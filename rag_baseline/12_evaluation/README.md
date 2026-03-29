# Stage 12 — Evaluation

## What this stage means in RAG

Evaluation turns subjective “feels better” into **repeatable metrics**: fixed datasets, retrieval scores, and RAG-specific generation measures. It is how you know whether a chunking, embedding, or retrieval change actually helped.

## Technique landscape

- **Golden sets** — curated question–answer or question–document relevance pairs.
- **Retrieval metrics** — recall@k, nDCG, MRR on labeled candidates.
- **RAG frameworks** — RAGAS-style faithfulness and relevance bundles.
- **Test integration** — harnesses that plug into CI-style runs.
- **Custom harnesses** — domain-specific rules and judges.

Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What do you need to measure?] --> B{Need a test dataset?}
    A --> C{Retrieval quality?}
    A --> D{RAG-specific metrics?}
    A --> E{Integrated eval framework?}
    A --> F{Full control?}

    B -->|Yes| B1[01 Golden Set — create evaluation datasets]
    C -->|Yes| C1[02 Retrieval Metrics — Recall@k, nDCG, MRR]
    D -->|Yes| D1[03 RAGAS — faithfulness, relevance, context precision]
    E -->|Yes| E1[04 DeepEval — RAGAS metrics + pytest integration]
    F -->|Yes| F1[05 Custom Harness — build your own eval pipeline]
```

## Tool summary

| Notebook | Tool | When to reach for it |
|----------|------|---------------------|
| `01_golden_set` | Manual + synthetic | Start here first; evaluation is only meaningful when the test set is explicit and repeatable. |
| `02_retrieval_metrics` | Recall@k, nDCG, MRR | Measure how well retrieval finds relevant chunks |
| `03_ragas` | RAGAS framework | Industry standard for RAG evaluation — faithfulness, relevance |
| `04_deepeval` | DeepEval framework | RAGAS metrics + pytest, caching, dashboard integration |
| `05_custom_harness` | Custom Python | Full control over metrics, domains, and evaluation logic |

## Practical defaults

- **Start with a golden set** — even 20-50 examples is enough to start measuring
- Use **retrieval metrics** (Recall@k) to tune chunking, embedding, and retrieval parameters
- Use **RAGAS** for end-to-end RAG quality (faithfulness + relevance + context precision)
- Build a **custom harness** when you need domain-specific metrics
