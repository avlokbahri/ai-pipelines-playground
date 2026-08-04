from __future__ import annotations

from typing import TypedDict

from config import Settings
from services.query_processing.base import classify_query, generate_query_variants, rewrite_query


class QueryState(TypedDict, total=False):
    question: str
    rewritten_query: str
    query_type: str
    query_variants: list[str]
    top_k: int


def query_node(state: QueryState, settings: Settings) -> QueryState:
    rewritten = rewrite_query(state["question"], settings)
    query_type = classify_query(rewritten, settings)
    return {
        "rewritten_query": rewritten,
        "query_type": query_type,
        "query_variants": generate_query_variants(rewritten, settings),
        "top_k": state.get("top_k", settings.top_k),
    }
