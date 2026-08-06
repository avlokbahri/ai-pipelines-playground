from __future__ import annotations

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import Settings
from services.chunking.base import ChunkStrategy, ChunkedDocument
from services.parsing.base import ParsedDocument


class RecursiveChunker(ChunkStrategy):
    name = "recursive"

    def chunk(self, document: ParsedDocument, settings: Settings) -> ChunkedDocument:
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap,
        )
        chunks = [
            Document(page_content=text, metadata={**document.metadata, "chunk_strategy": self.name, "chunk_id": f"{idx}"})
            for idx, text in enumerate(splitter.split_text(document.text))
        ]
        return ChunkedDocument(chunks=chunks, metadata={"strategy": self.name})
