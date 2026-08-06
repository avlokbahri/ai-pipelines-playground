# RAG baseline — end-to-end guide (what, why, and how to debug)

This document explains the **end-to-end reasoning** behind the stages implemented in `rag_baseline/` and how they connect into a production-shaped RAG system. It’s written to be read straight through, but each stage is also self-contained.

If you prefer learning by running code, the canonical notebooks are listed in `rag_baseline/README.md` (01 → 14). This guide is the “glue”: **why each stage exists, what artifacts it produces, what can go wrong, and how to tune it**.

---

## The core mental model (the whole pipeline in one sentence)

RAG is two systems glued together:

- **Offline / build-time**: ingest → parse → chunk → embed → index (build a searchable memory of your corpus)
- **Online / query-time**: process query → retrieve → rerank → assemble context → generate → ground/cite → evaluate/monitor (turn a question into an auditable answer under latency and cost constraints)

The most useful habit is to debug by separating failures into:

- **Recall failures**: the right evidence never shows up in top results (fix upstream: parsing/chunking/embeddings/indexing/retrieval/query processing)
- **Precision failures**: results show up but are noisy or weak (fix reranking/filters/context assembly)
- **Faithfulness failures**: evidence is present but the model still makes unsupported claims (fix prompting/assembly/grounding checks; sometimes change model)

---

## Repository conventions and “what is actually implemented here”

### Data locations

- **Committed sample corpus**: `data/rag/samples/` (small PDFs/HTML/notes for demos)
- **Manifests**: `data/rag/manifests/` (which sources to ingest)
- **Build artifacts / caches (gitignored)**: `data/.cache/`

The notebooks intentionally write intermediate artifacts to `data/.cache/` so that later stages can reuse them and so you can jump around after the first run.

### Canonical artifacts (you’ll see these referenced across notebooks)

These are the most important “handoff” files between stages:

- **Parsing outputs** (examples):
  - `data/.cache/parsed_demo.json` (written by parsing notebook; used as a reference/demo output)
  - Optional exports referenced by chunking: `data/.cache/parsed_pymupdf.json`, `data/.cache/parsed_texts.json`
- **Chunking outputs**:
  - `data/.cache/chunked_texts.json`
  - `data/.cache/enriched_chunks.json` (chunks + metadata/provenance)
- **Embedding outputs**:
  - `data/.cache/embeddings_minilm.npy` (baseline dense vectors for the same chunks)
- **Evaluation outputs**:
  - `data/.cache/golden_set.json`

Important nuance: many notebooks also implement **fallback paths** (e.g., if chunk JSON is missing, read PDFs from `data/.cache/` directly and do a coarse split). That makes each stage runnable, but **the intended learning path is sequential**.

---

## Stage 01 — Ingestion (`01_ingestion_sources.ipynb`)

### What this stage is really doing

Ingestion turns “things in the world” (files, URLs, blobs) into **stable, addressable items** that downstream stages can process consistently. In production, ingestion is where you also solve:

- connectors & auth (Drive/Confluence/S3/GitHub/etc.)
- schedules (batch vs streaming)
- deduplication and versioning
- identity (doc IDs that survive renames/moves)
- provenance (timestamps, source system, permissions)

### What the notebook implements

The notebook focuses on the **core invariants**:

- Store bytes locally (under `data/.cache/`)
- Record a small catalog: kind, size, mime guess, hash, ingestion timestamp

### Why this matters later

Everything downstream implicitly assumes:

- the bytes are retrievable again (for re-parsing / re-embedding)
- each item has a stable ID and metadata (for citations and refresh)

### Failure modes you’ll actually see

- **Stale answers**: ingestion doesn’t refresh, so your corpus drifts
- **Duplicate evidence**: multiple near-identical docs ingested without dedup → retrieval returns repeats
- **Broken provenance**: no stable ID → citations can’t map back reliably

### Key decisions (production)

- **Identity**: content hash vs source ID vs path-based IDs
- **Incremental refresh**: full rebuild vs per-doc upsert
- **Permissions**: do you filter at ingestion, at indexing, or at retrieval time?

---

## Stage 02 — Parsing (`02_parsing_documents.ipynb`)

### What parsing is

Parsing turns bytes into **readable text + structure** (pages, headings, tables, sections). This is *the* stage where many “RAG is bad” complaints originate: if extraction is wrong, retrieval can’t work.

### What the notebook implements

It maps formats to tool families and demonstrates common extractors:

- PDFs: `PyMuPDF`, `pypdf`, `pdfplumber` (different tradeoffs: speed vs layout vs tables)
- HTML/web: `trafilatura` vs `BeautifulSoup` (boilerplate removal vs custom DOM parsing)
- Office docs: `python-docx` (and similar patterns)
- OCR: `pytesseract` (with system Tesseract installed)

It also writes a demo parse artifact (`parsed_demo.json`) and sets up a repeatable way to choose a sample PDF from `data/.cache/`.

### Why parsing influences every later stage

- **Chunking** relies on boundaries and clean text (garbage-in → garbage chunks)
- **Embeddings** are sensitive to noise (nav bars, headers, duplicated footers)
- **Citations** need stable references (page numbers/sections)

### Practical heuristics

- For PDFs, compare **two extractors on the same document** before standardizing.
- For HTML, prioritize extractors that return the “main article” content, not the whole DOM.
- Preserve **at least**: `doc_id`, `source`, and something locational (`page`, `section`, or offsets).

### Common failure modes

- **Multi-column PDF order wrong** → retrieval returns text but it’s incoherent
- **Repeated headers/footers** dominate similarity → retrieval matches the wrong chunks
- **Scanned PDFs** have no text layer → you must OCR (and accept OCR noise)

---

## Stage 03 — Chunking (`03_chunking_strategies.ipynb`)

### The “why” of chunking (the key nuance)

Retrieval does not retrieve “documents.” It retrieves **chunks**. Chunking is your *unit of relevance*.

Your chunking choice sets the ceiling for:

- how precisely you can retrieve evidence
- how much context any retrieved unit carries
- how well citations map to something a user can read

### What the notebook implements

It walks a sequence of strategies (not a required checklist):

- fixed-size baseline
- recursive/content-aware splitting
- sentence-based splitting
- semantic and hierarchical chunking
- metadata enrichment

It loads from `data/.cache/parsed_pymupdf.json` or `parsed_texts.json` if present, otherwise falls back to extracting from PDFs in `data/.cache/`.

It writes:

- `data/.cache/chunked_texts.json`
- `data/.cache/enriched_chunks.json`

### The main tradeoff: precision vs context

- **Too small**: high precision but missing cross-sentence evidence; answers require stitching
- **Too big**: more context per chunk but lower ranking precision; top-k becomes noisy and burns token budget

### Tuning knobs that matter

- chunk size target (often token-based in production)
- overlap (enough to avoid boundary losses; not so much you duplicate everything)
- boundary rules (headings, paragraphs, sentences, code blocks)
- metadata fields (doc, section, page, timestamp, permissions)

### Failure modes (and how to recognize them)

- Evidence split across chunks → the model can’t “see” both pieces at once in top-k
- Top-k dominated by vague chunks → chunk size too large or not enough structure
- Retrieval hits correct doc but wrong section → metadata/structure missing or query needs rewrite

---

## Stage 04 — Embeddings (`04_embedding_models.ipynb`)

### What embeddings do (and what they don’t)

Embeddings make similarity search tractable: string → vector; nearest vectors → “semantically similar text.”

They do **not** guarantee:

- that the nearest chunk is actually *answer-bearing*
- that numeric/rare-token exact matches are preserved (hence hybrid retrieval later)

### What the notebook implements

- A baseline `SentenceTransformer` workflow (MiniLM-class)
- Notes on model families (BGE/E5/Nomic/ColBERT-like patterns) and throughput optimizations
- A shared loader that prefers `enriched_chunks.json`, then `chunked_texts.json`, then PDF fallback

Key artifact used across later stages:

- `data/.cache/embeddings_minilm.npy`

### Non-obvious nuance: “same geometry”

Query vectors and chunk vectors must be produced by the **same model and preprocessing** (including instruction prefixes for models that require them). If you change the embedding model, you usually must **re-embed the whole corpus**.

### Tuning knobs / decisions

- model choice (domain fit matters more than leaderboard rank)
- vector dimension and dtype (memory/latency)
- normalization (cosine similarity often implemented as dot product on L2-normalized vectors)
- batching and caching (dominates throughput)

### Failure modes

- queries “feel” close but retrieval misses → model mismatch or chunking mismatch
- embeddings too slow/costly → batch, quantize, or pick smaller encoder

---

## Stage 05 — Indexing (`05_indexing_systems.ipynb`)

### What indexing is deciding

Indexing determines how you will retrieve candidates at scale:

- exact vs approximate search
- persistence and upsert semantics
- operational features (shards, backups, filtering)

### What the notebook implements

- **FAISS Flat**: exact nearest neighbors (baseline for correctness and evaluation)
- **FAISS IVF / HNSW**: approximate nearest neighbors (tune recall/latency)
- **Vector DB clients** (optional installs): Chroma, Qdrant, LanceDB, pgvector
- **BM25** and “index lifecycle” concepts (for hybrid retrieval and maintenance)

In code you’ll repeatedly see the same baseline pattern:

- load chunks (from `enriched_chunks.json` or `chunked_texts.json`)
- load embeddings (commonly `embeddings_minilm.npy`)
- build an index structure

### The “index vs database” nuance

An “index” here is not just a data structure; it’s a **contract** about:

- how updates appear (immediate vs eventual)
- whether deletes truly disappear
- how filtering works (metadata filters can be first-class or bolted on)
- reproducibility (can you rebuild the exact same index from artifacts?)

### Key tuning knobs (FAISS examples)

- **Flat**: best quality, worst scaling
- **IVF**:
  - `nlist` (number of clusters)
  - `nprobe` (clusters to search at query time; higher → better recall, slower)
- **HNSW**:
  - graph connectivity (e.g. `M`)
  - search effort (e.g. `efSearch`)

### Failure modes

- latency grows linearly with corpus → still on exact search or no sharding
- recall collapses after ANN “optimization” → parameters too aggressive; re-tune using evals
- updates not visible → operational workflow issue (upsert/refresh), not a math bug

---

## Stage 06 — Query processing (`06_query_processing_strategies.ipynb`)

### What query processing is

Query processing changes the **question** before retrieval:

- rewrite (clean/clarify)
- expand (multi-query)
- generate a “hypothetical document” (HyDE)
- step-back (retrieve fundamentals first)
- classify and route (cheap path vs expensive path)

This stage is usually the cheapest way to lift **recall** without touching the corpus.

### What the notebook implements

- LLM-backed rewriting using **Ollama** when available
- Robust **fallback** to rule-based rewriting when Ollama is unavailable
- A set of strategies (rewrite, HyDE, multi-query, step-back, classification/routing)

### Nuance: query transforms can harm intent

The main risk is “helpful drift”:

- rewrite changes the user’s meaning
- expansions flood retrieval with off-topic variants

The guardrail is evaluation: measure improvements on representative queries, and keep transforms simple until proven helpful.

### Failure modes

- rewritten query drifts → intent preservation issue; add constraints or simplify
- recall improves but precision drops → over-expansion; cut breadth or add filters/reranking
- no improvement at all → bottleneck likely upstream (chunking, embeddings, indexing)

---

## Stage 07 — Retrieval (`07_retrieval_methods.ipynb`)

### What retrieval is responsible for

Retrieval returns a candidate set: **chunk IDs/text** that might contain evidence.

It is not the “final relevance.” It’s a high-recall pass designed to be fast.

### What the notebook implements (four patterns)

1. **Dense retrieval** (vector similarity)
2. **Hybrid retrieval (RRF)**: combine dense + sparse (BM25) ranked lists
3. **Adaptive retrieval**: shift weights based on query type
4. **Multi-hop retrieval**: retrieve → read → refine query → retrieve again

### Nuance: hybrid matters because embeddings blur rare tokens

If users ask about exact strings, model names, error codes, citations, part numbers, or metrics (for example “BLEU 28.4”), pure embeddings often underperform. BM25 helps because it’s literal token matching.

### Practical knobs

- `k` (how many candidates you keep for reranking/assembly)
- dense similarity choice (cosine/dot; normalization)
- BM25 tokenization choices
- RRF merge constant and list sizes
- multi-hop stopping conditions (avoid runaway topic drift)

### Failure modes

- right chunk never appears in top-k → recall problem (query processing/chunking/embeddings/indexing)
- top-k is mostly noise → need reranking and/or better filters; sometimes chunking is too coarse

---

## Stage 08 — Reranking (`08_reranking_methods.ipynb`)

### Why reranking exists

First-pass retrieval is built for speed. Reranking is where you spend more compute to improve **precision** of the final top-N evidence.

Typical flow:

1. retrieve top \(N\) cheaply (e.g. 50–500)
2. rerank with a stronger model
3. keep top \(K\) (e.g. 5–20) for context assembly

### What the notebook implements

- Cross-encoder reranking baseline (a strong practical default)
- Alternative patterns (hosted rerankers and ColBERT-style approaches)
- Guidance on **threshold calibration** (scores are relative; calibrate on your own query set)

### Nuance: reranking cannot fix recall

If the right passage isn’t in the candidate set, reranking can’t invent it. Always confirm recall before tuning rerankers.

### Key knobs

- candidate set size \(N\)
- kept set size \(K\)
- reranker model size and batching
- thresholding strategy (keep top-K vs keep above calibrated threshold)

### Failure modes

- latency spikes → reranking too many candidates or model too heavy; batch or reduce \(N\)
- inconsistent scores across versions → treat scores as relative; version models explicitly

---

## Stage 09 — Context assembly (`09_context_assembly_strategies.ipynb`)

### What context assembly is deciding

Even if retrieval is perfect, the model only answers from what you put in its prompt. Context assembly decides:

- which chunks to include
- how to order them
- how to format them (to support citations and reduce confusion)
- how to fit everything under a token budget

### What the notebook implements

- token budgeting (explicitly manage prompt size)
- position optimization (place best evidence where it’s likely to be used)
- chunk formatting patterns
- prompt templates (stable, testable prompt structure)

It recommends a canonical template like:

```text
[Source {rank}] doc_id={doc_id} section={heading}
{chunk_text}
```

### Non-obvious nuance: formatting affects model behavior

Two contexts with identical evidence can produce different answers if:

- provenance identifiers are unclear
- chunk boundaries aren’t visible
- instructions and evidence compete for attention

### Failure modes

- token limit errors → budgeting issue; drop/compress before blaming the model
- evidence present but ignored → ordering/formatting/instruction conflict
- key facts missing → retrieval/reranking issue upstream

---

## Stage 10 — Generation (`10_answer_generation.ipynb`)

### What generation is

Generation is the final synthesis step:

- choose runtime (local vs API)
- choose model and decoding settings
- define answer policy (what to do when evidence is missing)

### What the notebook implements

- Ollama connectivity checks and a wrapper that returns diagnostics when unavailable
- a “minimum runnable path” even without a running model server (so you can still learn prompt interfaces)
- multiple runtime patterns (local and provider-oriented)

### Nuance: fluent ≠ correct

Models optimize for plausible text. Without strict instructions and grounding checks, they will fill gaps with guesses.

### Key knobs

- system prompt policy (must cite; must abstain when unsupported)
- temperature/top_p (stability vs creativity)
- max tokens (cost/latency control)
- refusal/abstention behavior

---

## Stage 11 — Grounding & citations (`11_grounding_and_citations.ipynb`)

### What grounding adds that generation alone can’t

Grounding makes answers **auditable**:

- every claim should map to source evidence
- citations should be extractable and checkable

This stage also distinguishes “citation present” from “claim supported” (faithfulness).

### What the notebook implements

- a citation prompt pattern (“use ONLY sources; cite every claim; don’t claim unsupported facts”)
- citation extraction (`[n]` parsing)
- per-sentence citation coverage analysis

### Failure modes

- citations irrelevant → retrieval/reranking or citation mapping is wrong
- no citations → generation policy didn’t require them
- citations exist but claims unsupported → need faithfulness checks and stricter prompts

---

## Stage 12 — Evaluation (`12_evaluation_and_metrics.ipynb`)

### What evaluation is for (the real reason)

Without evaluation, you can’t tell whether a change improved retrieval, improved generation style only, or regressed a slice of traffic.

Evaluation turns RAG into an engineering system: change → measure → regress.

### What the notebook implements

- **Golden set** creation (manual and synthetic), written to `data/.cache/golden_set.json`
- **Retrieval metrics** (e.g., Recall@k, nDCG, MRR) when relevance judgments exist
- **Answer quality / RAG checks** (optional frameworks referenced)
- **Custom harness** patterns for CI-style regression gates

### Nuance: separate retrieval and generation before tuning

A stable minimal pack is:

- Recall@k (retrieval)
- nDCG@k (ranking quality)
- faithfulness (grounding)

### Failure modes

- metric up but users unhappy → coverage gap (golden set doesn’t match production)
- one number “looks good” but blind spots remain → wrong metric for the failure mode
- flaky evals → non-deterministic generation or tiny test sets

---

## Stage 13 — Feedback & monitoring (`13_feedback_and_monitoring.ipynb`)

### What monitoring is for

Evaluation is “offline truth.” Monitoring is “online reality.”

This stage ties query logs, latency, retrieval/rerank stats, and user feedback into alerting and response playbooks.

### What the notebook implements

- a metric logger example (local)
- suggested alert thresholds (quality drops, faithfulness drops, latency spikes)
- response playbook: confirm → localize → roll back → re-run eval

### Nuance: if you can’t act on a metric, it’s not a good metric (yet)

The quickest win is to ensure every alarm maps to an owner action (retrieval regression vs infra regression vs prompt regression).

---

## Stage 14 — Architectures (`14_rag_architectures_patterns.ipynb`)

### What architecture is deciding

Architecture is choosing the *shape* of the end-to-end system:

- Simple RAG (baseline)
- Corrective RAG (repair loops when low confidence)
- Agentic RAG (planning/tool orchestration)
- Graph RAG (relationship-centric retrieval)

The notebook’s key warning is practical: don’t adopt complexity before you can measure and operate the baseline.

### Nuance: “corrective” vs “agentic” is mostly about control and budgets

- corrective loops: targeted extra work only on low-confidence paths
- agentic: general planning (more variability; harder to make deterministic)

You typically graduate when you have clear evidence (from eval + telemetry) that baseline failures are systematic and worth the complexity cost.

---

## Debugging playbook (fast localization by symptom)

### Symptom: “It never finds the right doc”

- Start with parsing quality and chunking boundaries (02–03)
- Then check embedding model compatibility and re-embedding correctness (04)
- Then check retrieval strategy and hybrid BM25 (07), and query rewriting (06)

### Symptom: “It finds the right doc but not the right passage”

- Chunking: too large, missing headings/structure, or wrong boundaries (03)
- Query processing: rewrite/step-back to add missing terms (06)
- Retrieval: adaptive or multi-hop (07)

### Symptom: “Top results are noisy”

- Reranking: add/strengthen cross-encoder; reduce candidate set carefully (08)
- Chunk metadata: enrich and filter; remove boilerplate at parsing time (02–03)

### Symptom: “Evidence is present but the answer is wrong / hallucinates”

- Context assembly: formatting + ordering + budget stability (09)
- Generation policy: require citations + abstention when unsupported (10–11)
- Faithfulness checks: add validation gates (11–12)

### Symptom: “It worked yesterday; today it’s worse”

- Ingestion refresh: corpus changed but index didn’t (01, 05)
- Model drift: embedding or reranker versions changed (04, 08)
- Monitoring: confirm with regression sweep and roll back risky changes (12–13)

---

## How to read end-to-end (recommended path)

- **First pass (understand the system)**: 01 → 02 → 03 → 04 → 05 → 07 → 08 → 09 → 10 → 11 → 12 → 13 → 14
- **Second pass (debugger mindset)**: re-read 03, 07, 09, 11, 12; these stages usually dominate real-world quality.

