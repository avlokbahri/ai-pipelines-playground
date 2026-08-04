from __future__ import annotations

from langchain_core.documents import Document


def estimate_tokens(text: str) -> int:
    return max(1, len(text.split()))


def trim_to_budget(documents: list[Document], budget: int) -> list[Document]:
    selected: list[Document] = []
    used = 0
    for doc in documents:
        tokens = estimate_tokens(doc.page_content)
        if used + tokens > budget:
            break
        selected.append(doc)
        used += tokens
    return selected
