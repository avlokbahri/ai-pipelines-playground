# Stage 06 — Query Processing

Transform user queries before retrieval to bridge the vocabulary gap between how users ask and how documents are written. Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What's your query problem?] --> B{Short / ambiguous queries?}
    A --> C{Vocabulary mismatch?}
    A --> D{Complex multi-part questions?}
    A --> E{Mixed query types?}

    B -->|Expand context| B1[01 Query Rewriting — rephrase for clarity]
    C -->|Bridge the gap| C1[02 HyDE — generate hypothetical answer, embed that]
    D -->|Break apart| D1[03 Multi-Query — generate variant queries]
    C -->|Abstract first| C2[04 Step-Back — ask a higher-level question first]
    E -->|Route differently| E1[05 Query Classification — detect type, adjust strategy]
```

## Technique summary

| Notebook | Technique | When to reach for it |
|----------|-----------|---------------------|
| `01_query_rewriting` | LLM-based rewriting | Noisy user input — typos, fragments, implicit context |
| `02_hyde` | Hypothetical Document Embedding | Vocabulary mismatch — user language ≠ document language |
| `03_multi_query` | Multi-query expansion | Complex queries that need multiple retrieval angles |
| `04_step_back` | Step-back prompting | Specific questions that need broader context first |
| `05_query_classification` | Query type routing | Mixed workloads — factual vs conceptual vs navigational |

## Practical defaults

- Start with **query rewriting** — it's the simplest and most broadly useful
- Add **HyDE** if your queries use very different language than your documents
- Use **multi-query** for complex questions where a single retrieval pass misses relevant chunks
- **Query classification** is highest effort but highest reward (+8.3% recall reported)

## Data flow

Notebooks demonstrate query transformations using sample queries. Transformed queries can be fed into Stage 07 retrieval.
