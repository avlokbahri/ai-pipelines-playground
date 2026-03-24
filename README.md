# ai-pipelines-playground

Notebook-first ML/AI systems repository.

## Scope

Current implementation: **Retrieval-Augmented Generation (RAG)**.

This repository is organized as a sequential RAG pipeline so each stage can be studied and run independently.

## Repository layout

| Stage group | Directories |
|---|---|
| **Foundation pipeline** | `01_ingestion` -> `02_parsing` -> `03_chunking` -> `04_embedding` -> `05_indexing` |
| **Query pipeline** | `06_query_processing` -> `07_retrieval` -> `08_reranking` -> `09_context_assembly` -> `10_generation` |
| **Trust and measurement** | `11_grounding_citations` -> `12_evaluation` |
| **Production readiness** | `13_feedback_monitoring` -> `14_rag_architectures` |

```text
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

## Why each stage matters

### 1) Foundation pipeline

- **`01_ingestion`**: consistent ingestion prevents silent data gaps and stale knowledge.
- **`02_parsing`**: extraction quality sets the ceiling for everything downstream.
- **`03_chunking`**: chunk boundaries directly impact recall, precision, and context fit.
- **`04_embedding`**: embedding choice controls semantic matching quality and cost.
- **`05_indexing`**: index design determines query latency, scale, and retrieval behavior.

Output of this phase: searchable corpus artifacts ready for query-time retrieval.

### 2) Query pipeline

- **`06_query_processing`**: better query formulations improve retrieval before model generation.
- **`07_retrieval`**: retrieval quality is the core driver of factual answer quality.
- **`08_reranking`**: reranking improves relevance ordering and reduces noisy context.
- **`09_context_assembly`**: structured context packing prevents token waste and truncation errors.
- **`10_generation`**: model and prompting choices shape answer quality, style, and latency.

Output of this phase: grounded answer draft based on retrieved evidence.

### 3) Trust and measurement

- **`11_grounding_citations`**: citations and faithfulness checks make outputs auditable.
- **`12_evaluation`**: metrics turn pipeline changes into measurable decisions instead of guesswork.

Output of this phase: measurable quality signals (faithfulness/relevance/retrieval metrics).

### 4) Production readiness

- **`13_feedback_monitoring`**: feedback and drift signals expose regressions after deployment.
- **`14_rag_architectures`**: architecture patterns map different reliability/complexity tradeoffs.

Output of this phase: deployment-ready patterns and iterative quality controls.

## Running and validation

Execution and testing guidance is kept at the stage level so commands and prerequisites stay close to each notebook set.  
Start with the `README.md` inside each `rag_baseline/<stage>/` directory.

## Data policy

Large source files are not committed.  
Document manifests live in `data/manifests/`, and downloaded artifacts are cached in `data/.cache/` (gitignored).

## Roadmap

- Additional ML/AI tracks will be added alongside RAG.
- Structure remains stage-based with runnable artifacts.

## License

MIT
