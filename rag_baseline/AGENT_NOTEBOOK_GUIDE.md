# Agent notebook guide

Use this file as a lightweight authoring standard for future notebook edits.

## Expectations

- Keep prose-first structure: explain the idea before code appears.
- Prefer one canonical notebook per stage.
- Write artifacts to `data/.cache/` when downstream stages depend on them.
- Call out optional dependencies and runtime assumptions near the top.
- Keep examples small enough to run locally on a laptop when possible.

## Promotion rule

When helper code grows beyond a few cells or is reused across stages, move it into `shared/` and leave the notebook focused on explanation and orchestration.
