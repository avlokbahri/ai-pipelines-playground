# ai-pipelines-playground

Notebook-first **ML/AI pipeline** work with a clear path toward a reusable AI systems workspace: lifecycle chapters, evaluation tracks, and agent orchestration demos as runnable artifacts rather than a single opaque framework.

## Tracks

| Track | Status | Description |
|-------|--------|-------------|
| [`rag_baseline/`](rag_baseline/README.md) | Current | Full RAG lifecycle — ingestion through architectures, evaluation, and monitoring. |
| [`llm_evaluation/`](llm_evaluation/README.md) | Current | Standalone evaluation notebooks (layers, metrics, judges, tasks, workflows). Independent of other tracks. |
| [`projects/adk_baseline/`](projects/adk_baseline/README.md) | Current | Google ADK (Python) — Gemini-focused agent orchestration, tools, sessions, grounding, eval, deployment. |
| [`projects/rag_langgraph/`](projects/rag_langgraph/README.md) | New | End-to-end open-source RAG app with batch ingestion, LangGraph orchestration, FastAPI backend, and Streamlit UI. |

**RAG:** [rag_baseline/README.md](rag_baseline/README.md) · **LLM evaluation (cross-cutting):** [llm_evaluation/README.md](llm_evaluation/README.md) · **ADK:** [projects/adk_baseline/README.md](projects/adk_baseline/README.md)

## Python dependencies

Each track keeps its own `requirements.txt` (install from repo root, e.g. `pip install -r rag_baseline/requirements.txt`). Use one virtual environment per track or a combined env only if you understand the union.

| Track | File |
|:------|:-----|
| RAG | [`rag_baseline/requirements.txt`](rag_baseline/requirements.txt) |
| LLM evaluation | [`llm_evaluation/requirements.txt`](llm_evaluation/requirements.txt) (mostly optional extras for notebook **01**) |
| ADK | [`projects/adk_baseline/requirements.txt`](projects/adk_baseline/requirements.txt) |

## Repo review + next structure

A concrete review and migration plan for using this repository as a multi-project AI systems workspace is documented here:

- [`docs/REPO_STRUCTURE_REVIEW.md`](docs/REPO_STRUCTURE_REVIEW.md)
- [`docs/architecture/system-overview.md`](docs/architecture/system-overview.md)
- [`docs/decisions/README.md`](docs/decisions/README.md)
- [`docs/roadmap/README.md`](docs/roadmap/README.md)

## Repository principles

- RAG track: flat notebooks under [`rag_baseline/`](rag_baseline/README.md) plus a hub `README.md`; other tracks may use folders.
- Open-source-oriented examples; large blobs stay out of git (see data policy below).
## Data policy

Large source files are not committed. RAG manifests and small samples live under [`data/rag/`](data/README.md); downloaded artifacts go in `data/.cache/` (gitignored). See [`data/README.md`](data/README.md).

## License

MIT
