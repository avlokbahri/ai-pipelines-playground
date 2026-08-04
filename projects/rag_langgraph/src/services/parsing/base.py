from __future__ import annotations

from dataclasses import dataclass
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any

from config import Settings


@dataclass(slots=True)
class ParsedDocument:
    text: str
    metadata: dict[str, Any]


class Parser(ABC):
    name: str

    @abstractmethod
    def parse(self, path: Path, settings: Settings) -> ParsedDocument:
        raise NotImplementedError


def get_parser(path: Path) -> Parser:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        from services.parsing.pdf import PdfParser

        return PdfParser()
    if suffix == ".html":
        from services.parsing.html import HtmlParser

        return HtmlParser()
    if suffix in {".txt", ".md"}:
        from services.parsing.text import TextParser

        return TextParser()
    if suffix == ".json":
        from services.parsing.json import JsonParser

        return JsonParser()
    if suffix == ".docx":
        from services.parsing.word import WordParser

        return WordParser()
    return TextParser()
