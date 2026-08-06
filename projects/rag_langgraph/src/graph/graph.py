from __future__ import annotations

from typing import Any, TypedDict

from langchain_core.documents import Document
from langgraph.graph import END, START, StateGraph

from config import Settings
from graph.providers import get_chat_model
from graph.store import load_vector_store
from schemas import ChatResponse, SourceChunk
from services.context.base import assemble_context
from services.evaluation.base import evaluate_answer, evaluate_grounding, evaluate_retrieval
from services.grounding.base import check_grounding, validate_citations
from services.query_processing.base import classify_query, generate_query_variants, rewrite_query
from services.reranking.base import get_reranker


class GraphState(TypedDict, total=False):
    question: str
    top_k: int
    rewritten_query: str
    query_type: str
    query_variants: list[str]
    candidate_docs: list[Document]
    context_docs: list[Document]
    reranked_docs: list[Document]
    context: str
    answer: str
    retrieval_score: float
    answer_score: float
    grounding_score: float
    grounding: str
    needs_fallback: bool
    fallback_used: bool


def query_node(state: GraphState, settings: Settings) -> GraphState:
    question = state["question"]
    rewritten = rewrite_query(question, settings)
    query_type = classify_query(rewritten, settings)
    variants = generate_query_variants(rewritten, settings)
    return {
        "rewritten_query": rewritten,
        "query_type": query_type,
        "query_variants": variants,
        "top_k": state.get("top_k", settings.top_k),
    }


def retrieve_node(state: GraphState, settings: Settings) -> GraphState:
    vector_store = load_vector_store(settings)
    query = state.get("rewritten_query") or state["question"]
    top_k = state.get("top_k", settings.top_k)
    docs: list[Document] = []
    for variant in state.get("query_variants") or [query]:
        docs.extend(vector_store.similarity_search(variant, k=top_k))
    retrieval_eval = evaluate_retrieval(query, docs)
    return {
        "candidate_docs": docs,
        "context_docs": docs,
        "retrieval_score": retrieval_eval.score,
        "needs_fallback": retrieval_eval.score < 0.5,
    }


def fallback_retrieve_node(state: GraphState, settings: Settings) -> GraphState:
    vector_store = load_vector_store(settings)
    query = state.get("rewritten_query") or state["question"]
    fallback_query = f"{query} details context background examples"
    fallback_top_k = max(state.get("top_k", settings.top_k) * 2, settings.top_k)
    docs = vector_store.similarity_search(fallback_query, k=fallback_top_k)
    retrieval_eval = evaluate_retrieval(query, docs)
    return {
        "candidate_docs": docs,
        "context_docs": docs,
        "retrieval_score": retrieval_eval.score,
        "needs_fallback": False,
        "fallback_used": True,
    }


def rerank_node(state: GraphState, settings: Settings) -> GraphState:
    reranker = get_reranker(settings)
    query = state.get("rewritten_query") or state["question"]
    reranked = reranker.rerank(query, state.get("candidate_docs", []))
    docs = [item.document for item in reranked]
    return {
        "reranked_docs": docs,
        "context_docs": docs,
    }


def assemble_context_node(state: GraphState, settings: Settings) -> GraphState:
    docs = state.get("context_docs", [])
    context = assemble_context(docs, max_docs=min(len(docs), settings.top_k), token_budget=1800)
    return {"context": context}


def answer_node(state: GraphState, settings: Settings) -> GraphState:
    chat_model = get_chat_model(settings)
    context = state.get("context") or assemble_context(
        state.get("context_docs", []),
        max_docs=min(len(state.get("context_docs", [])), settings.top_k),
        token_budget=1800,
    )
    prompt = (
        "You are a grounded enterprise RAG assistant.\n\n"
        f"Question:\n{state['question']}\n\n"
        f"Context:\n{context}\n\n"
        "Answer concisely using only the context. "
        "Include inline source markers like [1] when relevant."
    )
    response = chat_model.invoke(prompt)
    return {"answer": response.content}


def ground_node(state: GraphState, settings: Settings) -> GraphState:
    answer = state.get("answer", "")
    docs = state.get("context_docs", [])
    grounding = check_grounding(answer, docs)
    citations = validate_citations(answer, docs)
    return {
        "grounding": "grounded" if grounding.grounded and citations.grounded else "ungrounded",
        "grounding_score": 1.0 if grounding.grounded and citations.grounded else 0.0,
        "needs_fallback": False if grounding.grounded and citations.grounded else state.get("needs_fallback", False),
    }


def evaluate_node(state: GraphState, settings: Settings) -> GraphState:
    answer = state.get("answer", "")
    docs = state.get("context_docs", [])
    answer_eval = evaluate_answer(answer, docs)
    grounding_eval = evaluate_grounding(answer, docs)
    return {
        "answer_score": answer_eval.score,
        "grounding_score": max(state.get("grounding_score", 0.0), grounding_eval.score),
    }


def compile_graph(settings: Settings):
    graph = StateGraph(GraphState)
    graph.add_node("query", lambda state: query_node(state, settings))
    graph.add_node("retrieve", lambda state: retrieve_node(state, settings))
    graph.add_node("fallback_retrieve", lambda state: fallback_retrieve_node(state, settings))
    graph.add_node("rerank", lambda state: rerank_node(state, settings))
    graph.add_node("assemble_context", lambda state: assemble_context_node(state, settings))
    graph.add_node("answer", lambda state: answer_node(state, settings))
    graph.add_node("ground", lambda state: ground_node(state, settings))
    graph.add_node("evaluate", lambda state: evaluate_node(state, settings))

    graph.add_edge(START, "query")
    graph.add_edge("query", "retrieve")
    graph.add_conditional_edges(
        "retrieve",
        lambda state: "fallback_retrieve" if state.get("needs_fallback") else "rerank",
        {
            "fallback_retrieve": "fallback_retrieve",
            "rerank": "rerank",
        },
    )
    graph.add_edge("fallback_retrieve", "rerank")
    graph.add_edge("rerank", "assemble_context")
    graph.add_edge("assemble_context", "answer")
    graph.add_edge("answer", "ground")
    graph.add_edge("ground", "evaluate")
    graph.add_edge("evaluate", END)
    return graph.compile()


def compile_chat_response(settings: Settings, question: str, top_k: int | None = None) -> ChatResponse:
    graph = compile_graph(settings)
    result: dict[str, Any] = graph.invoke(
        {
            "question": question,
            "top_k": top_k or settings.top_k,
        }
    )
    sources = [
        SourceChunk(
            source=doc.metadata.get("source", "unknown"),
            chunk_id=doc.metadata.get("chunk_id", "unknown"),
            content=doc.page_content,
            metadata=doc.metadata,
        )
        for doc in result.get("context_docs", [])
    ]
    return ChatResponse(answer=result.get("answer", ""), sources=sources)
