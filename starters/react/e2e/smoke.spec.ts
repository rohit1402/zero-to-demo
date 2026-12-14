import { expect, test } from '@playwright/test';

// Demo-path smoke test. The tester agent extends this to follow docs/demo-script.md step by step.
test('demo path: agent run shows a trace', async ({ page }) => {
  await page.route('**/api/health', (r) =>
    r.fulfill({ json: { status: 'ok', backend: 'fastapi', llm_provider: 'mock', features: ['items', 'ai', 'agent'] } }),
  );
  await page.route('**/api/items', (r) => r.fulfill({ json: [] }));
  await page.route('**/api/agent/run', (r) =>
    r.fulfill({
      json: {
        output: 'Here is what I found.',
        trace: [
          { type: 'model', agent: 'assistant', input: [{ name: 'web_search' }] },
          { type: 'tool_call', name: 'web_search', input: { query: 'tips' } },
          { type: 'final', output: 'Here is what I found.' },
        ],
      },
    }),
  );
  await page.goto('/');
  await page.getByLabel('Agent task').fill('find hackathon tips');
  await page.getByRole('button', { name: 'Run' }).click();
  await expect(page.getByLabel('Agent trace')).toContainText('web_search');
});
