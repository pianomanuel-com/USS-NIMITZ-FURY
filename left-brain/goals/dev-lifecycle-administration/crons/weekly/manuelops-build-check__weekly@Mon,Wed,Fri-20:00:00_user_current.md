---
id: manuelops-build-check
title: ManuelOps Build Check
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: weekly
  timezone: '@user.current'
  time: 20:00:00
  dow: [Mon, Wed, Fri]
metadata:
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
ManuelOps Build Check (Eve has taken over this check from Grok as of 2026-09-18):

1. Check the pianomanuel.com beta site status: verify the site is reachable and the latest deployed build loads correctly.
2. Check the Google Drive mirror: verify the expected project mirrors/backups are present and current.
3. Review SQA status: check ~/workspace/goals/dev-lifecycle-administration/ for open issues, recent test results, and any failing checks.
4. If anything is broken, stale, or missing, note exactly what and what the fix path is. If all is green, say so briefly.
5. Append brief run observations to ~/memory/YYYY-MM-DD.md (do not edit MEMORY.md).
6. Report completion through the final message; do not send Robert any extra chat messages about it unless something is broken and needs his action.
