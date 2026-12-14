from dataclasses import dataclass, field


@dataclass
class Agent:
    name: str
    system: str
    tools: list[str]
    handoffs: list[str] = field(default_factory=list)
    include_mcp_tools: bool = True


AGENTS: dict[str, Agent] = {
    "assistant": Agent(
        name="assistant",
        system=(
            "You are the demo app's assistant. Use a tool when it gives a better answer than memory. "
            "For open web research, hand off to the researcher. Answer in at most 5 short lines."
        ),
        tools=["query_db", "http_get", "web_search"],
        handoffs=["researcher"],
    ),
    "researcher": Agent(
        name="researcher",
        system="You research on the web, then report the 3 most useful findings with their URLs.",
        tools=["web_search", "http_get"],
        handoffs=["assistant"],
    ),
}

DEFAULT_AGENT = "assistant"
