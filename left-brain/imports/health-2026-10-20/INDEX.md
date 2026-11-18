# Health Records Pull — 2026-10-20

Pulled at Robert's order ("use all connectors also to pull my health records") through every
health connector. Raw responses are stored verbatim in one file per source; per-call pieces are
kept under `raw/`. Private data: workspace only, nothing sent or shared anywhere.

## Sources

### 1. HealthEx — CONNECTED → `healthex.json`
Medical records from his linked healthcare providers (records last updated at the source
2026-09-25). Category tools were paged backwards in 3-year windows per the connector protocol
(stop rule: two consecutive empty windows, or the 10-call cap).

| Category | Records | Windows checked |
|---|---|---|
| Conditions | 334 | 2005-10-14 → 2026-10-20 (7 calls) |
| Medications | 209 | 2005-10-14 → 2026-10-20 (7 calls) |
| Labs | 793 | 2008-10-15 → 2026-10-20 (6 calls) |
| Vitals | 167 | 2005-10-14 → 2026-10-20 (7 calls) |
| Visits | 231 | 1996-10-11 → 2026-10-20 (10 calls — protocol cap hit; the oldest window still held 3 records, so pre-1996 visits may exist) |
| Allergies | 1 | 2014-10-17 → 2026-10-20 (4 calls) |
| Immunizations | 8 | 2014-10-17 → 2026-10-20 (4 calls) |
| Procedures | 3 | 2017-10-18 → 2026-10-20 (3 calls) |
| Clinical notes | see below | — |

Clinical notes are not exposed as a bulk category on this server (the doc's `get_clinical_notes`
tool does not exist; the actual tool is `search_clinical_notes`, keyword search only). Seven
broad probe queries were run (assessment, examination, follow up, pain, sleep, surgery,
therapy), returning 803 matches in total and **254 distinct notes** after de-duplication by
resource ID. This is a probe sample, not a guaranteed-complete notes pull.

### 2. Apple Health (iPhone) — SYNCED DATA PRESENT → `apple-health.json`
- Synced store at pull time: daily-metrics 27,988 records, 2026-09-09 → 2026-10-20;
  sleep 10 sessions, 2026-09-10 → 2026-10-17; workouts 0.
- Pulled: daily metric rollups — 58 day-rows across 2 devices, 2026-09-09 → 2026-10-20
  (all observed field types: activity/energy, heart rate & HRV, audio exposure, body mass/BMI, etc.);
  sleep sessions — 10 records, 2026-09-10 → 2026-10-17; workout sessions — 0 records.
- Coverage note: 2026-10-20 (today) had not yet synced from the iPhone; the iPhone was offline
  at pull time (last seen Oct 17), so no backfill could be run. Everything through Oct 19 is in.

### 3. Withings — CONNECTED → `withings.json`
- Daily metrics queried 2015-01-01 → 2026-10-20 (weekly) and 2026-09-01 → 2026-10-20 (daily,
  full field list incl. activity, heart rate, blood pressure, SpO2, body composition).
- Found: body measurements on a single day — 2026-09-25 (2 readings). No other daily-metric
  rows, no sleep sessions (0), no workouts (0) in the entire range. No permission withholding
  was reported by the connector; the account simply holds almost no data.

### 4. Google Health Connect — NO SYNCED DATA → `health-connect.json`
- Status reachable; all categories show 0 records (no Android phone syncing). Nothing to pull.

## Files
- `healthex.json` (7.9 MB) — HealthEx status, records status, all category windows, note searches.
- `apple-health.json` — Apple Health status, daily metrics, sleep and workout sessions.
- `withings.json` — Withings status, weekly + daily metrics, sleep, workouts.
- `health-connect.json` — Health Connect status (empty).
- `raw/` — per-call raw responses and the HealthEx paging summary (`healthex-summary.json`).
