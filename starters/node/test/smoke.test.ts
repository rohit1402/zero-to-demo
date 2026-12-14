import os from 'node:os';
import path from 'node:path';
import fs from 'node:fs';
import request from 'supertest';
import { beforeAll, describe, expect, it } from 'vitest';

process.env.LLM_PROVIDER = 'mock';
process.env.DATABASE_PATH = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'z2d-')), 'test.db');

let app: import('express').Express;
beforeAll(async () => {
  app = (await import('../src/app.js')).createApp();
});

describe('shared API contract', () => {
  it('health', async () => {
    const res = await request(app).get('/api/health');
    expect(res.body).toMatchObject({ status: 'ok', backend: 'node', llm_provider: 'mock' });
  });

  it('items are seeded and can be created', async () => {
    expect((await request(app).get('/api/items')).body.length).toBeGreaterThanOrEqual(3);
    const created = await request(app).post('/api/items').send({ title: 'New' });
    expect(created.status).toBe(201);
    expect((await request(app).get(`/api/items/${created.body.id}`)).status).toBe(200);
    expect((await request(app).get('/api/items/99999')).status).toBe(404);
  });

  it('mock chat', async () => {
    const res = await request(app).post('/api/ai/chat').send({ messages: [{ role: 'user', content: 'hi' }] });
    expect(res.body).toEqual({ reply: '[mock] You said: hi', provider: 'mock' });
  });

  it('mock stream', async () => {
    const res = await request(app).post('/api/ai/stream').send({ messages: [{ role: 'user', content: 'hi' }] });
    expect(res.text).toContain('[DONE]');
  });
});
