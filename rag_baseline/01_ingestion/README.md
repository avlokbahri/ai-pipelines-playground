# Stage 01 — Ingestion

Bring raw sources into the pipeline so later stages operate on **known, reproducible inputs**.

## What this stage means in RAG

Ingestion is not “ML” by itself, but it defines **what the knowledge base actually is**. If files are missing, duplicated, or fetched inconsistently, retrieval will return wrong or stale evidence no matter how good the embedding model is. Manifests and pinned paths keep experiments comparable across notebooks.

## Technique landscape

- **Local and explicit paths** — simplest: read from disk when you already control the corpus.
- **HTTP / remote fetch** — needed for web or API-backed sources; must handle failures, caching, and rate limits.
- **Connectors and loaders** — patterns for plugging in buckets, feeds, or databases (same idea: normalize to files or records the parser can consume).

## Notebooks in this repo

| Notebook | Focus |
|----------|--------|
| `local_and_http_fetch` | Fetching from local paths and over HTTP into the cache layout. |
| `connectors_and_loaders` | Loader-style ingestion patterns for varied sources. |

## How to choose

Start with the notebook that matches where your data lives today (local files vs network). Align output locations with Stage 02 so parsers read stable paths under `data/.cache/`.

## Data flow

Outputs are written under `data/.cache/` for Stage 02 parsing. See notebook cells for exact filenames.
