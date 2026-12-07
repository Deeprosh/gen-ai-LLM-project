# Project memory

## Product intent & audience

- Repo/project: automation tool that generates a `Dockerfile` for a sample Flask app using a local Ollama LLM (llama3.2:1b) via a Python script.
- Audience: developers on Linux who want LLM-assisted Dockerfile generation; README doubles as a setup/tutorial guide.
- Deliverable is intended as a publishable GitHub repository with thorough documentation.

## Brand personality & voice

- Tutorial-style, instructional documentation with copy-pasteable terminal commands.
- Practical, developer-oriented tone; includes troubleshooting guidance.

## Visual design & UX direction

- No UI beyond CLI and Markdown docs; emphasis on clear, ordered command blocks (Linux/bash).
- README structured as a step-by-step Linux setup guide: Ollama install → serve → pull model → venv → pip install → run script → Docker build/run.

## Decisions, constraints & rationale

- Stack: Python 3 + `requirements.txt`, local Ollama server (no cloud API), model `llama3.2:1b`.
- Key commands baked into docs: `curl -fsSL https://ollama.com/install.sh | sh`, `ollama serve`, `ollama pull llama3.2:1b`, `python3 -m venv venv`, `source venv/bin/activate`, `pip3 install -r requirements.txt`, `python3 generate_dockerfile.py`.
- Core script: `generate_dockerfile.py` sends a prompt to local Ollama, validates the LLM output, writes `Dockerfile`.
- Sample app included (`app.py` Flask + `requirements.txt`) so there is a real target to containerize; `.gitignore` excludes venv and generated artifacts.
- Workspace blocks git commands — repo publishing (git init/remote/push) left as manual steps for the user in the README flow.

## Open questions & assumptions

- Assumes Linux environment and Python 3 / pip3 preinstalled.
- Model choice (llama3.2:1b) assumed acceptable; no fallback model defined.
- Git remote/repo name and GitHub username not yet known; placeholders used.
- Docker build/run behavior of the generated Dockerfile not yet verified end-to-end.