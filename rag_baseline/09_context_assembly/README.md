# Stage 09 — Context Assembly

## What this stage means in RAG

Even good chunks fail if they are **ordered badly, truncated oddly, or padded with noise**. Context assembly decides the exact string the LLM reads: token limits, chunk order (lost-in-the-middle), separators, and prompt scaffolding. It sits between reranking and generation.

## Technique landscape

- **Token budgeting** — hard caps and prioritization so the model never silently drops critical text.
- **Positioning** — place strongest evidence where attention is reliable.
- **Formatting** — chunk IDs, source labels, and separators for traceability and parsing.
- **Prompt templates** — stable system/user structure for reproducible outputs.

Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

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
