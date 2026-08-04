# System overview

This repository is meant to tell one coherent story:

1. `rag_baseline/` shows the full retrieval lifecycle.
2. `llm_evaluation/` isolates measurement and judgment patterns.
3. `adk_baseline/` explores agent orchestration, tools, runtime, and deployment.
4. `shared/` becomes the promotion path for repeated code.

## Current architecture

Today the codebase is still notebook-first. The strongest structure lives inside the track READMEs and notebook sequencing.

## Target architecture

```text
repo
├── rag_baseline/         # curriculum and demos
├── llm_evaluation/       # evaluation-first notebooks
├── adk_baseline/         # ADK and agent orchestration notebooks
├── shared/               # reusable Python code promoted from notebooks
├── docs/                 # architecture, decisions, roadmap
└── scripts/              # repeatable local commands
```

## Design intent

- Keep notebooks excellent for learning and exploration.
- Pull repeated logic into importable modules with small, testable surfaces.
- Document trade-offs explicitly so the repo signals systems thinking, not just model experimentation.

## Immediate next moves

- Extract low-risk helpers first: paths, cache handling, report formatting.
- Add scripts that standardize local setup and notebook execution.
- Capture a few architecture decisions before larger refactors begin.
