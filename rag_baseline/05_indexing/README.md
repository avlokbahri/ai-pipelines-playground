# Stage 05 — Indexing & Storage

Store embeddings (and optional keyword indices) so queries can **search the corpus without rereading every document**.

## What this stage means in RAG

**Indexing** is the step that turns offline work (chunks, vectors, metadata) into a **query-time structure**: a map from “query” to “likely relevant chunks.” Without it, retrieval would degenerate to brute-force scans or ad hoc file reads. In practice you precompute:

- dense vector indices for semantic nearest-neighbor search;
- optional **sparse** (keyword) indices for exact tokens, SKUs, and hybrid fusion with dense search;
- **metadata** and payloads for filtering (time, tenant, document type).

Downstream retrieval (Stage 07) assumes this stage produced something you can **search** and **filter** quickly at scale.

## Technique landscape

Rough groups (not mutually exclusive — production often combines them):

### Vector search algorithms (FAISS)

Libraries like **FAISS** implement *how* distance search is computed on a matrix of vectors:

| Idea | Meaning |
|------|--------|
| **Exact (Flat)** | Compare the query to every vector — best recall, linear cost in corpus size. |
| **IVF (Inverted File)** | Cluster vectors; search only a few clusters — much faster, approximate (tunable recall). |
| **HNSW** | Multi-layer graph navigation — strong speed/recall on many workloads; higher memory use. |

Use FAISS when you want **algorithm-level control** and in-process search without standing up a database.

### Vector databases and embedded stores

These add **persistence, APIs, metadata, and often multi-tenant ops**:

| Idea | Meaning |
|------|--------|
| **Embedded / local first** | Process runs in-app; good for demos and single-node workflows. |
| **Server vector DB** | Separate service — scaling, replication, auth, and heavy filtering. |
| **Columnar / lake-friendly** | Store vectors next to tables or files (e.g. object storage patterns). |
| **Postgres + pgvector** | One database for relational rows and vectors when the org already runs Postgres. |

### Keyword (sparse) index — BM25

**BM25** is a classical lexical relevance score. In RAG it is often combined with dense vectors (**hybrid** retrieval): vectors catch paraphrases; keywords catch exact matches (names, codes). Stage 08 in this repo assumes you may have both dense and sparse signals available.

### Index management

Beyond “build an index once”: **versioning**, **deduplication**, **rebuild vs incremental**, **multi-tenant** isolation, and **migration** when embeddings or chunking change. Poor ops here show up as silent staleness or duplicated documents in results.

## Notebooks in this repo

| Notebook | Tool | What it is |
|----------|------|------------|
| `01_faiss_flat` | FAISS `IndexFlatIP` | **Exact** inner-product search — strongest baseline for small/medium corpora; no approximation. |
| `02_faiss_ivf` | FAISS `IndexIVFFlat` | **IVF** — partition vectors into clusters and probe only a subset; much faster at scale, approximate. |
| `03_faiss_hnsw` | FAISS `IndexHNSWFlat` | **HNSW** graph ANN — often best speed/recall tradeoff in-process; higher RAM. |
| `04_chromadb` | ChromaDB | Embedded vector store — low setup, persistence, metadata; good default for app-style prototypes. |
| `05_qdrant` | Qdrant | Production-oriented vector DB — payloads, filtering, scaling patterns. |
| `06_lancedb` | LanceDB | Embedded/columnar style storage — serverless-friendly, versioning-oriented workflows. |
| `07_pgvector` | pgvector | Vectors inside **PostgreSQL** — unify app data and embeddings when Postgres is already central. |
| `08_bm25_keyword` | rank_bm25 | **Sparse** keyword index — complements dense retrieval for hybrid pipelines. |
| `09_index_management` | Patterns | Operational concerns: lifecycle, dedup, multi-tenant, versioning — not a single vendor API. |

Each notebook goes deep on one approach so you can compare tradeoffs without switching tools mid-cell.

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

## Practical defaults

- **Start with FAISS Flat** for prototyping (simple, exact, in-memory)
- **Move to Qdrant or ChromaDB** when you need persistence and metadata filtering
- **Add BM25** alongside dense search for hybrid retrieval (improves recall 5-15%)
- Use **pgvector** only if you're already on Postgres and want one fewer service
- Use **LanceDB** for serverless/embedded deployments

## Data flow

Notebooks read embeddings from `data/.cache/embeddings_*.npy` (Stage 04) and demonstrate index creation, search, and persistence.
