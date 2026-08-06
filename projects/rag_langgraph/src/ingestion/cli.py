from __future__ import annotations

from config import get_settings
from ingestion.pipeline import ingest_documents


def main() -> None:
    settings = get_settings()
    files_indexed, chunks_indexed = ingest_documents(settings)
    print(f"Indexed {files_indexed} files into {chunks_indexed} chunks")


if __name__ == "__main__":
    main()
