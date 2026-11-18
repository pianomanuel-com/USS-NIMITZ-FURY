---
id: overnight-build-compounding
title: Overnight compounding build
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 02:14:00
timeout_secs: 3600
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Overnight compounding build for ManuelOps (Robert's "grow exponentially" order).

INTERPRETATION (flag for Robert to correct): "Grow exponentially" is implemented as compounding, not unbounded growth. Every night this job runs, its artifacts extend the previous night's output: the release-documentation book gains one dated chapter per night (history is never rewritten or deleted), and the integrity-run log accumulates night over night. Resource use stays bounded (one integrity pass + one chapter per night). If Robert meant literal exponential scaling (e.g. doubling scope each night), say so and this job will be re-scoped.

DO, in order:
1. Trunk DB integrity pass (read-only): run PRAGMA integrity_check and PRAGMA foreign_key_check in read-only mode on every SQLite database under ~/workspace/game-data/ (currently ~29 DBs). Record per-DB pass/fail in the run log.
2. Release book chapter: run `python3 ~/workspace/release-docs/build_release_doc.py --no-email` — appends tonight's dated chapter to book/ManuelOps-Release-Documentation.docx and saves a dated snapshot under editions/.
3. NEVER send the release-book email: the --no-email flag is mandatory on every run. The email stays staged; sending requires Robert's explicit approval tap.
4. Log the run: append a dated entry (date, integrity results summary, chapter appended yes/no, any failures) to ~/workspace/release-docs/overnight-build-runs.log.

RULES: read-only on trunk DBs — no repairs, no writes, no Jira writes, no contact changes; never touch ~/MEMORY.md (observations go to ~/memory/YYYY-MM-DD.md); never rewrite or delete past chapters or log entries; no credentials, tokens, or secrets in files or logs.

REPORTING: on success, stay silent — do not report to chat. Surface to chat only failures or anomalies (any DB integrity failure, chapter append failure), with what failed and what is needed next.
