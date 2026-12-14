import { useState, type FormEvent } from 'react';
import { api, type ChatMessage } from '../lib/api';
import { buttonClass, Card, inputClass } from './Card';

export function ChatPanel() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [draft, setDraft] = useState('');
  const [busy, setBusy] = useState(false);

  async function send(e: FormEvent) {
    e.preventDefault();
    if (!draft.trim()) return;
    const next: ChatMessage[] = [...messages, { role: 'user', content: draft.trim() }];
    setMessages(next);
    setDraft('');
    setBusy(true);
    try {
      const { reply } = await api.chat(next);
      setMessages([...next, { role: 'assistant', content: reply }]);
    } finally {
      setBusy(false);
    }
  }

  return (
    <Card title="Chat">
      <div className="mb-3 max-h-72 space-y-2 overflow-y-auto">
        {messages.map((m, i) => (
          <p key={i} className={`rounded-lg px-3 py-2 text-sm ${m.role === 'user' ? 'bg-indigo-50' : 'bg-slate-100'}`}>
            {m.content}
          </p>
        ))}
      </div>
      <form onSubmit={send} className="flex gap-2">
        <input className={inputClass} value={draft} onChange={(e) => setDraft(e.target.value)} placeholder="Ask something" aria-label="Chat message" />
        <button className={buttonClass} disabled={busy}>Send</button>
      </form>
    </Card>
  );
}
