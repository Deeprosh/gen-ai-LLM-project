# Automated Dockerfile Generation with Ollama + Python

This project uses a **local Ollama LLM** (`llama3.2:1b`) to automatically generate a
`Dockerfile` for a Python Flask application. No API keys, no cloud services — the
model runs entirely on your own machine.

## How it works

1. A small Python script (`generate_dockerfile.py`) sends a prompt describing the
   project to a locally running Ollama server (`http://localhost:11434`).
2. The LLM (`llama3.2:1b`) returns a complete `Dockerfile`.
3. The script saves it to the project root as `Dockerfile`, ready to build with
   `docker build`.

## Prerequisites

- Linux (or macOS / WSL2 on Windows)
- Python 3.10+
- [Docker](https://docs.docker.com/engine/install/) (only needed to build the generated Dockerfile)

---

## Step 1 — Install Ollama on Linux

Install Ollama with the official one-line installer:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Start the Ollama server (keep this terminal open, or run it in the background):

```bash
ollama serve
```

Pull the lightweight Llama 3.2 model (about 1.3 GB):

```bash
ollama pull llama3.2:1b
```

Verify the model is available:

```bash
ollama list
```

---

## Step 2 — Install Python & set up a virtual environment

Make sure Python 3 and `venv` are installed:

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip
```

Create and activate a virtual environment in the project folder:

```bash
python3 -m venv venv
source venv/bin/activate  # On Linux/MacOS
```

Install the required Python packages:

```bash
pip3 install -r requirements.txt
```

---

## Step 3 — Generate the Dockerfile automatically

With the virtual environment active and `ollama serve` running:

```bash
python3 generate_dockerfile.py
```

The script prints the generated `Dockerfile` and writes it to the project root.

---

## Step 4 — Build and run the container

Build the image using the generated Dockerfile:

```bash
docker build -t flask-ollama-app .
```

Run the container:

```bash
docker run -p 5000:5000 flask-ollama-app
```

Test it:

```bash
curl http://localhost:5000/health
# {"status": "healthy"}
```

---

## Project structure

```
.
├── app.py                    # Sample Flask application to be containerized
├── requirements.txt          # Python dependencies (flask + requests)
├── generate_dockerfile.py    # The automation script (calls Ollama)
└── README.md
```

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `Could not connect to Ollama` | Run `ollama serve` in a separate terminal first. |
| `model not found` | Run `ollama pull llama3.2:1b` before executing the script. |
| Generated file is not a valid Dockerfile | Just re-run `python3 generate_dockerfile.py` — LLM output can vary slightly between runs. |
| `venv` cannot be created | Install it with `sudo apt install python3-venv`. |
