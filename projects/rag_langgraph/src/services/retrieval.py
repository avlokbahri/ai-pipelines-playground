from __future__ import annotations

from langchain_core.documents import Document

from config import Settings
from graph.providers import get_chat_model
from services.context.base import assemble_context
from services.grounding.base import check_grounding
from services.query_processing.base import generate_query_variants
from services.reranking.base import get_reranker


def retrieve_documents(settings: Settings, question: str, top_k: int | None = None) -> list[Document]:
    queries = generate_query_variants(question, settings)
    candidate_pool: list[Document] = []
    for variant in queries:
        candidate_pool.extend(retrieve_candidates(settings, variant, top_k or settings.top_k))
    reranker = get_reranker(settings)
    reranked = reranker.rerank(question, candidate_pool)
    return [item.document for item in reranked]


def generate_answer(settings: Settings, question: str, documents: list[Document]) -> str:
    chat_model = get_chat_model(settings)
    context = assemble_context(documents, max_docs=min(len(documents), settings.top_k), token_budget=1800)
    response = chat_model.invoke(
        f"You are a grounded assistant.\n\nQuestion:\n{question}\n\nContext:\n{context}\n\nAnswer with inline source markers like [1]."
    )
    return response.content


def retrieve_candidates(settings: Settings, query: str, top_k: int) -> list[Document]:
    from graph.store import load_vector_store

    vector_store = load_vector_store(settings)
    return vector_store.similarity_search(query, k=top_k)
