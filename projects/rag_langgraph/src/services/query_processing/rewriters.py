from __future__ import annotations

from config import Settings


def expand_query(question: str, settings: Settings) -> list[str]:
    base = question.strip()
    if not base:
        return []
    return [
        base,
        base.replace("?", ""),
        f"Explain {base}",
    ]
