-- Shared seed data for every backend starter. Replace the rows with ones that fit the event's idea.
CREATE TABLE IF NOT EXISTS items (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS documents (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  body TEXT NOT NULL,
  embedding TEXT
);

INSERT INTO items (title, description) VALUES
  ('Demo item one', 'Seed row so the demo has data from minute one.'),
  ('Demo item two', 'Swap these for realistic rows that match the idea.'),
  ('Demo item three', 'Judges notice realistic data more than extra features.');

INSERT INTO documents (title, body) VALUES
  ('Getting started', 'The app runs locally with one command and every external call has a mock switch.'),
  ('Demo path', 'The demo script lists the exact steps judges will see. Build that path first.'),
  ('Freeze rule', 'At 75 percent of the clock, code freezes and unfinished extras are switched off.');
