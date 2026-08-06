from __future__ import annotations

from langchain_core.documents import Document

from services.reranking.base import Reranker, RerankedResult


class CrossEncoderReranker(Reranker):
    name = "cross_encoder"

    def rerank(self, query: str, documents: list[Document]) -> list[RerankedResult]:
        results: list[RerankedResult] = []
        for doc in documents:
            overlap = _token_overlap(query, doc.page_content)
            score = overlap / max(len(query.split()), 1)
            results.append(RerankedResult(document=doc, score=score, strategy=self.name))
        return sorted(results, key=lambda item: item.score, reverse=True)


def _token_overlap(query: str, text: str) -> int:
    query_terms = {token.lower() for token in query.split()}
    text_terms = {token.lower() for token in text.split()}
    return len(query_terms & text_terms)
