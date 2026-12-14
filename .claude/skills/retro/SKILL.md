---
name: retro
description: Writes the post-event retro into kit/lessons.md and proposes kit changes for Rohit to approve. Use after submit.
---

# Retro

Read `docs/status.md`, `docs/decisions.md`, `docs/test-report.md` and the `/usage` numbers noted in status.

Append one entry to `kit/lessons.md` in the template's shape:
- Event, date, stack, idea, result.
- What worked, what broke, where time and usage went (top 3 consumers from `/usage`).
- Each phase: planned time against actual.

Then propose kit changes as a short numbered list (agent prompt edits, phase share changes, new skills,
a new starter from this event's stack). Do not apply them. Rohit approves which ones go in, so the kit
improves without drifting. A lesson that keeps repeating is a candidate for a new skill (use the
`skill-creator` skill between events, see `kit/skills.md`).

Also run `/insights` if available and add its findings to the entry.
