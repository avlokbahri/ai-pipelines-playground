from __future__ import annotations

from config import Settings
from graph.providers import get_chat_model
from services.context.base import assemble_context


def generate_answer(settings: Settings, question: str, documents: list) -> str:
    chat_model = get_chat_model(settings)
    context = assemble_context(documents)
    response = chat_model.invoke(
        f"{question}\n\nContext:\n{context}\n\nAnswer with concise citations."
    )
    return response.content
