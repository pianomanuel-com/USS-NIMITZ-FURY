# Contacts dedupe — Phase 1 inventory (read-only)

**Date:** Sunday, November 22, 2026, ~9:05–9:12 PM EST
**Order:** Robert — aggressive contacts clean/dedupe across all devices.
**This is INVENTORY ONLY. Nothing was deleted, merged, or edited on any device.**

## 1. Counts and freshness (verified)

| Device | Contacts | Cache sync | Freshness | vs Nov 16 |
|---|---|---|---|---|
| iPhone 17 Pro | **1,420** | Nov 22, 2026, 2:26:37 PM EST | **FRESH** (~6.5 h old at scan) | was 382 — **+1,038** |
| iPad Pro 12.9" 5th Gen | **2,444** | Nov 17, 2026, 8:49:11 AM EST | **STALE — 5 days old** | was 1,242 — **+1,202** |

Verification: exported rows match `device-data contacts status` exactly (1,420/1,420 iPhone; 2,444/2,444 iPad); zero duplicate IDs across pages. Both devices' counts swung up sharply since Nov 16 — contacts were restored/synced back in bulk (Nov 17 restore + later syncs), not deleted.

**iPhone live spot-check** (9:05 PM EST, `contacts.search`, first 100): all 100 live platformIds are present in the cache; first 2 IDs match cache order exactly; one-position ordering drift by live index 2 (ABC Shark Tank is cache index 3; Aaron Wharton sits at cache index 2 but live index 5). Cache is fresh and complete for the first 100 — minor live-vs-cache ordering drift only. Re-verify IDs live before any delete.

**iPad live read was impossible:** iPad offline since Nov 17. All iPad findings describe the Nov 17 state. **Re-pull the iPad after it next syncs before acting on iPad items.**

## 2. ⚠️ PROTECTED RECORDS — ALL THREE ARE BACK

Nov 16 they were gone from both devices. They have since been restored (sync) and are present now. **No merge/delete is proposed for any of them — presence report only.**

| Protected contact | iPhone | iPad |
|---|---|---|
| **Aaron Wharton** | **1 record** — `Aaron Wharton`, `D761B1AD-AC3A-4BFB-8A03-27EBCD5BC469`, email abwharton@yahoo.com, phones "(412) 821-2531; (412) 400-7696" (one ';'-joined value) | **2 records** — `Aaron Wharton` `53C6AB09-73C3-427A-818C-02417DC43CE2` and `97B570A8-226E-4B54-9CF3-B47EBDD71731:ABPerson`, both abwharton@yahoo.com, same phones |
| **Christopher Snyder** | **1 record** — `Christopher Snyder`, `6068308D-B2CC-4A10-8A94-0739B3302157`, 7247416734, christopher.snyder@omnicell.com | **2 records** — `Christopher Snyder` `577DD6C1-F00B-4BB3-80BF-05F7D2ECB779` and `Christopher Snyder Snyder` `A4AF59E6-FF2A-44E1-9BAF-41418BE9B403:ABPerson`, same phone + email |
| **Lindsay Sembrat** | **1 record** — `Lindsay Elyse Sembrat`, `3EB733D5-5845-4111-B2D3-0D2D70A038CD`, 4125391433 + 4129045300, lindsay@synergystaffing.com | **3 records** — `Lindsay Elyse Sembrat` `30C2F4D5-8454-4B88-9F71-3C62F509D353` and `B614466B-CC3A-4534-BBB0-0F93E204025E:ABPerson` (same phones + email), plus `Lindsay Elyse Sembrat Sembrat` `B7AD372E-DED2-4846-8BB9-93BD06BD5DB2:ABPerson` (one phone only) |

Note: the iPad holds duplicate copies of protected names (2–3 each) — report only; any dedupe touching them needs Robert's explicit tap per the standing protection.

## 3. Duplicate findings

### iPhone (1,420 contacts) — true duplicates are few

| Signal | Groups | Contacts involved |
|---|---|---|
| Exact same name | 7 groups (all pairs) | 14 |
| Same first+last name tokens | 32 groups | 65 |
| Exact same content (name + phones + emails) | 4 groups (all pairs) | 8 |
| Same phone on 2+ DIFFERENT contacts | 225 groups | 359 |
| Same email on 2+ DIFFERENT contacts | 39 groups | 79 |

Exact-content pairs (keep one = 4 deletions): Barron B. Mack, Jr. (×2, email only); Sandra Lane CPO (×2, one phone); John Kinyanjui PhD (×2, email only); Katie Clarke PMP CSM (×2, two phones + one email).

### iPad (2,444 contacts) — heavy duplication, as expected from the restored set

| Signal | Groups | Contacts involved |
|---|---|---|
| Exact same name | 753 groups (744 pairs, 9 triples) | 1,515 |
| Same first+last name tokens | 766 groups | 1,721 |
| **Exact same content (name + phones + emails)** | **429 groups (427 pairs, 2 triples)** | **860** |
| Same phone on 2+ DIFFERENT contacts | 606 groups | 1,438 |
| Same email on 2+ DIFFERENT contacts | 328 groups | 906 |

- 429 exact-content groups → **keeping one copy per group = 431 deletions**, the safest aggressive batch (was 117 on Nov 16 — the restored set reintroduced the duplicates). No protected name is in an exact-content group with a *different* person, but protected names DO appear as duplicate copies on the iPad (§2) — exclude them from any batch.
- Shared-phone / shared-email groups are mostly **field contamination**, not duplicates (same as Nov 16): e.g. the same numbers appear across different people. Never delete on shared-phone/email signal alone.

## 4. Field anomalies ("fields are messed up" — confirmed, both devices)

Counts are contacts affected. Method note: phone values are often ';'-joined multi-numbers or vCard-junk strings; numbers were extracted per ';'-part (digit runs broken by letters), US 11-digit reduced to 10.

| Anomaly | iPhone | iPad | Example (masked) |
|---|---|---|---|
| vCard junk embedded in phone values | 192 | 336 | `215 498-4332item2.X-ABLabel:other`; `214.458.9785X-SOCIALPROFILE;type=facebook;...http://www.facebook.com/...`; `(866) 789-1814\\\\...` (hundreds of backslashes); `(412)†749-8298` |
| Duplicate phone label in one contact | 3 | 685 | label `home` ×2 with different values |
| Duplicate email label in one contact | 15 | 0 | label `other` ×2 |
| Same number under multiple labels in one contact | 5 | 110 | `***9873` under both `other` and `home` |
| Doubled token in display name | 23 | 272 | `Beth Markel Markel Funtal`, `Apurva Kasala (TC) Kasala`, `Anthony jrs jrs Pizza` |
| Short / non-phone value in phone field | 47 | 134 | `111`, `213`, `115`, `83372`, `type=facebook` fragments, `x-displayname=...` fragments |
| Display name IS an email address | 52 | 85 | `ccwoody@att.net`, `bearco094@yahoo.com`, `paypalcustomerservice@mags.com` |
| No phone and no email | 97 | 118 | Empty shells, e.g. `Amylyn Kyler`, `Colin Mitchell` — **verify on device first**: the cache has no addresses/notes, so some may hold address-only data |
| Digits in display name | 10 | 22 | (names carrying a number) |
| Slash in display name | 1 | 4 | — |
| Email-shaped value in phone field | 0 | 1 | iPad: `Elbie Yaworsky (elbieyaworsky@hotmail.com)` as a phone value |
| Letters in phone value (other) | 4 | 16 | Non-vCard letter content in a phone value |
| Phone-shaped value in email field | 0 | 0 | None found |
| Malformed email (no @ / spaces) | 1 | 0 | iPhone: 1 record (id `97AA8E16-B60E-4C9C-ABD5-C2EC186D82CB`) |
| Empty display name | 0 | 0 | None found |

**Format note — why iPhone dup-label counts collapsed vs Nov 16 (79 → 3):** on the fresh iPhone cache, same-label numbers now arrive ';'-joined into a single labeled entry (e.g. `other: "+14123197925; +14122017712"`), so the duplicate-label signal is mostly collapsed at the source. The stale iPad cache still carries the old per-entry format (685 dup-label contacts). The underlying mess is the same; the signal just moved into ';'-joined values. Same-number-under-multiple-labels likewise reads low on iPhone (5) vs iPad (110) for the same reason.

## 5. Cross-device overlap

- **1,302 contacts are byte-identical in content** (same normalized name + phones + emails) on both devices — expected under shared iCloud sync; no action. (1,306 iPhone rows and 1,727 iPad rows sit in those shared contents — the iPad holds multiple copies of the same content.)
- **114 iPhone-only** distinct contents; **711 iPad-only** distinct contents (iPad holds the older, larger set).
- **4,850 pairs share a phone but differ in content** across devices; **1,658 pairs share an email but differ.** As in §3, most of this is field contamination plus genuine divergence between the fresh iPhone set and the stale iPad set — review signal only, never an auto-delete signal.

## 6. Limits — what could NOT be verified or fixed from here

1. **Outlook URLs: CANNOT be scanned or fixed from here.** URL/website fields are not exposed by any contacts command (live search or cached store). Removing Outlook URLs remains Robert's tap in the Contacts app on iPhone/iPad or iCloud.com. Never claim otherwise.
2. **Cache has no addresses, organizations, job titles, birthdays, or notes.** The 97 iPhone + 118 iPad "empty shells" may hold address-only data — verify on the device before deleting. Birthday corruption (year 4501) was seen live on Nov 16 but cannot be scanned at scale.
3. **iPad data is 5 days stale** (device offline since Nov 17). iPad findings describe the Nov 17 state. Re-pull after the iPad syncs before acting.
4. **Live iPhone state drifts slightly from the cache** (one-position ordering drift in the first 100). Re-verify record IDs live immediately before any delete.
5. **Shared phone/email across different names is contamination, not duplication.** The aggressive path must use exact-content and exact-name signals for deletion; shared-contact-detail signals get field repair, not deletion.
6. **Not paired / not pulled:** the mini iPad and any second iPad are NOT paired with Muse — no data exists for them here. The M1 MacBook exposes no contacts source to this pull. Robert's named scope also includes Outlook contacts and Gmail contacts — those are separate sources, not covered by this device pull.

## 7. Files

- **Raw pulls + manifest + checksums:** `~/workspace/contacts-dedupe/pulls/` — `iphone-2026-11-22/` (8 pages, 1,420 rows), `ipad-2026-11-22/` (13 pages, 2,444 rows), `iphone-2026-11-22/live-spotcheck-first100.json`, `manifest.json`, `SHA256SUMS.txt`
- **Machine-readable scan (groups + anomalies + IDs):** `~/workspace/contacts-dedupe/pulls/scan-results-2026-11-22.json`
- **Per-device summaries:** `~/workspace/contacts-dedupe/pulls/iphone-2026-11-22/summary.json`, `~/workspace/contacts-dedupe/pulls/ipad-2026-11-22/summary.json`
- **Analysis script:** `~/workspace/contacts-dedupe/pulls/analyze-2026-11-22.py`
- **This summary:** `~/workspace/contacts-dedupe/pulls/device-summary-2026-11-22.md`
- **Prior report (same taxonomy):** `~/workspace/contacts-cleanup-2026-11-16/REPORT.md`
