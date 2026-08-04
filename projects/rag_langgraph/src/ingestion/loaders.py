from __future__ import annotations

import json
from pathlib import Path

import docx2txt
from bs4 import BeautifulSoup
from markdownify import markdownify as html_to_markdown
from pypdf import PdfReader


SUPPORTED_SUFFIXES = {".pdf", ".txt", ".md", ".html", ".json", ".docx"}


def load_document(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return _load_pdf(path)
    if suffix == ".txt":
        return path.read_text(encoding="utf-8", errors="ignore")
    if suffix == ".md":
        return path.read_text(encoding="utf-8", errors="ignore")
    if suffix == ".html":
        return _load_html(path)
    if suffix == ".json":
        return _load_json(path)
    if suffix == ".docx":
        return docx2txt.process(str(path))
    raise ValueError(f"Unsupported file type: {path.suffix}")


def iter_supported_files(data_dir: Path) -> list[Path]:
    return sorted(
        path
        for path in data_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED_SUFFIXES
    )


def _load_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n\n".join(pages)


def _load_html(path: Path) -> str:
    html = path.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "html.parser")
    main = soup.find("main") or soup.body or soup
    return html_to_markdown(str(main))


def _load_json(path: Path) -> str:
    payload = json.loads(path.read_text(encoding="utf-8", errors="ignore"))
    return json.dumps(payload, indent=2, ensure_ascii=True)
