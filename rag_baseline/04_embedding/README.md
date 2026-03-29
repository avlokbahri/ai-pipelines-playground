# Stage 04 — Embedding

## What this stage means in RAG

Embeddings map chunks into a vector space where **distance approximates semantic similarity**. The encoder choice fixes the geometry of retrieval: multilingual needs, long contexts, instruction-tuned query/passage pairs, and latency/storage tradeoffs all start here.

## Technique landscape

- **Small general encoders** — fast iteration and CPU-friendly baselines.
- **Strong general-purpose bi-encoders** — default for many English corpora.
- **Instruction-tuned models** — separate treatment of queries vs passages (E5-style).
- **Long-context and multi-vector** — when documents exceed typical 512-token windows or need token-level late interaction (ColBERT-style demos).
- **Optimization** — batching, quantization, caching for throughput and cost.

Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What are your constraints?] --> B{Speed & memory tight?}
    A --> C{Need best English quality?}
    A --> D{Multilingual corpus?}
    A --> E{Need token-level matching?}

    B -->|Yes| B1[01 MiniLM — 80MB, fastest, good enough for prototypes]
    C -->|General purpose| C1[02 BGE — best quality/size ratio for English]
    C -->|Instruction-tuned| C2[03 E5 — prepend 'query:' / 'passage:' prefixes]
    C -->|Long context| C3[04 Nomic — 8192 tokens, open weights]
    D -->|Yes| D1[05 BGE-M3 — 100+ languages, dense + sparse]
    E -->|Yes| E1[06 MaxSim — token-level matching pattern (teaching demo), recall-focused]

    B1 --> F[07 Optimization — quantization, batching, caching]
    C1 --> F
    C2 --> F
    C3 --> F
    D1 --> F
    E1 --> F
```

## Model summary

| Notebook | Model | Dim | Size | When to reach for it |
|----------|-------|:---:|:----:|---------------------|
| `01_minilm` | all-MiniLM-L6-v2 | 384 | 80 MB | Fast prototyping, resource-constrained, baseline |
| `02_bge` | bge-base-en-v1.5 | 768 | 438 MB | Best quality/size for English — production default |
| `03_e5` | e5-base-v2 | 768 | 438 MB | Instruction-tuned, asymmetric query/passage encoding |
| `04_nomic` | nomic-embed-text-v1.5 | 768 | 560 MB | Long documents (8192 tokens), Matryoshka dimensions |
| `05_bge_m3` | bge-m3 | 1024 | 2.3 GB | Multilingual, hybrid dense+sparse, 100+ languages |
| `06_colbert` | MaxSim-style (toy demo) | 128/tok | ~500 MB | Token-level matching pattern (teaching demo), higher storage cost |
| `07_optimization` | — | — | — | Quantization, batching, caching — apply to any model |

## Practical defaults

- **Start with MiniLM** for prototyping (fast iteration)
- **Move to BGE** for production English pipelines
- Use **BGE-M3** only if your corpus is multilingual
- Use token-level MaxSim-style matching only if recall matters more than storage/latency
- **Always** apply the optimization techniques from notebook 07

## Data flow

Notebooks read from `data/.cache/enriched_chunks.json` (Stage 03) and save embeddings to `data/.cache/` for Stage 05 indexing.
