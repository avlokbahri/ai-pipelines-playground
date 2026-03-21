# Execution plan

> **Agent playbooks** live only under **`.cursor/`** — see [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full file list.

The **published** product checklist (when committed) is [`docs/stage-register.md`](../docs/stage-register.md) and [`docs/autonomous-implementation-plan.md`](../docs/autonomous-implementation-plan.md).

## Problem statement

**Solve:** Give a **structured, stage-by-stage** place to learn and demonstrate AI product work (parsing → embeddings → eval → retrieval/RAG → agents …) using **notebooks**, without committing to a heavy shared pipeline package or **every** technique in the literature.

**Non-goals:** Exhaustive coverage of all tools; large binary fixtures in git; implementing new stages before **research + approval**.

**Implementation default:** **Open source and free**—merged notebooks and code use OSS and avoid required paid APIs unless the maintainer opts in (see [`docs/research/rag-blocks-and-techniques.md`](../docs/research/rag-blocks-and-techniques.md)).

**How:** [`AGENTS.md`](AGENTS.md) opens with the same problem framing; [`docs/stage-register.md`](../docs/stage-register.md) lists stages and status.

## What we’re building

A **notebook-first** repo covering that lifecycle in **ordered stages**. **Research** `*-landscape.md` files stay **broad**; **notebooks** stay **narrow** (approved buckets only).

## How work flows (per stage)

```mermaid
flowchart LR
  R[Research landscape]
  A[Maintainer approval]
  I[Implementation]
  R --> A --> I
```

1. **Research** — Agent fills **planning blocks + technique options + recommendation** (see **Maintainer sign-off package** in [`AGENTS.md`](AGENTS.md)); update `docs/research/*-landscape.md` (or [`docs/research/rag-blocks-and-techniques.md`](../docs/research/rag-blocks-and-techniques.md) for RAG-wide taxonomy) with the landscape.  
2. **Approval** — Maintainer signs off on what to build; update `docs/stage-register.md`.  
3. **Implementation** — Code, notebooks, tests for that stage only.

**Infra** (fetch script, `data/.cache/`, CI, `notebook_bootstrap.py`) may land when the maintainer asks; it is **not** required to “finish planning.”

## Git / GitHub

- **`main`**: changes via **PR**; protect branch + CI green.  
- **Branches**: `feat/<slug>` per stage or infra milestone; `fix/<slug>` for fixes.  
- **Tags**: optional; use `CHANGELOG.md` for releases when you cut them.

```bash
git checkout main && git pull
git checkout -b feat/document-parsing-baseline
# … work …
git push -u origin feat/document-parsing-baseline
# open PR → main
```

## Repo layout (target — follow committed tree when it diverges)

```
ai-pipelines-playground/
├── README.md
├── LICENSE
├── pyproject.toml
├── CHANGELOG.md
├── docs/
│   ├── stage-register.md           # all stages + status
│   ├── autonomous-implementation-plan.md
│   └── research/                     # *-landscape.md per stage
├── notebooks/                       # notebooks/<Stage>/*.ipynb
├── src/                             # optional shared library code
├── scripts/                         # e.g. fetch_demo_docs.py
├── data/.cache/                     # gitignored downloads
├── tests/
└── .github/workflows/
```

## Principles

- **Curation:** Broad coverage in **research**; **narrow** runnable notebooks (one per conceptual bucket where possible).  
- **Reproducibility:** Pinned URLs + manifest; no ad-hoc scraping of arbitrary sites.  
- **Boundaries:** Stages in `docs/stage-register.md` — parsing ≠ embedding ≠ eval.  
- **Plan vs code:** Agree the plan in `docs/` first; implementation follows approval.

## Protect `main`

- Require PR; require status checks (CI).  
- Optional: linear history, no force-push.

---

*Tags / version bumps are optional; stage register + CHANGELOG can drive communication instead.*

---

**See also:** [`CONTRIBUTING.md`](CONTRIBUTING.md) (index of all `.cursor/` agent files), [`AGENTS.md`](AGENTS.md), [`docs/code-review.md`](docs/code-review.md).
