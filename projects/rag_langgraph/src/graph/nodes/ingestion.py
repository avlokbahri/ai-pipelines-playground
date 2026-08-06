from __future__ import annotations

from config import Settings
from services.chunking.base import get_chunker
from services.ingestion import build_ingest_bundle
from services.indexing.base import index_documents
from services.parsing.base import ParsedDocument


def ingest_node(settings: Settings) -> tuple[int, int]:
    bundle = build_ingest_bundle(settings)
    index_documents(settings, bundle.chunk_documents)
    return len(bundle.files), len(bundle.chunk_documents)


def ingest_with_spacy_node(settings: Settings) -> tuple[int, int]:
    bundle = build_ingest_bundle(settings)
    chunker = get_chunker("sentence")
    spacy_chunks = [
        chunk
        for doc in bundle.raw_documents
        for chunk in chunker.chunk(ParsedDocument(text=doc.page_content, metadata=doc.metadata), settings).chunks
    ]
    index_documents(settings, spacy_chunks)
    return len(bundle.files), len(spacy_chunks)
