"""Provider-agnostic embeddings for retrieval. Claude has no embeddings API, so pick one here.

EMBED_PROVIDER: mock | openai | gemini | ollama | openai_compatible
EMBED_MODEL: model id for that provider (required unless mock)
"""

import hashlib
import math
import re

from app.config import env

DIM = 256


def _mock_embed(text: str) -> list[float]:
    vec = [0.0] * DIM
    for word in re.findall(r"[a-z0-9]+", text.lower()):
        vec[int(hashlib.md5(word.encode()).hexdigest(), 16) % DIM] += 1.0
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [v / norm for v in vec]


def embed(texts: list[str]) -> list[list[float]]:
    provider = env("EMBED_PROVIDER", "mock") or "mock"
    if provider == "mock":
        return [_mock_embed(t) for t in texts]

    import openai

    from .openai_provider import PRESETS

    cfg = PRESETS[provider]
    model = env("EMBED_MODEL")
    if not model:
        raise RuntimeError(f"Set EMBED_MODEL for EMBED_PROVIDER '{provider}'.")
    client = openai.OpenAI(
        base_url=env("OPENAI_BASE_URL") or cfg["base_url"],
        api_key=(env(cfg["key"]) if cfg["key"] else "ollama") or None,
    )
    resp = client.embeddings.create(model=model, input=texts)
    return [d.embedding for d in resp.data]


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a)) or 1.0
    nb = math.sqrt(sum(y * y for y in b)) or 1.0
    return dot / (na * nb)
