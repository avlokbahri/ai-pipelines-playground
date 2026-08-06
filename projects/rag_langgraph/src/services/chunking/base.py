from __future__ import annotations

from dataclasses import dataclass
from abc import ABC, abstractmethod
from typing import Any

from langchain_core.documents import Document

from config import Settings
from services.parsing.base import ParsedDocument


@dataclass(slots=True)
class ChunkedDocument:
    chunks: list[Document]
    metadata: dict[str, Any]


class ChunkStrategy(ABC):
    name: str

    @abstractmethod
    def chunk(self, document: ParsedDocument, settings: Settings) -> ChunkedDocument:
        raise NotImplementedError


def get_chunker(strategy: str | None = None) -> ChunkStrategy:
    name = (strategy or "recursive").lower()
    if name == "recursive":
        from services.chunking.recursive import RecursiveChunker

        return RecursiveChunker()
    if name == "sentence":
        from services.chunking.sentence import SentenceChunker

        return SentenceChunker()
    if name == "semantic":
        from services.chunking.semantic import SemanticChunker

        return SemanticChunker()
    if name == "table":
        from services.chunking.table import TableChunker

        return TableChunker()
    return RecursiveChunker()
