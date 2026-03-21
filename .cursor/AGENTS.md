# Implementation playbook

**Index of all agent files:** [`CONTRIBUTING.md`](CONTRIBUTING.md).

Pairs with [`execution_plan.md`](execution_plan.md).

## Problem statement (what this repo is for)

- **Goal:** A **notebook-first** portfolio that walks the **full AI build lifecycle** in clear stages—document parsing, embeddings, evaluations, retrieval/RAG, agents, etc.—so developers can see **what matters at each step** without a monolithic “pipeline framework.”
- **Constraint:** Each stage has **many** possible techniques; we do **not** implement everything. **Research docs** map the landscape; **notebooks** implement only **approved** buckets (representative demos, not an exhaustive benchmark lab).
- **Stack:** **Open source and free** for implemented code—OSS dependencies, no required paid APIs or proprietary-only tools unless the maintainer explicitly opts in for a milestone.
- **Data:** Avoid bloating git with PDFs and blobs—**pinned fetch** into **`data/.cache/`** + manifest when demos need files.
- **Process:** **Research → maintainer approval → implementation** per stage so scope is agreed before code lands; **plan-first** is valid (docs without scripts) until approval or an explicit infra ask.
- **Inspiration:** Collections like [Documents-Parsing-Lab](https://github.com/AdemBoukhris457/Documents-Parsing-Lab)-style notebooks, organized by **lifecycle chapter** rather than one flat list of tools.

If this drifts from what the maintainer wants, **update this section** and [`docs/stage-register.md`](../docs/stage-register.md) together.

**Review standards (agent-local):** [`docs/code-review.md`](docs/code-review.md) — always under **`.cursor/docs/`**; do not rely on a duplicate in repo `docs/`.

**Committed source of truth (published with the repo):**

- [`docs/stage-register.md`](../docs/stage-register.md) — lifecycle stages, order, research targets, approval/implementation columns  
- [`docs/autonomous-implementation-plan.md`](../docs/autonomous-implementation-plan.md) — plan vs implementation, per-stage gates  

If this playbook conflicts with **committed** `docs/`, **follow the repo** and update `.cursor/` in a small local edit.

---

## Execution model (non-negotiable)

| Phase | What | Owner |
|-------|------|--------|
| **Research** | Sign-off package (below) + `docs/research/*-landscape.md` | **Agent** (draft) |
| **Approval** | Maintainer signs off on blocks + technique choices + what to build | **Maintainer** |
| **Implementation** | Notebooks, `src/`, `scripts/`, tests — only what was approved | Contributor / agent |

**Plan-first:** Defining stages and research docs does **not** require pre-built scripts. **Stop after the sign-off package** until **maintainer sign-off**, unless the maintainer explicitly greenlights **infra** (CI, fetch script, layout) in the same window.

**Maintainer sign-off** freezes the **block + technique matrix** for v1 when recorded (checklist in [`docs/research/rag-blocks-and-techniques.md`](../docs/research/rag-blocks-and-techniques.md) for RAG-wide scope, or the stage `*-landscape.md` / proposal for a single stage).

### Maintainer sign-off package (agent drafts; you approve)

The maintainer does **not** need to pre-fill “planning blocks.” The **agent** should produce them for each stage, **before** implementation:

1. **Planning blocks (explicit)** — short answers the agent fills in:
   - **Goal** — what this stage proves in *this* repo.
   - **Scope / non-goals** — in vs out for this milestone.
   - **Inputs** — data source (e.g. pinned fetch, cache path).
   - **Constraints** — CPU-only, no API keys, offline, etc.
   - **Risks / unknowns** — e.g. heavy GPU deps, flaky downloads.
   - **Verification** — commands or checks that define “done.”
2. **Technique options (landscape)** — **widely used** approaches (industry + OSS), not every paper. Present as a **small table**: technique | typical use | tradeoffs (latency, cost, quality, ops) | link or pointer to docs.
3. **Recommendation** — **minimal** set for v1 (which buckets / which tool paths to demo first) and what to **defer**.
4. **Sign-off** — you approve (comment, PR, or update to [`docs/stage-register.md`](../docs/stage-register.md)). **No implementation** of that stage’s notebooks/code until then.

The research markdown file is where the **landscape** lives; the **blocks + recommendation** can start in chat or a short `docs/research/<stage>-proposal.md` if you want it committed—either way, **approval** is the gate.

---

## Fixed decisions

| Decision | Value |
|----------|--------|
| PyPI / project name | `ai-pipelines-playground` (`pyproject.toml`) |
| Layout | **Lifecycle chapters** under `notebooks/<Stage>/` (e.g. `notebooks/Document_Parsing/`) **or** repo-root chapter folders — **one convention**; optional shared **`src/`** for library code. No mandatory `modules/` or `pipelines/` parent. |
| Inputs | **Pinned fetch** → **`data/.cache/`** (gitignored) + manifest; avoid large committed binaries. |
| Python | **3.11+** |
| Lint / test | **Ruff** + **pytest** |
| Branches | `feat/<slug>` → PR → `main` |
| License | **MIT** |
| Implemented stack | **Open source and free** (local/OSS inference; paid APIs only if maintainer opts in) |

---

## Dispatch: continue vs escalate

**Continue** when work matches the **stage register**, approval for that stage (if implementing), and this playbook.

**Escalate** for secrets, force-push to `main`, GitHub policy, or product ambiguity not in `docs/stage-register.md`.

**Never** commit API keys, tokens, or personal paths.

---

## One milestone per branch / PR

1. `git fetch origin && git checkout main && git pull`  
2. `git checkout -b feat/<slug>`  
3. Scope = **one stage** or **one infra slice** (no unrelated stages).  
4. `ruff check .` / `ruff format --check .` / `pytest -q` until green.  
5. Commit; open PR to `main`.  

---

## Verification

```bash
ruff check .
ruff format --check .
pytest -q
```

Optional GPU/network checks: mark or skip; document in the stage README.

---

## Separation rule

- **`docs/stage-register.md`** lists stages (document parsing, embeddings, evaluations, …).  
- **Document parsing** owns parse/chunk/normalize for documents.  
- **Embeddings** owns encoders; consumes parser **outputs**, does not reimplement parsing.  
- **Evaluations** owns metrics; consumes upstream outputs.  
- **Single input policy:** pinned URLs + cache; do not duplicate raw inputs across stages.

---

## Parallel work (waves)

| Wave | Touches only | Runs after |
|------|----------------|------------|
| **W1** | `docs/` (stage register, research, autonomous plan), `pyproject.toml`, `.github/`, root `README.md`, `CHANGELOG.md` header | — |
| **W2** | `notebooks/<Stage>/`, `src/`, `tests/`, `scripts/`, `CHANGELOG.md` entry | W1 merged or W1 paths frozen |

**Rule:** One integrator per `feat/*` branch unless merged between pushes.

---

## Milestone checklists (align with stage register)

Work is **stage-driven**, not only version tags. Example:

### Stage: Document parsing (first implementation slice)

- [ ] [`docs/research/document-parsing-landscape.md`](../docs/research/document-parsing-landscape.md) reflects approved buckets  
- [ ] Maintainer approval recorded (stage register or issue/PR)  
- [ ] `notebooks/Document_Parsing/` + README; baseline notebook(s) per approval  
- [ ] `src/document_parser/` (or approved layout); tests  
- [ ] Optional extras in `pyproject.toml` documented in README  
- [ ] `CHANGELOG.md`  

### Stage: Embeddings (when stage 1 is satisfied or explicitly parallelized)

- [ ] `docs/research/embeddings-landscape.md` (or TBD) + approval  
- [ ] `notebooks/Embeddings/` …  

*(Add rows to [`docs/stage-register.md`](../docs/stage-register.md) as stages firm up.)*

---

## PR template

```markdown
## Summary
<Stage name — e.g. Document parsing baseline>

## Checklist
- [ ] Matches `docs/stage-register.md` + approval for this stage
- [ ] `ruff` / `pytest` green
- [ ] `CHANGELOG` if user-visible
- [ ] No secrets; authorship per [`.cursor/docs/code-review.md`](docs/code-review.md)
```

---

*Keep aligned with [`execution_plan.md`](execution_plan.md).*
