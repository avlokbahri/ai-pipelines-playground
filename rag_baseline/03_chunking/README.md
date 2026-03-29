# Stage 03 — Text Chunking

## What this stage means in RAG

Chunking defines the **atomic units of retrieval**. Too large: noise and wasted context window. Too small: concepts split across chunks and missed by embedding search. Overlap and boundaries directly affect recall@k and what the generator sees.

## Technique landscape

- **Fixed-size** — predictable and cheap; weak when semantics span window boundaries.
- **Recursive / sentence-aware** — respects natural breaks before character limits.
- **Semantic** — split when topic similarity shifts (good for unstructured prose).
- **Hierarchical** — parent/child chunks for long structured documents.
- **Metadata enrichment** — headings, dedup keys, and labels that improve filtering and display.

Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What kind of document?] --> B{Well-structured with headings?}
    A --> C{Long unstructured prose?}
    A --> D{Just need something quick?}

    B -->|Yes| B1[hierarchical_chunking — parent-child with heading paths]
    B -->|Partially| B2[recursive_character — respects paragraph boundaries]

    C -->|Topics shift without headings| C1[semantic_chunking — embedding boundary detection]
    C -->|Consistent style| B2

    D -->|Baseline / budget control| D1[fixed_size — predictable, simple]
    D -->|Better default| B2

    B1 --> E[Always run metadata_enrichment on top]
    B2 --> E
    C1 --> E
    D1 --> E
```

## Strategy summary

| Notebook | Strategy | When to reach for it |
|----------|----------|---------------------|
| `01_fixed_size` | Fixed N chars + overlap | Token-budget control, baselines, simple pipelines |
| `02_recursive_character` | LangChain recursive splitter | **General-purpose default.** Respects paragraph > sentence > word boundaries. |
| `03_sentence_based` | NLTK sentence grouping | Precision-sensitive Q&A where no sentence should be cut |
| `04_semantic_chunking` | Embedding similarity breaks | Unstructured text (transcripts, conversations) where topic shifts don't align with paragraphs |
| `05_hierarchical_chunking` | Section → parent/child chunks | Structured documents (papers, reports, manuals) — index small, return large |
| `06_metadata_enrichment` | Heading paths, summaries, dedup | **Always apply.** Heading-path prepend is free and improves retrieval 10-15%. |

## Practical defaults

- Start with **recursive_character** at 500 chars / 100 overlap
- If your docs have clear headings, switch to **hierarchical_chunking**
- Always run **metadata_enrichment** on top of whatever strategy you choose
- Only use **semantic_chunking** if you've verified that topic boundaries don't align with paragraph breaks in your corpus

## Data flow

Notebooks read from `data/.cache/parsed_pymupdf.json` (Stage 02 preferred) and fall back to `data/.cache/parsed_texts.json` if needed. All chunked outputs are written to `data/.cache/` for Stage 04 embedding.
