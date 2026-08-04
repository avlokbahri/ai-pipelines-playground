from __future__ import annotations

from langchain_core.documents import Document

from config import Settings
from services.reranking.base import Reranker, RerankedResult


class LLMJudgeReranker(Reranker):
    name = "llm_judge"

    def __init__(self, settings: Settings):
        self.settings = settings

    def rerank(self, query: str, documents: list[Document]) -> list[RerankedResult]:
        # Stub judge path for now; replace with model-backed scoring when needed.
        results: list[RerankedResult] = []
        for idx, doc in enumerate(documents):
            score = 1.0 / (idx + 1)
            results.append(RerankedResult(document=doc, score=score, strategy=self.name))
        return results
