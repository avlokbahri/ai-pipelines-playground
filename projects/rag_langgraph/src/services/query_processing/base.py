from __future__ import annotations

from dataclasses import dataclass

from config import Settings
from services.query_processing.rewriters import expand_query


@dataclass(slots=True)
class QueryPlan:
    original_query: str
    rewritten_query: str
    query_type: str
    top_k: int


def classify_query(question: str, settings: Settings) -> str:
    lowered = question.lower()
    if any(token in lowered for token in ["how many", "count", "number of", "metric"]):
        return "analytical"
    if any(token in lowered for token in ["compare", "difference", "vs", "versus"]):
        return "comparative"
    return "factual"


def rewrite_query(question: str, settings: Settings) -> str:
    # Baseline rewrite path. Swap in LLM rewriting later if needed.
    return question.strip()


def generate_query_variants(question: str, settings: Settings) -> list[str]:
    return expand_query(question, settings)
