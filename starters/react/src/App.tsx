import { useEffect, useState } from 'react';
import { AgentPanel } from './components/AgentPanel';
import { ChatPanel } from './components/ChatPanel';
import { ItemsPanel } from './components/ItemsPanel';
import { api, type Health } from './lib/api';

/** Panels appear for the features the backend reports, so one frontend fits every backend variant. */
export default function App() {
  const [health, setHealth] = useState<Health | null>(null);
  const [error, setError] = useState('');

  useEffect(() => {
    api.health().then(setHealth).catch((e: Error) => setError(e.message));
  }, []);

  const has = (feature: string) => health?.features?.includes(feature) ?? false;

  return (
    <main className="mx-auto max-w-3xl space-y-6 p-6">
      <header className="flex items-baseline justify-between">
        <h1 className="text-2xl font-bold">zero-to-demo</h1>
        {health && (
          <span className="text-xs text-slate-500">
            {health.backend} · LLM: {health.llm_provider}
          </span>
        )}
      </header>
      {error && <p className="rounded-lg bg-red-50 p-3 text-sm text-red-700">Backend not reachable: {error}</p>}
      {health && (
        <>
          {has('agent') && <AgentPanel />}
          {has('ai') && <ChatPanel />}
          {has('items') && <ItemsPanel />}
        </>
      )}
    </main>
  );
}
