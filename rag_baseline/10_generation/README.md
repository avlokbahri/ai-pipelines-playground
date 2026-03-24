# Stage 10 — Generation

Produce answers from assembled context using an LLM. Each notebook goes deep on one approach so readers can evaluate tradeoffs without context switching.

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
