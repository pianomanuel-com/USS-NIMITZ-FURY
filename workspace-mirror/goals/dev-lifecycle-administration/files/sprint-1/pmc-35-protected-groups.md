# PMC-35 — Protected near-duplicate groups verification (Sprint 1, Ruth Calloway, Senior QA)

**Date:** 2026-09-19
**Method:** Read-only. No Jira writes, no code changes, no contacts touched (no restores, sorts, merges, deletes, or updates). The mirror DB was opened `sqlite3 -readonly`.
**Source of truth for current state:** the iPhone mirror `~/workspace/pianomanuel-hub/contacts/contacts.sqlite3` — last successful sync 2026-09-18T23:44:20Z, pull count 536. This reflects the **post-incident** device state: on Sep 18 between the 16:54 EDT verified backup (2,638 contacts) and the 18:42 EDT sync, the iPhone's address book was replaced by an unknown device-side process (2,535 baseline ids gone, 433 new ids). Rows below marked "current" have `last_seen_utc = 2026-09-18T23:44:20Z`; "stale" rows are pre-incident baseline members absent from the latest pull.
**Group definitions:** the six "Review groups" from `~/workspace/.jarvis/contacts-dedupe/dedupe-report.md` (Sep 15), the same six memory records as protected.

## Group-by-group status

### 1. deb martz — FAIL (group gone from live device; survivor intact)
- Sep 15 group: 4 entries (475A94D9…, 61594144…, 82369589…, AFDB6FD1… with extra emails).
- Pre-incident iPhone baseline: 2 records (`5D6B1B03…` stale, `AF2CFD76…`).
- Current: **1** record — `AF2CFD76-EF36-4B39-8644-9D84DF0CB55C` — with all 5 emails (`martzdeb@gmail.com`, `jwalton@ccgf.org`, `Jwmusicmail@yahoo.com`, `stpworshipteam@gmail.com`, `no-reply@planningcenteronline.com`) and phone 7243161605 intact, matching the group's most-complete member.
- Verdict: the group no longer exists as a group. The surviving record is content-intact. Loss caused by the Sep 18 device-side replacement — **not** by any dedup op (deletion lists contain no protected id; see PMC-36 item 8).

### 2. kcurrie@ccgf.org varma — FAIL (group gone from live device; survivor intact)
- Sep 15 group: 3 entries (7630A930…, 9107FA5F…, 9A3BCA02…).
- Pre-incident iPhone baseline: 3 records (2 stale, 1 current).
- Current: **1** record — `75C7DB57-3174-439D-818D-E9134A618096` — with all 4 emails (`kcurrie@ccgf.org`, `dsykut@yahoo.com`, `jott@ccgf.org`, `tushar.varma@nlbservices.com`) and phones (800-841-3000, +14127881071) intact, matching the group's most-complete member. (A separate `Penmetsa Varma` record exists — distinct name, not part of this group.)
- Verdict: group gone from live device; survivor content-intact. Same causation as group 1.

### 3. lindsay elyse sembrat — FAIL (group gone from live device; survivor intact)
- Sep 15 group: 4 entries (8B8B3BC2…, C9D29686…, D9EE7CCC…, DE764F7B…).
- Pre-incident iPhone baseline: 2 records (`25BE2397…` stale, `20D779B2…`).
- Current: **1** record — `20D779B2-937C-4530-8C54-E9673688EA50` — email `Lindsay@synergystaffing.com`, phones `412-904-5300` and `412-539-1433` intact, matching the protected content recorded in the contacts README.
- Verdict: group gone from live device; survivor content-intact. Same causation.

### 4. robert manuel — FAIL (group gone from live device; survivor intact)
- Sep 15 group: 4 entries (46A95058…, 5F74B5E9…, A0A6C710…, EEF96ADB…).
- Pre-incident iPhone baseline: 1 record (`7EE4CB71…`, already single before the incident).
- Current: **1** record — `7EE4CB71-5295-4FC2-B1C9-472BD1F69877` — emails `pianomanuel@gmail.com`, `my@remarkable.com`, `jrobert.manuel@icloud.con`, phone (724) 272-1175, intact.
- Verdict: group gone (was already a single record on the iPhone pre-incident); survivor intact.

### 5. ron lejeune — FAIL (group gone from live device; survivor intact)
- Sep 15 group: 4 entries (266CF434…, 812A4677…, BC472BD4…, E183E90F…).
- Pre-incident iPhone baseline: 1 record (`5DCA7339…`, already single before the incident).
- Current: **1** record — `5DCA7339-EFCE-432D-B386-E26099F47CBF` — all 4 emails (`confluence@omnicell-eng.atlassian.n`, `confluence@omnicell-eng.atlassian.net`, `Mark.Webb@omnicell.com`, `Ron.LeJeune@omnicell.com`) and both phones ((724) 741-8352, (724) 741-8072) intact, matching the group's most-complete member.
- Verdict: group gone (already single pre-incident); survivor intact.

### 6. christopher snyder — FAIL (the protected pair no longer exists as a pair; one content-identical record survives)
- Sep 15 review group: 5 entries sharing phone 7247416734 (3× "Christopher Snyder" + 2× "Christopher Snyder Snyder"). Exact-dup cleanup kept one of each → the **protected pair**.
- Sep 17 final reconciliation (verified by re-running `final-reconcile.py`): exactly 1 exact-duplicate group in the 872 set — the protected pair (`18BC167F…:ABPerson`, `69950656…:ABPerson`). Sep 18 morning wave-4 report: "Christopher Snyder (2 records) intact — before and after."
- Pre-incident iPhone baseline (2,638): 2 records (`0B91E53E…`, `244F7A7F…` — the pair).
- Current: **1** record — `37E90E9C-1609-4397-AC27-EC3DFF9FCEAB` (first seen 2026-09-18T23:44:01Z, i.e. a new device-side id issued during the replacement) — email `christopher.snyder@omnicell.com`, phone `17247416734`, identical content to the pair, matching the contacts README's post-incident protected status.
- Verdict: the pair does **not** exist as a pair on the live device — one content-identical record survives. The pair was **never flagged for deletion** by us (keepers in `proposed-deletions.json`, zero overlap in every delete batch — verified). The loss is from the Sep 18 device-side replacement, not from any operation run from here. **The Christopher Snyder protection was honored; it must remain protected — never flag the surviving record for deletion.**

## Tally

- **PASS:** 0
- **FAIL:** 6 (all six groups no longer exist as multi-record groups on the live device)
- **UNVERIFIABLE:** 0

Survivor content: 6/6 intact against pre-incident group membership. Protection compliance: honored in all six cases (no protected id in any delete batch; keepers preserved through Sep 18 morning).

## Blockers (by whom)

1. **Robert** — the 536-vs-2,638 count discrepancy (Sep 18 device-side replacement incident) must be resolved before any contacts state can be called good; the six groups' collapse is part of that incident.
2. **Robert** — "Update all contacts" (PMC-34) still unclarified; nothing here authorizes any restore, merge, or re-creation of the lost group members.
3. Note: the mirror's last successful sync is 2026-09-18T23:44:20Z. If the device has changed since, only a fresh read-only pull (Robert's device online) would show it.

## Standing note

Anything touching contacts stays out of "done" until Robert clarifies "Update all contacts" and the 536-vs-2,638 count discrepancy is resolved. These groups cannot be marked intact, complete, or done.

## Verdict

Verification complete and honest: **all six protected groups are gone as groups from the live device** — collateral of the Sep 18 device-side address-book replacement, not of dedup operations. Every surviving record is content-intact, and the protection rule was honored throughout (the Christopher Snyder pair was never flagged for deletion and must stay protected). Nothing here is "done."
