---
name: retro
description: Writes the run's retro into kit/lessons.md and proposes kit changes for the owner to approve. Use after the submit or release.
---

# Retro

Read `docs/status.md`, `docs/decisions.md`, `docs/test-report.md` and the `/usage` numbers noted in status.

Append one entry to `kit/lessons.md` in the template's shape:
- Run, date, mode, stack, idea or goal, result.
- What worked, what broke, where time and usage went (top 3 consumers from `/usage`).
- Each phase: planned time against actual.

Then propose kit changes as a short numbered list (agent prompt edits, phase share changes, new skills,
a new starter from this run's stack). Do not apply them. The owner approves which ones go in, so the kit
improves without drifting. A lesson that keeps repeating is a candidate for a new skill (use the
`skill-creator` skill between runs, see `kit/skills.md`).

Product mode: also propose the next milestone: the top extras that were cut, open bugs, and user feedback, as a draft goal for the next `/kickoff`.

Run `/insights` if available and add its findings to the entry.
