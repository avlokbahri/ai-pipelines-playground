from __future__ import annotations

from pathlib import Path

from config import Settings
from ingestion.loaders import _load_json
from services.parsing.base import ParsedDocument, Parser


class JsonParser(Parser):
    name = "json"

    def parse(self, path: Path, settings: Settings) -> ParsedDocument:
        return ParsedDocument(
            text=_load_json(path),
            metadata={"parser": self.name, "suffix": ".json"},
        )
