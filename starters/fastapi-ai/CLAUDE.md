# AI overlay (on top of the FastAPI starter)

Adds streaming chat (`POST /api/ai/stream`, server-sent events), document ingest and retrieval
(`POST /api/ai/ingest`, `GET /api/ai/search`) and a retrieval-augmented answer (`POST /api/ai/ask`).
Vectors live as JSON in the `documents` table; search is cosine in Python, fine for demo-sized data.

- Embeddings: `EMBED_PROVIDER` and `EMBED_MODEL` in `.env`. Mock embeddings are hashed words, good enough to build with.
- Test: `pytest -q tests/test_ai_plus.py`
