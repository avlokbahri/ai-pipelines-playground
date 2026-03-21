# ai-pipelines-playground

Notebook-first exploration of the **AI build lifecycle** (document handling, embeddings, retrieval/RAG, evaluation, and related stages) with clear boundaries: **research and maintainer sign-off** before heavy implementation.

**Implementation default:** **Open source and free**—notebooks and library code use OSS you can run locally without paid APIs, unless a maintainer explicitly approves a different slice.

## Where to start

- **RAG blocks + techniques (taxonomy, OSS options, notebook policy):** [`docs/research/rag-blocks-and-techniques.md`](docs/research/rag-blocks-and-techniques.md)
- **Stage register (status per chapter):** [`docs/stage-register.md`](docs/stage-register.md)

**Maintainer sign-off** on the research checklist freezes what gets built for v1; see the sign-off section in the research doc.

## Data

Pinned fetch + local cache under `data/.cache/` (gitignored) when demos need files—avoid large binaries in git.

## License

MIT
