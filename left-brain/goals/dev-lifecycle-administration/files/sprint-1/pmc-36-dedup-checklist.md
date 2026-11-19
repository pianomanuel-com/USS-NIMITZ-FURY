# PMC-36 — Dedup checklist verification (Sprint 1, Ruth Calloway, Senior QA)

**Date:** 2026-09-19
**Method:** Read-only. No Jira writes, no code changes, no contacts touched. sqlite opened `-readonly`; scripts run were read-only analysis.
**Checklist source:** there is no single "checklist" file; items were reconstructed from the working artifacts in `~/workspace/.jarvis/contacts-dedupe/` (dedupe report, deletion batches, reconciliation reports), the encrypted snapshots in `~/workspace/contacts-build/`, and the mirror in `~/workspace/pianomanuel-hub/contacts/`. Each item below carries its evidence.

## Item-by-item verdicts

| # | Checklist item | Verdict | Evidence |
|---|---|---|---|
| 1 | Exact-duplicate scan complete: 489 groups / 1,035 redundant identified (Sep 15) | **PASS** | `dedupe-report.md` header; `proposed-deletions.json` independently counted: 489 groups, 1,035 unique delete ids, every group has a keeper |
| 2 | All 1,035 approved exact-duplicate contacts deleted (Sep 15–16), none surviving | **PASS** | 0 of the 1,035 doomed ids appear in the final 872-contact set (checked against `final-pages/`). Local batch files (`delbatch-0..3` × 30 + `delete123` × 123 = 243) are a partial local record of the final chunks; the deletion confirmations live in the Sep 15–16 session record, which reports completion |
| 3 | 6 near-duplicate groups protected — left for Robert's merge decision, never force-merged | **PASS** | `dedupe-report.md` "Review groups" section intact (deb martz, kcurrie ccgf org varma, lindsay elyse sembrat, robert manuel, ron lejeune, phone-7416734); `final-reconcile.py` PROTECTED set covers them; zero of their keeper ids appear in any delete batch (item 8) |
| 4 | Sep 17 reclean: 255 restored exact duplicates deleted in 5 batches of 51 | **PASS** | `reclean-batch-0..4.json`: 5 × 51 = 255; `wave4-baseline-873.json` holds 873 entries, matching the reported post-reclean count |
| 5 | Final reconciliation: 872 contacts, zero unprotected exact duplicates (only the protected Christopher Snyder pair remains) | **PASS** | Re-ran `final-reconcile.py` read-only on `final-pages/`: 872 unique ids, exactly 1 exact-duplicate group — the protected Christopher Snyder pair (`18BC167F…:ABPerson`, `69950656…:ABPerson`) — and 44 non-exact same-name groups |
| 6 | Encrypted backups regenerated from the final set; old `.enc` preserved as `.prev`; plaintexts shredded | **PASS** | `contacts-build/contacts-post-dedupe.sqlite3.enc` (233,504 B, dated Sep 18 00:07 UTC = Sep 17 ~8:07 PM EDT) + `.prev-2026-09-16`; SQL `.enc` + `.prev` symlink in `Root/All my Files Robert/`; no `.sql`/`.sqlite` plaintexts anywhere in `contacts-build/` or the Root contacts files. Independent round-trip re-verification would need Robert's passphrase — noted, not performed |
| 7 | Wave-4 iPhone pass (Sep 18): 112 records / 91 groups deleted, all confirmed; 10 ambiguous groups (17 records) HELD for Robert's call | **PASS** | `wave4-iphone-delbatch-final{,-2,-3}.json`: 50 + 50 + 12 = 112; `wave4-iphone-final-report-2026-09-18.md` documents all `deleted:true`, the 10 held groups, and the safety gates (Snyder/Sembrat/Aaron Wharton intact before and after). The held-groups decision is **Robert's call — still pending** (gated by PMC-34) |
| 8 | Protected records never touched by any deletion op | **PASS** | Programmatic zero-overlap checks recorded in the wave-4 reports; the near-duplicate keepers and the Snyder pair appear in `proposed-deletions.json` only as **keepers**, never as delete targets; no `*delbatch*`/`reclean-batch*` file contains a protected id |
| 9 | Post-wave-4 encrypted backup regenerated | **N/A (superseded)** | The wave-4 report explicitly records "Encrypted backup NOT regenerated" per instructions at the time. This was overtaken by events: the Facebook import, the 2,638-contact encrypted backup (Sep 18 16:54 EDT, round-trip verified), the 23:43 UTC iPhone-live encrypted backup, and then the device-side replacement incident |
| 10 | Facebook-friend import count consistent | **FLAGGED** | Local artifacts are unanimous: 1,958 friends pulled, **1,215** created on-device (5 batches, all `ok:true`, verified on-device) per `fb-add-2026-09-18/REPORT.md` and batch files. The standing memory note says "668 imported" — these conflict and the gap is unexplained. Also: 872 (Sep 17 final) − 112 (wave-4) + 1,215 (FB) = 1,975, not the 2,638 of the Sep 18 baseline — ~663 contacts unaccounted for in the local record |

## Tally

- **PASS:** 8 (items 1–8)
- **N/A (superseded):** 1 (item 9)
- **FLAGGED:** 1 (item 10 — import-count conflict)
- **FAIL:** 0
- **UNVERIFIABLE:** 0

## Blockers (by whom)

1. **Robert** — the 10 ambiguous groups (17 records) held for his merge decision (item 7); still awaiting his call.
2. **Robert** — the 536-vs-2,638 count discrepancy must be resolved before any contacts work can be called complete; see standing note. The item-10 import-count conflict (668 vs 1,215) is part of the same tangle.
3. **Robert** — independent round-trip re-verification of the contacts `.enc` backups needs his passphrase (never requested; not performed).

## Standing note

Anything touching contacts stays out of "done" until Robert clarifies "Update all contacts" (PMC-34) and the 536-vs-2,638 count discrepancy is resolved. The dedup checklist items above verify the Sep 15–18 *operations*; they do not certify the current live device state, which was replaced device-side on Sep 18 (see PMC-35).

## Verdict

The dedup operations check out against the local evidence: 8 PASS, 0 FAIL. **Not claimable as complete** — the 10 held groups await Robert's decision and the count discrepancies (items 10, standing note) are unresolved.
