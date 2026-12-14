# Node.js backend

Node 22.13+, Express 5, TypeScript (run with tsx), SQLite via the built-in `node:sqlite`. Serves the shared contract in `../contract/openapi.yaml`.

- Setup: `npm ci && cp .env.example .env`
- Run: `npm run dev` (port 8000)
- Test: `npm test` (Vitest + Supertest). Type check: `npm run build`
- Deploy (free tier): Render web service, start command `npm start`

Rules
- Every LLM call goes through `getLLM()` in `src/llm`. Never import a provider SDK elsewhere.
- Keep `LLM_PROVIDER=mock` while building.
- The agentic overlay is Python only. Pick the FastAPI backend for agent ideas.
