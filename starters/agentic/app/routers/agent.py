from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.agent.agents import AGENTS
from app.agent.loop import run_agent
from app.config import env

router = APIRouter(tags=["agent"])
FEATURE = "agent"


class RunRequest(BaseModel):
    input: str
    agent: str | None = None


@router.post("/agent/run")
async def run(body: RunRequest):
    if body.agent and body.agent not in AGENTS:
        raise HTTPException(404, f"Unknown agent {body.agent}")
    if env("AGENT_ENGINE") == "langgraph":
        from app.agent.langgraph_flow import run_graph

        return await run_graph(body.input)
    return await run_agent(body.input, body.agent)


@router.get("/agent/agents")
def agents():
    return [{"name": a.name, "tools": a.tools, "handoffs": a.handoffs} for a in AGENTS.values()]
