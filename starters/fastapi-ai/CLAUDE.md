# AI overlay

- Endpoints: `/api/ai/stream` (SSE), `/api/ai/ingest`, `/api/ai/search`, `/api/ai/ask`.
- Claude has no embeddings API: set `EMBED_PROVIDER` (`mock`, `openai`, `gemini`, `ollama`, `openai_compatible`) and `EMBED_MODEL`.
