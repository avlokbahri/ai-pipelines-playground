# RAG baseline

End-to-end **Retrieval-Augmented Generation (RAG)** notebooks organized by pipeline stage. Each folder is one lifecycle chapter: read its `README.md` for what the stage means, which techniques exist, and how to pick a notebook.

## How notebooks are organized

Each numbered notebook focuses on **one technique or tool** so you can compare approaches without switching contexts mid-notebook. Per-stage READMEs list those notebooks in a **Notebooks in this repo** table, then a **How to choose** diagram for decision flow.

## Pipeline overview

Stages run in order: documents are **ingested** and **parsed**, split into **chunks**, turned into **embeddings**, stored in **indexes**, then at query time the **query** is processed, **candidates retrieved** and **reranked**, **context** is assembled, and an LLM **generates** an answer. **Grounding**, **evaluation**, and **monitoring** close the loop; **architecture** notebooks compose full patterns.

| Order | Stage | Role |
|:---:|:---|:---|
| 01 | [Ingestion](01_ingestion/README.md) | Bring sources into the pipeline with reproducible fetches and manifests. |
| 02 | [Parsing](02_parsing/README.md) | Turn bytes into clean text and structure; quality caps everything downstream. |
| 03 | [Chunking](03_chunking/README.md) | Split text into retrieval units; boundaries drive recall and precision. |
| 04 | [Embedding](04_embedding/README.md) | Map chunks to vectors for semantic similarity search. |
| 05 | [Indexing](05_indexing/README.md) | Build searchable structures (vectors, keywords, metadata) for fast query-time lookup. |
| 06 | [Query processing](06_query_processing/README.md) | Rewrite or expand queries so they match how documents are written. |
| 07 | [Retrieval](07_retrieval/README.md) | Fetch candidate chunks (dense, hybrid, adaptive, multi-hop). |
| 08 | [Reranking](08_reranking/README.md) | Re-score top candidates for higher precision before generation. |
| 09 | [Context assembly](09_context_assembly/README.md) | Fit chunks into the model context with budgets and formatting. |
| 10 | [Generation](10_generation/README.md) | Produce answers from context with local or hosted LLMs. |
| 11 | [Grounding & citations](11_grounding_citations/README.md) | Tie claims to sources and check faithfulness. |
| 12 | [Evaluation](12_evaluation/README.md) | Measure retrieval and generation quality on fixed test sets. |
| 13 | [Feedback & monitoring](13_feedback_monitoring/README.md) | Track drift, user signals, and regressions in production. |
| 14 | [RAG architectures](14_rag_architectures/README.md) | End-to-end patterns (simple, corrective, agentic, graph). |

## Why stages exist (short)

- **Without solid ingestion and parsing**, retrieval searches noise or missing text.
- **Chunking and embeddings** define what “similar” means; bad splits or weak encoders hurt recall.
- **Indexing** makes search sublinear; without it, every query would rescan raw corpora.
- **Query processing and retrieval** decide which evidence the model sees; they dominate factual accuracy.
- **Reranking and context assembly** trim irrelevant text and avoid token waste or lost-in-the-middle effects.
- **Generation** only reflects the context you pass; **grounding and evaluation** make quality visible.
- **Monitoring** catches drift when data or usage changes; **architecture** notebooks trade complexity for reliability.

## Data flow (typical)

Cached artifacts under `data/.cache/` connect stages (see each stage README). Large binaries stay out of git; manifests live under `data/manifests/` where applicable.

## Glossary

Cross-stage terms: [GLOSSARY.md](GLOSSARY.md).
