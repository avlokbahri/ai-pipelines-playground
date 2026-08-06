from __future__ import annotations

import os
from functools import lru_cache

from config import Settings


@lru_cache(maxsize=1)
def configure_observability(settings: Settings) -> bool:
    if not settings.otel_enabled:
        return False

    os.environ.setdefault("PHOENIX_COLLECTOR_ENDPOINT", settings.otel_collector_endpoint)
    os.environ.setdefault("PHOENIX_PROJECT_NAME", settings.phoenix_project_name)

    try:
        from openinference.instrumentation.langchain import LangChainInstrumentor
        from phoenix.otel import register
    except ImportError:
        return False

    tracer_provider = register(
        project_name=settings.phoenix_project_name,
        endpoint=settings.otel_collector_endpoint,
        auto_instrument=False,
    )
    LangChainInstrumentor().instrument(tracer_provider=tracer_provider)
    return True
