# React frontend

- Setup: `npm ci`. Run: `npm run dev` (proxies `/api` to `VITE_API_TARGET`, default `http://localhost:8000`)
- Test: `npm test`. E2E: `npm run e2e -- --trace off`, with `/api` mocked in the browser.
- The tester extends `e2e/smoke.spec.ts` to follow `docs/demo-script.md`.
