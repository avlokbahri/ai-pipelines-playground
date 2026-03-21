# Stage register

**Canonical RAG taxonomy + techniques:** [`research/rag-blocks-and-techniques.md`](research/rag-blocks-and-techniques.md)

**Implementation default:** open source and free (see research doc). No paid-only or proprietary-only dependencies in merged notebooks/code unless the maintainer explicitly approves.

This register tracks **lifecycle chapters** in this repo and maps them to **RAG block IDs** (B1–B12) from that document. Status values: `research` → `approved` → `implemented`.

| Chapter / slice | RAG blocks | Linked research | Status | Notes |
|-----------------|------------|-------------------|--------|--------|
| RAG taxonomy (reference) | B1–B12 | [`research/rag-blocks-and-techniques.md`](research/rag-blocks-and-techniques.md) | research | Maintainer sign-off freezes block + technique matrix |
| Document parsing | B2, B3 | same (B2/B3 sections) | research | |
| Embeddings | B4 | same (B4 section) | research | e.g. one notebook per shortlisted OSS model |
| Indexing / vector store | B5 | same | research | |
| Retrieval / hybrid / rerank | B6–B8 | same | research | |
| Evaluation | B12 | same | research | |

Add rows as chapters firm up. **Do not** implement notebooks for a slice until its **Status** is `approved` and sign-off is recorded (PR comment, issue, or update in [`research/rag-blocks-and-techniques.md`](research/rag-blocks-and-techniques.md)).
