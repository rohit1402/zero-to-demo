import fs from 'node:fs';
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';
import { config } from './config.js';

let db: DatabaseSync | undefined;

export function getDb(): DatabaseSync {
  if (db) return db;
  fs.mkdirSync(path.dirname(config.databasePath), { recursive: true });
  const fresh = !fs.existsSync(config.databasePath);
  db = new DatabaseSync(config.databasePath);
  if (fresh && fs.existsSync(config.seedPath)) db.exec(fs.readFileSync(config.seedPath, 'utf8'));
  return db;
}
