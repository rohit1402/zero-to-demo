# Phase plan

Phases are shares of the timebox. Intake turns them into real local times in `docs/brief.md`.
The shares are a first guess; the retro adjusts them from real runs.

## Hackathon mode
| Phase | Share of clock | 24 h event | 48 h event |
|---|---|---|---|
| Intake, ideas, validate, pick, demo script, setup, spec | 0 to 15% | 0:00 to 3:36 | 0:00 to 7:12 |
| Build 1: demo path end to end (mocks allowed) | 15 to 45% | 3:36 to 10:48 | 7:12 to 21:36 |
| Build 2: real calls on the demo path, then extras | 45 to 75% | 10:48 to 18:00 | 21:36 to 36:00 |
| Cut at 75%: code freeze, fixes only, backup video | 75 to 85% | 18:00 to 20:24 | 36:00 to 40:48 |
| Ship: deck, README, submission pack, rehearsal | 85 to 100% | 20:24 to 24:00 | 40:48 to 48:00 |

## Product mode (one milestone, default one week)
| Phase | Share of timebox | 5 working days |
|---|---|---|
| Intake, options, validate, pick, user journey, setup, spec | 0 to 15% | day 1 morning |
| Build 1: the user journey end to end (mocks allowed) | 15 to 45% | to day 3 morning |
| Build 2: real integrations on the journey, then extras | 45 to 75% | to day 4 midday |
| Cut at 75%: release cut, fixes, docs, quality bar | 75 to 90% | to day 5 morning |
| Ship: release notes, deploy, launch pack | 90 to 100% | day 5 |

On an existing codebase, the first phase is spec only, so build starts sooner.
Testing runs from the first PR until just before submit or release.

## Usage windows (Claude Pro resets every 5 hours)
A 24 hour event spans about 5 windows, a 48 hour event about 10. A product milestone has as many as the
owner gives it; plan one window per phase and stop between windows rather than leave a session idle.

| Window | 24 hour event |
|---|---|
| 1 | Intake, ideas, validate, pick, demo script, setup, spec |
| 2 | Build 1 |
| 3 | Real calls on the demo path, then extras |
| 4 | Fix loop, cut, backup video |
| 5 | Deck, script, rehearsal, submit |

Keep the Claude app idle during a run: chats draw from the same budget.
