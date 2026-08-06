from __future__ import annotations

from pathlib import Path

from config import Settings
from services.parsing.base import ParsedDocument, Parser


class TextParser(Parser):
    name = "text"

    def parse(self, path: Path, settings: Settings) -> ParsedDocument:
        return ParsedDocument(
            text=path.read_text(encoding="utf-8", errors="ignore"),
            metadata={"parser": self.name, "suffix": path.suffix.lower()},
        )
