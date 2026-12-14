import 'dotenv/config';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const env = (name: string, fallback = ''): string => (process.env[name] ?? fallback).trim();

export const config = {
  port: Number(env('PORT', '8000')),
  databasePath: path.resolve(ROOT, env('DATABASE_PATH', 'data/app.db')),
  seedPath: env('SEED_PATH') || path.resolve(ROOT, '..', 'contract', 'seed.sql'),
  corsOrigins: env('CORS_ORIGINS', 'http://localhost:5173').split(',').filter(Boolean),
};
