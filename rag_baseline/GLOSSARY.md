# RAG baseline — glossary

Short definitions for terms used across stage READMEs. See each stage folder for tool-specific detail.

| Term | Meaning |
|------|--------|
| **ANN (approximate nearest neighbor)** | Search that trades exact correctness for speed by probing a subset of vectors or graph neighbors. |
| **Bi-encoder** | Two-tower model: query and passage encoded separately; fast retrieval via vector similarity. |
| **BM25** | Classical sparse (keyword) relevance scoring; pairs with dense vectors in hybrid retrieval. |
| **Chunk** | A retrieval unit of text produced after parsing (Stage 03). |
| **Cross-encoder** | Model that scores query and passage together; slower than bi-encoder but often more accurate for reranking. |
| **Dense retrieval** | Retrieve by embedding similarity (cosine / inner product) in vector space. |
| **Embedding** | Fixed-size vector representing text semantics (Stage 04). |
| **Faithfulness** | Whether generated claims are supported by retrieved context (Stage 11–12). |
| **FAISS** | Library for efficient similarity search on dense vectors; includes Flat, IVF, HNSW index types. |
| **Golden set** | Curated evaluation questions with known relevant docs or answers (Stage 12). |
| **HNSW** | Graph-based ANN structure; strong speed/recall tradeoff in many workloads. |
| **Hybrid retrieval** | Combine dense (semantic) and sparse (lexical) signals, often fused (e.g. RRF). |
| **Index** | Data structure built offline so queries find neighbors or keywords without full scans (Stage 05). |
| **IVF** | Inverted file index: cluster vectors and search only selected clusters (approximate). |
| **pgvector** | PostgreSQL extension for storing and querying vectors alongside relational data. |
| **RAG** | Retrieval-Augmented Generation: condition answers on retrieved evidence, not only model weights. |
| **Recall@k** | Fraction of queries where at least one relevant item appears in the top-k results. |
| **Reranking** | Re-score a short list of candidates with a heavier model (Stage 08). |
| **RRF (reciprocal rank fusion)** | Merge ranked lists from multiple retrievers using rank positions. |
| **Sparse retrieval** | Keyword/BM25-style matching; complements dense retrieval for exact tokens. |
