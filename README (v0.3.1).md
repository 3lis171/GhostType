# GhostType v0.3.1 — Cloud AI (Windows alpha)

A small update based on the working v0.3.0 desktop edition, **not** the v0.4 branch. The existing text selection, clipboard restoration, Win32 hotkey registration and paced output logic are retained. Cloud inference is optional and uses your own API key. This is early-alpha software, not a production-ready release.

## Start or upgrade

1. Fully exit other GhostType versions through the notification-area menu (or Ctrl+C for the CLI). If you enabled Windows startup, disable it in the old version first. Only one version should run at once.
2. Extract this archive into a new folder; keep v0.3.0 as your backup.
3. Python with Tcl/Tk and pyperclip are required. Existing users do not need to reinstall them. For a fresh installation, inspect the source and install dependencies with `py -m pip install -r requirements.txt` in the extracted folder (or use the Setup.cmd convenience launcher). Keep Windows security enabled; report blocked files.
4. Open `Start GhostType.cmd` or, for a visible troubleshooting terminal, run `py app.py` in the folder. If Windows blocks a launcher, do not disable protection; report the warning and review the source before using the development workflow.
5. Use the same settings interface and shortcuts as v0.3.0.

## Cloud AI — no Ollama or model download needed

1. Create your own account/API key at [OpenRouter](https://openrouter.ai/keys) or [Groq](https://console.groq.com/keys). Use Groq on its Free plan or OpenRouter free models. Do not share keys in screenshots, issues, chat or source code.
2. In GhostType, click **Cloud API…** (top of the settings window). Shortcuts are suspended while entering credentials.
3. Choose `openrouter` or `groq`, paste your key into the masked field and click **Save key**. Credentials are stored in Windows Credential Manager, not in settings.json. Clear a copied API key from the clipboard when you have finished setting it up (and consider clearing clipboard history if enabled).
4. Click **Refresh models** and pick an available model. For OpenRouter, `openrouter/free` automatically selects a free model; individual `:free` models are also supported. This build does not allow OpenRouter paid model IDs. Groq lists models from your account and may charge on a paid plan; check your plan before sending requests.
5. Optionally click **Test connection**. This sends a short non-sensitive test prompt and uses quota; charges may apply depending on the provider/account.
6. Click **Select model**, then **Apply changes** on the main window, and confirm the cloud-processing notice. The header should show `Cloud: OpenRouter (active)` or `Cloud: Groq (active)`. This indicates the saved provider selection, not a live connection guarantee.
7. In Notepad type and highlight `Explain gravity in one sentence.` Press Ctrl+Shift+Space. Keep the selected text and window unchanged until insertion finishes.

The app has no hosted inference backend, includes no API keys, does not purchase credits or automatically retry with paid models. Provider free quotas and availability can change; a cloud request can fail or be slow. GPT/Claude/Gemini flagship models are not promised free and are not directly integrated in this preview.

**Local mode:** To switch back, start Ollama, click Refresh in the main window, choose an installed local model (no `provider::` prefix), and Apply changes. Local requests use the unchanged Ollama loopback endpoint. An unavailable Ollama service does not prevent cloud use.

## Controls

- Ctrl+Shift+Space: instant replacement of the selected instruction with its response.
- Ctrl+Shift+F9: paced character-by-character output, single-line printable text only.
- Esc: stop paced output. Partial output may remain; review or undo in the target editor.
- Cancel task: prevents insertion when pending generation returns; does not cancel the underlying HTTP request or refund quota/charges.
- Pause: disables shortcut processing (registered hotkeys remain reserved).
- Apply changes: registers shortcuts and saves preferences. The modifier is Ctrl+Shift, keys are Space or F6–F12. Choose two different keys.
- Refresh: lists installed Ollama models; use Cloud API… > Refresh models for cloud models.
- Close: hides the window if notification-area preference is enabled and registration succeeded. Double-click tray icon to restore or right-click > Exit to quit.
- Windows startup: optional per-user registry entry. Disable before moving the folder. Versions share this registry entry; never enable two versions simultaneously.
- To remove a cloud key, use Cloud API… > Remove key. You may also remove the GhostType/API credentials through Windows Credential Manager. The v0.3.1 preferences file is `%LOCALAPPDATA%\GhostType\settings-v0.3.1.json`. Local preferences from v0.3 may be imported on first start, with startup disabled. v0.3.0 settings are left untouched.

## Troubleshooting

- Groq HTTP 403: this hotfix explicitly identifies the Groq HTTP client as GhostType/0.3.1. If access is still denied, check the Groq account/project permissions and test the official API client. This does not change quotas, billing, or access permissions. The maintainer reported successful Groq testing after this fix; other account/network setups may differ.

- No shortcut response: fully exit other GhostType versions; select different shortcuts if needed. After selecting a cloud model, Apply changes is required.
- Missing/invalid API key: save the correct provider key in Cloud API settings and run Test connection.
- HTTP 429: rate limit/free quota exhausted. Wait or switch providers explicitly. HTTP 402: credits/billing required. No automatic paid fallback.
- Network error: internet access is required for cloud models. No system HTTP proxy or redirect is used by the cloud client; networks that require a proxy may not work.
- Clipboard contains non-text data: v0.3's existing safety check remains. Save important clipboard content elsewhere and copy plain text before activation.
- Paced mode fails with multiline text: use instant mode; paced mode is limited to printable single-line responses.
- App won't launch: open PowerShell in the extracted folder and run `py app.py`. If dependencies are missing, run `py -m pip install -r requirements.txt`. Tkinter requires a Python build including Tcl/Tk.

## Privacy and safety

Local inference remains local to the configured Ollama service; independently verify its configuration. In cloud mode, the selected instruction and a short system instruction are sent over HTTPS to the selected external provider on explicit shortcut activation. Cloud providers may retain/process data under their own policies. Do not use confidential text without appropriate permission. GhostType does not save prompt or answer logs. API keys are stored using Windows Credential Manager; other software running as the same Windows user may have access. No key is embedded in source or settings. Do not use your provider's paid plan if you do not want charges.

Use Notepad and disposable text first. Avoid password fields, important documents, terminals or forms that auto-submit. The v0.3 engine checks selection, focus and clipboard sequence before insertion, but race conditions remain. Editing within the same control can interfere. Clipboard restoration is best-effort plain text only; rich formats and clipboard history are not preserved. Do not assume generated text is human-authored. Review all generated content. No universal undo or signed installer. The minimal layout changes reserve space for the footer; small display sizes may still clip other settings and Windows DPI behavior needs live testing.

## Tests

Run `py -m unittest discover -v` from the project folder. 31 automated tests passed in the development environment. A Linux/Tk GUI smoke test with a mocked Windows backend checked the footer at three sizes, red errors, the cloud dialog and activation without Ollama. The maintainer reported successful live OpenRouter and Groq testing. Full Windows integration, model availability, costs and Windows rendering still require broader validation. No live API keys were used in automated development tests.

## License

MIT for the GhostType source. Model, provider and dependency terms are separate. Review licenses, security and distribution requirements before publishing. No direct Gemini, OpenAI or Anthropic API integration, no payment system and no premium modules in this preview.
