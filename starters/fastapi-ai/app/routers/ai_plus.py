"""AI overlay: streaming chat, document ingest and retrieval (embed, store, search) in SQLite."""

import json

from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from app import db
from app.llm import get_llm
from app.llm.embeddings import cosine, embed
from app.routers.ai import ChatRequest

router = APIRouter(tags=["ai"])
FEATURE = "ai_plus"


@router.post("/ai/stream")
def stream(body: ChatRequest):
    llm = get_llm()

    def events():
        for delta in llm.stream([m.model_dump() for m in body.messages], system=body.system):
            yield f"data: {json.dumps({'delta': delta})}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(events(), media_type="text/event-stream")


class Doc(BaseModel):
    title: str
    body: str


@router.post("/ai/ingest", status_code=201)
def ingest(docs: list[Doc]):
    vectors = embed([d.body for d in docs])
    with db.connect() as conn:
        for d, v in zip(docs, vectors):
            conn.execute(
                "INSERT INTO documents (title, body, embedding) VALUES (?, ?, ?)", (d.title, d.body, json.dumps(v))
            )
    return {"ingested": len(docs)}


def _ensure_embeddings() -> None:
    missing = db.rows("SELECT id, body FROM documents WHERE embedding IS NULL")
    if not missing:
        return
    vectors = embed([r["body"] for r in missing])
    with db.connect() as conn:
        for r, v in zip(missing, vectors):
            conn.execute("UPDATE documents SET embedding = ? WHERE id = ?", (json.dumps(v), r["id"]))


def search_docs(q: str, k: int = 3) -> list[dict]:
    _ensure_embeddings()
    qv = embed([q])[0]
    docs = db.rows("SELECT id, title, body, embedding FROM documents")
    scored = [
        {"id": d["id"], "title": d["title"], "body": d["body"], "score": cosine(qv, json.loads(d["embedding"]))}
        for d in docs
    ]
    return sorted(scored, key=lambda d: d["score"], reverse=True)[:k]


@router.get("/ai/search")
def search(q: str, k: int = 3):
    return search_docs(q, k)


class AskRequest(BaseModel):
    question: str
    k: int = 3


@router.post("/ai/ask")
def ask(body: AskRequest):
    """Retrieval-augmented answer: search, then answer from the top matches."""
    hits = search_docs(body.question, body.k)
    context = "\n\n".join(f"[{h['title']}]\n{h['body']}" for h in hits)
    llm = get_llm()
    result = llm.chat(
        [{"role": "user", "content": f"Context:\n{context}\n\nQuestion: {body.question}"}],
        system="Answer only from the context. Cite titles in brackets.",
    )
    return {"reply": result.text, "provider": llm.name, "sources": hits}
