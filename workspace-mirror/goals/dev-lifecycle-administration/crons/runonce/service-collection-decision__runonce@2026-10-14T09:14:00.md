---
id: service-collection-decision
title: Service Collection trial — pre-lapse verification
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: runonce
  timezone: America/New_York
  at: 2026-10-14T09:14:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Pre-lapse verification for the Atlassian Service Collection Premium trial. STANDING ORDER (Robert, Oct 13, 2026, ~9:30 PM EDT): KILL ALL ATLASSIAN BILLING — free versions only; the sales outreach is just marketing. On Oct 13 he had Eve reply to the Atlassian sales rep (ticket GROWTH-3477195) closing the quote inquiry and declining all paid plans, trial conversions, and sales follow-up. The Oct 8, 2026 verdict (full writeup at ~/workspace/your_files/Atlassian-Trial-Verdict-2026-10-08.docx) is LET BOTH TRIALS LAPSE — no payment method on file, so the trial simply deactivates Oct 17, 2026 rather than charging the USD 48.24/mo (1 agent). This run does NOT re-ask the keep/lapse question; it verifies the kill is clean.

Do a check-only read of his Atlassian billing via his saved Jira/Atlassian SSO browser session (the same path used for the Oct 8 live billing check). Verify: (1) Service Collection Premium (Jira Service Management Premium + Customer Service Management Premium) still shows the trial ending Oct 17, 2026 and lapsing to Free (not converting); (2) still no payment method on file; (3) the "Jira Product Discovery Standard, 1 paid seat" usage row flagged in the verdict — confirm it lapses with the rest and would not charge; (4) no new paid subscription or trial was started (e.g., anything the sales rep set up).

NEVER submit any billing form, add a payment method, change plans, or cancel anything. Check-only reads.

Report to the main chat: if everything matches (trials lapsing, no payment method, nothing paid), one short confirmation line only. If anything differs — a payment method was added, an end date moved, any line would charge, or a new paid plan/trial appeared — escalate immediately with the specifics. This is a runonce; nothing to reschedule afterward.
