#!/usr/bin/env python3
"""PreToolUse hook: keep only the last 100 lines of test runner output.

Test output is the biggest context sink in a build. This rewrites test commands to pipe through
`tail -n 100` while keeping the runner's exit code. Other commands pass through untouched.
"""

import json
import re
import sys

LINES = 100
TEST_COMMAND = re.compile(
    r"(^|[;&|]\s*|\s)(pytest|vitest|playwright test|npm (run )?(test|e2e)|npx (vitest|playwright)|uv run pytest)\b"
)


def main() -> None:
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return
    command = event.get("tool_input", {}).get("command", "")
    if not command or not TEST_COMMAND.search(command) or "| tail" in command:
        return
    trimmed = f"( set -o pipefail; ( {command} ) 2>&1 | tail -n {LINES} )"
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": {**event["tool_input"], "command": trimmed}}}))


if __name__ == "__main__":
    main()
