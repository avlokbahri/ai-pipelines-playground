from __future__ import annotations

from pathlib import Path

import docx2txt

from config import Settings
from services.parsing.base import ParsedDocument, Parser


class WordParser(Parser):
    name = "word"

    def parse(self, path: Path, settings: Settings) -> ParsedDocument:
        return ParsedDocument(
            text=docx2txt.process(str(path)) or "",
            metadata={"parser": self.name, "suffix": ".docx"},
        )
