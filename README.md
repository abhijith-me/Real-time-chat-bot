# Real-time Chat Bot

A simple real-time chat page with instant bot replies, built with
**Python + FastAPI + WebSockets**.

Replies are rule-based by default (try `hi`, `help`, `joke`, `time`), so it
runs with no API keys. Set the Azure OpenAI variables below and it answers
with Azure instead, falling back to the rules if Azure is unreachable.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 and start chatting. Messages travel over a
WebSocket at `/ws`, so replies appear instantly without page refreshes.

## Project layout

- `app/main.py` — FastAPI app, WebSocket endpoint, static file serving
- `app/bot.py` — bot reply logic (rule-based v1, Azure hook ready)
- `app/static/` — chat page (`index.html`, `styles.css`, `app.js`)
- `tests/test_bot.py` — unit tests for the reply logic

## Tests

```bash
python -m unittest discover -s tests
```

## Azure OpenAI (optional)

In PowerShell, inside the project folder, set your Azure values for that
window only (never commit a real key), then start the server:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "your-key-here"
$env:AZURE_OPENAI_DEPLOYMENT = "your-deployment-name"
uvicorn app.main:app --reload
```

`get_reply()` prefers Azure when all three are set and falls back to the
rule-based replies on any Azure error. See `.env.example` for the names.
