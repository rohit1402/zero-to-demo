# zero-to-demo

A reusable hackathon kit for Claude Code. One person plus a team of agents takes an event from a blank
page to a submitted demo. Rohit answers the intake and submits at the end; everything between runs on its own.

## Start an event
1. On GitHub: **Use this template** and create a repo for the event. Clone it.
2. Check the one-time setup below.
3. In the repo: `claude --permission-mode auto`, then `/hack`.
4. Answer the intake: theme, stack, clock, rules. The stack is asked every time.
5. Follow along on the run's GitHub tracking issue. Come back to submit using `docs/submission.md`.

Resume after a break or a usage reset with `/hack`. It picks up from `docs/status.md`.

## One-time setup (your machine)
- Claude Code signed in with your Claude Pro plan. Keep usage credits off.
- **Continue automatically at usage limit** stays on in `/config` (the default). It lives in user settings,
  so the kit can't set it for you, and setting it in a project file would turn it off.
- Auto mode is a user-level choice: start with `--permission-mode auto`, or set `permissions.defaultMode`
  to `auto` in `~/.claude/settings.json`. The repo's `.claude/settings.json` adds an allowlist for git, gh,
  npm, uv and the test runners.
- `gh auth login`, Node 22.13+, Python 3.12+ and `uv`.
- In `/mcp`, turn off any MCP server the event doesn't need.

## How it works
- **Orchestrator**: the main session, driven by the `hack` skill and the lean `CLAUDE.md`.
- **Agents** in `.claude/agents/`: ideation, research, architect, builder, tester, pitch. They run one at a
  time and hand off through files in `docs/`, never through chat history.
- **Demo-first**: the pitch agent writes the 2 minute demo script right after the idea pick. The spec,
  build order and tests follow the script. Code freezes at 75% of the clock.
- **Autonomous**: idea pick, spec and freeze are automatic and logged in `docs/decisions.md`.
- **Starters** in `starters/`: React, Node, FastAPI, an AI overlay and an agentic overlay, sharing one API
  contract and SQLite seed data. Every LLM call is provider-agnostic with a mock switch.
- **Token savings**: lean CLAUDE.md, skills that load on demand, subagents for noisy work, Sonnet by default
  and Haiku for research, `/clear` between phases, a hook that trims test output to 100 lines.

## Layout
| Path | What |
|---|---|
| `CLAUDE.md` | Orchestrator rules, kept short because it loads on every request |
| `.claude/agents/` | Subagent definitions |
| `.claude/skills/` | Kit skills (hack, intake, starter-setup, submission-pack, retro) and vendored Anthropic skills |
| `.claude/hooks/` | Test output trim hook |
| `kit/` | Handoff templates, phase plan, lessons, skill notes |
| `starters/` | Pre-built starters |
| `docs/`, `app/` | Created per event |

## Between events
- `kit/lessons.md` grows one entry per event. Rohit approves which lessons change the kit.
- CI reruns every starter's tests weekly, so dependency drift shows up before an event.
- To update a vendored skill, read its new SKILL.md, then run `scripts/vendor-skill.sh` with the new commit.
