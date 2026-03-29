# ai-pipelines-playground

Notebook-first **ML/AI pipeline** work: lifecycle chapters (ingest, transform, index, retrieve, evaluate, monitor) as runnable artifacts, not a single opaque framework.

## Tracks

| Track | Status | Description |
|-------|--------|-------------|
| [`rag_baseline/`](rag_baseline/README.md) | Current | Full RAG lifecycle — ingestion through architectures, evaluation, and monitoring. |
| Additional tracks (e.g. agent / ADK-style stacks) | Planned | Reserved for future pipeline chapters; same repo layout pattern. |

**RAG details:** [rag_baseline/README.md](rag_baseline/README.md)

## Repository principles

- Stage-based folders with local `README.md` files next to notebooks.
- Open-source-oriented examples; large blobs stay out of git (see data policy below).

## Data policy

Large source files are not committed. Document manifests live in `data/manifests/`, and downloaded artifacts are cached in `data/.cache/` (gitignored).

## License

MIT
