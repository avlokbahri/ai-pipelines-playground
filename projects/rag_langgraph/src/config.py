from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


REPO_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=REPO_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = Field(default="rag-langgraph", alias="RAG_APP_NAME")
    data_dir: Path = Field(default=REPO_ROOT / "data/rag_langgraph/raw", alias="RAG_DATA_DIR")
    index_dir: Path = Field(default=REPO_ROOT / "data/.cache/rag_langgraph/index", alias="RAG_INDEX_DIR")
    collection_name: str = Field(default="rag_langgraph", alias="RAG_COLLECTION_NAME")
    embedding_provider: str = Field(default="openai", alias="RAG_EMBEDDING_PROVIDER")
    embedding_model: str = Field(default="text-embedding-3-small", alias="RAG_EMBEDDING_MODEL")
    llm_provider: str = Field(default="openai", alias="RAG_LLM_PROVIDER")
    llm_model: str = Field(default="gpt-4o-mini", alias="RAG_LLM_MODEL")
    top_k: int = Field(default=6, alias="RAG_TOP_K")
    chunk_size: int = Field(default=1200, alias="RAG_CHUNK_SIZE")
    chunk_overlap: int = Field(default=200, alias="RAG_CHUNK_OVERLAP")
    api_base_url: str = Field(default="http://127.0.0.1:8000", alias="RAG_API_BASE_URL")
    reranker: str = Field(default="bm25", alias="RAG_RERANKER")
    otel_enabled: bool = Field(default=True, alias="RAG_OTEL_ENABLED")
    otel_collector_endpoint: str = Field(
        default="http://phoenix:6006/v1/traces",
        alias="RAG_OTEL_COLLECTOR_ENDPOINT",
    )
    phoenix_project_name: str = Field(
        default="rag-langgraph-local",
        alias="RAG_PHOENIX_PROJECT_NAME",
    )

    def ensure_directories(self) -> None:
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.index_dir.mkdir(parents=True, exist_ok=True)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    settings = Settings()
    settings.ensure_directories()
    return settings
