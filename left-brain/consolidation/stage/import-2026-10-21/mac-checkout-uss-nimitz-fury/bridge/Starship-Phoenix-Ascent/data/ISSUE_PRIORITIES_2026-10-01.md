# GitHub issue priorities — 2026-10-01

This is a provisional triage based on the issue titles supplied for review. Issue
bodies, states, and dependencies were not available, so the ordering should not be
treated as a verified execution plan.

| Priority | Issues | Suggested focus |
|---|---|---|
| P0 — Go-live path | #42, #47, #46, #45, #33 | Organize work around the 2026-10-10 go-live target. Tentatively sequence Alpha, DEV branch, and Beta, with BETA SQLite integrity/meta-key checks as a validation gate. Confirm dependencies before fixing this order. |
| P0 — Approval gate | #38 | Obtain the requested sign-off before MSSQL schema/load promotion. Do not assume approval or start a major schema/bulk-data change. |
| P1 — Operational tracking | #23, #13, #16–#22 | Consolidate TRK-015 bug intake and environment readiness across the referenced workspaces and tools. |
| P1 — Core surfaces and controls | #29, #34, #35, #36 | Clarify go-live scope for the website/app, events desk, key-clear registry, and player board/settings DB. Keep SEND blocked and avoid unapproved integrations. |
| P2 — Tracking and board improvements | #1, #3, #27 | Follow up on Jira/GitHub tracking, PCS rank-order copy, and the Jira roof check. |
| After go-live | #44, #39 | Schedule post-go-live work and the sprint retrospective after the launch path. |

