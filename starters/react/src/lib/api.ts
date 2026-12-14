/** Typed client for the shared API contract (starters/contract/openapi.yaml). */
export type Item = { id: number; title: string; description: string; created_at: string };
export type Health = { status: 'ok'; backend: string; llm_provider: string; features?: string[] };
export type ChatMessage = { role: 'user' | 'assistant'; content: string };
export type TraceStep = {
  type: 'model' | 'tool_call' | 'tool_result' | 'handoff' | 'final' | 'error';
  agent?: string;
  name?: string;
  input?: unknown;
  output?: unknown;
  ms?: number;
};
export type AgentRun = { output: string; trace: TraceStep[] };

async function call<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`/api${path}`, {
    ...init,
    headers: { 'Content-Type': 'application/json', ...init?.headers },
  });
  if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);
  return res.json() as Promise<T>;
}

export const api = {
  health: () => call<Health>('/health'),
  items: () => call<Item[]>('/items'),
  createItem: (title: string, description = '') =>
    call<Item>('/items', { method: 'POST', body: JSON.stringify({ title, description }) }),
  chat: (messages: ChatMessage[], system?: string) =>
    call<{ reply: string; provider: string }>('/ai/chat', { method: 'POST', body: JSON.stringify({ messages, system }) }),
  runAgent: (input: string, agent?: string) =>
    call<AgentRun>('/agent/run', { method: 'POST', body: JSON.stringify({ input, agent }) }),
};
