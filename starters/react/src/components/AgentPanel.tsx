import { useState, type FormEvent } from 'react';
import { api, type AgentRun } from '../lib/api';
import { buttonClass, Card, inputClass } from './Card';
import { TraceViewer } from './TraceViewer';

export function AgentPanel() {
  const [input, setInput] = useState('');
  const [run, setRun] = useState<AgentRun | null>(null);
  const [busy, setBusy] = useState(false);

  async function go(e: FormEvent) {
    e.preventDefault();
    if (!input.trim()) return;
    setBusy(true);
    try {
      setRun(await api.runAgent(input.trim()));
    } finally {
      setBusy(false);
    }
  }

  return (
    <Card title="Agent">
      <form onSubmit={go} className="mb-3 flex gap-2">
        <input className={inputClass} value={input} onChange={(e) => setInput(e.target.value)} placeholder="Give the agent a task" aria-label="Agent task" />
        <button className={buttonClass} disabled={busy}>{busy ? 'Running' : 'Run'}</button>
      </form>
      {run && (
        <>
          <p className="mb-3 rounded-lg bg-slate-100 px-3 py-2 text-sm">{run.output}</p>
          <TraceViewer trace={run.trace} />
        </>
      )}
    </Card>
  );
}
