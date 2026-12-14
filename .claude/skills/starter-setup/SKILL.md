---
name: starter-setup
description: Copies the starters that match the stack in docs/brief.md into app/ and checks they run. Use once per run after the pick. Skip it when the run works on an existing codebase.
---

# Starter setup

Read the stack in `docs/brief.md`. Then copy, from the repo root:

```bash
mkdir -p app
cp -r starters/contract app/contract
cp -r starters/react app/web                      # React frontend
cp -r starters/fastapi app/api                    # or: cp -r starters/node app/api
# FastAPI only, when the idea needs them:
cp -r starters/fastapi-ai/. app/api/ && cat starters/fastapi-ai/.env.example >> app/api/.env.example
cp -r starters/agentic/. app/api/ && cat starters/agentic/.env.example >> app/api/.env.example
```

Skip `node_modules`, `.venv` and `data` if they exist in `starters/` (delete them in `app/`).
The agentic overlay is Python only: an agent idea on Node means FastAPI for the agent service.

Install and check, each in a subagent so the logs stay out of the main context:
- FastAPI: `cd app/api && uv venv && uv pip install -r requirements-dev.txt` (plus `requirements-agentic.txt` for the overlay), `cp .env.example .env`, `pytest -q`
- Node: `cd app/api && npm ci && cp .env.example .env && npm test`
- React: `cd app/web && npm ci && npm test`

Stack with no starter, or hackathon rules that forbid prior code: scaffold with the framework's official CLI
(for example `npm create vite@9.4.1`, always with an exact version), wire one passing smoke test, and copy the mock-switch pattern from the
nearest starter. After the run the retro proposes saving it as a new starter.

Delete what the idea does not need (for example the items panel) only after the demo path works.
Log the setup in `docs/decisions.md`. Done when every app test passes.
