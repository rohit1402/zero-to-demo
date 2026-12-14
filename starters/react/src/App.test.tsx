import { render, screen } from '@testing-library/react';
import { afterEach, expect, it, vi } from 'vitest';
import App from './App';
import { TraceViewer } from './components/TraceViewer';

afterEach(() => vi.restoreAllMocks());

function mockApi(features: string[]) {
  vi.spyOn(globalThis, 'fetch').mockImplementation(async (url) => {
    const path = String(url);
    const body = path.endsWith('/health')
      ? { status: 'ok', backend: 'fastapi', llm_provider: 'mock', features }
      : [{ id: 1, title: 'Seed item', description: '', created_at: '' }];
    return new Response(JSON.stringify(body), { status: 200 });
  });
}

it('shows panels for the features the backend reports', async () => {
  mockApi(['items', 'ai']);
  render(<App />);
  expect(await screen.findByText('Seed item')).toBeInTheDocument();
  expect(screen.getByText('Chat')).toBeInTheDocument();
  expect(screen.queryByText('Agent')).not.toBeInTheDocument();
});

it('renders a trace', () => {
  render(
    <TraceViewer
      trace={[
        { type: 'tool_call', name: 'web_search', input: { query: 'x' } },
        { type: 'final', output: 'done' },
      ]}
    />,
  );
  expect(screen.getByText('web_search')).toBeInTheDocument();
  expect(screen.getByText('done')).toBeInTheDocument();
});
