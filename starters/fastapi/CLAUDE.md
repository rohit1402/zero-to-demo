# FastAPI backend

Python, FastAPI, Pydantic, SQLite (stdlib). Serves the shared contract in `../contract/openapi.yaml`.

- Setup: `uv venv && . .venv/bin/activate && uv pip install -r requirements-dev.txt && cp .env.example .env`
- Run: `uvicorn app.main:app --reload --port 8000`
- Test: `pytest -q`
- Dependencies: exact pins in `requirements.in` and `requirements-dev.in`. After changing one: `uv pip compile --universal --python-version 3.13 --no-header --no-annotate requirements.in -o requirements.txt` (same for dev).
- Deploy (free tier): Render web service, start command `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

Environment (`.env`, copied from `.env.example`)
- `LLM_PROVIDER`: `mock` (default, no keys), `anthropic`, `openai`, `gemini`, `ollama`, `openai_compatible`.
- `LLM_MODEL`: model id. Empty means the provider default, which only `anthropic` has (`claude-opus-5-5`).
- `ANTHROPIC_FALLBACKS`: `default` turns on server-side refusal fallback for Claude; empty turns it off.
- `OPENAI_BASE_URL`: for `openai_compatible` hosts (OpenRouter, Groq, Together, LM Studio) or a non-default Ollama host.
- `DATABASE_PATH`: SQLite file, created and seeded from `../contract/seed.sql` on first start.

LLM interface (`app/llm`)
- Messages: `{"role": "user", "content"}`, `{"role": "assistant", "content", "tool_calls", "provider_content"}`,
  `{"role": "tool", "tool_call_id", "name", "content"}`. Tools: `{"name", "description", "parameters"}` (JSON schema).
- `provider_content` lets an adapter replay its own assistant turn unchanged; Claude needs its thinking blocks back as they came.

Rules
- New endpoints go in a new file in `app/routers/` with a `router` and a `FEATURE` name. `main.py` mounts it.
- Every LLM call goes through `app.llm.get_llm()`. Never import a provider SDK elsewhere.
- Keep `LLM_PROVIDER=mock` while building. Switch to a real provider only for the demo path.
- The database seeds from `../contract/seed.sql` on first start. Delete `data/app.db` to reseed.
