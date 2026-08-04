from __future__ import annotations

from dataclasses import dataclass

from langchain_core.documents import Document


@dataclass(slots=True)
class GroundingResult:
    grounded: bool
    notes: list[str]


def check_grounding(answer: str, documents: list[Document]) -> GroundingResult:
    lowered = answer.lower()
    evidence_terms = {
        token.lower().strip(".,:;()[]{}")
        for doc in documents
        for token in doc.page_content.split()[:30]
        if token
    }
    grounded = any(term and term in lowered for term in evidence_terms)
    notes = [] if grounded else ["Answer does not visibly overlap with retrieved evidence."]
    return GroundingResult(grounded=grounded, notes=notes)


def validate_citations(answer: str, documents: list[Document]) -> GroundingResult:
    if "[" not in answer or "]" not in answer:
        return GroundingResult(grounded=False, notes=["No explicit citation markers found."])
    return check_grounding(answer, documents)
