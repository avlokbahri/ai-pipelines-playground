from __future__ import annotations

from langchain_core.documents import Document
from services.context.token_budget import trim_to_budget


def assemble_context(documents: list[Document], max_docs: int = 6, token_budget: int = 1800) -> str:
    selected = trim_to_budget(documents[:max_docs], token_budget)
    blocks: list[str] = []
    for idx, doc in enumerate(selected, start=1):
        source = doc.metadata.get("source", "unknown")
        chunk_id = doc.metadata.get("chunk_id", "unknown")
        blocks.append(
            f"[{idx}] Source: {source}\nChunk: {chunk_id}\n{doc.page_content}"
        )
    return "\n\n".join(blocks)
