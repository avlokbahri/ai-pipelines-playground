from __future__ import annotations

from pathlib import Path

from config import Settings
from ingestion.loaders import _load_html
from services.parsing.base import ParsedDocument, Parser


class HtmlParser(Parser):
    name = "html"

    def parse(self, path: Path, settings: Settings) -> ParsedDocument:
        return ParsedDocument(
            text=_load_html(path),
            metadata={"parser": self.name, "suffix": ".html"},
        )
