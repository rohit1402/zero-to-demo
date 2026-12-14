import cors from 'cors';
import express, { type NextFunction, type Request, type Response } from 'express';
import { config } from './config.js';
import { getDb } from './db.js';
import { providerName } from './llm/index.js';
import { ai } from './routes/ai.js';
import { items } from './routes/items.js';

export function createApp() {
  getDb();
  const app = express();
  app.use(cors({ origin: config.corsOrigins }));
  app.use(express.json());

  const features = ['ai', 'items'];
  app.get('/api/health', (_req, res) => {
    res.json({ status: 'ok', backend: 'node', llm_provider: providerName(), features });
  });
  app.use('/api', items, ai);

  app.use((err: Error, _req: Request, res: Response, _next: NextFunction) => {
    console.error(err);
    res.status(500).json({ detail: err.message });
  });
  return app;
}
