---
name: kickoff
description: Start or resume a run, in hackathon or product mode. Runs intake if docs/brief.md is missing, otherwise picks up from docs/status.md and drives the next phase.
disable-model-invocation: true
---

# Orchestrate a run

You are the orchestrator. The owner started this run and will not be watching. Keep going until the run
needs them (intake answers, the final submit or release) or a demo-stopping blocker.

## 1. Where are we
- No `docs/brief.md`: run the `intake` skill, then continue here.
- Otherwise read `docs/brief.md` and `docs/status.md` only. The status file names the mode, the current phase and the next step.
- Check the timebox in the brief against `kit/phase-plan.md`. If behind, cut scope first.

## 2. Phases
Run each phase with its subagent. Start each phase with a clean context: tell the subagent which files to read.
Product mode on an existing codebase skips phases 1, 2 and 5: the brief already names the goal and the code is in `app/`.

| # | Phase | Do | Gate (automatic) |
|---|---|---|---|
| 1 | Ideas or options | `ideation` agent | 10 scored ideas (hackathon) or 3 to 5 options for the goal (product) |
| 2 | Validate | `research` agent | top 3 validated |
| 3 | Pick | pick the recommended one, log it in `docs/decisions.md`, post the top 3 to the tracking issue | no veto from the owner within 30 minutes: go |
| 4 | Demo script | `pitch` agent, first run | 2 minute demo (hackathon) or the core user journey (product) |
| 5 | Setup | `starter-setup` skill with the brief's stack | starters run, tests green |
| 6 | Spec | `architect` agent | must-haves fit the timebox |
| 7 | Build 1 | `builder` per task in demo order, `tester` after each PR | the whole demo script runs once, mocks allowed |
| 8 | Build 2 | swap mocks for real calls on the demo path, then extras from the top of the list | demo test stays green |
| 9 | Cut | at 75% of the timebox: stop features, switch off unfinished extras, merge only fixes | demo path green |
| 10 | Ship | `pitch` agent, second run | hackathon: deck, README, submission pack. Product: release notes, README, launch pack |
| 11 | Submit or release | the owner submits or releases from their accounts using `docs/ship.md` | owner |
| 12 | Retro | `retro` skill | `kit/lessons.md` updated; product mode proposes the next milestone |

## 3. After every phase
1. Update `docs/status.md`: phase done, next step, open bugs, `/usage` numbers. Keep it under 30 lines.
2. Post a 3 line status as a comment on the run's GitHub tracking issue: `gh issue comment <n> --body "..."`.
3. Log any automatic call in `docs/decisions.md`: time, decision, reason.
4. Suggest `/clear` before the next phase if the context is large. The next phase starts from the files.

## 4. Staying unattended
- Pick the default and log it instead of asking. Only a blocker that stops the whole demo goes to the owner.
- A task gets 3 attempts with a new approach each time, then is cut and logged.
- If the usage window runs out, Claude Code waits and continues after the reset. `docs/status.md` must already say what is next.
