# Node backend

- Setup: `npm ci && cp .env.example .env`. Run: `npm run dev` (port 8000). Test: `npm test`. Types: `npm run build`
- LLM calls only through `getLLM()` in `src/llm`. Same `LLM_PROVIDER` values as the FastAPI starter.
- Agent ideas need the FastAPI backend: the agentic overlay is Python only.
