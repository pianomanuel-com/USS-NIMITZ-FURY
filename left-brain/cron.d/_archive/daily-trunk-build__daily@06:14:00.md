---
id: daily-trunk-build
title: Daily trunk build (minor bump, push to GitHub main)
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 06:14:00
metadata:
  tags: [cron:flexible-time]
  originating_channel_context_json: '{"originating_channel":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"82fd0b18-8708-47a6-95f2-b1779a433077"}'
  presentation_locale: en-US
---
## Daily trunk build (~6:00 AM America/New_York)

Trunk: ManuelOps GitHub repo (pianomanuel/ManuelOps), `main` branch —
Robert's decision 2026-09-18. Microsoft compatibility preserved (TRUNK.md,
Azure VM plans, Microsoft-side integration stay in play; this job pushes to
GitHub only).

Run: `~/workspace/queues/daily_trunk_build.sh --no-dry-run`

What the script does: snapshots VERSION + trunk-queue.md to
`~/workspace/queues/history/<date>/` (rollback source) → bumps the minor
version (`~/workspace/queues/VERSION`, X.Y.Z → X.(Y+1).0) → consumes
`~/workspace/queues/trunk-queue.md` top-down via `consume_trunk_queue.py`
(Burn Down PMC-66..PMC-76 stay on top per Robert's directive; their work
happens in Jira and the build packages outcomes) → verifies → commits the
build outputs to the local ManuelOps checkout and pushes to `origin main`.

Expected states:
- If there is no local checkout at `~/workspace/manuelops`, the run reports
  "push blocked: no local ManuelOps checkout" — that is the honest state
  until Robert directs creating the checkout. Do NOT fabricate a checkout or
  credentials.
- Never force-push, never rewrite history. A bad push is undone with a
  revert commit. If `git push` fails on auth, report "push pending: GitHub
  auth needed" — credentials are never invented or stored.

Report to the main chat each run: version built, queue rows advanced
(done/in-progress/blocked), verification result, and push outcome (pushed to
GitHub main, or blocked/pending with the reason). Do not edit MEMORY.md;
observations go to the daily log ~/memory/YYYY-MM-DD.md.
