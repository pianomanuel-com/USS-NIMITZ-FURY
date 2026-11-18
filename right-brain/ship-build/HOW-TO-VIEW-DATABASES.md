# How to look at the databases — three ways, easiest first

## 1. The viewer page (zero install) — start here
Open this file in any browser (double-click it):
`~/workspace/ship-build/db-viewer.html`
Tabbed, read-only views of the crew, requirements, templates, mission-ops, and patient-guidance databases. No server, no setup.

## 2. DB Browser for SQLite (full power, free)
For real SQL queries, sorting, and editing:
- Mac: `brew install --cask db-browser-for-sqlite`
- Or download: https://sqlitebrowser.org/dl/#macos
- Then: File → Open Database → pick any `.sqlite3` file under `~/workspace/game-data/`.

## 3. sqlite3 in the terminal (quick lookups)
```bash
sqlite3 ~/workspace/game-data/crew/crew.sqlite3 "SELECT name, rank FROM crew_members;"
sqlite3 ~/workspace/game-data/mission-ops/mission_ops.sqlite3 "SELECT * FROM demo_requests;"
```

**Private databases** (contacts, health, private books) are locked to mode 600 and are never in the shareable zip. You can open them the same three ways — they're just yours alone.
