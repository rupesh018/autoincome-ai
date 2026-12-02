# Optional local Ollama mode

This mode requires a computer that stays available; it is not suitable for GitHub-hosted scheduled Actions because the runner cannot reach your phone or home computer by default.

1. Install Ollama on a computer.
2. Run `ollama pull llama3.2`.
3. Set `AI_PROVIDER=ollama`, `AI_BASE_URL=http://localhost:11434`, and `AI_MODEL=llama3.2`.
4. Run `python generate.py`.

For GitHub Actions, use a hosted API endpoint and repository secrets. Hosted API use may cost money.
