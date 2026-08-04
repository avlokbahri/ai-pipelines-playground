from __future__ import annotations

from dataclasses import dataclass

from langchain_core.documents import Document


@dataclass(slots=True)
class EvaluationResult:
    name: str
    score: float
    notes: str = ""


def evaluate_retrieval(question: str, documents: list[Document]) -> EvaluationResult:
    score = min(len(documents), 6) / 6 if documents else 0.0
    return EvaluationResult(name="retrieval_hit_rate", score=score)


def evaluate_answer(answer: str, documents: list[Document]) -> EvaluationResult:
    return EvaluationResult(
        name="answer_coverage",
        score=1.0 if answer.strip() and documents else 0.0,
    )


def evaluate_grounding(answer: str, documents: list[Document]) -> EvaluationResult:
    grounded = 1.0 if answer.strip() and documents else 0.0
    return EvaluationResult(name="grounding", score=grounded)
