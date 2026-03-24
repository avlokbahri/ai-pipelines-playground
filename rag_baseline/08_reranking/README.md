# Stage 08 — Reranking

Re-score top-k candidates with a more powerful model for higher precision. The single highest-leverage addition after hybrid search (+33-42% accuracy on benchmarks). Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What's your constraint?] --> B{Speed + English only?}
    A --> C{Multilingual corpus?}
    A --> D{Best quality, budget OK?}
    A --> E{Already using ColBERT?}

    B -->|Yes| B1[01 Cross-Encoder MiniLM — <50ms, CPU-friendly]
    C -->|Yes| C1[02 BGE Reranker — 100+ languages, OSS]
    D -->|Yes| D1[03 Cohere Rerank — strongest benchmarks, API]
    E -->|Yes| E1[04 MaxSim pattern rerank — late-interaction scoring demo]
```

## Reranker summary

| Notebook | Model | Latency | When to reach for it |
|----------|-------|---------|---------------------|
| `01_cross_encoder` | ms-marco-MiniLM-L6-v2 | <50ms | Fast prototyping, English-only, CPU-friendly |
| `02_bge_reranker` | bge-reranker-v2-m3 | 50-100ms | Multilingual, OSS, Apache 2.0 |
| `03_cohere_rerank` | Cohere Rerank 3 | 80-200ms | Best benchmark scores, 32K context, API-based |
| `04_colbert_rerank` | MaxSim pattern reranking (toy) | varies | Late-interaction scoring demo (not real ColBERT stacks) |

## Practical defaults

- **Start with cross-encoder MiniLM** — fast, free, good enough for most English use cases
- **Upgrade to BGE reranker** for multilingual or higher quality
- Use **Cohere** if budget allows and you need best-in-class quality
- **Pattern:** retrieve 50-100 candidates → rerank to 10 → assemble context from top 5-7
