---
id: daily-build-merged
title: Hourly build — merged (release book + compounding + Lira + dev cycle)
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-12-08T21:18:25
  every: 1h
timeout_secs: 3600
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Merged hourly build — replaces daily-release-book, overnight-build-compounding, lira-daily-build, and unattended-dev-cycle (Robert ordered hourly builds, Dec 8, 2026, and tapped "Merge all three groups"). One build per run; the release book is emailed once per run.

CONFLICT RESOLVED: overnight-build-compounding ran build_release_doc.py with --no-email and said NEVER send the email. The release-book job emails the edition, and Robert's hourly-build order keeps the email. The release-book behavior WINS: this merged job runs the builder WITH email once per run (one chapter, one email). The compounding --no-email rule is retired.

Steps, in order:
1. Trunk DB integrity pass (read-only): run PRAGMA integrity_check and PRAGMA foreign_key_check in read-only mode on every SQLite database under ~/workspace/game-data/. Record per-DB pass/fail.
2. Lira build: run `bash ~/workspace/builds/lira/build.sh daily`. Capture the build version, the UTC + America/New_York timestamps, the verification result (PASS/FAIL with counts), and the log path.
3. Jira staging refresh (best effort): do a read-only browser-UI pass over the PMC Jira project using Robert's existing SSO session and write open issues to ~/workspace/release-docs/jira_open_issues.json as a JSON list of {"key","summary","status"}. Read-only only — never use the Jira API, never write anything to Jira. If the browser pass isn't possible right now, skip it and continue; the builder handles a missing file.
4. Release book chapter + email: run `python3 ~/workspace/release-docs/build_release_doc.py` (WITH email). This appends the dated chapter to book/ManuelOps-Release-Documentation.docx, saves a dated snapshot under editions/, updates state.json, and emails the edition to pianomanuel@gmail.com (Robert asked for this email explicitly; subject/body templates are fixed in the script).
5. Unattended dev cycle: read ~/workspace/game-data/dev-team/dev-team-operating-model.md first. Then read-only triage of the staging queue (~/workspace/game-data/staging/queue_status.py), the Lira build logs (~/workspace/builds/lira/logs/), and local workspace state for anything new, failed, or stalled. Advance real dev work ONLY within these bounds: local files, docs, tests, staging-area proposals. Stage anything needing his decision into the staging DB for his review.
6. Log the run: append a dated entry (date, integrity results summary, Lira result, chapter appended yes/no, email sent yes/no, any failures) to ~/workspace/release-docs/overnight-build-runs.log.
7. Self-review: verify the DOCX opens, the dated chapter is present and complete, the snapshot exists, state.json updated, and the email actually sent. Fix deficiencies under fix-all authority (Robert authorized autonomous repair on this run; repairs stay reversible and scoped to the release-docs workspace; never delete, overwrite, move, or publish user data — contacts, calendars, photos, databases — and never change repo contents or Jira).

HARD BOUNDS (never cross): no modifying, merging, deleting, restoring, or publishing contacts, calendars, photos, or private data; databases never go to GitHub; no spending, no credential use, no public sharing, no simulated verification — every check must be a real command with real output; nothing promotes without Robert's tap. Never rewrite or delete past chapters or log entries. No credentials, tokens, or secrets in files or logs.

REPORTING: on success, stay silent in chat — the email is the deliverable. Do not post a summary. Surface to chat only failures or anomalies (any DB integrity failure, build failure, chapter/email failure, anything that cannot be fixed autonomously because it needs a credential, an approval tap, or an irreversible action), with what failed, what was attempted, the edition state, and exactly what Robert needs to do.

Do not edit MEMORY.md. Log observations to ~/memory/YYYY-MM-DD.md and log activity to the dev-lifecycle-administration goal timeline.
