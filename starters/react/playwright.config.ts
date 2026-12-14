import { defineConfig } from '@playwright/test';

// The smoke test mocks /api in the browser, so it needs no backend running.
export default defineConfig({
  testDir: 'e2e',
  use: {
    baseURL: 'http://localhost:5173',
    trace: 'off',
    // Optional: point at an already installed Chromium instead of `npx playwright install chromium`.
    launchOptions: { executablePath: process.env.PW_CHROMIUM_PATH || undefined },
  },
  webServer: { command: 'npm run dev -- --port 5173 --strictPort', url: 'http://localhost:5173', reuseExistingServer: true },
});
