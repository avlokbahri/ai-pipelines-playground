# ai-pipelines-playground

Build and understand production-grade RAG systems, one stage at a time.

This repository is a notebook-first guide to the full Retrieval-Augmented Generation lifecycle: ingestion, parsing, chunking, embeddings, retrieval, reranking, context assembly, generation, grounding, evaluation, monitoring, and end-to-end RAG architectures.

The goal is practical learning: every stage focuses on real implementation choices, measurable tradeoffs, and runnable examples.

## Why this repo is useful

- It is structured as a learning journey from foundations to advanced architectures.
- It compares techniques with the same data so differences are visible, not theoretical.
- It is designed for builders who want both understanding and working prototypes.

## What you will find

The project is organized into 14 stages:

| Stage Group | Stages |
|---|---|
| **Foundation pipeline** | Ingestion → Parsing → Chunking → Embedding → Indexing |
| **Query pipeline** | Query processing → Retrieval → Reranking → Context assembly → Generation |
| **Trust and measurement** | Grounding & citations → Evaluation |
| **Production readiness** | Feedback & monitoring → End-to-end RAG architectures |

## Notebook structure

Each stage contains:

- a `README.md` that helps readers choose the right approach,
- focused notebooks that explain when to use a technique,
- runnable code with concrete outputs.

Current stage directories:

```
rag_baseline/
├── 01_ingestion/
├── 02_parsing/
├── 03_chunking/
├── 04_embedding/
├── 05_indexing/
├── 06_query_processing/
├── 07_retrieval/
├── 08_reranking/
├── 09_context_assembly/
├── 10_generation/
├── 11_grounding_citations/
├── 12_evaluation/
├── 13_feedback_monitoring/
└── 14_rag_architectures/
```

## Naming direction (`rag_baseline`)

Using `rag_baseline` in notebook names is a good idea when a notebook represents the default production starting point.

Recommended convention:

- `01_rag_baseline.ipynb` for the canonical starting implementation in a stage.
- Keep specialized notebooks as explicit technique names (for example, `02_hybrid_rrf.ipynb`, `03_agentic_rag.ipynb`).

This keeps onboarding clear without losing specificity.

## Stack

Open-source first. Local inference and OSS tools are preferred.

## Data policy

Large source files are not committed. Document manifests live in `data/manifests/`, and downloaded artifacts are cached in `data/.cache/` (gitignored).

## License

MIT
