from fastapi import APIRouter
from pydantic import BaseModel

from app.llm import get_llm

router = APIRouter(tags=["ai"])
FEATURE = "ai"


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage]
    system: str | None = None


@router.post("/ai/chat")
def chat(body: ChatRequest):
    llm = get_llm()
    result = llm.chat([m.model_dump() for m in body.messages], system=body.system)
    return {"reply": result.text, "provider": llm.name}
