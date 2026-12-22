# Real-time Chat Bot

A simple real-time chat page with instant bot replies, built with
**Python + FastAPI + WebSockets**.

V1 replies are rule-based (try `hi`, `help`, `joke`, `time`), so it runs
with no API keys. Azure OpenAI is the planned next step.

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

## Next step: Azure OpenAI

Set these environment variables and implement `azure_reply()` in
`app/bot.py`:

- `AZURE_OPENAI_ENDPOINT`
- `AZURE_OPENAI_API_KEY`
- `AZURE_OPENAI_DEPLOYMENT`

`get_reply()` already prefers the Azure path when these are configured,
and falls back to the rule-based replies until it is implemented.
