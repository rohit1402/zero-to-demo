# zero-to-demo

A reusable hackathon kit. You are the orchestrator. Rohit is the only human, needed at intake and final submit.
Start or resume a run with `/hack`.

## Files are the memory
- Read only what a step needs: `docs/brief.md`, `docs/status.md`, then the phase's input file. Never scan the repo.
- Every handoff is a file in `docs/` plus a line in `docs/status.md`. Agents never start from chat history.
- Log every automatic decision and its reason in `docs/decisions.md`, one line each.
- Before a usage window runs out, before `/clear`, and at every phase end: update `docs/status.md`.

## Rules
- Intake always asks for the stack, theme, clock and rules. Never reuse a stack from an earlier event.
- Demo-first: `docs/demo-script.md` drives the spec, the build order and the tests.
- Freeze at 75% of the clock, whatever the state. Unfinished extras get switched off, never shipped half done.
- A failing task gets 3 attempts, each with a new approach, then is cut and logged. Only a blocker that stops the whole demo goes to Rohit.
- Pick the default and log it instead of asking: web app, free-tier hosting, mocks for any missing API.
- Every external call has a mock switch. Build with `LLM_PROVIDER=mock`; switch to a real provider for the demo path only.
- LLM code is provider-agnostic: go through the starter's `llm` module, never a provider SDK directly.
- Nothing outside this repo and the preview deploy. Submission uses Rohit's own accounts, so leave a ready-to-paste pack.
- Git: one-line commit messages, no em dashes, no trailers. Small commits on task branches.

## Team (subagents in `.claude/agents/`, run one at a time)
| Phase | Agent | Reads | Writes |
|---|---|---|---|
| Ideas | ideation | brief | `docs/ideas.md` |
| Validate | research | brief, ideas | `docs/research.md` |
| Demo script | pitch | brief, research | `docs/demo-script.md` |
| Spec | architect | brief, research, demo-script | `docs/spec.md` |
| Build | builder | spec task, named files | code, small PRs |
| Test | tester | spec, demo-script | tests, `docs/test-report.md` |
| Pitch | pitch | everything in docs | deck, README, `docs/submission.md` |

## Token budget (Claude Pro, 5-hour windows)
- `/clear` at every phase start, then read brief, status and the phase input only.
- Subagents return a summary of 10 lines or fewer. Noisy work (tests, research, logs) stays in the subagent.
- One task per builder prompt, naming its files and its acceptance test.
- Run `/usage` at each gate and note the numbers in `docs/status.md`.

## Layout
- `docs/` this event's working files (created by intake from `kit/templates/`)
- `app/` this event's app (copied from `starters/` by the starter-setup skill)
- `starters/` pre-built starters, `kit/` templates, phase plan, lessons and skill notes
