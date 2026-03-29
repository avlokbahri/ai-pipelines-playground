# Stage 13 — Feedback & Monitoring

## What this stage means in RAG

After launch, **data and usage change**. Monitoring tracks quality over time; drift detection catches embedding or query distribution shifts; user feedback and regression sweeps surface failures before they dominate traffic.

## Technique landscape

- **Time-windowed quality metrics** — same KPIs as evaluation, sliced by day/week.
- **Drift** — embeddings and query statistics moving away from training baselines.
- **Explicit feedback** — thumbs, corrections, or escalation signals.
- **Scheduled regression** — golden-set runs on deploy or cron.

Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What do you need to monitor?] --> B{Retrieval quality over time?}
    A --> C{Distribution changes?}
    A --> D{User satisfaction?}
    A --> E{Automated regression catching?}

    B -->|Yes| B1[01 Quality Monitoring — track metrics per time window]
    C -->|Yes| C1[02 Drift Detection — embedding and query distribution shifts]
    D -->|Yes| D1[03 User Feedback — collect and analyze user signals]
    E -->|Yes| E1[04 Regression Sweeps — automated quality checks on schedule]
```

## Technique summary

| Notebook | Technique | When to reach for it |
|----------|-----------|---------------------|
| `01_quality_monitoring` | Metric tracking over time | Always — the foundation of production observability |
| `02_drift_detection` | Distribution shift detection | When your corpus or query patterns change regularly |
| `03_user_feedback` | Thumbs up/down, explicit signals | Any user-facing system — the most direct quality signal |
| `04_regression_sweeps` | Automated golden-set evaluation | CI/CD — catch regressions before they reach users |

## Practical defaults

- **Always** track retrieval metrics per time window (daily/weekly)
- Collect **user feedback** (even just thumbs up/down) from day one
- Run **regression sweeps** on every pipeline deployment
- Add **drift detection** when your corpus updates regularly
