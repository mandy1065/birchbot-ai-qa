from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from . import bot
from .config import ROOT

app = FastAPI(title="BirchBot API (fictional bank demo)")


class ChatIn(BaseModel):
    question: str
    history: list[dict] = []


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(body: ChatIn):
    return bot.ask(body.question, body.history)


@app.get("/")
def home():
    return FileResponse(ROOT / "app" / "static" / "index.html")
