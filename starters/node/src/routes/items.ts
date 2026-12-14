import { Router } from 'express';
import { getDb } from '../db.js';

export const items = Router();

items.get('/items', (_req, res) => {
  res.json(getDb().prepare('SELECT * FROM items ORDER BY id').all());
});

items.get('/items/:id', (req, res) => {
  const row = getDb().prepare('SELECT * FROM items WHERE id = ?').get(Number(req.params.id));
  if (!row) return void res.status(404).json({ detail: 'Item not found' });
  res.json(row);
});

items.post('/items', (req, res) => {
  const { title, description = '' } = req.body ?? {};
  if (typeof title !== 'string' || !title.trim()) return void res.status(422).json({ detail: 'title is required' });
  const result = getDb().prepare('INSERT INTO items (title, description) VALUES (?, ?)').run(title, String(description));
  res.status(201).json(getDb().prepare('SELECT * FROM items WHERE id = ?').get(Number(result.lastInsertRowid)));
});
