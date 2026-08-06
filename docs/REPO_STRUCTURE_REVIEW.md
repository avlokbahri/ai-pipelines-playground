# Repo structure review and multi-project plan

This review is based on the current repository layout in April 2026.

## Current state (what is strong)

- The `rag_baseline/` track is exceptionally well structured as a lifecycle curriculum with 14 clearly separated stages.
- Stage-level `README.md` files make the notebook flow navigable.
- The progression already reflects production concerns (evaluation, monitoring, and architecture variants), not just model demos.

## Current gap (what limits portfolio impact)

The repository currently signals a **single notebook-first RAG track**. That is good for depth, but it does not yet present a reusable AI systems platform for multiple projects (for example ADK/agents/evaluation frameworks under one operating model).

## Recommended target: platform-style mono-repo

Keep this repository and evolve it into a "multi-project AI systems workspace" with three layers:

1. `projects/` for showcase implementations
2. `shared/` for reusable components
3. `docs/` for architecture, trade-offs, and system thinking

### Proposed target tree

```text
ai-pipelines-playground/
  README.md
  pyproject.toml
  requirements.txt
  .env.example

  projects/
    rag_baseline/                 # migrate existing track here
    agentic_workflows/            # LangGraph/ADK workflow patterns
    llm_evaluation/               # judges, groundedness, regression harness
    adk_playground/               # ADK-specific tool + state demos

  shared/
    llm/                          # provider wrappers, retries, rate-limits
    retrieval/                    # chunking/retrieval/rerank utilities
    eval/                         # metrics, judges, score schemas
    observability/                # tracing, tokens/cost, structured logs
    data/                         # loaders, manifests, caching helpers
    utils/                        # config, io, typing helpers

  docs/
    architecture/                 # diagrams + reference architectures
    decisions/                    # ADRs and trade-offs
    evaluation/                   # eval methodology and scorecards
    roadmap/                      # next milestones

  scripts/
    bootstrap.sh
    run_project.sh
    test.sh
```

## How to reuse the same repo for new AI work

Use one routing rule for all new work:

- Reusable capability across projects -> `shared/`
- Portfolio-worthy end-to-end use case -> `projects/<name>/`
- Early exploration -> `projects/<name>/notebooks/`

Promotion rule:

- If notebook logic is reused twice, promote it to `shared/` Python modules.
- Keep notebooks as experiments and reporting layers, not as the only source of core logic.

## Migration plan from current layout

### Phase 1 (safe, no code breakage)

- Create `projects/` and move `rag_baseline/` to `projects/rag_baseline/`.
- Keep lightweight compatibility notes in root README so old links are easy to fix.

### Phase 2 (establish reusable foundation)

- Extract cross-stage helpers from notebooks into `shared/retrieval/` and `shared/eval/`.
- Add a minimal package layout so projects can import shared code cleanly.

### Phase 3 (add two strategic tracks)

- `projects/llm_evaluation/`: golden sets, retrieval metrics, LLM-as-judge, groundedness checks, regression runs.
- `projects/agentic_workflows/`: retrieve -> generate -> validate -> retry workflows with failure handling and fallback policies.

### Phase 4 (senior-level signaling)

- Add `docs/architecture/system-overview.md` with one high-level architecture diagram.
- Add `docs/decisions/` ADRs (chunk size policy, rerank thresholding, eval gates, model routing).
- Add "failure cases" documentation with representative misses and mitigation strategy.

## Suggested project templates

Each folder under `projects/` should follow:

```text
projects/<project_name>/
  README.md
  src/
  config/
  tests/
  notebooks/
```

Each project `README.md` should include:

1. Problem and scope
2. Architecture and data flow
3. Run instructions
4. Evaluation approach
5. Known failure cases
6. Production scaling notes (latency, cost, reliability)

## Positioning guidance for your profile

Lead with this story in the top-level README and professional profiles:

> Building production-grade AI systems: RAG pipelines, agentic workflows, and evaluation/reliability harnesses.

That framing keeps your MLE depth visible but makes systems design, reliability, and agentic orchestration your primary signal.
