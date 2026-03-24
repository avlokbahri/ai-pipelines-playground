# Stage 14 — End-to-End Pipelines

Assemble the full RAG pipeline and explore advanced architectural patterns. Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What pipeline do you need?] --> B{Basic RAG?}
    A --> C{Handle retrieval failures?}
    A --> D{Complex multi-step reasoning?}
    A --> E{Entity-rich documents?}

    B -->|Yes| B1[01 Simple Pipeline — retrieve, rerank, generate]
    C -->|Yes| C1[02 Corrective RAG — grade docs, reroute on failure]
    D -->|Yes| D1[03 Agentic RAG — agent-driven multi-step retrieval]
    E -->|Yes| E1[04 Graph RAG — knowledge graph augmented retrieval]
```

## Pipeline summary

| Notebook | Pattern | When to reach for it |
|----------|---------|---------------------|
| `01_simple_pipeline` | Retrieve → Rerank → Generate | Starting point. Covers 80% of use cases. |
| `02_corrective_rag` | CRAG: grade → reroute → regenerate | When retrieval quality is inconsistent |
| `03_agentic_rag` | Agent plans, retrieves, reasons iteratively | Complex multi-hop questions needing planning |
| `04_graph_rag` | Vector + knowledge graph traversal | Entity-rich documents with relationship queries |

## Practical defaults

- **Start with the simple pipeline** — it's production-viable and handles most queries
- Add **corrective RAG** when you observe retrieval failures in production logs
- Use **agentic RAG** only for complex question types that demonstrably need it
- **Graph RAG** is specialized — only when entity relationships are central to your use case
