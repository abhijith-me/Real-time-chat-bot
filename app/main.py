"""Real-time chat bot: FastAPI + WebSockets.

Run locally:
    uvicorn app.main:app --reload
Then open http://127.0.0.1:8000
"""

import asyncio
from pathlib import Path

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.bot import get_reply

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="Real-time Chat Bot")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
async def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}


@app.websocket("/ws")
async def chat_socket(websocket: WebSocket) -> None:
    await websocket.accept()
    await websocket.send_json(
        {"sender": "bot", "text": "Connected. Say hi, or type 'help'."}
    )
    try:
        while True:
            message = await websocket.receive_text()
            await websocket.send_json({"sender": "you", "text": message})
            await websocket.send_json({"sender": "bot", "text": await asyncio.to_thread(get_reply, message)})
    except WebSocketDisconnect:
        pass
