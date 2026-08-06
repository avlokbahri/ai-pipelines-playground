from __future__ import annotations

from typing import TypedDict

from config import Settings
from services.evaluation.base import evaluate_answer, evaluate_grounding
from services.grounding.base import check_grounding, validate_citations


class QualityState(TypedDict, total=False):
    answer: str
    context_docs: list
    grounding: str
    grounding_score: float
    answer_score: float
    needs_fallback: bool


def ground_node(state: QualityState, settings: Settings) -> QualityState:
    answer = state.get("answer", "")
    docs = state.get("context_docs", [])
    grounding = check_grounding(answer, docs)
    citations = validate_citations(answer, docs)
    grounded = grounding.grounded and citations.grounded
    return {
        "grounding": "grounded" if grounded else "ungrounded",
        "grounding_score": 1.0 if grounded else 0.0,
        "needs_fallback": False if grounded else state.get("needs_fallback", False),
    }


def evaluate_node(state: QualityState, settings: Settings) -> QualityState:
    answer = state.get("answer", "")
    docs = state.get("context_docs", [])
    answer_eval = evaluate_answer(answer, docs)
    grounding_eval = evaluate_grounding(answer, docs)
    return {
        "answer_score": answer_eval.score,
        "grounding_score": max(state.get("grounding_score", 0.0), grounding_eval.score),
    }
