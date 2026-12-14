# Node.js backend

Node 22.23.5, Express 5, TypeScript (run with tsx), SQLite via the built-in `node:sqlite`. Serves the shared contract in `../contract/openapi.yaml`.

- Node 22.23.5 (`.nvmrc`). Exact versions only (`.npmrc` has `save-exact`).
- Setup: `npm ci && cp .env.example .env`
- Run: `npm run dev` (port 8000)
- Test: `npm test` (Vitest + Supertest). Type check: `npm run build`
- Deploy (free tier): Render web service, start command `npm start`

Environment (`.env`, copied from `.env.example`)
- `LLM_PROVIDER`: `mock` (default, no keys), `anthropic`, `openai`, `gemini`, `ollama`, `openai_compatible`.
- `LLM_MODEL`: model id. Empty means the provider default, which only `anthropic` has (`claude-opus-5-5`).
- `ANTHROPIC_FALLBACKS`: `default` turns on server-side refusal fallback for Claude; empty turns it off.
- `OPENAI_BASE_URL`: for `openai_compatible` hosts (OpenRouter, Groq, Together, LM Studio) or a non-default Ollama host.
- `DATABASE_PATH`: SQLite file, created and seeded from `../contract/seed.sql` on first start.
- `PORT`: default 8000.

Rules
- Every LLM call goes through `getLLM()` in `src/llm`. Never import a provider SDK elsewhere.
- Keep `LLM_PROVIDER=mock` while building.
- The agentic overlay is Python only. Pick the FastAPI backend for agent ideas.
