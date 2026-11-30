import io, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError, URLError
import cloud
from engine import generate
from settings import validate, DEFAULTS, save, load

class CloudTests(unittest.TestCase):
    def test_local_unchanged(self):
        self.assertEqual(cloud.split_model('qwen3:8b'), ('ollama','qwen3:8b'))
    def test_openrouter_free_router(self):
        self.assertEqual(cloud.split_model('openrouter::openrouter/free'), ('openrouter','openrouter/free'))
    def test_reject_paid_openrouter(self):
        with self.assertRaises(ValueError): cloud.split_model('openrouter::openai/gpt-5')
    def test_reject_invalid_provider(self):
        for model in ('evil::model','groq::https://evil.example?x','openrouter::a:free::b','qwen:cloud'):
            with self.subTest(model=model), self.assertRaises(ValueError): cloud.split_model(model)
    @patch('cloud.request_json')
    def test_engine_cloud_dispatch(self, req):
        req.return_value={'choices':[{'message':{'content':' OK '},'finish_reason':'stop'}]}
        self.assertEqual(generate('Say OK','openrouter::openrouter/free'),'OK')
        provider,path,payload,timeout=req.call_args.args
        self.assertEqual((provider,path),('openrouter','/chat/completions'))
        self.assertEqual(payload['model'],'openrouter/free')
        self.assertEqual(payload['messages'][1],{'role':'user','content':'Say OK'})
        self.assertFalse(payload['stream']); self.assertNotIn('models',payload)
    @patch('cloud.request_json')
    def test_no_paid_fallback(self, req):
        req.side_effect=RuntimeError('quota reached')
        with self.assertRaisesRegex(RuntimeError,'quota'): generate('Hi','openrouter::openrouter/free')
        req.assert_called_once()
    @patch('cloud.request_json')
    def test_groq_dispatch(self, req):
        req.return_value={'choices':[{'message':{'content':'Hi'}}]}
        self.assertEqual(generate('Hi','groq::openai/gpt-oss-20b'),'Hi')
        self.assertEqual(req.call_args.args[0],'groq')
    @patch('cloud.request_json')
    def test_malformed_and_empty(self, req):
        for data in ({},{'choices':[]},{'choices':[{'message':{'content':None}}]},{'choices':[{'message':{'content':' '}}]}):
            req.return_value=data
            with self.assertRaisesRegex(RuntimeError,'no usable text'): generate('Hi','openrouter::openrouter/free')
    @patch('cloud.request_json')
    def test_incomplete_output_rejected(self, req):
        req.return_value={'choices':[{'finish_reason':'length','message':{'content':'partial'}}]}
        with self.assertRaisesRegex(RuntimeError,'incomplete'): generate('Hi','openrouter::openrouter/free')
    @patch('cloud.request_json')
    def test_free_list(self, req):
        req.return_value={'data':[{'id':'z/model:free'},{'id':'a/paid'},{'id':'a/vision:free','architecture':{'output_modalities':['image']}},{'id':'a/model:free'}]}
        self.assertEqual(cloud.list_models('openrouter'),['openrouter/free','a/model:free','z/model:free'])
    @patch('cloud.request_json')
    def test_groq_list(self, req):
        req.return_value={'data':[{'id':'whisper-large'},{'id':'model-a','active':False},{'id':'model-b','active':True}]}
        self.assertEqual(cloud.list_models('groq'),['model-b'])
    @patch('cloud.read_key',return_value=None)
    @patch('cloud.build_opener')
    def test_missing_key_no_network(self, opener,key):
        with self.assertRaisesRegex(RuntimeError,'key missing'): cloud.request_json('groq','/models')
        opener.assert_not_called()
    @patch('cloud.read_key',return_value='test-secret')
    @patch('cloud.build_opener')
    def test_https_auth_and_endpoint(self, opener,key):
        opener.return_value.open.return_value=io.BytesIO(b'{"data":[]}')
        self.assertEqual(cloud.request_json('groq','/models'),{'data':[]})
        req=opener.return_value.open.call_args.args[0]
        self.assertEqual(req.full_url,'https://api.groq.com/openai/v1/models')
        self.assertEqual(req.get_header('Authorization'),'Bearer test-secret')
        self.assertIsInstance(opener.call_args.args[1],cloud.NoRedirect)
        self.assertEqual(req.get_header('User-agent'),'GhostType/0.3.1')
    @patch('cloud.read_key',return_value='test-secret')
    @patch('cloud.build_opener')
    def test_groq_client_identity_for_generation_only_groq(self, opener,key):
        for provider in ('groq','openrouter'):
            opener.return_value.open.return_value=io.BytesIO(b'{"choices":[]}')
            cloud.request_json(provider,'/chat/completions',{'model':'example'})
            req=opener.return_value.open.call_args.args[0]
            self.assertEqual(req.get_header('User-agent'), 'GhostType/0.3.1' if provider=='groq' else None)
            self.assertEqual(req.get_method(),'POST')
    @patch('cloud.read_key',return_value='test-secret')
    @patch('cloud.build_opener')
    def test_errors_sanitized(self, opener,key):
        for code,reason in ((401,'key rejected'),(402,'billing required'),(429,'quota reached'),(503,'provider unavailable'),(302,'request rejected')):
            opener.return_value.open.side_effect=HTTPError('https://example.com',code,'test-secret',{},io.BytesIO(b'test-secret'))
            with self.assertRaises(RuntimeError) as caught: cloud.request_json('openrouter','/models')
            self.assertIn(reason,str(caught.exception)); self.assertNotIn('test-secret',str(caught.exception))
    @patch('cloud.read_key',return_value='test-secret')
    @patch('cloud.build_opener')
    def test_network_error(self, opener,key):
        opener.return_value.open.side_effect=URLError('private details')
        with self.assertRaisesRegex(RuntimeError,'network connection failed'): cloud.request_json('groq','/models')
    def test_settings_never_save_key(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'settings.json'; s={**DEFAULTS,'model':'openrouter::openrouter/free','api_key':'secret-value'}
            save(s,p); self.assertNotIn('secret-value',p.read_text()); self.assertEqual(load(p)['model'],s['model'])
    def test_no_invalid_cloud_settings(self):
        with self.assertRaises(ValueError): validate({**DEFAULTS,'model':'openrouter::paid/model'})

if __name__=='__main__': unittest.main()
