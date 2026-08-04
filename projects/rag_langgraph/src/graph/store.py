from __future__ import annotations

from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from config import Settings
from graph.providers import get_embeddings


def _index_path(settings: Settings) -> Path:
    return settings.index_dir / settings.collection_name


def build_vector_store(settings: Settings, documents: list[Document]) -> None:
    embeddings = get_embeddings(settings)
    vector_store = FAISS.from_documents(documents, embeddings)
    save_path = _index_path(settings)
    save_path.mkdir(parents=True, exist_ok=True)
    vector_store.save_local(str(save_path))


def load_vector_store(settings: Settings) -> FAISS:
    load_path = _index_path(settings)
    if not load_path.exists():
        raise FileNotFoundError(f"Vector index not found at {load_path}. Run the ingestion CLI first.")
    embeddings = get_embeddings(settings)
    return FAISS.load_local(
        str(load_path),
        embeddings=embeddings,
        allow_dangerous_deserialization=True,
    )
