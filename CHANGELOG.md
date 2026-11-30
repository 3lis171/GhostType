# Changelog

## v0.3.1 — Cloud AI (alpha)

### Added
- Optional OpenRouter and Groq integration with user-supplied API keys.
- Cloud provider/model selection, model refresh and connection test.
- Windows Credential Manager storage for cloud API keys.
- Separate v0.3.1 settings file and cloud-processing confirmation.

### Fixed
- Groq HTTP 403 observed during model discovery: identify the client as `GhostType/0.3.1`. The maintainer confirmed the hotfix worked.
- Minor status/footer improvements and red error messages.

### Retained
- v0.3 desktop UI, Windows shortcuts, clipboard approach, instant and paced typing, local Ollama inference.
- OpenRouter is restricted to free model IDs; no automatic paid fallback.

### Validation
- 31 automated tests passed in the development environment. Live OpenRouter and Groq tests reported successful by the maintainer. Full Windows integration and distribution/security review are pending.

## v0.3.0 — Desktop alpha

- Desktop configuration interface, Ollama model detection, system tray, configurable shortcuts and optional Windows startup.
- Instant and paced text generation.
