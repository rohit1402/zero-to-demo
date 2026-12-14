"""Optional LangGraph engine for ideas that need branching flows (AGENT_ENGINE=langgraph).

Example graph: a router node picks which agent handles the request, then that agent runs the
normal loop. Replace the routing rule and add nodes for the event's idea.
Install with: pip install -r requirements-langgraph.txt
"""

from typing import TypedDict

from .loop import run_agent


class State(TypedDict, total=False):
    input: str
    route: str
    output: str
    trace: list


def _route(state: State) -> State:
    research_words = ("research", "latest", "news", "web", "find")
    route = "researcher" if any(w in state["input"].lower() for w in research_words) else "assistant"
    return {"route": route, "trace": [{"type": "handoff", "agent": "router", "name": route, "input": {}}]}


def _agent_node(name: str):
    async def node(state: State) -> State:
        result = await run_agent(state["input"], name)
        return {"output": result["output"], "trace": state.get("trace", []) + result["trace"]}

    return node


def build_graph():
    from langgraph.graph import END, START, StateGraph

    graph = StateGraph(State)
    graph.add_node("router", _route)
    graph.add_node("assistant", _agent_node("assistant"))
    graph.add_node("researcher", _agent_node("researcher"))
    graph.add_edge(START, "router")
    graph.add_conditional_edges("router", lambda s: s["route"], ["assistant", "researcher"])
    graph.add_edge("assistant", END)
    graph.add_edge("researcher", END)
    return graph.compile()


async def run_graph(user_input: str) -> dict:
    result = await build_graph().ainvoke({"input": user_input})
    return {"output": result["output"], "trace": result["trace"]}
