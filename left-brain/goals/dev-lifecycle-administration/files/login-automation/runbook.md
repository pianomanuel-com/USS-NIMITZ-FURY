# Login automation runbook

Owner: Robert Manuel. Standing rule (set 2026-09-16): **if one login fails, stop that process immediately and move to the next card.** No retries, no credential re-entry, no lockout risk. Check-only: verify existing sessions, never submit login forms.

## Cards (accounts)

| # | Card | Check URL | Pass = |
|---|------|-----------|--------|
| 1 | GitHub | https://github.com/settings/profile | Profile page loads signed in as pianomanuel |
| 2 | Atlassian Jira | https://pianomanuel.atlassian.net/jira/software/projects/PMC/boards/37/backlog | PMC backlog visible |
| 3 | Google | https://myaccount.google.com/ | Account page signed in as pianomanuel@gmail.com |
| 4 | Microsoft | https://onedrive.live.com/ | File view visible (not marketing page) |

Out of scope: Apple Account (locked for security reasons — do not attempt).

## Procedure per card
1. Navigate to the check URL.
2. If signed in → record PASS, move to next card.
3. If signed out / expired / error → record FAIL with the reason, **stop that card**, move to next card. Do not attempt sign-in.

## Reporting
- Per-card PASS/FAIL with reason. Failures are reported to Robert; sign-in recovery is his step (takeover) or a fresh session task.
- This runbook is the repeatable definition — any agent run follows it exactly.
