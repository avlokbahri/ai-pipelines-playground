from __future__ import annotations

from dataclasses import dataclass
from abc import ABC, abstractmethod

from langchain_core.documents import Document

from config import Settings


@dataclass(slots=True)
class RerankedResult:
    document: Document
    score: float
    strategy: str


class Reranker(ABC):
    name: str

    @abstractmethod
    def rerank(self, query: str, documents: list[Document]) -> list[RerankedResult]:
        raise NotImplementedError


def get_reranker(settings: Settings) -> Reranker:
    strategy = getattr(settings, "reranker", "bm25").lower()
    if strategy == "bm25":
        from services.reranking.bm25 import BM25Reranker

        return BM25Reranker()
    if strategy == "cross_encoder":
        from services.reranking.cross_encoder import CrossEncoderReranker

        return CrossEncoderReranker()
    if strategy == "llm_judge":
        from services.reranking.llm_judge import LLMJudgeReranker

        return LLMJudgeReranker(settings)
    if strategy == "score_fusion":
        from services.reranking.score_fusion import ScoreFusionReranker

        return ScoreFusionReranker(settings)
    return BM25Reranker()
