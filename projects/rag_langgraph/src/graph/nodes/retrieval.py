from __future__ import annotations

from typing import TypedDict

from langchain_core.documents import Document

from config import Settings
from graph.store import load_vector_store
from services.evaluation.base import evaluate_retrieval
from services.reranking.base import get_reranker


class RetrievalState(TypedDict, total=False):
    question: str
    rewritten_query: str
    query_variants: list[str]
    top_k: int
    candidate_docs: list[Document]
    context_docs: list[Document]
    reranked_docs: list[Document]
    retrieval_score: float
    needs_fallback: bool
    fallback_used: bool


def retrieve_node(state: RetrievalState, settings: Settings) -> RetrievalState:
    vector_store = load_vector_store(settings)
    query = state.get("rewritten_query") or state["question"]
    top_k = state.get("top_k", settings.top_k)
    docs: list[Document] = []
    for variant in state.get("query_variants") or [query]:
        docs.extend(vector_store.similarity_search(variant, k=top_k))
    retrieval_eval = evaluate_retrieval(query, docs)
    return {
        "candidate_docs": docs,
        "context_docs": docs,
        "retrieval_score": retrieval_eval.score,
        "needs_fallback": retrieval_eval.score < 0.5,
    }


def fallback_retrieve_node(state: RetrievalState, settings: Settings) -> RetrievalState:
    vector_store = load_vector_store(settings)
    query = state.get("rewritten_query") or state["question"]
    fallback_query = f"{query} details context background examples"
    fallback_top_k = max(state.get("top_k", settings.top_k) * 2, settings.top_k)
    docs = vector_store.similarity_search(fallback_query, k=fallback_top_k)
    retrieval_eval = evaluate_retrieval(query, docs)
    return {
        "candidate_docs": docs,
        "context_docs": docs,
        "retrieval_score": retrieval_eval.score,
        "needs_fallback": False,
        "fallback_used": True,
    }


def rerank_node(state: RetrievalState, settings: Settings) -> RetrievalState:
    reranker = get_reranker(settings)
    query = state.get("rewritten_query") or state["question"]
    reranked = reranker.rerank(query, state.get("candidate_docs", []))
    docs = [item.document for item in reranked]
    return {"reranked_docs": docs, "context_docs": docs}
