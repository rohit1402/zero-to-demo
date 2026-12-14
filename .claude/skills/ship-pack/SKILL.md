---
name: ship-pack
description: Builds docs/ship.md, a ready-to-paste pack for a hackathon submission form or a product release. Use in the ship phase.
---

# Ship pack

The owner submits or releases from their own accounts, so everything must be paste-ready. Read `docs/brief.md`
for the mode and constraints, `docs/demo-script.md`, `docs/test-report.md` and the README.

Write `docs/ship.md`.

Hackathon mode:
1. One block per form field, in the form's order, each within the field's length limit.
   Usual fields: project name, tagline (under 60 characters), problem, solution, how it was built,
   challenges, what was learned, what's next, built with (tags), links.
2. Links: repo, live preview URL, demo video (placeholder until uploaded), deck.
3. Pre-submit checklist: repo public if required, README run steps tested, video under the limit,
   every required sponsor API shown in the demo, license file present.

Product mode:
1. Release notes: what's new for users, in plain words, then fixes and known issues.
2. Changelog entry and the version tag to create.
3. Launch copy: a short announcement and a one-paragraph description, each paste-ready.
4. Pre-release checklist: tests green, the quality bar from the brief met, deploy steps tested, rollback step written down.

Both modes end with the exact steps the owner takes, numbered, 5 or fewer.
Plain text in each block, no markdown inside form fields unless the form renders it. No em dashes. No personal names.
