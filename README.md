# zero-to-demo

A reusable kit for Claude Code that takes an idea from zero to a working demo with a team of agents.
It runs in two modes:

- **Hackathon**: a fixed event clock, a code freeze at 75%, and a ready-to-paste submission.
- **Product**: one milestone of product development, on a new product or an existing codebase, ending in a release.

The owner answers the intake and does the final submit or release; everything between runs on its own.

## Start a run
1. New product or hackathon: on GitHub, **Use this template** and create a repo. Clone it.
   Existing product: copy `.claude/`, `kit/` and `CLAUDE.md` into its repo (add `starters/` only if you want them).
2. Check the one-time setup below.
3. In the repo: `claude --permission-mode auto`, then `/kickoff`.
4. Answer the intake: mode, goal, stack, timebox, constraints. The stack is asked every time.
5. Follow along on the run's GitHub tracking issue. Come back to submit or release using `docs/ship.md`.

Resume after a break or a usage reset with `/kickoff`. It picks up from `docs/status.md`.
In product mode, the retro drafts the next milestone, so the next `/kickoff` starts from it.

## One-time setup (your machine)
- Claude Code signed in with a Claude Pro plan. Keep usage credits off.
- **Continue automatically at usage limit** stays on in `/config` (the default). It lives in user settings,
  so the kit can't set it for you, and setting it in a project file would turn it off.
- Auto mode is a user-level choice: start with `--permission-mode auto`, or set `permissions.defaultMode`
  to `auto` in `~/.claude/settings.json`. The repo's `.claude/settings.json` adds an allowlist for git, gh,
  npm, uv and the test runners.
- `gh auth login`, Node 22.23.5, Python 3.13 and `uv` 0.11.32 (the versions the starters are pinned and tested on).
- In `/mcp`, turn off any MCP server the run doesn't need.

## How it works
- **Orchestrator**: the main session, driven by the `kickoff` skill and the lean `CLAUDE.md`.
- **Agents** in `.claude/agents/`: ideation, research, architect, builder, tester, pitch. They run one at a
  time and hand off through files in `docs/`, never through chat history.
- **Demo-first**: right after the pick, the pitch agent writes the demo script (the 2 minute hackathon demo,
  or the product's core user journey). The spec, build order and tests follow it. The cut comes at 75% of the timebox.
- **Autonomous**: the pick, spec and cut are automatic and logged in `docs/decisions.md`.
- **Starters** in `starters/`: React, Node, FastAPI, an AI overlay and an agentic overlay, sharing one API
  contract and SQLite seed data. Every LLM call is provider-agnostic with a mock switch.
- **Token savings**: lean CLAUDE.md, skills that load on demand, subagents for noisy work, Sonnet by default
  and Haiku for research, `/clear` between phases, a hook that trims test output to 100 lines.

## Layout
| Path | What |
|---|---|
| `CLAUDE.md` | Orchestrator rules, kept short because it loads on every request |
| `.claude/agents/` | Subagent definitions |
| `.claude/skills/` | Kit skills (kickoff, intake, starter-setup, ship-pack, retro) and vendored Anthropic skills |
| `.claude/hooks/` | Test output trim hook |
| `kit/` | Handoff templates, phase plan for both modes, lessons, skill notes |
| `starters/` | Pre-built starters |
| `docs/`, `app/` | Created per run |

## Between runs
- `kit/lessons.md` grows one entry per run. The owner approves which lessons change the kit.
- Every dependency is pinned to an exact version. CI still reinstalls and tests every starter weekly, to catch what pins don't cover: a yanked package, a new runner image, a Node or Python patch release.
- To upgrade a dependency on purpose: change its pin, reinstall, run the tests, commit the lockfile.
- To update a vendored skill, read its new SKILL.md, then run `scripts/vendor-skill.sh` with the new commit.
