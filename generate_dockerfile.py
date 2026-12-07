"""
generate_dockerfile.py

Uses a local Ollama LLM (llama3.2:1b) to automatically generate a
Dockerfile for this project. The generated Dockerfile is written to
the current directory as "Dockerfile".
"""

import json
import sys

import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:1b"

PROMPT = """You are an expert DevOps engineer. Generate ONLY a Dockerfile
for a Python Flask application with no explanations, no markdown fences,
and no commentary before or after the file content.

Requirements:
- Base image: python:3.12-slim
- Set a working directory /app
- Copy requirements.txt first and install dependencies (leverages Docker layer caching)
- Copy the rest of the application code into the container
- Expose port 5000
- Run the app with: python3 app.py

The Dockerfile must start with a FROM instruction.
"""


def generate_dockerfile() -> str:
    payload = {
        "model": MODEL,
        "prompt": PROMPT,
        "stream": False,
        "options": {"temperature": 0.2},
    }

    print(f"Asking Ollama ({MODEL}) to generate a Dockerfile ...")
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=300)
        response.raise_for_status()
    except requests.exceptions.ConnectionError:
        sys.exit(
            "ERROR: Could not connect to Ollama.\n"
            "Make sure it is running first:  ollama serve"
        )
    except requests.exceptions.RequestException as exc:
        sys.exit(f"ERROR: Request to Ollama failed: {exc}")

    result = response.json()
    dockerfile = result.get("response", "").strip()

    if not dockerfile:
        sys.exit("ERROR: Ollama returned an empty response. Try again.")

    # Strip accidental markdown code fences if the model added them.
    if dockerfile.startswith("```"):
        lines = dockerfile.splitlines()
        lines = [l for l in lines if not l.strip().startswith("```")]
        dockerfile = "\n".join(lines)

    if not dockerfile.upper().startswith("FROM"):
        sys.exit(
            "ERROR: The model did not return a valid Dockerfile "
            f"(output started with: {dockerfile[:60]!r}). Try running again."
        )

    return dockerfile + "\n"


def main() -> None:
    dockerfile = generate_dockerfile()

    with open("Dockerfile", "w", encoding="utf-8") as f:
        f.write(dockerfile)

    print("Dockerfile generated successfully:\n")
    print(dockerfile)


if __name__ == "__main__":
    main()
