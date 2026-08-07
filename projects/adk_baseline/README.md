# ADK baseline (Gemini)

Notebook track for **[Google Agent Development Kit (ADK)](https://google.github.io/adk-docs/)** using the **Python** package [`google-adk`](https://github.com/google/adk-python). Examples use **Gemini** only (Google AI API or Vertex AI). They focus on **agentic orchestration and architecture**, not on comparing third-party model backends.

## Credentials

- Copy [`.env.example`](../.env.example) to **`.env`** in the repo root and set `GOOGLE_API_KEY`, or export the variable in your shell. The file **`.env`** is gitignored.
- Setup cells call `load_dotenv()` while walking up from the current working directory until a `.env` file is found (so you can run Jupyter with the repo root or a chapter folder as cwd).

## Running all notebooks locally

From the repo root, with `ipykernel` installed for the same Python you use for `google-adk`:

```bash
source .env   # or: export GOOGLE_API_KEY=...
./scripts/run_adk_notebooks.sh
```

Or: `python3 -m nbconvert --to notebook --execute adk_baseline/<chapter>/<notebook>.ipynb --inplace`.

**Note:** Live Gemini calls use `await` (not `asyncio.run`) so cells work under Jupyter’s event loop. [`02_agents_llm`](02_agents_llm/02_agents_llm.ipynb) catches `google.genai.errors.ClientError` so quota or billing issues do not fail the whole notebook during batch runs.

## Constraints for this track

- **Models:** Gemini model IDs only. Configure auth with `GOOGLE_API_KEY` (Google AI) or Vertex credentials as in the ADK docs.
- **Dependencies:** `pip install -r adk_baseline/requirements.txt` (from repo root). Do **not** add LiteLLM or optional extras that pull it; keep the supply chain minimal.
- **Python:** Use **Python 3.10+** for notebooks that rely on MCP-related APIs in ADK (see [`09_tools_mcp_openapi`](09_tools_mcp_openapi/README.md)).

## How notebooks are organized

Each numbered folder is one chapter: read its `README.md` for scope, then open the matching `.ipynb`. Narrative and behavior follow the **official ADK documentation**; code is checked against the **pinned `google-adk`** release.

## Chapter index

| Chapter | Topic |
|:--------|:------|
| [01_get_started](01_get_started/README.md) | Install, env vars, minimal agent, CLI / dev UI pointers |
| [02_agents_llm](02_agents_llm/README.md) | `LlmAgent`: instructions, Gemini model id |
| [03_agents_workflow](03_agents_workflow/README.md) | `Sequential`, `Parallel`, `Loop` workflow agents |
| [04_multi_agent](04_multi_agent/README.md) | Sub-agents, coordination, delegation |
| [05_agent_config](05_agent_config/README.md) | Declarative agent config (`root_agent.yaml` pattern) |
| [06_gemini_runtime](06_gemini_runtime/README.md) | Gemini-only: model IDs, Google AI vs Vertex |
| [07_tools_function](07_tools_function/README.md) | Function tools |
| [08_tools_builtin](08_tools_builtin/README.md) | Built-in tools (e.g. search, code execution) per docs |
| [09_tools_mcp_openapi](09_tools_mcp_openapi/README.md) | MCP and OpenAPI-backed tools |
| [10_tools_confirmation](10_tools_confirmation/README.md) | Tool confirmation / HITL |
| [11_sessions_state_memory](11_sessions_state_memory/README.md) | Sessions, state, memory |
| [12_sessions_rewind_migrate](12_sessions_rewind_migrate/README.md) | Rewind and session migration |
| [13_context_callbacks](13_context_callbacks/README.md) | Context, callbacks, artifacts, events |
| [14_runtime](14_runtime/README.md) | Web UI, CLI, API server, resume |
| [15_grounding](15_grounding/README.md) | Google Search / Vertex AI Search grounding |
| [16_evaluation](16_evaluation/README.md) | Evaluation sets and criteria (`adk eval`; Gemini-native paths) |
| [17_observability](17_observability/README.md) | Logging and tracing hooks |
| [18_safety_security](18_safety_security/README.md) | Safety patterns from docs |
| [19_deployment](19_deployment/README.md) | Agent Engine, Cloud Run, GKE (overview) |
| [20_a2a_and_extensions](20_a2a_and_extensions/README.md) | A2A, apps, plugins |

## Related material in this repo

- RAG lifecycle depth lives under [`docs/rag_architecture/`](../docs/rag_architecture/README.md). ADK grounding chapters complement that track; they do not replace it.

## See also

- [ADK documentation](https://google.github.io/adk-docs/)
- [adk-python on GitHub](https://github.com/google/adk-python)
