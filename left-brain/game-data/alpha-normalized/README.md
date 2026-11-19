# Alpha Normalization — USS Phoenix Ascendant beta (test only)

The alpha is pianomanuel.com: the single point of entry. Robert's standing
rule: **"Only accept normalized and packaged in secure containers."**

## What normalization means here

Raw staged content (memories, quotes) is validated and cleaned before the
alpha may consume it. Nothing dirty enters the container.

## The script

`normalize_alpha.py` — runnable, re-runnable (rebuilds output tables each run):

    python3 normalize_alpha.py

Inputs (read-only):
- `~/workspace/site-database/site.db` :: `memories`
- `~/workspace/quotes-book/quotes.sqlite3` :: `quotes`, IF it exists
  (currently absent — the run logs the skip honestly and continues)

Output: `alpha_normalized.sqlite3` (perms 600, integrity ok)
- `normalized_memories(id, title, body, happened_on, source,
  normalized_at, validator)` — clean rows only.
- `normalization_log(id, ts, source_table, rows_in, rows_out,
  rejected, notes)` — one row per source plus a run summary.

## Validation rules

1. Reject rows with empty title or empty body (after stripping).
2. Strip control characters (keep `\n` and `\t`; drop the rest).
3. Cap body at 5000 chars; truncation is noted in the log.
4. Every rejection is recorded in `normalization_log.notes` — rejections
   are never silent.

## Latest run (2026-09-29)

- Source: `memories` — rows in 10, rows out 10, rejected 0.
- Quotes skipped: quotes book not present yet.
- All 10 normalized rows verified byte-faithful to source (no control
  chars present, none needed truncation).
