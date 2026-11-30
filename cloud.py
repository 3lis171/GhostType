"""Explicit opt-in cloud providers. Fixed HTTPS hosts, no retries or paid fallback."""
import json
import re
from urllib.error import HTTPError, URLError
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler
from credentials import read_key

BASE = {'openrouter': 'https://openrouter.ai/api/v1', 'groq': 'https://api.groq.com/openai/v1'}
LABEL = {'openrouter': 'OpenRouter', 'groq': 'Groq'}
FREE_ROUTER = 'openrouter/free'
MODEL_ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9._:/-]{0,199}\Z')


def split_model(value):
    """Return provider/model for a saved selection, or local/model."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError('Choose an AI model.')
    if '::' not in value:
        if 'cloud' in value.lower():
            raise ValueError('Choose an installed local model, not an Ollama cloud model.')
        return 'ollama', value
    provider, model = value.split('::', 1)
    if provider not in BASE or not MODEL_ID.fullmatch(model) or '::' in model:
        raise ValueError('Choose a valid cloud provider and model.')
    if provider == 'openrouter' and model != FREE_ROUTER and not model.endswith(':free'):
        raise ValueError('This version supports OpenRouter free models only.')
    return provider, model


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def request_json(provider, path, payload=None, timeout=30):
    if provider not in BASE or path not in ('/models', '/chat/completions'):
        raise ValueError('Unsupported API request.')
    key = read_key(provider)
    if not key:
        raise RuntimeError(f'{LABEL[provider]} API key missing. Open Cloud API settings.')
    headers = {'Authorization': 'Bearer ' + key, 'Accept': 'application/json'}
    # Identify our Groq API client accurately instead of the urllib default.
    if provider == 'groq': headers['User-Agent'] = 'GhostType/0.3.1'
    if payload is not None: headers['Content-Type'] = 'application/json'
    req = Request(BASE[provider] + path, data=None if payload is None else json.dumps(payload).encode('utf-8'),
                  headers=headers, method='GET' if payload is None else 'POST')
    try:
        # Do not forward secrets or selected text through configured HTTP proxies/redirects.
        with build_opener(ProxyHandler({}), NoRedirect()).open(req, timeout=timeout) as reply:
            data = json.load(reply)
    except HTTPError as e:
        code = e.code; e.close()
        reason = {400:'request or model not supported',401:'API key rejected',402:'credits or billing required',
                  403:'access denied',404:'model or endpoint unavailable',408:'request timed out',
                  429:'rate limit or free quota reached'}.get(code, 'provider unavailable' if code >= 500 else 'request rejected')
        raise RuntimeError(f'{LABEL[provider]}: {reason} (HTTP {code}).') from None
    except (URLError, TimeoutError, OSError):
        raise RuntimeError(f'{LABEL[provider]}: network connection failed or timed out.') from None
    except (ValueError, UnicodeError):
        raise RuntimeError(f'{LABEL[provider]} returned an unreadable response.') from None
    if not isinstance(data, dict) or data.get('error'):
        raise RuntimeError(f'{LABEL[provider]} returned an API error. Check the model, key and quota.')
    return data


def list_models(provider):
    data = request_json(provider, '/models')
    rows = data.get('data')
    if not isinstance(rows, list):
        raise RuntimeError(f'{LABEL[provider]} returned no model list.')
    ids = set()
    for row in rows:
        if not isinstance(row, dict): continue
        model = row.get('id')
        if not isinstance(model, str) or not MODEL_ID.fullmatch(model): continue
        if provider == 'openrouter':
            if not model.endswith(':free'): continue
            # Exclude image/audio-only models when modality metadata is available.
            arch = row.get('architecture') or {}
            if not isinstance(arch, dict): continue
            if arch.get('input_modalities') and 'text' not in arch['input_modalities']: continue
            if arch.get('output_modalities') and 'text' not in arch['output_modalities']: continue
        elif row.get('active') is False: continue
        elif any(word in model.lower() for word in ('whisper', 'tts', 'guard', 'moderation', 'embed', 'speech')): continue
        ids.add(model)
    return ([FREE_ROUTER] if provider == 'openrouter' else []) + sorted(ids - {FREE_ROUTER})


def generate_cloud(prompt, selection, system, timeout=120):
    provider, model = split_model(selection)
    if provider not in BASE: raise ValueError('Choose a cloud provider.')
    payload = {'model': model, 'messages': [{'role':'system','content':system}, {'role':'user','content':prompt}], 'stream': False}
    data = request_json(provider, '/chat/completions', payload, timeout)
    try:
        choice = data['choices'][0]
        if choice.get('finish_reason') in ('length', 'content_filter', 'error'):
            raise RuntimeError(f'{LABEL[provider]} returned an incomplete or blocked response; nothing inserted.')
        content = choice['message']['content']
        if not isinstance(content, str) or not content.strip(): raise ValueError()
        return content.strip()
    except (KeyError, IndexError, TypeError, AttributeError, ValueError):
        raise RuntimeError(f'{LABEL[provider]} returned no usable text response.') from None
