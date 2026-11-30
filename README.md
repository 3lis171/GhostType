<p align="center">
  <img src="assets/ghosttype-logo.png" alt="GhostType" width="420">
</p>
<h1 align="center">Your AI. Right where you type.</h1>
<p align="center">
  AI-powered text generation inside your Windows applications.<br>
  Select text, press a shortcut, and get an answer without switching windows.
</p>
<p align="center">
  <a href="https://github.com/3lis171/GhostType/releases"><img alt="Release" src="https://img.shields.io/badge/release-v0.3.1%20alpha-555"></a>
  <img alt="Windows" src="https://img.shields.io/badge/platform-Windows%2010%20%2F%2011-0078D4">
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-555"></a>
</p>
<p align="center">
  <a href="https://github.com/3lis171/GhostType/releases"><b>Download</b></a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#choose-your-ai">AI providers</a> ·
  <a href="https://github.com/3lis171/GhostType/issues">Report an issue</a>
</p>

## What is GhostType?

GhostType is a free, open-source, local-first AI assistant for Windows. It turns selected instructions into AI-generated text in compatible applications. No separate chat window or manual copy-and-paste workflow is required.

1. Select a question or instruction in your text editor.
2. Press **Ctrl + Shift + Space**.
3. GhostType sends the instruction to your chosen AI and replaces the selected text with the response.

**New in v0.3.1:** use cloud AI through Groq or OpenRouter, even on computers that cannot comfortably run local models. The existing v0.3 keyboard shortcuts, typing modes and clipboard approach are retained.

## Features

- **Instant mode:** insert the complete AI response in one action.
- **Paced typing:** output printable single-line text character by character, with adjustable speed and optional simulated corrections.
- **Local or cloud:** choose Ollama, Groq or OpenRouter.
- **Bring your own API key:** optional cloud access; keys are stored in Windows Credential Manager.
- **Desktop controls:** configurable shortcuts, pause/cancel, system tray and optional launch at Windows sign-in.

## Choose your AI

| Provider | Runs on | Requirements | Cost |
| --- | --- | --- | --- |
| **Ollama** | Your computer | Ollama and a compatible local model | No provider API fee; hardware and electricity are your responsibility |
| **Groq** | Cloud | Internet, account, API key | Free tier available; paid accounts may incur charges |
| **OpenRouter** | Cloud | Internet, account, API key | This version accepts only `openrouter/free` and `:free` model IDs |

Cloud providers have their own quotas, account terms, availability and privacy policies. GhostType does not include shared API keys, buy credits, or automatically fall back to paid models. No GhostType subscription is required. The model you use depends on your selection; `openrouter/free` routes to available free models and is not a fixed ChatGPT model.

## Installation

**Requirements:** Windows 10/11, [Python](https://www.python.org/downloads/windows/) with Tcl/Tk, and Python dependencies from `requirements.txt`. Ollama is optional if you choose cloud AI.

1. Open [Releases](https://github.com/3lis171/GhostType/releases) and download the v0.3.1 application ZIP. Extract it into a new folder. If using the repository source ZIP, open the `ghosttype-v0.3.1` subfolder.
2. If upgrading, disable automatic startup in the old version and exit it completely from the tray before launching the new one. Keep the old folder as a backup.
3. Open PowerShell in the folder that contains `app.py` and run:

   ```powershell
   py -m pip install -r requirements.txt
   py app.py
   ```

   Alternatively, after reviewing the source, use `Setup.cmd` once and `Start GhostType.cmd` to launch. Keep Windows security enabled; do not bypass warnings for blocked launchers.

### Option A — Cloud AI (no local model download)

1. Create your own API key: [Groq](https://console.groq.com/keys) or [OpenRouter](https://openrouter.ai/keys). To avoid cloud charges, stay on the provider's free offering, avoid buying credits or enabling paid billing, and check your account usage.
2. Open **Cloud API…** in GhostType and choose your provider.
3. Paste the key into the masked field and click **Save key**. Clear the copied key from your clipboard and clipboard history if applicable. Never share it in an issue or screenshot.
4. Click **Refresh models**, then choose a model. For OpenRouter, `openrouter/free` is available as an automatic free-model selector.
5. Click **Test connection** to send a small test request (uses quota and may incur charges on a paid account).
6. Click **Select model**, then **Apply changes** in the main window. Confirm the cloud-processing notice.

Check your actual usage and limits in [Groq Console](https://console.groq.com/) or [OpenRouter Activity](https://openrouter.ai/activity). A saved provider label is not proof of a live connection. Internet access is required for cloud generation.

### Option B — Local AI (no cloud account needed)

Install [Ollama](https://ollama.com/) and download a compatible local model, for example:

```powershell
ollama pull qwen2.5:1.5b
```

Start Ollama, click **Refresh** in GhostType, choose an installed local model and click **Apply changes**. Larger models may require more memory and take longer to generate responses. Model licenses are separate from GhostType's software license.

## Quick start

Open Notepad and type a disposable instruction:

> Explain gravity in one sentence.

Highlight the instruction, press **Ctrl + Shift + Space** and wait for the replacement. Keep the selected text and window unchanged while the AI works. Review the result before using it elsewhere.

| Default shortcut | Action |
| --- | --- |
| `Ctrl + Shift + Space` | Instant replacement |
| `Ctrl + Shift + F9` | Paced typing |
| `Esc` | Stop paced typing |

Shortcuts can be customised. **Pause** disables shortcut processing; **Cancel task** prevents pending output from being inserted but does not abort the provider's HTTP request or refund usage.

## Privacy and safety

- Local mode uses the configured local Ollama endpoint. Verify your model and local setup independently.
- Cloud mode sends the selected instruction and a short system instruction over HTTPS to the chosen provider, which may process or retain data under its own policies. Do not send sensitive or confidential text without appropriate permission.
- GhostType does not save prompt or response logs. Cloud credentials are stored in Windows Credential Manager rather than settings files. Other software running as the same Windows user may have access to those credentials.
- The clipboard is used internally; restoration is best-effort plain text only. Rich content and clipboard history are not preserved.
- Use AI-generated text responsibly. Review it for accuracy and do not misrepresent generated output as human-authored. Avoid password fields, important documents, terminals and auto-submitting forms.

## Known limitations

GhostType is early-alpha software, not a production-ready Windows integration. It does not guarantee compatibility with every application. Paced typing supports only printable single-line responses; cancellation can leave partial output. Focus/selection checks reduce but do not eliminate race conditions. There is no universal undo, signed executable or standalone installer. Small windows and display scaling may clip controls. Cloud failures and rate limits are possible.

## Troubleshooting

| Problem | What to try |
| --- | --- |
| No response to shortcut | Exit other GhostType versions, check shortcuts and click Apply changes. |
| Cloud model list is empty | Save the correct provider key, then Refresh models. Check the status message. |
| HTTP 401 / 403 | Check the key, account/project permissions and internet connection. Use v0.3.1 including the Groq client-identification fix. |
| HTTP 402 / 429 | Check billing, quota or rate limits; wait or manually switch providers. No automatic paid fallback. |
| Clipboard error | Save important clipboard content elsewhere and copy plain text before retrying. |
| Paced mode cannot insert a response | Use instant mode for multiline text. |
| App does not launch | Run `py app.py` in the application folder and review the terminal error. |

## Development & feedback

Source: [`ghosttype-v0.3.1/`](ghosttype-v0.3.1/) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md)

```powershell
cd ghosttype-v0.3.1
py -m pip install -r requirements.txt
py -m unittest discover -v
```

The v0.3.1 Groq hotfix passes 31 automated tests in the development environment. The maintainer has reported successful live OpenRouter and Groq tests; full Windows compatibility and security validation remain incomplete.

Found a bug? [Open an issue](https://github.com/3lis171/GhostType/issues/new) with your Windows version, GhostType version, provider/model, affected application and steps to reproduce. Remove API keys and sensitive text from diagnostic reports. Contributions are welcome.

## License

GhostType source code is available under the [MIT License](LICENSE). Third-party libraries, AI models and cloud services have separate licenses and terms.

---
<p align="center"><b>GhostType — Local or cloud. Your choice.</b></p>
