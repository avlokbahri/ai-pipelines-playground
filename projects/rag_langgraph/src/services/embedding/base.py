from __future__ import annotations

from langchain_core.documents import Document

from config import Settings
from graph.providers import get_embeddings


def embed_documents(settings: Settings, documents: list[Document]) -> list[list[float]]:
    embeddings = get_embeddings(settings)
    texts = [doc.page_content for doc in documents]
    return embeddings.embed_documents(texts)


def embed_query(settings: Settings, query: str) -> list[float]:
    embeddings = get_embeddings(settings)
    return embeddings.embed_query(query)
