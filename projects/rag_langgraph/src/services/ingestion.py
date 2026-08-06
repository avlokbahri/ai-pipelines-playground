from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from langchain_core.documents import Document

from config import Settings
from services.chunking.base import get_chunker
from services.parsing.base import get_parser
from services.parsing.base import ParsedDocument


@dataclass(slots=True)
class IngestedBundle:
    files: list[Path]
    raw_documents: list[Document]
    chunk_documents: list[Document]


def build_ingest_bundle(settings: Settings) -> IngestedBundle:
    files = sorted(
        path
        for path in settings.data_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in {".pdf", ".txt", ".md", ".html", ".json", ".docx"}
    )
    raw_documents: list[Document] = []
    for path in files:
        parser = get_parser(path)
        parsed = parser.parse(path, settings)
        text = parsed.text.strip()
        if not text:
            continue
        raw_documents.append(
            Document(
                page_content=text,
                metadata={**_base_metadata(settings, path), **parsed.metadata},
            )
        )

    chunker = get_chunker(getattr(settings, "chunk_strategy", "recursive"))
    chunk_documents: list[Document] = []
    for document in raw_documents:
        parsed_document = ParsedDocument(text=document.page_content, metadata=document.metadata)
        chunk_documents.extend(chunker.chunk(parsed_document, settings).chunks)

    return IngestedBundle(
        files=files,
        raw_documents=raw_documents,
        chunk_documents=chunk_documents,
    )


def _base_metadata(settings: Settings, path: Path) -> dict[str, Any]:
    return {
        "source": str(path.relative_to(settings.data_dir.parent.parent)),
        "filename": path.name,
        "suffix": path.suffix.lower(),
    }
