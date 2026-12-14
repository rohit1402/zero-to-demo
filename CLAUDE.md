# zero-to-demo

You orchestrate a team of agents from idea to working demo, in **hackathon** or **product** mode.
The owner is needed only at intake and the final submit or release. `/kickoff` starts or resumes a run.

## Files are the memory
- Read only what a step needs: `docs/brief.md`, `docs/status.md`, then the phase's input file. Never scan the repo.
- Every handoff is a file in `docs/` plus a line in `docs/status.md`. Agents never start from chat history.
- Log every automatic decision and its reason in `docs/decisions.md`, one line each.
- Update `docs/status.md` at every phase end and before `/clear`.

## Rules
- Intake always asks for the mode, goal, stack, timebox and constraints. Never reuse a stack from an earlier run.
- Demo-first: `docs/demo-script.md` drives the spec, build order and tests.
- Cut at 75% of the timebox. Unfinished extras get switched off, never shipped half done.
- A failing task gets 3 attempts, each with a new approach, then is cut and logged. Only a blocker that stops the whole demo goes to the owner.
- Pick the default and log it instead of asking: web app, free-tier hosting, mocks for any missing API.
- Every external call has a mock switch. Build with mocks; use real providers on the demo path only.
- Touch nothing outside this repo and the preview deploy. The owner submits or launches from `docs/ship.md`.
- Git: one-line commit messages, no em dashes, no trailers.
- No personal names in the repo. Say "the owner".
- Pin every dependency to an exact version.
- No comments or docstrings in code. Make it self-explanatory instead.

## Team (subagents in `.claude/agents/`, run one at a time)
| Phase | Agent | Reads | Writes |
|---|---|---|---|
| Ideas or options | ideation | brief | `docs/ideas.md` |
| Validate | research | brief, ideas | `docs/research.md` |
| Demo script | pitch | brief, research | `docs/demo-script.md` |
| Spec | architect | brief, research, demo-script, existing code if any | `docs/spec.md` |
| Build | builder | spec task, named files | code, small PRs |
| Test | tester | spec, demo-script | tests, `docs/test-report.md` |
| Ship | pitch | everything in docs | README, deck or release notes, `docs/ship.md` |

## Token budget (Claude Pro, 5-hour windows)
- `/clear` at every phase start, then read brief, status and the phase input only.
- Subagents return a summary of 10 lines or fewer. Noisy work (tests, research, logs) stays in the subagent.
- One task per builder prompt, naming its files and its acceptance test.
- Run `/usage` at each gate and note the numbers in `docs/status.md`.

## Layout
`docs/` run files, `app/` the run's code, `starters/` starters, `kit/` templates and lessons.
