"""Provider-agnostic agent loop with tool calling, MCP tools, handoffs and a trace.

The trace is what the React trace viewer shows: every model step, tool call, result and handoff.
"""

import asyncio
import json
import time
from typing import Any

from app.llm import get_llm

from .agents import AGENTS, DEFAULT_AGENT, Agent
from .mcp_client import mcp_manager
from .tools import BUILTIN, run_builtin

MAX_STEPS = 8
HANDOFF_PREFIX = "handoff_to_"


def _ms(t0: float) -> float:
    return round((time.perf_counter() - t0) * 1000, 1)


def tool_specs(agent: Agent) -> list[dict]:
    specs = [BUILTIN[name][0] for name in agent.tools if name in BUILTIN]
    if agent.use_mcp:
        specs += mcp_manager.specs()
    for target in agent.handoffs:
        specs.append(
            {
                "name": f"{HANDOFF_PREFIX}{target}",
                "description": f"Hand the conversation to the {target} agent. {AGENTS[target].system[:120]}",
                "parameters": {"type": "object", "properties": {"reason": {"type": "string"}}, "required": ["reason"]},
            }
        )
    return specs


async def call_tool(name: str, args: dict) -> Any:
    if name in BUILTIN:
        return await run_builtin(name, args)
    if name in mcp_manager.tools:
        return await mcp_manager.call(name, args)
    return {"error": f"Unknown tool {name}"}


async def run_agent(user_input: str, agent_name: str | None = None, max_steps: int = MAX_STEPS) -> dict:
    await mcp_manager.start()
    llm = get_llm()
    agent = AGENTS[agent_name or DEFAULT_AGENT]
    messages: list[dict] = [{"role": "user", "content": user_input}]
    trace: list[dict] = []

    for _ in range(max_steps):
        t0 = time.perf_counter()
        resp = await asyncio.to_thread(llm.chat, messages, agent.system, tool_specs(agent))
        trace.append(
            {
                "type": "model",
                "agent": agent.name,
                "output": resp.text,
                "input": [{"name": c.name, "args": c.args} for c in resp.tool_calls],
                "ms": _ms(t0),
            }
        )
        if not resp.tool_calls:
            trace.append({"type": "final", "agent": agent.name, "output": resp.text})
            return {"output": resp.text, "trace": trace}

        messages.append(resp.as_message())
        for call in resp.tool_calls:
            t0 = time.perf_counter()
            if call.name.startswith(HANDOFF_PREFIX):
                target = call.name.removeprefix(HANDOFF_PREFIX)
                trace.append({"type": "handoff", "agent": agent.name, "name": target, "input": call.args})
                agent = AGENTS[target]
                result: Any = f"Handed off to {target}. Continue as {target}."
            else:
                trace.append({"type": "tool_call", "agent": agent.name, "name": call.name, "input": call.args})
                try:
                    result = await call_tool(call.name, call.args)
                except Exception as exc:
                    result = {"error": str(exc)}
                trace.append({"type": "tool_result", "agent": agent.name, "name": call.name, "output": result, "ms": _ms(t0)})
            is_error = isinstance(result, dict) and "error" in result
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "name": call.name,
                    "content": result if isinstance(result, str) else json.dumps(result, default=str),
                    "is_error": is_error,
                }
            )

    trace.append({"type": "error", "agent": agent.name, "output": f"Stopped after {max_steps} steps"})
    return {"output": "Stopped before finishing. Try a narrower request.", "trace": trace}
