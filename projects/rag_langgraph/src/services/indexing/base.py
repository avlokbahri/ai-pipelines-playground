from __future__ import annotations

from pathlib import Path

from langchain_core.documents import Document

from config import Settings
from graph.store import build_vector_store


def index_documents(settings: Settings, documents: list[Document]) -> Path:
    build_vector_store(settings, documents)
    return settings.index_dir
