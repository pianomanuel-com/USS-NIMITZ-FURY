# Zephyr Beta Test Cases — Import Guide

**Status: DRAFT — nothing imported anywhere yet.** Files live in `~/workspace/zephyr-test-cases/`:
- `test-suite.md` — the readable 32-case suite (objectives, steps, expected results, traceability)
- `zephyr-scale-import.csv` — import-ready CSV for Zephyr

## Step 0 — The single tap Robert needs (trial activation)

The Zephyr **Standard** 30-day free trial was authorized Sep 29, 2026, but its
installation was **never proven complete** — the start-trial browser task was
accepted but returned no verified result, and the Zephyr trial email is sitting
**unopened in Gmail Trash**.

**Robert's one tap:** open that Zephyr trial email in Gmail (check Trash) and
click its **start-trial / activate** link. No payment is entered; the trial is
free for 30 days ($10/mo Standard only if he keeps it past ~Oct 29, 2026 —
that keep/cancel call is already on his calendar).

**Verify it's live:** in Jira (`pianomanuel.atlassian.net`) go to
**Apps → Your apps** — Zephyr should appear as **"Zephyr Essential"** and show
an active trial, not "Start trial".

## Step 1 — Import the CSV into Zephyr

1. In Jira: **Apps → Zephyr → Test Cases**.
2. Open the **import** function (⋯ menu → *Import test cases* / *Import from CSV*).
3. Upload `zephyr-scale-import.csv`.
4. Map columns as below (Zephyr's importer lets you map each CSV column to a field;
   accept the defaults where they already match).

### Column mapping

| CSV column | Zephyr field | Notes |
|---|---|---|
| Name | Test case name | Includes the case ID, e.g. `PB-001 — …`. Repeated names = steps of one case |
| Objective | Objective | Only on the first row of each case |
| Precondition | Precondition | Only on the first row of each case |
| Priority | Priority | Highest / High / Medium (matches Jira priorities) |
| Folder | Folder | Creates: `Patient Beta`, `Care Products`, `Two-Way MCS (provisional)` |
| Component | Component | Left blank — assign later if wanted |
| Labels | Labels | `DRAFT`, scope tag, REQ/H trace, `PROVISIONAL`, `BLOCKED` where applicable |
| Owner | Owner | Left blank — assign to testers later |
| Estimated Time | Estimated time | Rough per-case estimate |
| Test Script Step | Step | Numbered step text |
| Test Script Data | Test data | Synthetic-data notes (never real PHI) |
| Test Script Expected Result | Expected result | Per-step expectation |

5. Run the import; confirm **32 test cases** land in the three folders:
   - Patient Beta: **8** (PB-001…PB-008)
   - Care Products: **15** (CP-001…CP-015)
   - Two-Way MCS (provisional): **9** (MCS-001…MCS-009)

## Step 2 — What stays out of Zephyr for now

- **5 BLOCKED cases** import fine as drafts, but cannot be executed until Robert
  makes the calls: CP-004 (H-03 confirm-step), MCS-004 (escalation),
  MCS-005 (identity), MCS-006 (offline/queue), MCS-008 (retention).
- **All 9 MCS cases are PROVISIONAL** — the two-way MCS concept itself is
  unconfirmed. If Robert redefines MCS, these cases get rewritten.

## Evidence rule (applies to every executed case)

Each execution needs **both**: a screen recording (MP4, full procedure, no cuts)
**and** a written pass/fail log entry (timestamp, tester, build ID, result).
Synthetic data only — a single real name, number, or PHI value is an automatic FAIL.
