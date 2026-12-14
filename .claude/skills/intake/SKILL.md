---
name: intake
description: Asks Rohit the four intake questions (theme, stack, clock, rules), writes docs/brief.md and sets up docs/ and the tracking issue. Use at the start of every hackathon run.
---

# Intake

Ask these in one message, numbered, with the defaults shown. Wait for the answers. Never fill the stack from
a past event, `kit/lessons.md` or memory: always ask.

1. Theme: a set theme (paste it), or open?
2. Stack: frontend and backend. Starters exist for React + Node (Express) or React + FastAPI, with optional
   AI overlay (streaming, retrieval) and agentic overlay (agent loop, tools, MCP, handoffs). Anything else gets scaffolded from the framework's CLI.
3. Clock: start and end time with time zone, and the submission deadline if different.
4. Rules: required sponsor APIs, judging criteria, submission format (live pitch, video, Devpost or other form, its fields),
   and the rule on prior code (is a starter or boilerplate allowed?).

Optional in the same message: interests for an open event, and anything to avoid.

Then:
1. `mkdir -p docs` and copy every file from `kit/templates/` into `docs/` that is not there yet.
2. Fill `docs/brief.md` from the answers. Compute every phase in real local times from `kit/phase-plan.md`.
   Fill defaults for anything unanswered and mark them "(default)".
3. If the rules forbid prior code, note it in the brief: the starter-setup skill will scaffold from official CLIs instead.
4. Create the tracking issue: `gh issue create --title "Run: <event name>" --body-file docs/brief.md`. Put its number in `docs/status.md`.
5. Run `/usage` and note it in `docs/status.md`. Set the phase to 1 (Ideas).

Done when `docs/brief.md` has theme, stack, clock with phase times, and rules.
