# Build-Instructions Database

**Private. For Robert's SQA only — nothing published, nothing shared.**

Aggregates every recorded instruction/order Robert gave for building the app, the website, the beta, and related systems — drawn from his daily logs (`~/memory/2026-09-14.md` … `~/memory/2026-09-29.md`) and `~/MEMORY.md`, as of September 29, 2026.

## File

- `build_instructions.sqlite3` (mode 600) — `PRAGMA integrity_check` = ok.

## Schema

`instructions(id, date, instruction_text, category, status, source)`

- **date** — the date the instruction was recorded (YYYY-MM-DD).
- **instruction_text** — Robert's verbatim words where the logs quote him; otherwise a faithful paraphrase, explicitly marked "(paraphrased)". Nothing invented.
- **category** — app/beta, website, database, SQA, security, book, ui/design, other.
- **status** — done, pending, blocked, superseded, or unclear. Statuses come only from explicit log evidence; "unclear" means the log neither confirms nor refutes completion.
- **source** — the log file and line the entry was drawn from (e.g. `memory/2026-09-18.md:784`).

## Contents (80 rows)

| Category | Rows |
|---|---|
| database | 19 |
| other | 14 |
| app/beta | 11 |
| security | 10 |
| website | 8 |
| ui/design | 8 |
| SQA | 8 |
| book | 2 |

| Status | Rows |
|---|---|
| done | 61 |
| pending | 7 |
| unclear | 5 |
| superseded | 5 |
| blocked | 2 |

Notes: Monopoly-level and other game builds are filed under `other` (no game category exists); Jira/sprint/SDLC operations sit under `other` or `SQA` by closest fit. The "blocked" pair: the declined "set security to always allow" order, and a destructive DB consolidation that was correctly never performed.

## Refresh

Re-run the extraction over the daily logs and rebuild when Robert issues new build orders. Statuses change only on his tap or on verified completion recorded in the logs — never by assumption.
