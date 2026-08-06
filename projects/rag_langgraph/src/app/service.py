from __future__ import annotations

from config import Settings
from graph.graph import compile_chat_response
from schemas import ChatResponse


def answer_question(settings: Settings, question: str, top_k: int | None = None) -> ChatResponse:
    return compile_chat_response(settings, question, top_k=top_k)
