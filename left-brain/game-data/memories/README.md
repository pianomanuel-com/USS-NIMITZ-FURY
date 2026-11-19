# memories — the beta's memory database

`memories.sqlite3` (file perms 600).

## Schema

- `memories(id INTEGER PRIMARY KEY, title TEXT, body TEXT, happened_on TEXT, source TEXT)` —
  top-level memories.
- `sub_memories(id INTEGER PRIMARY KEY, memory_id INTEGER REFERENCES memories(id), title TEXT, body TEXT)` —
  smaller moments belonging to a memory.
- `dreams(id INTEGER PRIMARY KEY, title TEXT, body TEXT, dreamed_on TEXT)` — dreams.
- `ai_requests(id INTEGER PRIMARY KEY, requester TEXT, kind TEXT, proposed_title TEXT, proposed_body TEXT,
  status TEXT DEFAULT 'pending', decided_by TEXT, decided_at TEXT)` —
  requests by AIs to create their own memories/proposals. **Nothing auto-approves:
  every request stays `pending` until Robert's tap sets it approved or declined,
  recorded in `decided_by` / `decided_at`.**

## Seed sources (2026-09-29)

- 10 memories copied **verbatim** from `~/workspace/site-database/site.db`
  (themselves Robert's own words from `my_life_2026.docx`). Source field cites
  site.db; `happened_on` left NULL where no date is known — not guessed.
- `sub_memories` and `dreams` start empty, awaiting Robert.
- One `ai_requests` row: a **pending** example from requester "Eve" proposing a
  memory about the night the ship was named USS Phoenix Ascendant. Status is
  `pending`; it becomes real only on Robert's approval.

## Rules

- Every public sentence about Robert comes from him. AI-proposed content is
  staged in `ai_requests`, never inserted silently.
- No PHI (none exists — keep it that way). No invented facts.
- Integrity: `PRAGMA integrity_check` and `foreign_key_check` = clean (verified at build).
