# AI Email Generator

A beginner-friendly academic mini-project that generates professional emails using **Flask** and a **local LLM through Ollama**. No paid cloud AI APIs are used.

## Project Description

AI Email Generator helps users create well-structured emails based on:

- Recipient name
- Sender name
- Purpose of the email
- Tone (Professional, Friendly, Formal, Casual)
- Optional additional details

The Flask backend sends a prompt to a local Ollama model, receives the generated email, and displays it in the browser with subject and body separated.

## Features

- Clean web-based user interface
- Multiple email tone options
- AI-powered email generation using a local LLM (Ollama)
- Structured output with separate **Subject** and **Body**
- Copy to clipboard button
- Regenerate button
- Loading indicator while the AI is working
- User-friendly error messages
- Input validation for required fields

## Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python, Flask |
| AI | Ollama (local LLM) |
| Frontend | HTML, CSS, JavaScript |
| HTTP Client | requests |
| Config | python-dotenv |

## Folder Structure

```
PYTHON-EMAIL-GENERATOR-AI/
├── app.py                 # Flask routes and validation
├── email_generator.py     # Ollama integration and response parsing
├── requirements.txt       # Python dependencies
├── .env.example           # Example environment variables
├── .gitignore
├── README.md
├── templates/
│   └── index.html         # Main web page
└── static/
    ├── style.css          # Page styling
    └── script.js          # Form handling, API calls, copy button
```

## Prerequisites

- macOS
- Python 3.9 or newer
- [Ollama](https://ollama.com) installed locally

## Ollama Installation

1. Download Ollama for macOS from [https://ollama.com](https://ollama.com)
2. Install and open the Ollama app (or run `ollama serve` in a terminal)
3. Verify Ollama is running:

```bash
curl http://localhost:11434/api/tags
```

You should get a JSON response listing available models.

## Model Installation

Pull the default model used by this project:

```bash
ollama pull llama3.2
```

Verify the model is installed:

```bash
ollama list
```

You should see `llama3.2` in the list.

To use a different local model, copy `.env.example` to `.env` and change `OLLAMA_MODEL`.

## Python Setup

1. Open Terminal and go to the project folder:

```bash
cd PYTHON-EMAIL-GENERATOR-AI
```

2. Create a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. (Optional) Create your local config file:

```bash
cp .env.example .env
```

Edit `.env` only if you need a different Ollama URL or model name.

## How to Run the Application

1. Make sure Ollama is running
2. Make sure the model is installed (`ollama pull llama3.2`)
3. Start the Flask app:

```bash
python app.py
```

4. Open your browser and visit:

```
http://127.0.0.1:5000
```

5. Fill in the form and click **Generate Email**

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `Could not connect to Ollama` | Start Ollama (`ollama serve` or open the Ollama app) |
| `model not found` | Run `ollama pull llama3.2` or set `OLLAMA_MODEL` to an installed model |
| Homepage does not load | Make sure Flask is running and visit `http://127.0.0.1:5000` |
| Generation is slow | Local models depend on your Mac's hardware; wait or try a smaller model |
| Port 5000 already in use | Stop the other app using port 5000, or run Flask on another port |

## How the Architecture Works

```
Browser (index.html + script.js)
        |
        |  POST /generate (JSON)
        v
Flask (app.py)
        |
        |  validates form data
        v
email_generator.py
        |
        |  POST /api/chat to Ollama
        v
Ollama (local LLM)
        |
        |  returns generated text
        v
email_generator.py parses Subject + Body
        |
        v
Flask returns JSON to browser
        |
        v
Browser displays subject/body and enables Copy / Regenerate
```

1. The user fills out the form in the browser.
2. JavaScript sends a JSON request to Flask (`/generate`).
3. Flask validates required fields.
4. `email_generator.py` builds a prompt and calls Ollama's local API.
5. Ollama runs the LLM and returns the generated email text.
6. Python parses the response into **Subject** and **Body**.
7. Flask sends the result back to the browser as JSON.
8. The frontend displays the email and supports copy/regenerate actions.

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama server URL |
| `OLLAMA_MODEL` | `llama3.2` | Local model name |

See `.env.example` for a template.

## Author Notes

This project is designed as a simple academic mini-project. It intentionally avoids over-engineering while demonstrating a complete web + local AI workflow on macOS.
