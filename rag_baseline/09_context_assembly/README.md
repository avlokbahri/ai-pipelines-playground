# Stage 09 — Context Assembly

Select final chunks, respect token budgets, format for the LLM. This stage sits between reranking and generation — it determines exactly what the LLM sees. Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What context problem?] --> B{Hitting token limits?}
    A --> C{LLM ignoring middle content?}
    A --> D{Need structured format?}
    A --> E{Need consistent prompt design?}

    B -->|Yes| B1[01 Token Budgeting — count, truncate, prioritize]
    C -->|Yes| C1[02 Position Optimization — address lost-in-the-middle]
    D -->|Yes| D1[03 Chunk Formatting — separators, metadata, IDs]
    E -->|Yes| E1[04 Prompt Templates — system + user prompt architecture]
```

## Technique summary

| Notebook | Technique | When to reach for it |
|----------|-----------|---------------------|
| `01_token_budgeting` | Token counting + truncation | Always — prevent context overflow and wasted budget |
| `02_position_optimization` | Strategic chunk ordering | When LLMs miss content in the middle of context windows |
| `03_chunk_formatting` | Separators, metadata, chunk IDs | Always — structured context improves generation quality |
| `04_prompt_templates` | System + user prompt design | Always — the foundation of consistent generation |

## Practical defaults

- **Always** apply token budgeting — a hard cap prevents silent truncation by the model
- **Always** format chunks with clear separators and source labels
- Put most relevant chunks at the **beginning and end** of context (lost-in-the-middle)
- Keep context to **6-10 chunks, 150-300 words each** — more isn't always better
