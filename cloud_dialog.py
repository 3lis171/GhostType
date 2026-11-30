"""Small provider configuration dialog; no changes to text insertion."""
import queue
import threading
import webbrowser
import tkinter as tk
from tkinter import ttk, messagebox
from cloud import BASE, LABEL, FREE_ROUTER, list_models, generate_cloud, split_model
from credentials import read_key, save_key, delete_key

KEY_URLS = {'openrouter':'https://openrouter.ai/keys', 'groq':'https://console.groq.com/keys'}


def show_cloud_dialog(app, resume):
    root = app.root
    win = tk.Toplevel(root); win.title('GhostType — Cloud API'); win.configure(bg='#202124')
    win.transient(root); win.resizable(True, True); win.minsize(430, 350)
    panel = ttk.Frame(win, padding=18); panel.pack(fill='both', expand=True)
    provider, current = split_model(app.v['model'].get())
    if provider not in BASE: provider, current = 'openrouter', FREE_ROUTER
    p = tk.StringVar(value=provider); m = tk.StringVar(value=current); key = tk.StringVar(); status = tk.StringVar()
    key_status = tk.StringVar(); info = tk.StringVar(); results = queue.Queue(); busy = False; closed = False
    ttk.Label(panel,text='Cloud AI (optional)',font=('Segoe UI Semibold',15)).pack(anchor='w')
    ttk.Label(panel,text='Your selected instruction is sent to the chosen provider. Never use sensitive text without checking its privacy policy.',wraplength=450,justify='left').pack(anchor='w',pady=(5,12))
    ttk.Label(panel,text='Provider').pack(anchor='w')
    providers = ttk.Combobox(panel,textvariable=p,values=list(BASE),state='readonly'); providers.pack(fill='x')
    ttk.Label(panel,textvariable=info,wraplength=450,justify='left',style='Muted.TLabel').pack(anchor='w',pady=(4,8))
    ttk.Label(panel,textvariable=key_status).pack(anchor='w')
    entry = ttk.Entry(panel,textvariable=key,show='*'); entry.pack(fill='x',pady=(3,5))
    actions = ttk.Frame(panel); actions.pack(fill='x')
    def update_key_status():
        try: key_status.set('API key: saved in Windows Credential Manager' if read_key(p.get()) else 'API key: not configured')
        except Exception: key_status.set('API key: Credential Manager unavailable')
    def store():
        try: save_key(p.get(),key.get()); key.set(''); update_key_status(); status.set('Key saved. Refresh models or test the connection.')
        except (ValueError,RuntimeError) as e: status.set(str(e))
    def remove():
        try: delete_key(p.get()); key.set(''); update_key_status(); status.set('Key removed.')
        except (ValueError,RuntimeError) as e: status.set(str(e))
    save_btn = ttk.Button(actions,text='Save key',command=store); save_btn.pack(side='left')
    del_btn = ttk.Button(actions,text='Remove key',command=remove); del_btn.pack(side='left',padx=6)
    ttk.Button(actions,text='Get a key',command=lambda:webbrowser.open(KEY_URLS[p.get()])).pack(side='right')
    ttk.Label(panel,text='Model').pack(anchor='w',pady=(14,3))
    model_box = ttk.Combobox(panel,textvariable=m,state='readonly'); model_box.pack(fill='x')
    row = ttk.Frame(panel); row.pack(fill='x',pady=(7,0))
    def set_busy(value):
        nonlocal busy
        busy = value
        for button in (save_btn,del_btn,refresh_btn,test_btn,use_btn): button.config(state='disabled' if value else 'normal')
        providers.config(state='disabled' if value else 'readonly'); model_box.config(state='disabled' if value else 'readonly')
    def launch(kind):
        if busy: return
        provider = p.get(); selection = provider+'::'+m.get()
        if kind=='test':
            try: split_model(selection)
            except ValueError as e: status.set(str(e)); return
            if not messagebox.askyesno('Test cloud API','Send a non-sensitive test prompt to '+LABEL[provider]+'? This uses your API quota and may incur provider charges depending on your account.',parent=win): return
        set_busy(True); status.set('Contacting '+LABEL[provider]+'…')
        def work():
            try:
                value = list_models(provider) if kind=='models' else generate_cloud('Reply with OK only.',selection,'Return a short plain-text reply.',30)
                results.put((kind,value,None))
            except Exception as e:
                # Known provider errors are sanitized; do not display unexpected exception details.
                results.put((kind,None,str(e) if isinstance(e,(RuntimeError,ValueError)) else 'Cloud request failed.'))
        threading.Thread(target=work,daemon=True).start()
    refresh_btn=ttk.Button(row,text='Refresh models',command=lambda:launch('models')); refresh_btn.pack(side='left')
    test_btn=ttk.Button(row,text='Test connection',command=lambda:launch('test')); test_btn.pack(side='left',padx=6)
    ttk.Label(panel,textvariable=status,wraplength=450,justify='left').pack(anchor='w',fill='x',pady=(10,8))
    footer=ttk.Frame(panel); footer.pack(fill='x',side='bottom',pady=(6,0))
    def close():
        nonlocal closed
        if busy:
            status.set('Wait for the connection request to finish.'); return
        closed=True; key.set(''); win.destroy(); resume()
    def use():
        try:
            selection=p.get()+'::'+m.get(); split_model(selection)
            if not read_key(p.get()): raise ValueError('Save your API key first.')
            if key.get(): raise ValueError('Save or clear the unsaved API key first.')
            app.select_cloud(selection); close()
        except (ValueError,RuntimeError) as e: status.set(str(e))
    ttk.Button(footer,text='Close',command=close).pack(side='left')
    use_btn=ttk.Button(footer,text='Select model',style='Accent.TButton',command=use); use_btn.pack(side='right')
    def changed(*_):
        key.set(''); update_key_status()
        if p.get()=='openrouter':
            info.set('Free models only; availability and request quotas vary.')
            defaults=[FREE_ROUTER]
        else:
            info.set('Groq account required. Free-tier limits apply; paid accounts may incur charges.')
            defaults=[]
        if provider==p.get() and current and current not in defaults: defaults.append(current)
        model_box.config(values=defaults); m.set(current if current in defaults else defaults[0] if defaults else '')
        status.set('Save a key, then refresh models.')
    providers.bind('<<ComboboxSelected>>',changed); changed()
    def poll():
        if closed: return
        try: kind,value,error=results.get_nowait()
        except queue.Empty: pass
        else:
            set_busy(False)
            if error: status.set(error)
            elif kind=='models':
                model_box.config(values=value)
                if m.get() not in value: m.set(value[0] if value else '')
                status.set(f'{len(value)} models available.' if value else 'No supported models found.')
            else: status.set('Connection test succeeded. Text generation is available.')
        win.after(100,poll)
    win.protocol('WM_DELETE_WINDOW',close); win.grab_set(); win.after(100,poll)
    entry.focus_set()
