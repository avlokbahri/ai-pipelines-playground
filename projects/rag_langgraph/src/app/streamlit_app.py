from __future__ import annotations

import httpx
import streamlit as st

from config import get_settings


settings = get_settings()

st.set_page_config(page_title="RAG LangGraph", page_icon=":books:", layout="wide")
st.title("RAG LangGraph")
st.caption("LangGraph + FastAPI + Streamlit with provider-configurable models")

with st.sidebar:
    st.subheader("Configuration")
    st.write(f"API: `{settings.api_base_url}`")
    st.write(f"LLM: `{settings.llm_provider}:{settings.llm_model}`")
    st.write(f"Embeddings: `{settings.embedding_provider}:{settings.embedding_model}`")

question = st.text_area("Ask a question about your indexed documents", height=140)

if st.button("Ask", type="primary") and question.strip():
    with st.spinner("Querying the RAG backend..."):
        response = httpx.post(
            f"{settings.api_base_url}/chat",
            json={"question": question},
            timeout=120,
        )

    if response.is_success:
        payload = response.json()
        st.subheader("Answer")
        st.write(payload["answer"])

        st.subheader("Sources")
        for source in payload["sources"]:
            with st.expander(source["source"]):
                st.write(source["content"])
    else:
        st.error(response.text)

if st.button("Rebuild index"):
    with st.spinner("Running ingestion..."):
        response = httpx.post(f"{settings.api_base_url}/ingest", timeout=300)
    if response.is_success:
        payload = response.json()
        st.success(
            f"Indexed {payload['files_indexed']} files and {payload['chunks_indexed']} chunks."
        )
    else:
        st.error(response.text)
