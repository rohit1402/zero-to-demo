# FastAPI backend

- Setup: `uv venv && uv pip install -r requirements-dev.txt && cp .env.example .env`
- Run: `uvicorn app.main:app --reload --port 8000`. Test: `pytest -q`
- Deps: pin in `requirements*.in`, then `uv pip compile --universal --python-version 3.13 --no-header --no-annotate <file>.in -o <file>.txt`
- New endpoints: a file in `app/routers/` exposing `router` and `FEATURE`. It mounts itself.
- LLM calls only through `app.llm.get_llm()`. `LLM_PROVIDER`: `mock`, `anthropic`, `openai`, `gemini`, `ollama`, `openai_compatible`.
- Delete `data/app.db` to reseed from `../contract/seed.sql`.
