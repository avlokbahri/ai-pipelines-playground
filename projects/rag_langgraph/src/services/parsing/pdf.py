from __future__ import annotations

from pathlib import Path

from config import Settings
from ingestion.loaders import _load_pdf
from services.parsing.base import ParsedDocument, Parser


class PdfParser(Parser):
    name = "pdf"

    def parse(self, path: Path, settings: Settings) -> ParsedDocument:
        return ParsedDocument(
            text=_load_pdf(path),
            metadata={"parser": self.name, "suffix": ".pdf"},
        )
