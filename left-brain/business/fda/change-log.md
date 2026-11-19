# Change Log — FDA-Style Package Scope

> **DOCUMENTATION ONLY. This is an internal design-history-style record.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or approved,
> and nothing in this log claims otherwise.**

All timestamps UTC. Newest first. Events mirror `~/workspace/game-data/audit/audit.sqlite3`,
which is the **system of record** — where this log and the audit DB differ, the audit DB wins.

| UTC | Event |
|---|---|
| 2026-09-30T05:25Z | Robert ordered "all missing general documentation for a FDA approval and hospital two-way MCS" (documentation only). Added: gap-analysis-2026-09-30.md (inventory of the package, 11 general submission gaps, two-way MCS gaps, honest limits statement), two-way-mcs-device-description.md (DRAFT — "two-way MCS" is Robert's term, interpreted as hospital two-way messaging for the patient beta; needs his confirmation), software-requirements-outline.md (DRAFT SRS outline, REQ-101…REQ-901 placeholders, all verification PLANNED). Still owed: beta test cases and test docs in Zephyr (pending Robert's three decision calls); H-03, H-09, H-10 decisions; regulatory-counsel call on device-vs-non-device. Nothing filed; no clearance claimed. |
| 2026-09-29T18:56Z | Care-products risk documentation set written (documentation only): risk-management-plan.md, hazard-analysis.md (13 hazards; H-03 confirm-step choice and H-09/H-10 Critical residual risks need Robert's explicit call), intended-use.md (with non-indications), software-safety-classification.md (S-01=A, S-02=A, S-03=B, S-04=C; yellow-path chat unclassified/not built), device-classification-rationale.md (all non-device; break-glass UI borderline Class I if ever regulated — not a regulatory determination), traceability-matrix.md (verification PLANNED, not performed, except H-04 schema read). Scope: Class II risk level and below. Yellow-path chat out of scope (future wiring). Session work log: session-2026-09-29/work.log. |
| 2026-09-19T02:30Z | SDLC master rebuilt; `jira-standup-briefing` cron corrected to Mon/Wed/Fri schedule; `weekly-pmc-sprint` auto-sprint cron disabled (sprint starts are Robert's call only). |
| 2026-09-19T02:29Z | Robert ordered the full SDLC package: recreate + start SDLC, unattended builds, all help docs, FDA-style paperwork package (documentation only), new append-only trunk "audit" database, DRAFT-only email to Maggie (sending requires his approval tap). |
| 2026-09-19T02:26Z | `daily-trunk-build` cron registered (daily ~6:14 AM ET, first run Sat 2026-09-19); known limit: no local checkout, push steps will report "push blocked: no local checkout". |
| 2026-09-19T02:25Z | 50 change requests drafted (CR-14 linked to existing PMC-67 instead of duplicated); trunk, non-trunk, and bug-kill queues created; `weekly-bug-kill-triage` cron registered (Fri 4:00 PM ET, first run 2026-09-25). |
| 2026-09-19T02:23Z | Workspace backup archive created: `workspace-backup-2026-09-19T022231Z.tar.enc` — end-to-end encrypted, Robert holds the key. |
| 2026-09-19T02:20:46Z | PHI package + doctor portal completed. PHI database: **0 real PHI** present (honest); 3 synthetic rows masked with AES-256-GCM (verified); BOGUS dataset stamped: 28 patients / 60 encounters / 25 consents, 0 real rows, purge/swap path proven. Portal built as private demo shell, never publicly shared. |
| 2026-09-19T02:20:46Z | HIPAA-compliance database created: 10 DRAFT policies (0 approved); incident, training, vendor, and risk tables honestly empty; Compliance Officer working role spec written (reports to Robert, not a real employee). |
| 2026-09-19T02:19:57Z | PMC-77 "AI Exchange — Concentric Circles of Joy" verified childless and permanently deleted per Robert's kill order. Net effect on open-issue counts: zero. |
| 2026-09-19T02:19Z | Robert ordered "kill unnecessary epic" — the in-flight AI Exchange Jira creation was stopped; PMC-77 flagged for deletion. |
| 2026-09-19T02:18Z | Epic PMC-77 "AI Exchange — Concentric Circles of Joy" created in Jira project PMC (later deleted, see above). |
