# RAG application: blocks and techniques

This document is the **research source** for which **blocks** exist in a typical retrieval-augmented generation (RAG) system, which **OSS-oriented techniques** apply per block, and how **notebooks** might map to techniques. **Maintainer sign-off** (see checklist at end) freezes the matrix before implementation.

**Default implementation policy:** Whatever lands in **notebooks, `src/`, and `scripts/`** must be **open source and free to run**—permissive or copyleft OSS on PyPI/GitHub, local or self-hosted inference, **no paid APIs or proprietary-only dependencies** unless the maintainer explicitly opts in for a slice. Research tables may still list commercial or hosted options as *deferred* for comparison.

---

## Scope

**In scope (this repo’s mental model):**

- A **reference RAG pipeline**: ingest documents → normalize/parse → chunk → embed → index → retrieve (optionally rerank) → assemble context → generate an answer with traceability where possible.
- **OSS-first** options and widely deployed patterns; commercial or paid APIs appear only as *deferred* in research tables—not in default implementations.
- **Notebook-first** demos: each approved technique slice gets a clear home under `notebooks/<Chapter>/` once sign-off is recorded.

**Out of scope for v1 unless added to scope explicitly:**

- Full **MLOps** (training custom embedders/LLMs from scratch).
- **Production** concerns at scale (multi-tenant auth, SLAs, full observability stacks)—may appear as a small cross-cutting block later.
- **Exhaustive** academic coverage; tables favor **practical** tools and patterns.

**Definition used here:** A **block** is a separable concern with defined inputs/outputs; a **technique** is a concrete approach or tool family within that block.

---

## Block list

Blocks are ordered roughly in **data flow** order. Dependencies list **upstream block IDs** (not every optional path).

| ID | Block | Purpose | Inputs → outputs | Depends on |
|----|--------|---------|-------------------|------------|
| B1 | **Ingestion / connectors** | Bring raw sources into the pipeline | URIs, files, APIs → byte streams or records | — |
| B2 | **Format normalization / parsing** | Turn bytes into clean text or structured representation | PDF/HTML/DOCX/… → text, layout, metadata | B1 |
| B3 | **Chunking / segmentation** | Split text for embedding and retrieval units | Text → chunks + offsets/metadata | B2 |
| B4 | **Embedding** | Map chunks (and queries) to vectors | Text → vectors | B3 |
| B5 | **Index / vector store** | Persist and query vectors (and optional metadata) | Vectors + ids → searchable index | B4 |
| B6 | **Retrieval** | Fetch top-k relevant chunks for a query | Query + index → candidate chunks | B4, B5 |
| B7 | **Reranking (optional)** | Re-score candidates for better precision | Query + candidates → ordered list | B6 |
| B8 | **Hybrid retrieval (optional)** | Combine dense + sparse (e.g. BM25) signals | Query + corpus/index → fused candidates | B3, B5, B6 |
| B9 | **Context assembly / prompting** | Build the prompt: system rules, citations, truncation | Chunks + query → prompt messages | B6 (B7/B8 optional) |
| B10 | **Generation** | Produce the final answer | Prompt → answer (+ optional tool use) | B9 |
| B11 | **Grounding / citations** | Tie answers to sources; reduce hallucination risk | Answer + chunks → cited answer | B6, B9, B10 |
| B12 | **Evaluation** | Measure quality of retrieval and/or generation | Datasets + pipeline → metrics | B1–B11 (subset per eval) |

**Cross-cutting (not a separate numbered stage in the table above):** configuration, secrets hygiene, pinned data + `data/.cache/`, reproducibility.

---

## Per-block techniques

**OSS + free for anything implemented:** shortlisted rows for notebooks/code use libraries and models you can run without a paid subscription or mandatory cloud API. **Notebook candidate** is a proposal until sign-off.

### B1 — Ingestion / connectors

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| Local files / pinned HTTP(S) fetch | Demos, reproducibility | Simple; network flakiness | Yes (script + manifest) |
| Object storage SDK (S3-compatible) | Near-prod patterns | Credentials, cost | Deferred |
| Crawler / sitemap | Web corpora | Legal/robots; noise | Deferred |

### B2 — Format normalization / parsing

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| Unstructured, marker, **PyMuPDF** (fitz), pdfminer | PDF/HTML extraction | Speed vs layout fidelity | Yes (per format family) |
| **pypdf** / **pdfplumber** | Lightweight PDF text | Tables/layout vary | Yes |
| **docling**, **LlamaParse** (service) | Rich layout | External deps or API | Optional / deferred |

### B3 — Chunking / segmentation

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| Fixed-size + overlap | Baseline | Fast; may split semantics | Yes |
| Sentence/paragraph-aware (spaCy, **NLTK**, regex) | Better boundaries | Tuning | Yes |
| Semantic / hierarchical (e.g. late chunking patterns) | Long docs | Heavier | Deferred |

### B4 — Embedding

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| **sentence-transformers** (e.g. `all-MiniLM-L6-v2`, `bge-*`, `e5-*`) | General RAG | CPU/GPU; model size | **Yes — one notebook per shortlisted model** |
| **OpenCLIP** / image-text (if multimodal) | Image+text | Scope creep | Deferred |
| Provider APIs (OpenAI, Cohere, …) | Convenience | Keys, cost | Deferred unless approved |

### B5 — Index / vector store

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| **FAISS** (in-process) | Local demos | No server ops | Yes |
| **Chroma**, **Qdrant** (local), **LanceDB** | Persistence + filters | Dependency surface | Yes (pick 1–2) |
| **pgvector** | SQL + vectors | Needs Postgres | Deferred |

### B6 — Retrieval

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| kNN cosine / inner product on normalized vectors | Baseline | Fast; no lexical match | Yes |
| MMR / diversity | Reduce redundancy | Extra compute | Optional |
| Metadata filters | ACLs, doc types | Schema design | Optional |

### B7 — Reranking

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| **cross-encoder** (sentence-transformers) | Precision | Latency | Yes |
| Lightweight score fusion | Cheap rerank | Less accurate | Optional |

### B8 — Hybrid retrieval (optional)

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| **BM25** (Whoosh, rank_bm25, Elasticsearch) + dense fusion | Keyword + semantic | Index duplication | Yes |
| Reciprocal rank fusion (RRF) | Combine lists | Tuning | Optional |

### B9 — Context assembly / prompting

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| Fixed templates (Jinja, f-strings) | Clarity | Manual | Yes |
| Trim by token budget | Fit context window | May drop tail | Yes |
| **LangChain** / **LlamaIndex** abstractions | Faster iteration | Abstraction weight | Optional |

### B10 — Generation

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| Local **llama.cpp** / **Ollama** / **vLLM** | Offline demos | Hardware | Optional |
| Hosted APIs | Quality | Keys, cost | Deferred unless approved |

### B11 — Grounding / citations

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| Inline chunk ids + quote spans | Auditability | Parsing alignment | Yes |
| **RAGAS**-style checks (separate eval) | QA faithfulness | Extra runs | Link to B12 |

### B12 — Evaluation

| Technique | Typical use | Tradeoffs | Notebook candidate |
|-----------|----------------|-----------|---------------------|
| **RAGAS**, **BEIR**/retrieval metrics, nDCG@k | Retrieval quality | Golden sets | Yes |
| Human spot-check protocol | Trust | Manual | Doc only |

---

## Notebook policy (proposal)

- **Stack:** all implemented notebooks follow the **open source and free** policy above (local `sentence-transformers`, Ollama/llama.cpp-style generation, etc.—not OpenAI/Cohere-only paths unless explicitly approved).
- **Embeddings (B4):** one notebook per **shortlisted** OSS embedding model (e.g. 5–6 models), plus optional **one** comparison notebook or README table summarizing latency/dimensionality on a fixed snippet set.
- **Parsing (B2) / chunking (B3):** one notebook per **approved** format or chunking strategy slice (avoid unbounded proliferation).
- **Index (B5):** at most **two** store families in v1 unless sign-off expands (e.g. FAISS + one persisted option).
- **Retrieval + hybrid + rerank (B6–B8):** combine in **one** “retrieval ladder” notebook **or** split only if sign-off lists separate notebooks.
- **Generation (B10):** gated on maintainer constraints (local vs API); default to **one** path in v1.

All policies are **defaults**; **maintainer sign-off** overrides.

---

## Sign-off checklist (maintainer)

**Signing off freezes the block list + technique shortlist + notebook mapping for v1.**

- [ ] **Scope** — Inclusions/exclusions above are accepted (or edited in this file before merge).
- [ ] **Block list** — B1–B12 accepted as the canonical taxonomy for this repo (or trimmed with rationale in `docs/stage-register.md`).
- [ ] **Technique shortlist** — Per block, which rows are **in** for the next implementation milestone.
- [ ] **Notebook policy** — Embeddings-per-model rule and caps on B2/B3/B5 accepted.
- [ ] **Implementation order** — Which blocks get notebooks first (e.g. B2→B4→B5→B6→B12 before B10).
- [ ] **OSS + free** — Confirmed: implemented work stays open source and free to run; any paid/proprietary path is explicitly out of scope or listed as a future opt-in.

**Recorded by:** name / date / PR link (optional):

| Field | Value |
|-------|--------|
| Date | |
| PR / issue | |
| Notes | |

---

## References (pointers, not exhaustive)

- Retrieval + RAG survey-style overviews (for vocabulary alignment only).
- Official docs for **sentence-transformers**, **FAISS**, **Chroma**, **Qdrant**, **LanceDB**, **RAGAS**.

Update this document when the taxonomy or shortlist changes; keep [`docs/stage-register.md`](../stage-register.md) in sync.
