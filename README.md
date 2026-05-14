# 🤖 Learning AI Agents

A hands-on Python project for exploring how to build and run AI agents — both locally on your machine and in the cloud. This repository serves as a practical sandbox for learning different AI model integrations, from running open-source models offline with Ollama to calling Google's cloud-based Gemini API.

---

## 📁 Project Structure

```
learning-ai-agents/
├── local_agent.py      # Runs an AI agent locally using Llama 3 via Ollama
├── hybrid_agent.py     # Compares a local Llama 3 model against Google's Gemini API
├── practice.py         # Scratch file for quick experiments
├── requirements.txt    # All Python dependencies
└── .vscode/            # VS Code workspace settings
```

---

## 🧩 Scripts

### `local_agent.py`
Runs a simple AI agent **entirely on your local machine** using [Ollama](https://ollama.com/) and the Llama 3 model. No API keys or internet connection required after the initial model download.

The agent sends a prompt asking for a one-sentence welcome message for a new AI developer and prints the response to the console.

```bash
python local_agent.py
```

---

### `hybrid_agent.py`
Demonstrates a **hybrid approach** by calling two different LLMs with the same prompt and comparing their outputs side by side:

- **Llama 3 (Local)** — runs on your machine via Ollama, completely private and free to use.
- **Gemini 2.5 Flash (Cloud)** — runs on Google's infrastructure via the `google-genai` SDK, requires a Gemini API key.

```bash
python hybrid_agent.py
```

---

### `practice.py`
A minimal scratch file used for quick experiments and testing snippets during development.

---

## ⚙️ Setup

### Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/) installed and running locally
- A [Google Gemini API key](https://aistudio.google.com/app/apikey) (only needed for `hybrid_agent.py`)

### 1. Clone the repository

```bash
git clone https://github.com/Jazym-15/learning-ai-agents.git
cd learning-ai-agents
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Pull the Llama 3 model via Ollama

```bash
ollama pull llama3
```

### 5. Configure your Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

> The `.env` file is already listed in `.gitignore` — your key will not be committed.

---

## 🚀 Running the Agents

| Script | Command | Requires API Key? |
|---|---|---|
| Local agent (Llama 3 only) | `python local_agent.py` | No |
| Hybrid agent (Llama 3 + Gemini) | `python hybrid_agent.py` | Yes (Gemini) |

---

## 📦 Key Dependencies

| Package | Purpose |
|---|---|
| `ollama` | Runs local LLMs (Llama 3) on your machine |
| `google-genai` | Official Google Generative AI SDK for Gemini |
| `python-dotenv` | Loads environment variables from `.env` |
| `httpx`, `pydantic` | HTTP client and data validation utilities |

---

## 📚 What You'll Learn

- How to run open-source LLMs locally with Ollama
- How to call cloud-based LLMs via an API (Google Gemini)
- How to safely manage API keys using environment variables
- How to compare outputs from different AI models on the same prompt

---

## 📝 License

This project is open for learning purposes. Feel free to fork and experiment!
