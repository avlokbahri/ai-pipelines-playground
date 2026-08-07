# RAG LangGraph

Open-source, end-to-end RAG application scaffold inspired by the architecture in [`docs/rag_architecture/README.md`](../../docs/rag_architecture/README.md), but adapted for local development and provider flexibility.

## What this project includes

- Batch ingestion for files placed under `data/rag_langgraph/raw/`
- Parsing and chunking for common document formats
- Local vector indexing with FAISS
- LangGraph retrieval and answer generation workflow
- FastAPI backend for chat and ingestion control
- Streamlit frontend for conversational use
- Phoenix-based LLM tracing in a separate container

## Design goals

- Stay adaptable to different LLM providers
- Preserve the main RAG lifecycle concerns from `docs/rag_architecture/`
- Keep local development lightweight and reviewable
- Prefer open-source or self-hostable components where practical

## Layout

```text
projects/rag_langgraph/
  README.md
  requirements.base.txt
  requirements.observability.txt
  src/
    api/
    app/
    ingestion/
    nodes/
    prompts/
    rag/
    schemas/
    services/
```

## Data layout

- Source files: `data/rag_langgraph/raw/`
- Built index: `data/.cache/rag_langgraph/index/`

Add PDFs or other supported files into `data/rag_langgraph/raw/`, then run the ingestion job.

## Supported file types

- `.pdf`
- `.txt`
- `.md`
- `.html`
- `.json`
- `.docx`

## Quick start

1. Create an environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r projects/rag_langgraph/requirements.base.txt
pip install -r projects/rag_langgraph/requirements.observability.txt
```

2. Configure `.env` values for your chosen model provider.

3. Put source files in `data/rag_langgraph/raw/`.

4. Build the index:

```bash
PYTHONPATH=projects/rag_langgraph/src python -m ingestion.cli
```

5. Start the API:

```bash
PYTHONPATH=projects/rag_langgraph/src uvicorn api.main:app --reload
```

6. Start the Streamlit app:

```bash
PYTHONPATH=projects/rag_langgraph/src streamlit run projects/rag_langgraph/src/app/streamlit_app.py
```

## Docker setup

The repo now includes a three-service local stack:

- `backend`: FastAPI RAG API
- `frontend`: Streamlit chat UI
- `phoenix`: Arize Phoenix tracing UI and collector

Start everything with:

```bash
docker compose up --build
```

Then open:

- API: `http://localhost:8000/docs`
- Streamlit: `http://localhost:8501`
- Phoenix: `http://localhost:6006`

The frontend calls the backend over the Docker network, and the backend exports LangChain traces to Phoenix.

## Provider switching

Embeddings and chat models are configured independently with environment variables:

- `RAG_EMBEDDING_PROVIDER`
- `RAG_EMBEDDING_MODEL`
- `RAG_LLM_PROVIDER`
- `RAG_LLM_MODEL`

The current code supports the following provider labels:

- `openai`
- `anthropic`
- `google`
- `ollama`

Base dependencies install the OpenAI path. For the other providers, add the matching LangChain integration package:

- `langchain-anthropic`
- `langchain-google-genai`
- `langchain-ollama`

If the provider package is missing, the app raises a clear import error at runtime.

## Observability

Tracing is configured through:

- `RAG_OTEL_ENABLED`
- `RAG_OTEL_COLLECTOR_ENDPOINT`
- `RAG_PHOENIX_PROJECT_NAME`

The backend auto-instruments LangChain when the tracing packages are installed and OTEL is enabled.
