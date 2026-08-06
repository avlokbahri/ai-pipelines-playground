from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from app.service import answer_question
from config import get_settings
from graph.graph import compile_chat_response
from ingestion.pipeline import ingest_documents
from observability import configure_observability
from schemas import ChatRequest, ChatResponse, IngestResponse


settings = get_settings()
configure_observability(settings)
app = FastAPI(title="RAG LangGraph API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "app": settings.app_name}


@app.post("/ingest", response_model=IngestResponse)
def ingest() -> IngestResponse:
    files_indexed, chunks_indexed = ingest_documents(settings)
    return IngestResponse(
        files_indexed=files_indexed,
        chunks_indexed=chunks_indexed,
    )


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    try:
        return compile_chat_response(settings, request.question, request.top_k)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/chat/stream")
def chat_stream(request: ChatRequest) -> StreamingResponse:
    try:
        response = compile_chat_response(settings, request.question, request.top_k)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    def generate():
        yield response.answer

    return StreamingResponse(generate(), media_type="text/plain")
