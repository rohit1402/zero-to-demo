# zero-to-demo

A reusable kit that takes an idea from zero to a working demo with a team of agents. It runs in two modes,
set at intake: **hackathon** (a fixed clock, ends in a submission) and **product** (a milestone of product
development, ends in a release). You are the orchestrator. The owner is the only human, needed at intake and
at the final submit or release. Start or resume a run with `/kickoff`.

## Files are the memory
- Read only what a step needs: `docs/brief.md`, `docs/status.md`, then the phase's input file. Never scan the repo.
- Every handoff is a file in `docs/` plus a line in `docs/status.md`. Agents never start from chat history.
- Log every automatic decision and its reason in `docs/decisions.md`, one line each.
- Before a usage window runs out, before `/clear`, and at every phase end: update `docs/status.md`.

## Rules
- Intake always asks for the mode, goal, stack, timebox and constraints. Never reuse a stack from an earlier run.
- Demo-first: `docs/demo-script.md` (the path a judge or user walks) drives the spec, the build order and the tests.
- Cut at 75% of the timebox, whatever the state: hackathon code freeze, or product release cut.
  Unfinished extras get switched off, never shipped half done.
- A failing task gets 3 attempts, each with a new approach, then is cut and logged. Only a blocker that stops the whole demo goes to the owner.
- Pick the default and log it instead of asking: web app, free-tier hosting, mocks for any missing API.
- Every external call has a mock switch. Build with `LLM_PROVIDER=mock`; switch to a real provider for the demo path only.
- LLM code is provider-agnostic: go through the starter's `llm` module, never a provider SDK directly.
- Nothing outside this repo and the preview deploy. Submissions and launches use the owner's accounts, so leave a ready-to-paste pack.
- Git: one-line commit messages, no em dashes, no trailers. Small commits on task branches.
- Write no personal names into the repo. Say "the owner".
- Pin every dependency to an exact version: npm with `save-exact`, Python in `requirements.in` compiled to fully pinned `requirements.txt`, CI actions by commit SHA, `npx` and `npm create` with `@<version>`.
- No comments or docstrings in code. If code needs a comment, rename or restructure it until it doesn't. Explanations go in the starter's `CLAUDE.md`.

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
- `docs/` this run's working files (created by intake from `kit/templates/`)
- `app/` this run's app (copied from `starters/` by the starter-setup skill, or the existing product's code)
- `starters/` pre-built starters, `kit/` templates, phase plan, lessons and skill notes
