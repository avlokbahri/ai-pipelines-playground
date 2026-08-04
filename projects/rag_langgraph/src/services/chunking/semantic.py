from __future__ import annotations

from services.chunking.base import ChunkStrategy, ChunkedDocument
from services.chunking.recursive import RecursiveChunker
from services.parsing.base import ParsedDocument
from config import Settings


class SemanticChunker(ChunkStrategy):
    name = "semantic"

    def chunk(self, document: ParsedDocument, settings: Settings) -> ChunkedDocument:
        return RecursiveChunker().chunk(document, settings)
