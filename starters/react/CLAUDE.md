# React frontend

Vite, React 19, TypeScript, Tailwind 4. Talks to either backend through `src/lib/api.ts` (shared contract).

- Node 22.23.5 (`.nvmrc`). Exact versions only (`.npmrc` has `save-exact`).
- Setup: `npm ci`
- Run: `npm run dev` (port 5173, proxies `/api` to `VITE_API_TARGET`, default `http://localhost:8000`)
- Test: `npm test` (Vitest). E2E: `npx playwright install chromium` once, then `npm run e2e -- --trace off`.
  The e2e test mocks `/api` in the browser, so it needs no backend. `PW_CHROMIUM_PATH` points it at an installed Chromium instead.
- Build: `npm run build`
- Deploy (free tier): Vercel or Netlify, build `npm run build`, output `dist`, rewrite `/api/*` to the backend URL

Rules
- Panels show for the features `/api/health` reports. The trace viewer is `src/components/TraceViewer.tsx`.
- The e2e smoke test mocks `/api`; the tester extends it to follow `docs/demo-script.md`.
