# Conversation import — manual backfill of real exports (2026-10-11T02:25Z)

Operator: Eve (subagent). Scope: `conversations.sqlite3` ONLY. Nothing else touched.

## Files staged
Copied (never moved) from `~/workspace/user/files/` into `~/workspace/user/inbox/`:
- `Grok_3_dj3u.html` (1,189,426 bytes, Sep 20)
- `Chief-of-Staff-Chat-Export-part1-to-2026-09-14.md` (371,956 bytes, Oct 10)
Originals untouched in `user/files/`.

## Importer run
`python3 import_conversations.py` (from `import-pipeline/`):
- 6 test JSON files: already imported, skipped by SHA-256 dedup (no changes).
- `Chief-of-Staff-Chat-Export-part1-to-2026-09-14.md`: imported as source `pasted`,
  1 conversation, but the stock importer stored the whole 372 KB file as ONE
  message — message structure lost.
- `Grok_3_dj3u.html`: NOT handled by the importer (it only reads `*.zip`,
  `*.json`, `*.md`). See below.

## Markdown re-parse (speaker turns)
The stock "pasted" behavior was replaced with a proper per-turn parse
(`markdown-speaker-turns-v1`, script kept at `/tmp/parse_chief_of_staff.py`):
- Header format: `**Speaker** (Day Mon DD YYYY, HH:MM AM/PM ET)` plus two variants:
  `**Speaker** asked (ts): <inline question>` and `**Speaker** sent a file (ts): <hash>`.
- 1,614 turns parsed; 1,579 messages stored (35 exact-duplicate texts collapsed
  by the UNIQUE(conversation_id, text_hash) constraint, e.g. repeated "Ok").
- Senders normalized to `robert` / `chief_of_staff`; timestamps ISO-8601 EDT
  (`-04:00`; file spans Aug 28–Sep 14 2026, all daylight time).
- 132 bold `**label**` line-starts inside message bodies were correctly NOT
  treated as speaker headers (they carry no timestamp).
- The crude 1-message row was deleted; conversation title set to
  "Chief of Staff (Grok Bot) chat export, part 1 — Aug 28 to Sep 14, 2026".
- Spot checks: first three messages (correct speakers/text/timestamps),
  an `asked` variant, and a `sent a file` variant all parse correctly.
- Re-running the parser is idempotent (INSERT OR IGNORE).

## Grok_3_dj3u.html — deliberately SKIPPED
This file is NOT a conversation export. It is a "Save Page" snapshot of the
grok.com homepage (`<!-- saved from url=(0017)https://grok.com/ -->`):
3,730 visible characters of sidebar/nav plus cookie-consent boilerplate, no
conversation messages. Importing it would pollute the DB with nav chrome.
Useful residue: its sidebar lists Robert's Grok chat titles (e.g. "The Main
Thing", "TTS", "Jira Kanban Board Link", "ManuelOps Setup: Grok-Gemini-Meta
Handoff", "Eve's Surrender Practice Instruction") — an inventory for future
real exports via grok.x.ai → Settings → Data Controls → Download your data
(the format the pipe actually reads: `export_data/**/prod-grok-backend.json`).

## Final per-source totals
| source   | conversations | messages |
|----------|---------------|----------|
| chatgpt  | 2             | 3        |
| claude   | 1             | 2        |
| deepseek | 1             | 2        |
| gemini   | 1             | 2        |
| generic  | 1             | 2        |
| grok     | 1             | 2        |
| pasted   | 1             | 1,579    |
| TOTAL    | 8             | 1,592    |

`PRAGMA integrity_check` → ok. DB: `~/workspace/import-pipeline/conversations.sqlite3`.

## Notes / follow-ups for Robert
- Only TEST data existed before this run; the real Grok/ChatGPT/Claude/Meta
  exports have never been dropped in the inbox. The next real Grok data export
  (ZIP from Data Controls) will import automatically.
- `~/workspace/ai-assistant/ai.sqlite3` (`chat_logs`, currently 0 rows) was
  deliberately NOT touched per task scope.
