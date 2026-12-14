# Phase plan

Phases are shares of the event clock. Intake turns them into real local times in `docs/brief.md`.
The shares are a first guess; the retro adjusts them from real events.

| Phase | Share of clock | 24 h event | 48 h event |
|---|---|---|---|
| Intake, ideas, validate, pick, demo script, setup, spec | 0 to 15% | 0:00 to 3:36 | 0:00 to 7:12 |
| Build sprint 1: demo path end to end (mocks allowed) | 15 to 45% | 3:36 to 10:48 | 7:12 to 21:36 |
| Build sprint 2: real calls on the demo path, then extras | 45 to 75% | 10:48 to 18:00 | 21:36 to 36:00 |
| Freeze at 75%: fixes only, backup video | 75 to 85% | 18:00 to 20:24 | 36:00 to 40:48 |
| Pitch: deck, README, submission pack, rehearsal | 85 to 100% | 20:24 to 24:00 | 40:48 to 48:00 |

Testing runs from the first PR until just before submit.

## Usage windows (Claude Pro resets every 5 hours)
A 24 hour event spans about 5 windows, a 48 hour event about 10.

| Window | 24 hour event |
|---|---|
| 1 | Intake, ideas, validate, pick, demo script, setup, spec |
| 2 | Build sprint 1 |
| 3 | Real calls on the demo path, then extras |
| 4 | Fix loop, freeze, backup video |
| 5 | Deck, script, rehearsal, submit |

Keep the Claude app idle during an event: chats draw from the same budget.
