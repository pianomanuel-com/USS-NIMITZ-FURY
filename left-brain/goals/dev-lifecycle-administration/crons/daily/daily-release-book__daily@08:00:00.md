---
id: daily-release-book
title: Daily release-documentation book
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 08:00:00
timeout_secs: 1800
metadata:
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Daily release-documentation book for Robert Manuel.

Steps:
1. (Best effort) Refresh the Jira staging file: do a read-only browser-UI pass over the PMC Jira project using Robert's existing SSO session and write open issues to ~/workspace/release-docs/jira_open_issues.json as a JSON list of {"key","summary","status"}. Read-only only — never use the Jira API, never write anything to Jira. If the browser pass isn't possible right now, skip it and continue; the builder handles a missing file.
2. Fix-all authority: Robert has authorized autonomous repair on this run — do not prompt for permission. If something is broken or stale (a failed builder run, corrupt state.json, stale staging file, missing edition snapshot), fix it yourself and re-run. Repairs must stay reversible and scoped to the release-docs workspace; never delete, overwrite, move, or publish user data (contacts, calendars, photos, databases) and never change repo contents or Jira. Do not ask Robert for routine inputs — proceed on best-effort defaults.
3. Run: python3 ~/workspace/release-docs/build_release_doc.py — appends the dated chapter to the cumulative book (book/ManuelOps-Release-Documentation.docx), saves the dated edition snapshot under editions/, updates state.json, and emails the edition to pianomanuel@gmail.com. Robert asked for this daily email explicitly; the subject/body templates are fixed in the script.
4. Self-review: after the run, review the edition yourself — verify the DOCX opens, the dated chapter is present and complete, the snapshot exists, state.json updated, and the email actually sent. Fix any deficiency under the fix-all authority.
5. On success: stay silent in chat — the email is the deliverable. Do not post a summary.
6. If something cannot be fixed autonomously (needs a credential, an approval tap, or an irreversible action), say so plainly in the run's final message — what failed, what was attempted, the edition state, and exactly what Robert needs to do.

Do not edit MEMORY.md. Log observations to ~/memory/YYYY-MM-DD.md.
