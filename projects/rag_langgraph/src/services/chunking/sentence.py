from __future__ import annotations

from langchain_core.documents import Document

from config import Settings
from services.chunking.base import ChunkStrategy, ChunkedDocument
from services.parsing.base import ParsedDocument


class SentenceChunker(ChunkStrategy):
    name = "sentence"

    def chunk(self, document: ParsedDocument, settings: Settings) -> ChunkedDocument:
        sentences = [s.strip() for s in document.text.split(".") if s.strip()]
        chunks = [
            Document(page_content=sentence, metadata={**document.metadata, "chunk_strategy": self.name, "chunk_id": f"{idx}"})
            for idx, sentence in enumerate(sentences)
        ]
        return ChunkedDocument(chunks=chunks, metadata={"strategy": self.name})
