import type { TraceStep } from '../lib/api';

const STYLE: Record<TraceStep['type'], { label: string; color: string }> = {
  model: { label: 'Model', color: 'border-indigo-400 bg-indigo-50' },
  tool_call: { label: 'Tool call', color: 'border-amber-400 bg-amber-50' },
  tool_result: { label: 'Result', color: 'border-emerald-400 bg-emerald-50' },
  handoff: { label: 'Handoff', color: 'border-fuchsia-400 bg-fuchsia-50' },
  final: { label: 'Answer', color: 'border-slate-500 bg-white' },
  error: { label: 'Error', color: 'border-red-500 bg-red-50' },
};

function show(value: unknown): string {
  if (value === undefined || value === null || value === '') return '';
  if (Array.isArray(value) && value.length === 0) return '';
  return typeof value === 'string' ? value : JSON.stringify(value, null, 2);
}

/** Shows each agent step live in the demo: model turns, tool calls, results and handoffs. */
export function TraceViewer({ trace }: { trace: TraceStep[] }) {
  return (
    <ol className="space-y-2" aria-label="Agent trace">
      {trace.map((step, i) => {
        const style = STYLE[step.type];
        const input = show(step.input);
        const output = show(step.output);
        return (
          <li key={i} className={`rounded-lg border-l-4 px-3 py-2 text-sm ${style.color}`}>
            <div className="flex items-center gap-2 font-medium">
              <span>{style.label}</span>
              {step.name && <code className="rounded bg-white/70 px-1">{step.name}</code>}
              {step.agent && <span className="text-xs text-slate-500">{step.agent}</span>}
              {step.ms !== undefined && <span className="ml-auto text-xs text-slate-500">{step.ms} ms</span>}
            </div>
            {input && <pre className="mt-1 overflow-x-auto whitespace-pre-wrap text-xs text-slate-600">{input}</pre>}
            {output && <pre className="mt-1 overflow-x-auto whitespace-pre-wrap text-xs">{output}</pre>}
          </li>
        );
      })}
    </ol>
  );
}
