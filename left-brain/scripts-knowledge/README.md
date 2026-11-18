# Scripts Knowledge Pipeline

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

Robert's scripts knowledge database with a learning pipeline that feeds new LLM
models — applied workspace-wide (network scope), with a full test suite.

## Deliverables

| File | What it is |
|---|---|
| `scripts.sqlite3` | 42 scripts cataloged: path, language, purpose (from docstring/header), inputs/outputs (static scan), project area, verified flag |
| `learnings.sqlite3` | 30 durable learnings: standing rules, decisions, mistakes+fixes, conventions, facts — each with real source and date, nothing invented |
| `llm_feed.jsonl` | 72 self-contained context chunks (30 learnings + 42 script purposes), one JSON object per line with `text`, `category`, `source` — the ingestion-ready feed for new LLM models. No training happens here. |
| `test_suite.sqlite3` | 11 tests, all run for real against the pipeline functions: up (ingest/learn), down (feed), positive/negative/normal |

## Builders (repeatable)

- `build_scripts_db.py` — discovers `*.py`/`*.sh` (excludes venvs, node_modules, .git), parses purposes, writes `scripts.sqlite3`
- `build_learnings.py` — curated learnings (sourced from MEMORY.md, daily logs, project READMEs) → `learnings.sqlite3`
- `export_feed.py` — learnings + script purposes → `llm_feed.jsonl`; includes `validate_feed()` line-by-line validator
- `run_tests.py` — executes all 11 tests in temp sandboxes against the real pipeline functions and records results

Rebuild everything: `python3 build_scripts_db.py && python3 build_learnings.py && python3 export_feed.py && python3 run_tests.py`

## Test results: 11/11 PASS

- T01–T04 (up/ingest): valid script cataloged; malformed .py handled (unverified flag, no crash); binary garbage .sh handled (no crash); rebuild idempotent
- T05–T07 (up/learn): valid learning stored; empty statement raises ValueError (never silent); unknown date → 'unknown'
- T08–T11 (down/feed): valid chunks export with required fields; corrupt JSONL lines detected without crashing; feed line count == learnings + scripts rows; production DBs pass integrity_check

## Judgment calls

- The 4 pipeline builders catalog themselves in `scripts.sqlite3` — honest and self-documenting for a "whole workspace" survey.
- One script (`wave4-pull.sh`) has no readable header and is flagged `verified_flag=0` rather than guessed at.
- Learnings sources are stated verbatim (e.g. `memory/2026-09-16.md`); confidence is high only where the log is explicit.
- Encrypted backups (`*.enc`) and venv internals were excluded from the script survey by design.
