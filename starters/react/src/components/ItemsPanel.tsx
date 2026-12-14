import { useEffect, useState, type FormEvent } from 'react';
import { api, type Item } from '../lib/api';
import { buttonClass, Card, inputClass } from './Card';

export function ItemsPanel() {
  const [items, setItems] = useState<Item[]>([]);
  const [title, setTitle] = useState('');

  useEffect(() => {
    api.items().then(setItems).catch(console.error);
  }, []);

  async function add(e: FormEvent) {
    e.preventDefault();
    if (!title.trim()) return;
    const item = await api.createItem(title.trim());
    setItems((prev) => [...prev, item]);
    setTitle('');
  }

  return (
    <Card title="Items">
      <ul className="mb-3 space-y-1">
        {items.map((item) => (
          <li key={item.id} className="rounded-lg bg-slate-50 px-3 py-2 text-sm">
            <span className="font-medium">{item.title}</span>
            {item.description && <span className="text-slate-500"> · {item.description}</span>}
          </li>
        ))}
      </ul>
      <form onSubmit={add} className="flex gap-2">
        <input className={inputClass} value={title} onChange={(e) => setTitle(e.target.value)} placeholder="New item" aria-label="New item" />
        <button className={buttonClass}>Add</button>
      </form>
    </Card>
  );
}
