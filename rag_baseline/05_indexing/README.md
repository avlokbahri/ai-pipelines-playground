# Stage 05 — Indexing & Storage

Store embeddings in searchable indexes. Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What's your scale and setup?] --> B{Prototyping / small corpus?}
    A --> C{Production with persistence?}
    A --> D{Need SQL + vectors?}
    A --> E{Need keyword search too?}

    B -->|Exact search baseline| B1[01 FAISS Flat — exact NN, fits in memory]
    B -->|Faster approximate| B2[02 FAISS IVF — inverted file, 10-100x faster]
    B -->|Best recall/speed| B3[03 FAISS HNSW — graph ANN, production quality]

    C -->|Simple local store| C1[04 ChromaDB — embedded, zero config]
    C -->|Production vector DB| C2[05 Qdrant — filtering, payloads, scalable]
    C -->|Serverless / embedded| C3[06 LanceDB — columnar, no server needed]

    D -->|Yes| D1[07 pgvector — Postgres + vectors in one DB]

    E -->|Yes| E1[08 BM25 — sparse keyword index for hybrid search]

    B1 --> F[09 Index Management — versioning, dedup, multi-tenant]
    C2 --> F
```

## Index summary

| Notebook | Tool | When to reach for it |
|----------|------|---------------------|
| `01_faiss_flat` | FAISS IndexFlatIP | Exact nearest neighbor — baseline, small corpora (<100K vectors) |
| `02_faiss_ivf` | FAISS IndexIVFFlat | Approximate NN — 10-100x faster, good recall at scale |
| `03_faiss_hnsw` | FAISS IndexHNSWFlat | Graph-based ANN — best recall/speed trade-off for production |
| `04_chromadb` | ChromaDB | Simple persistent vector store — zero config, embedded mode |
| `05_qdrant` | Qdrant | Production vector DB — filtering, payloads, horizontal scaling |
| `06_lancedb` | LanceDB | Serverless columnar vectors — no server, embedded, versioned |
| `07_pgvector` | pgvector | SQL + vectors — when you already have Postgres |
| `08_bm25_keyword` | rank_bm25 | Sparse keyword index — for hybrid dense+sparse retrieval |
| `09_index_management` | Patterns | Versioning, dedup, multi-tenant — operational concerns |

## Practical defaults

- **Start with FAISS Flat** for prototyping (simple, exact, in-memory)
- **Move to Qdrant or ChromaDB** when you need persistence and metadata filtering
- **Add BM25** alongside dense search for hybrid retrieval (improves recall 5-15%)
- Use **pgvector** only if you're already on Postgres and want one fewer service
- Use **LanceDB** for serverless/embedded deployments

## Data flow

Notebooks read embeddings from `data/.cache/embeddings_*.npy` (Stage 04) and demonstrate index creation, search, and persistence.
