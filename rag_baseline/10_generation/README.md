# Stage 10 — Generation

## What this stage means in RAG

Generation turns **retrieved context + user question** into a natural-language answer. The model does not “know” your private corpus unless it appears in context; choices here affect latency, cost, quality, and deployment constraints (local vs hosted, batching, quantization).

## Technique landscape

- **Local desktop runners** — fast setup for development and single-user use.
- **Efficient local inference** — GGUF/llama.cpp-style stacks for constrained hardware.
- **Throughput-oriented servers** — batched serving for many concurrent users.
- **Remote APIs** — managed models when ops and peak quality matter more than self-hosting.

Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

## How to choose

```mermaid
graph TD
    A[What's your deployment?] --> B{Local dev / single user?}
    A --> C{Edge / air-gapped?}
    A --> D{Production multi-user?}
    A --> E{Best quality / zero ops?}

    B -->|Yes| B1[01 Ollama — 5-min setup, Apple Silicon optimized]
    C -->|Yes| C1[02 llama.cpp — minimal deps, GGUF quantized models]
    D -->|Yes| D1[03 vLLM — continuous batching, 270x better TTFT at scale]
    E -->|Yes| E1[04 API Providers — OpenAI, Anthropic, managed quality]
```

## Engine summary

| Notebook | Engine | When to reach for it |
|----------|--------|---------------------|
| `01_ollama` | Ollama | Local dev, single-user, Apple Silicon. 5-min setup. |
| `02_llama_cpp` | llama.cpp | Edge, air-gapped, minimal deps. GGUF quantized models. |
| `03_vllm` | vLLM | Production serving. Multi-user. Continuous batching. |
| `04_api_providers` | OpenAI / Anthropic | Best quality, zero ops. API key and go. |

## Practical defaults

- **Prototyping:** Ollama — fastest to get running, good Apple Silicon support
- **Production (self-hosted):** vLLM — mandatory for multi-user (270x better TTFT than Ollama at 8 users)
- **Production (managed):** API providers — no infrastructure, best model quality
- **Edge/air-gapped:** llama.cpp with GGUF quantized models
