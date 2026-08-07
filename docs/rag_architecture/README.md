# RAG baseline

End-to-end **Retrieval-Augmented Generation (RAG)** notebooks: one **stage** per chapter-style notebook—prose-first explanations and runnable cells that demonstrate each idea.

---

## Overview

**RAG** connects a language model to **your** documents. The system retrieves a small set of relevant passages, puts them in the prompt, and generates an answer. The model does not “know” your private corpus until you **ingest**, **parse**, **chunk**, **embed**, and **index** it, then **retrieve** (and often **rerank** and **assemble context**) at query time.

If you want a single narrative explanation of the whole pipeline (notebook-by-notebook reasoning, tradeoffs, artifacts, and debugging), start here: **this document**.

| Term | Meaning |
|:---|:---|
| **Context** | The model was given text from your store in the prompt. |
| **Grounding** | The answer is **supported by** that text. Good RAG design makes unsupported claims easier to spot (see **Grounding & citations** and **Evaluation**). |

This track walks the pipeline in order: from files in the world to search structures, query-time behavior, generation, trust, measurement, and production patterns. Chapters share vocabulary and `data/.cache/` so you can read them in sequence or jump to one stage.

**Tradeoffs:** stronger retrieval and safer answers usually cost more **latency**, **compute**, and **operations**—there is no single knob that optimizes everything.

---

## How to use this course

| Step | What to do |
|:---|:---|
| 1. Reading order | Use the pipeline table below from **01** to **14** for the full arc. Each notebook opens with where that stage sits. |
| 2. Before code | Read **`## Prerequisites`** and the intro cells so disk layout and optional packages are clear. |
| 3. Caches | Most examples need artifacts under `data/.cache/` from earlier stages. See **Fresher run path**. |
| 4. Compute & keys | Many labs run on CPU with small public models; **Generation** or API sections may need Ollama or provider keys—see **Runtime prerequisites**. |
| 5. Contributing | Conventions: see the `AGENT_NOTEBOOK_GUIDE.md` in the `rag_baseline/` track (deleted in restructuring). |

**Paths:**

| Path | Sequence | Best for |
|:---|:---|:---|
| **Full pipeline** | `01 → 02 → 03 → … → 14` | First-time readers; one story across chapters |
| **Quick sample** (caches already exist) | `03 → 05 → 07 → 08 → 10 → 12 → 14` | Retrieval through evaluation on existing cache |

---

## Notebook model

- Canonical notebooks live under `docs/rag_architecture/` as `NN_<stage>_<focus>.ipynb`.
- Older per-technique sources may live in stage folders and are merged into these articles where applicable.

---

## Pipeline notebooks

| Order | Stage | Notebook |
|:---:|:---|:---|
| 01 | Ingestion | [`01_ingestion_sources.ipynb`](01_ingestion_sources.ipynb) |
| 02 | Parsing | [`02_parsing_documents.ipynb`](02_parsing_documents.ipynb) |
| 03 | Chunking | [`03_chunking_strategies.ipynb`](03_chunking_strategies.ipynb) |
| 04 | Embedding | [`04_embedding_models.ipynb`](04_embedding_models.ipynb) |
| 05 | Indexing | [`05_indexing_systems.ipynb`](05_indexing_systems.ipynb) |
| 06 | Query processing | [`06_query_processing_strategies.ipynb`](06_query_processing_strategies.ipynb) |
| 07 | Retrieval | [`07_retrieval_methods.ipynb`](07_retrieval_methods.ipynb) |
| 08 | Reranking | [`08_reranking_methods.ipynb`](08_reranking_methods.ipynb) |
| 09 | Context assembly | [`09_context_assembly_strategies.ipynb`](09_context_assembly_strategies.ipynb) |
| 10 | Generation | [`10_answer_generation.ipynb`](10_answer_generation.ipynb) |
| 11 | Grounding & citations | [`11_grounding_and_citations.ipynb`](11_grounding_and_citations.ipynb) |
| 12 | Evaluation | [`12_evaluation_and_metrics.ipynb`](12_evaluation_and_metrics.ipynb) |
| 13 | Feedback & monitoring | [`13_feedback_and_monitoring.ipynb`](13_feedback_and_monitoring.ipynb) |
| 14 | RAG architectures | [`14_rag_architectures_patterns.ipynb`](14_rag_architectures_patterns.ipynb) |

---

## Fresher run path

- **First run:** `01 → 02 → 03`, then continue in order as needed.
- **Why:** those stages populate `data/.cache/` for downstream notebooks.
- In each notebook, read **`## Prerequisites`** before running code.
- **Quick sample** (after caches exist): `03 → 05 → 07 → 08 → 10 → 12 → 14`.

---

## Runtime prerequisites

- **Python 3.10+** recommended. Notebooks run in a **Jupyter kernel** tied to an environment; install dependencies into that same environment.
- **Shared dependency file:** [`requirements.txt`](requirements.txt) — Jupyter + common pipeline imports; optional blocks are commented (extra vector DBs, APIs). Uncomment lines to match the notebooks you run, or install only what each **## Prerequisites** section lists.
- Optional local runtime for generation: Ollama at `http://localhost:11434`.
- Optional API keys where noted: `COHERE_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`.
- Network for ingestion and first-time model downloads.

---

## Other material in this repository

- **[`projects/adk_baseline/`](../projects/adk_baseline/README.md)** — Google ADK agent orchestration, tools, sessions, grounding, eval, deployment.

---

## Data flow

- **Sample corpus (committed):** [`data/rag/samples/`](../data/rag/samples/) — PDFs, HTML, and notes for [`01_ingestion_sources.ipynb`](01_ingestion_sources.ipynb).
- **Ingested copies:** `data/.cache/` (gitignored).
- **Manifests:** [`data/rag/manifests/`](../data/rag/manifests/) — `local_ingestion_demo.json` (paths into `samples/`), `flight_download_demo.json` (on-the-fly download demo).

---

## Glossary

See the glossary in the deleted `rag_baseline/GLOSSARY.md` (removed during restructuring).
