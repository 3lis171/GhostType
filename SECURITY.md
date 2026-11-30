# Security and responsible disclosure

GhostType is early-alpha software. Treat all releases as experimental. Use non-sensitive test text in a disposable editor first.

## Reporting

If you find a security problem, use [GitHub private vulnerability reporting](https://github.com/3lis171/GhostType/security/advisories/new) if enabled. If it is unavailable, open a minimal [issue](https://github.com/3lis171/GhostType/issues/new) asking for a private contact channel; do not include exploit details, credentials or sensitive data publicly. No response-time guarantee is made.

## API keys and data

- Never commit an API key or include one in screenshots or reports. Revoke and replace exposed keys in your provider account.
- Keys are stored in Windows Credential Manager; cloud requests send the selected instruction and a short system instruction to the provider.
- Cloud quotas, billing and provider data policies are controlled by the provider.
- Clipboard preservation is best-effort plain text only. Avoid confidential documents, password fields, terminals and auto-submitting forms.
- Keep Windows security protections enabled. No signed executable is currently provided.

For usage guidance see [README](README.md).
