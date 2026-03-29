# Stage 11 — Grounding & Citations

## What this stage means in RAG

Grounding makes answers **traceable to evidence**: citations, validation that references exist, and checks that claims stay faithful to context. Without it, users cannot audit failures and the system drifts toward unstoppable hallucination in high-stakes settings.

## Technique landscape

- **Inline citations** — require chunk or source IDs in the model output.
- **Citation validation** — post-process to ensure links resolve to real passages.
- **Faithfulness checks** — claim-level verification against retrieved context.

Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What level of grounding?] --> B{Basic traceability?}
    A --> C{Verify citations are real?}
    A --> D{Check factual accuracy?}

    B -->|Yes| B1[01 Inline Citations — chunk IDs in generated text]
    C -->|Yes| C1[02 Citation Validation — post-process to verify source links]
    D -->|Yes| D1[03 Faithfulness Check — verify claims against context]
```

## Technique summary

| Notebook | Technique | When to reach for it |
|----------|-----------|---------------------|
| `01_inline_citations` | Chunk ID references in output | Always — minimal cost, enables source tracing |
| `02_citation_validation` | Post-generation citation verification | When citations must be verifiable (legal, medical, enterprise) |
| `03_faithfulness_check` | Claim-by-claim context verification | When accuracy is critical — catches hallucinated claims |

## Practical defaults

- **Always** use inline citations — the prompt instruction is free
- Add **citation validation** for any user-facing production system
- Add **faithfulness checking** when accuracy is non-negotiable (regulated domains)
