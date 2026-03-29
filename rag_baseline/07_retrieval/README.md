# Stage 07 — Retrieval

## What this stage means in RAG

Retrieval is the **evidence-fetching** step: given a query (and indices from Stage 05), return a ranked list of chunks the generator may use. This stage usually dominates factual correctness: if the right passage is not in top-k, the model cannot ground on it.

## Technique landscape

- **Dense** — vector similarity alone; strong for paraphrase, weak on exact tokens.
- **Hybrid (e.g. dense + BM25 + fusion)** — combines semantic and lexical signals.
- **Adaptive** — adjust fusion or routing by query class.
- **Multi-hop** — iterative retrieval when one pass is insufficient.

Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What retrieval approach?] --> B{Starting simple?}
    A --> C{Need keyword + semantic?}
    A --> D{Query types vary?}
    A --> E{Complex multi-step questions?}

    B -->|Yes| B1[01 Dense — vector similarity, semantic matching]
    C -->|Yes| C1[02 Hybrid RRF — dense + BM25 fused with Reciprocal Rank Fusion]
    D -->|Yes| D1[03 Adaptive — classify query type, shift fusion weights]
    E -->|Yes| E1[04 Multi-Hop — iterative retrieval for complex questions]
```

## Strategy summary

| Notebook | Strategy | When to reach for it |
|----------|----------|---------------------|
| `01_dense_retrieval` | Vector cosine similarity | Baseline semantic search — good default for most queries |
| `02_hybrid_rrf` | Dense + BM25 + RRF | **Production standard.** Every production write-up uses hybrid. |
| `03_adaptive_retrieval` | Query-classified weight shifting | Mixed workloads — +8.3% recall reported by adjusting weights per query type |
| `04_multi_hop` | Iterative retrieval with context accumulation | Complex multi-part questions that need progressive context gathering |

## Practical defaults

- **Start with hybrid RRF** — it's the production standard and consistently outperforms dense-only or sparse-only
- Add **adaptive retrieval** when you have diverse query types and can afford the classification step
- Use **multi-hop** only for complex questions that demonstrably need it (adds latency)

## Data flow

Notebooks use embeddings and BM25 index from Stages 04-05 and return ranked candidate lists for Stage 08 reranking.
