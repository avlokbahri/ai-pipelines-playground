from __future__ import annotations

import math
from collections import Counter

from langchain_core.documents import Document

from services.reranking.base import Reranker, RerankedResult


class BM25Reranker(Reranker):
    name = "bm25"

    def rerank(self, query: str, documents: list[Document]) -> list[RerankedResult]:
        query_terms = Counter(_tokenize(query))
        results: list[RerankedResult] = []
        for doc in documents:
            doc_terms = Counter(_tokenize(doc.page_content))
            score = 0.0
            for term, q_freq in query_terms.items():
                d_freq = doc_terms.get(term, 0)
                if d_freq:
                    score += (q_freq * d_freq) / math.sqrt(sum(doc_terms.values()) or 1)
            results.append(RerankedResult(document=doc, score=score, strategy=self.name))
        return sorted(results, key=lambda item: item.score, reverse=True)


def _tokenize(text: str) -> list[str]:
    return [token.lower() for token in text.split() if token.strip()]
