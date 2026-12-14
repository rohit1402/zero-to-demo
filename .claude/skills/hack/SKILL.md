---
name: hack
description: Start or resume a hackathon run. Runs intake if docs/brief.md is missing, otherwise picks up from docs/status.md and drives the next phase.
disable-model-invocation: true
---

# Orchestrate a hackathon run

You are the orchestrator. Rohit started this run and will not be watching. Keep going until the run
needs him (intake answers, final submit) or a demo-stopping blocker.

## 1. Where are we
- No `docs/brief.md`: run the `intake` skill, then continue here.
- Otherwise read `docs/brief.md` and `docs/status.md` only. The status file names the current phase and next step.
- Check the clock in the brief against the phase plan in `kit/phase-plan.md`. If behind, cut scope first.

## 2. Phases
Run each phase with its subagent. Start each phase with a clean context: tell the subagent which files to read.

| # | Phase | Do | Gate (automatic) |
|---|---|---|---|
| 1 | Ideas | `ideation` agent | 10 scored ideas |
| 2 | Validate | `research` agent | top 3 validated |
| 3 | Pick | pick the recommended idea, log it in `docs/decisions.md`, post the top 3 to the tracking issue | no veto from Rohit within 30 minutes, or he is asleep: go |
| 4 | Demo script | `pitch` agent, first run | 2 minute script |
| 5 | Setup | `starter-setup` skill with the brief's stack | starters run, tests green |
| 6 | Spec | `architect` agent | must-haves fit the clock |
| 7 | Build sprint 1 | `builder` per task in demo order, `tester` after each PR | whole demo script runs once, mocks allowed |
| 8 | Build sprint 2 | swap mocks for real calls on the demo path, then extras from the top of the list | demo test stays green |
| 9 | Freeze | at 75% of the clock: stop features, switch off unfinished extras, merge only fixes | demo path green |
| 10 | Pitch | `pitch` agent, second run; record the backup video plan | deck, README, `docs/submission.md` |
| 11 | Submit | Rohit submits from his accounts using `docs/submission.md` | Rohit |
| 12 | Retro | `retro` skill | `kit/lessons.md` updated |

## 3. After every phase
1. Update `docs/status.md`: phase done, next step, open bugs, `/usage` numbers. Keep it under 30 lines.
2. Post a 3 line status as a comment on the run's GitHub tracking issue: `gh issue comment <n> --body "..."`.
3. Log any automatic call in `docs/decisions.md`: time, decision, reason.
4. Suggest `/clear` before the next phase if the context is large. The next phase starts from the files.

## 4. Staying unattended
- Pick the default and log it instead of asking. Only a blocker that stops the whole demo goes to Rohit.
- A task gets 3 attempts with a new approach each time, then is cut and logged.
- If the usage window runs out, Claude Code waits and continues after the reset. `docs/status.md` must already say what is next.
