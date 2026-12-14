---
name: intake
description: Asks the owner the intake questions (mode, goal, stack, timebox, constraints), writes docs/brief.md and sets up docs/ and the tracking issue. Use at the start of every run.
---

# Intake

Ask these in one message, numbered, with the defaults shown. Wait for the answers. Never fill the stack from
an earlier run, `kit/lessons.md` or memory: always ask.

1. Mode: hackathon, or product development? For product: a new product, or an existing codebase (which repo or folder)?
2. Goal: hackathon theme (paste it) or open; product problem, target users and what this milestone must deliver.
3. Stack: frontend and backend. Starters exist for React + Node (Express) or React + FastAPI, with optional
   AI overlay (streaming, retrieval) and agentic overlay (agent loop, tools, MCP, handoffs). Anything else gets
   scaffolded from the framework's CLI. An existing codebase keeps its own stack.
4. Timebox: start and end with time zone. Hackathon: the event clock and submission deadline.
   Product: the milestone deadline (default one week from now).
5. Constraints. Hackathon: required sponsor APIs, judging criteria, submission format and its form fields,
   the rule on prior code. Product: must-use services, quality bar (tests, accessibility, docs), where it deploys, what counts as released.

Optional in the same message: interests for an open hackathon, and anything to avoid.

Then:
1. `mkdir -p docs` and copy every file from `kit/templates/` into `docs/` that is not there yet.
2. Fill `docs/brief.md` from the answers. Compute every phase in real local times from `kit/phase-plan.md`
   for the mode. Fill defaults for anything unanswered and mark them "(default)".
3. Hackathon rules that forbid prior code: note it in the brief; the starter-setup skill scaffolds from official CLIs instead.
4. Existing codebase: copy or clone it into `app/` (or note its path), and note its run and test commands in the brief.
5. Create the tracking issue: `gh issue create --title "Run: <name>" --body-file docs/brief.md`. Put its number in `docs/status.md`.
6. Run `/usage` and note it in `docs/status.md`. Set the mode and phase in `docs/status.md`.

Done when `docs/brief.md` has mode, goal, stack, timebox with phase times, and constraints.
