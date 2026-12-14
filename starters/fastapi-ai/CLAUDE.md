# AI overlay (on top of the FastAPI starter)

Adds streaming chat (`POST /api/ai/stream`, server-sent events), document ingest and retrieval
(`POST /api/ai/ingest`, `GET /api/ai/search`) and a retrieval-augmented answer (`POST /api/ai/ask`).
Vectors live as JSON in the `documents` table; search is cosine in Python, fine for demo-sized data.

- Embeddings: Claude has no embeddings API, so `EMBED_PROVIDER` picks one: `mock` (hashed words, good enough to build with), `openai`, `gemini`, `ollama`, `openai_compatible`. `EMBED_MODEL` is required unless mock.
- Test: `pytest -q tests/test_ai_plus.py`
