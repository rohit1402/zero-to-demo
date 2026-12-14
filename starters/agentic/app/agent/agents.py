"""Named agents. Each one has a system prompt, the tools it may use and who it may hand off to.

Edit this file for the event's idea. Keep prompts short: they are resent on every step.
"""

from dataclasses import dataclass, field


@dataclass
class Agent:
    name: str
    system: str
    tools: list[str]
    handoffs: list[str] = field(default_factory=list)
    use_mcp: bool = True  # include every tool from servers in mcp.json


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
