# Skills

Skills load only when called, but each installed skill puts its description in every request.
So the kit installs only these. Third-party skills are read before install and vendored at a pinned commit
with `scripts/vendor-skill.sh`, so an upstream change can't alter the kit mid-run.

## Installed in `.claude/skills/`
| Skill | Source | Pinned commit | Used by | Why |
|---|---|---|---|---|
| kickoff | kit | | orchestrator | start or resume a run, hackathon or product mode |
| intake | kit | | orchestrator | the intake questions and the brief |
| starter-setup | kit | | orchestrator | copy and check the starters |
| ship-pack | kit | | pitch | ready-to-paste submission or release pack |
| retro | kit | | orchestrator | lessons and proposed kit changes |
| frontend-design | anthropics/skills, Apache 2.0 | c82f95b | builder | polished UI without design back and forth |
| webapp-testing | anthropics/skills, Apache 2.0 | c82f95b | tester | drive the app with Playwright |
| pptx | anthropics/skills, Apache 2.0 | c82f95b | pitch | build the slide deck |

## Built into Claude Code (nothing to install)
- claude-api: architect and builder, only when the idea calls Claude itself. The starters' `llm` modules stay provider-agnostic.

## Between runs only (not installed, to keep run context lean)
- skill-creator (anthropics/skills): turn repeated lessons from `kit/lessons.md` into new kit skills.
  `scripts/vendor-skill.sh anthropics/skills skills/skill-creator c82f95bc9d46711013adb11f692bcd915f559ce0`, use it, then delete the folder.

## Pending the owner's confirmation
- i-have-adhd (ayghri/i-have-adhd, MIT, commit 658a9d0): next action first, numbered steps, lists of 5 or fewer.
  For orchestrator status updates and tester bug reports. Other skills share the name (drolok/adhd,
  UditAkhourii/adhd); confirm which one before install. It sets `disable-model-invocation`, so it would be
  turned on with `/i-have-adhd` at intake. Install after confirmation:
  `scripts/vendor-skill.sh ayghri/i-have-adhd skills/i-have-adhd 658a9d0ff51e087300d864d8fa3569426337f997`
