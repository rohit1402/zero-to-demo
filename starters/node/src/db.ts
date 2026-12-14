import fs from 'node:fs';
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';
import { config } from './config.js';

let db: DatabaseSync | undefined;

/** Open the SQLite file, creating and seeding it from ../contract/seed.sql on first start. */
export function getDb(): DatabaseSync {
  if (db) return db;
  fs.mkdirSync(path.dirname(config.databasePath), { recursive: true });
  const fresh = !fs.existsSync(config.databasePath);
  db = new DatabaseSync(config.databasePath);
  if (fresh && fs.existsSync(config.seedPath)) db.exec(fs.readFileSync(config.seedPath, 'utf8'));
  return db;
}
