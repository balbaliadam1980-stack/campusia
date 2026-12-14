"""API web de CampusIA (FastAPI).

Lancement : uvicorn campusia.api:app --reload
"""
from __future__ import annotations

import uuid
from collections import defaultdict, deque

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from . import __version__
from .agent import TutorAgent
from .config import BASE_DIR, settings
from .costs import tracker
from .gouvernance import UsageNonAutorise
from .guardrails import looks_like_injection
from .llm import LLMRouter, Message, ProviderError
from .quiz import Quiz, generate_quiz
from .rag import KnowledgeBase
from .tools import ToolRegistry

app = FastAPI(title="CampusIA", version=__version__)
kb = KnowledgeBase()
router = LLMRouter()
agent = TutorAgent(router, ToolRegistry(kb))
# Historique court par session (en production : Redis ou base de données)
sessions: dict[str, deque[Message]] = defaultdict(lambda: deque(maxlen=10))


class AskIn(BaseModel):
    question: str = Field(min_length=2, max_length=4000)
    session_id: str | None = None
    expert: bool = False


class AskOut(BaseModel):
    session_id: str
    answer: str
    sources: list[str]
    input_tokens: int
    output_tokens: int
    cost_usd: float
    models: list[str]


class QuizIn(BaseModel):
    topic: str = Field(min_length=2, max_length=200)
    n: int = Field(default=5, ge=1, le=20)
    finalite: str = Field(default="auto_evaluation", max_length=60)


@app.get("/")
def index() -> FileResponse:
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "version": __version__, "provider": settings.provider,
            "chunks": len(kb.chunks), "depense_usd": round(tracker.total_usd, 4)}


@app.post("/api/ask", response_model=AskOut)
def ask(body: AskIn) -> AskOut:
    if looks_like_injection(body.question):
        raise HTTPException(400, "Requête refusée : tentative de contournement détectée.")
    sid = body.session_id or str(uuid.uuid4())
    history = list(sessions[sid])
    try:
        res = agent.run(body.question, history, tier="expert" if body.expert else "chat")
    except ProviderError as exc:
        raise HTTPException(503, f"Service IA indisponible : {exc}") from exc
    sessions[sid].extend([Message("user", body.question), Message("assistant", res.answer)])
    return AskOut(session_id=sid, answer=res.answer, sources=res.sources,
                  input_tokens=res.usage.input_tokens, output_tokens=res.usage.output_tokens,
                  cost_usd=round(res.cost_usd, 6), models=res.models)


@app.post("/api/quiz", response_model=Quiz)
def quiz(body: QuizIn) -> Quiz:
    try:
        return generate_quiz(router, kb, body.topic, body.n, finalite=body.finalite)
    except UsageNonAutorise as exc:   # finalité non couverte par le registre
        raise HTTPException(403, str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(404, str(exc)) from exc
    except ProviderError as exc:
        raise HTTPException(503, str(exc)) from exc


@app.post("/api/reload")
def reload_corpus() -> dict:
    kb.reload()
    return {"chunks": len(kb.chunks), "sources": kb.sources()}
