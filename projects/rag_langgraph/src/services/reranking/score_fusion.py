from __future__ import annotations

from langchain_core.documents import Document

from config import Settings
from services.reranking.bm25 import BM25Reranker
from services.reranking.cross_encoder import CrossEncoderReranker
from services.reranking.base import Reranker, RerankedResult


class ScoreFusionReranker(Reranker):
    name = "score_fusion"

    def __init__(self, settings: Settings):
        self.settings = settings
        self.primary = BM25Reranker()
        self.secondary = CrossEncoderReranker()

    def rerank(self, query: str, documents: list[Document]) -> list[RerankedResult]:
        primary_scores = {id(item.document): item.score for item in self.primary.rerank(query, documents)}
        secondary_scores = {id(item.document): item.score for item in self.secondary.rerank(query, documents)}
        results: list[RerankedResult] = []
        for doc in documents:
            score = 0.6 * primary_scores.get(id(doc), 0.0) + 0.4 * secondary_scores.get(id(doc), 0.0)
            results.append(RerankedResult(document=doc, score=score, strategy=self.name))
        return sorted(results, key=lambda item: item.score, reverse=True)
