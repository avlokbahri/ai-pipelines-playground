from __future__ import annotations

from typing import TypedDict

from config import Settings
from graph.providers import get_chat_model
from services.context.base import assemble_context


class GenerationState(TypedDict, total=False):
    question: str
    context_docs: list
    context: str
    answer: str


def assemble_context_node(state: GenerationState, settings: Settings) -> GenerationState:
    docs = state.get("context_docs", [])
    context = assemble_context(docs, max_docs=min(len(docs), settings.top_k), token_budget=1800)
    return {"context": context}


def answer_node(state: GenerationState, settings: Settings) -> GenerationState:
    chat_model = get_chat_model(settings)
    context = state.get("context") or assemble_context(
        state.get("context_docs", []),
        max_docs=min(len(state.get("context_docs", [])), settings.top_k),
        token_budget=1800,
    )
    prompt = (
        "You are a grounded enterprise RAG assistant.\n\n"
        f"Question:\n{state['question']}\n\n"
        f"Context:\n{context}\n\n"
        "Answer concisely using only the context. "
        "Include inline source markers like [1] when relevant."
    )
    response = chat_model.invoke(prompt)
    return {"answer": response.content}
