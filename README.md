<p align="center">
  <img src="./ghosttype-logo.png" alt="GhostType" width="420">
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
  <img alt="AI Providers" src="https://img.shields.io/badge/AI%20providers-3-555">
</p>

<p align="center">
  <a href="https://github.com/3lis171/GhostType/releases"><b>Download</b></a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#choose-your-ai">AI providers</a> ·
  <a href="https://github.com/3lis171/GhostType/issues">Report an issue</a>
</p>

---

## What is GhostType?

GhostType is a free, open-source, local-first AI assistant for Windows that brings artificial intelligence directly into your existing applications.

No separate chat window. No switching applications. No manual copying and pasting.

1. Select a question or instruction in a compatible application.
2. Press **Ctrl + Shift + Space**.
3. GhostType generates an answer and replaces the selected text directly.

**New in v0.3.1:** Cloud AI through Groq and OpenRouter makes GhostType accessible to users without powerful hardware or large local AI models.

## Features

- **Instant Mode** — Insert the complete AI response immediately.
- **Paced Typing** — Generate text character by character at an adjustable speed.
- **Local AI** — Run compatible models locally through Ollama.
- **Cloud AI** — Access external AI models through Groq and OpenRouter.
- **Bring Your Own API Key** — Connect your personal cloud API account.
- **Credential Storage** — API keys are stored in Windows Credential Manager.
- **Custom Shortcuts** — Configure GhostType to match your workflow.
- **System Tray** — Keep GhostType running in the background.
- **Optional Startup** — Launch GhostType automatically when signing into Windows.
- **Pause and Cancel** — Control when GhostType processes and inserts text.

## Choose your AI

GhostType is model-independent. Choose the provider that works best for your computer and workflow.

| Feature | Ollama | Groq | OpenRouter |
| --- | --- | --- | --- |
| Processing | Local | Cloud | Cloud |
| Free option | Yes | Yes | Yes |
| API key required | No | Yes | Yes |
| Internet required for generation | No | Yes | Yes |
| Local model download | Yes | No | No |
| External usage limits | No | Yes | Yes |

### Ollama

Run AI directly on your computer without a cloud account. Performance depends on your hardware and selected model.

Website: [ollama.com](https://ollama.com/)

### Groq

Fast cloud-based AI generation without downloading local models. Recommended as a starting point for users with less powerful computers.

Website: [groq.com](https://groq.com/)

API keys: [console.groq.com/keys](https://console.groq.com/keys)

### OpenRouter

Access a range of AI models through a single API. GhostType v0.3.1 restricts OpenRouter to free model identifiers, including `openrouter/free` and `:free` models.

Website: [openrouter.ai](https://openrouter.ai/)

API keys: [openrouter.ai/keys](https://openrouter.ai/keys)

> Cloud providers have independent usage limits, availability, privacy policies and account terms. Free tiers are available but are not unlimited. Paid Groq accounts may incur charges. GhostType does not purchase credits or automatically fall back to paid models.

## Installation

### Requirements

- Windows 10 or Windows 11
- Python with Tcl/Tk support
- Python dependencies listed in `requirements.txt`
- Internet access for cloud AI
- Ollama only if you want to use local AI

Download Python from [python.org](https://www.python.org/downloads/windows/).

### Step 1 — Download GhostType

Visit the [Releases page](https://github.com/3lis171/GhostType/releases) and download **GhostType v0.3.1**.

Extract the ZIP into a new folder.

If you download the repository source code instead, use the main directory containing `app.py`. The `ghosttype-v0.3` directory contains the previous version.

If upgrading, disable automatic startup in the old version and exit it completely before starting the new version.

### Step 2 — Install dependencies

Open PowerShell in the folder containing `app.py` and run:

```powershell
py -m pip install -r requirements.txt
```

### Step 3 — Start GhostType

```powershell
py app.py
```

Alternatively, after reviewing the source code, you can use:

- `Setup.cmd` — Install dependencies.
- `Start GhostType.cmd` — Launch GhostType.

Keep Windows security enabled. Do not bypass security warnings for blocked launchers.

## Configure Cloud AI

No Ollama installation or local model download is required when using a cloud provider.

1. Create a personal API key through [Groq](https://console.groq.com/keys) or [OpenRouter](https://openrouter.ai/keys).
2. Open GhostType.
3. Click **Cloud API...**
4. Select your preferred provider.
5. Paste your API key into the masked field.
6. Click **Save key**.
7. Click **Refresh models**.
8. Select an available AI model.
9. Click **Test connection**.
10. Click **Select model**.
11. Click **Apply changes** in the main window and confirm the cloud-processing notice.

For OpenRouter, select `openrouter/free` to automatically route requests to available free models.

API keys are stored in Windows Credential Manager. Never share your API key publicly or include it in screenshots.

### Cloud usage and costs

GhostType itself is free and does not require a subscription.

To avoid cloud charges, remain on your provider's free offering, avoid purchasing credits or enabling paid billing, and monitor your usage.

- [Groq Console](https://console.groq.com/)
- [OpenRouter Activity](https://openrouter.ai/activity)
- [OpenRouter Credits](https://openrouter.ai/credits)

Connection tests also consume provider quota. Free model availability and usage limits may change.

## Configure Local AI

Install [Ollama](https://ollama.com/) and download a compatible model.

For example:

```powershell
ollama pull qwen2.5:1.5b
```

For computers with more available memory:

```powershell
ollama pull qwen2.5:7b
```

Start Ollama, open GhostType and refresh the local model list.

Select your preferred model and click **Apply changes**.

Larger models may provide better responses but require more memory and processing power. AI model licenses are separate from GhostType's software license.

## Quick Start

Open Notepad and type:

> Explain gravity in one sentence.

Highlight the sentence and press:

**Ctrl + Shift + Space**

GhostType will generate an answer and replace the selected instruction.

Keep the selected text and active window unchanged during generation. Review the result before using it elsewhere.

## Keyboard Shortcuts

| Default shortcut | Action |
| --- | --- |
| `Ctrl + Shift + Space` | Instant AI response |
| `Ctrl + Shift + F9` | Paced typing |
| `Esc` | Stop paced typing |

Shortcuts can be customised in the application.

**Pause** disables shortcut processing.

**Cancel task** prevents pending output from being inserted. It does not necessarily terminate the external API request or refund provider usage.

## Privacy and Safety

GhostType gives users the choice between local and cloud AI.

- Local mode uses the configured Ollama endpoint.
- Cloud mode sends selected instructions and a short system instruction over HTTPS to the selected AI provider.
- GhostType does not save prompt or response logs.
- API keys are stored in Windows Credential Manager rather than settings files.
- Other software running under the same Windows user may have access to stored credentials.
- Clipboard restoration is best-effort and supports plain text only. Rich clipboard content and clipboard history are not preserved.
- Do not send confidential or sensitive information to cloud providers without appropriate permission.
- Review AI-generated content for accuracy and use it responsibly.
- Do not misrepresent AI-generated content as human-authored.
- Avoid using GhostType in password fields, terminals, important documents or auto-submitting forms.

Cloud providers process information according to their own privacy policies and terms of service.

## Troubleshooting

| Problem | Solution |
| --- | --- |
| GhostType does not launch | Run `py app.py` in PowerShell and check the error message. |
| Keyboard shortcut does not work | Exit other GhostType versions and check your shortcut settings. |
| Cloud model list is empty | Save your API key and click Refresh models. |
| HTTP 401 or 403 | Check your API key, provider permissions and internet connection. |
| HTTP 402 or 429 | Check your provider's billing settings, quota and rate limits. |
| Local models are not displayed | Make sure Ollama is running. |
| Local generation is too slow | Use a smaller local model or switch to cloud AI. |
| Clipboard error | Save important clipboard content elsewhere and copy plain text before retrying. |
| Paced typing fails | Use Instant Mode for multiline responses. |

## Known Limitations

GhostType is currently in early alpha development.

- Compatibility with every Windows application is not guaranteed.
- Paced typing supports printable single-line responses.
- Cancelling paced typing may leave partially inserted text.
- Clipboard restoration is limited to plain text.
- Focus and selection checks do not eliminate every possible race condition.
- Cloud providers may experience outages or usage restrictions.
- Small windows and display scaling may clip interface controls.
- No universal undo functionality.
- No standalone installer or digitally signed executable yet.

Always test GhostType with disposable text before using it in important applications.

## Version History

### v0.3.1 — Cloud AI Update

- Added Groq API support.
- Added OpenRouter API support.
- Added cloud model selection.
- Added API connection testing.
- Added Windows Credential Manager integration.
- Fixed Groq HTTP 403 connection issue.
- Retained the existing v0.3 interface and typing functionality.

### v0.3.0 — Desktop Application

- Graphical user interface.
- Local Ollama integration.
- Configurable keyboard shortcuts.
- System tray integration.
- Instant and paced typing modes.

For more information, see the [Changelog](CHANGELOG.md).

## Development

The current GhostType source code is located in the main repository directory.

The previous v0.3 version is preserved in `ghosttype-v0.3/`.

To run the automated tests, open PowerShell in the main repository directory:

```powershell
py -m pip install -r requirements.txt
py -m unittest discover -v
```

### Development Status

- 31 automated tests passed in the development environment.
- Local Ollama generation tested.
- OpenRouter integration tested by the maintainer.
- Groq integration tested by the maintainer.

Broader Windows compatibility and independent security validation remain outstanding.

## Feedback and Contributions

GhostType is an open-source project. Feedback, bug reports and contributions are welcome.

When reporting an issue, please include:

- GhostType version
- Windows version
- Selected AI provider and model
- Affected application
- Steps to reproduce the issue
- Relevant error messages

Remove API keys and sensitive information before submitting a report.

[Report an issue](https://github.com/3lis171/GhostType/issues/new)

For security-related information, see [SECURITY.md](SECURITY.md).

## License

GhostType is released under the [MIT License](LICENSE).

Third-party libraries, AI models and cloud services are subject to their own licenses and terms.

---

<p align="center">
  <b>GhostType</b>
</p>

<p align="center">
  Local or cloud. Your choice.
</p>

<p align="center">
  Free · Open Source · Windows
</p>

<p align="center">
  <a href="https://github.com/3lis171/GhostType/releases">Download GhostType</a> ·
  <a href="https://github.com/3lis171/GhostType/issues">Feedback</a>
</p>
