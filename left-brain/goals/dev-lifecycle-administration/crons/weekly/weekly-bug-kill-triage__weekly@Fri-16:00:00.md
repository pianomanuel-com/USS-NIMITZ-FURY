---
id: weekly-bug-kill-triage
title: Weekly bug-kill triage (Fridays 4pm ET)
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: weekly
  timezone: America/New_York
  time: 16:00:00
  dow: [Fri]
metadata:
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
## Weekly bug-kill triage (Fridays ~4:00 PM America/New_York)

Project: PMC (pianomanuel.atlassian.net). Goal: triage newly filed Bug-typed
issues and drive toward Robert's 100/week kill target.

Do this every run:
1. Read-only scan of Jira project PMC for Bug-typed issues created in the
   last 7 days (use the established read-only browser pattern via the Google
   SSO session; check-only — never submit a login form; if the session is
   expired, note it and continue with local state only).
2. Severity-sort new bugs (Highest/High first; security-relevant bugs jump the
   queue per the standing security directive: normalize inputs, rate-limit,
   session-only sensitive data, sandbox embeds).
3. Update `~/workspace/queues/bug-kill-queue.md`: add new rows as `triaged`,
   advance worked rows to `in-progress` → `killed` (or `deferred` with a
   reason — never silently), and append the week's numbers to the scoreboard.
4. Report to the main chat: bugs filed this week / killed / carried over vs
   the 100/week target. If zero bugs were filed, say so honestly — never
   invent bugs to hit the number.

Hard rules: NO Jira writes from this job — no creating, editing, transitioning,
or closing issues. Jira changes need Robert's direction. This job updates the
local queue file and reports only. Do not edit MEMORY.md; observations go to
the daily log ~/memory/YYYY-MM-DD.md.
