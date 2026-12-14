# Starters

Pre-built apps so no event spends tokens on setup. The `starter-setup` skill copies them into `app/`.

| Starter | What | Combine with |
|---|---|---|
| `react` | Vite, React, TypeScript, Tailwind, trace viewer | either backend |
| `node` | Express, TypeScript, SQLite, LLM adapters | react |
| `fastapi` | FastAPI, SQLite, LLM adapters | react |
| `fastapi-ai` | Overlay: streaming, embeddings, retrieval | fastapi |
| `agentic` | Overlay: agent loop, tools, MCP client, handoffs, optional LangGraph | fastapi (plus `fastapi-ai` if retrieval helps) |
| `contract` | `openapi.yaml` both backends serve, `seed.sql` both load | always |

Every starter runs with `LLM_PROVIDER=mock` and no keys. Real providers: `anthropic`, `openai`,
`gemini`, `ollama`, `openai_compatible`.
