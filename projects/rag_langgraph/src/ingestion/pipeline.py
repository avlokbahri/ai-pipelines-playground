from __future__ import annotations

from config import Settings
from graph.nodes.ingestion import ingest_node


def ingest_documents(settings: Settings) -> tuple[int, int]:
    return ingest_node(settings)
