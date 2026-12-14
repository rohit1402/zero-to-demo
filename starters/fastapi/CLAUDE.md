# FastAPI backend

Python, FastAPI, Pydantic, SQLite (stdlib). Serves the shared contract in `../contract/openapi.yaml`.

- Setup: `uv venv && . .venv/bin/activate && uv pip install -r requirements-dev.txt && cp .env.example .env`
- Run: `uvicorn app.main:app --reload --port 8000`
- Test: `pytest -q`
- Deploy (free tier): Render web service, start command `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

Rules
- New endpoints go in a new file in `app/routers/` with a `router` and a `FEATURE` name. `main.py` mounts it.
- Every LLM call goes through `app.llm.get_llm()`. Never import a provider SDK elsewhere.
- Keep `LLM_PROVIDER=mock` while building. Switch to a real provider only for the demo path.
- The database seeds from `../contract/seed.sql` on first start. Delete `data/app.db` to reseed.
