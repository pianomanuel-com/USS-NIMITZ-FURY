# Contacts dedupe — Phase 1 INVENTORY (read-only)

**Date:** Sunday, November 22, 2026, ~9:05–9:12 PM EST
**Mac addendum:** Nov 22, 11:52 PM EST (2026-11-23T04:52:18Z) — MacBook came online and the full Mac pull completed; §§1–4, 7–8 updated with Mac results below.
**Order:** Robert — "Fix everything and dedupe everything," aggressive clean dedupe across iPhone, both iPads, MacBook + external drive, Outlook contacts, Gmail/Google contacts; fix incorrect field information.
**This is INVENTORY ONLY. Nothing was deleted, merged, or edited anywhere — no contact, no file, no record.**
**Safety net:** Robert confirmed he already has a successful Time Machine run. Any deletions happen later, only on his tap of the grouped list in §8, and on BOTH places (devices and mail contacts).
**Method:** fresh pulls tonight from all four reachable sources, analyzed with the same taxonomy as the Nov 16 report (`~/workspace/contacts-cleanup-2026-11-16/REPORT.md`, groups A–I — those groups were computed on STALE data and are superseded by this inventory).

## 1. Per-source totals and freshness

| Source | Contacts | Freshness | How pulled |
|---|---|---|---|
| iPhone 17 Pro (512 GB) | **1,420** | **FRESH** — cache synced Nov 22, 2:26:37 PM EST (~6.5 h old); live spot-check of first 100 passed | Device-data daemon store bulk pull + live `contacts.search` spot-check |
| iPad Pro 12.9" 5th Gen | **2,444** | **STALE — 5 days old** — cache synced Nov 17, 8:49:11 AM EST; device offline since Nov 17 | Device-data daemon store bulk pull only (live read impossible) |
| Google Contacts (pianomanuel@gmail.com) | **1,329** | Fresh pull tonight, complete (API `totalItems` = 1,329, 2 pages) | Google Contacts connector, healthy |
| Outlook Contacts (Microsoft 365) | **1,330** | Fresh pull tonight, 14 pages to exhaustion, 1,330 unique IDs (connector returned no server total) | Outlook Contacts connector, healthy, `needs_reauth: false` |
| M1 MacBook ("Macintosh HD") | **1,419** | **FRESH** — live pull Nov 22, 10:59–11:52 PM EST (2026-11-23T03:59–04:52Z); 1,444 platformId rows deduped to 1,419 by UUID base (25 `:ABPerson` suffix double-counts) | Live `contacts.search`: letter slices A–Z + 34 targeted name batches (20 names each) closing the 661-name gap vs Robert's pasted list; cross-check: 0 live names missing from paste, 1 paste name a display-name variant ("Luke M. M. Wehner") |
| Mini iPad | **No data** | **NOT PAIRED** with Muse — not reachable from here | — |
| "18-inch iPad" (his phrasing) | **No data** | **NOT PAIRED** with Muse — only one iPad (Pro 12.9") is paired | — |

Notes:
- Counts swung up sharply since Nov 16 (iPhone 382 → 1,420; iPad 1,242 → 2,444) — the Nov 17 restore + later syncs brought contacts back in bulk; nothing was deleted to get here.
- Pulled rows match `contacts status` exactly on both devices (1,420/1,420; 2,444/2,444), zero duplicate IDs across pages.
- iPhone live-vs-cache: first 2 platformIds match cache order; one-position ordering drift by live index 2. Re-verify record IDs live immediately before any delete.
- The Mac discrepancy (resolved): Robert said ~9 PM the MacBook "is up right now," but the gateway still showed it offline (last seen 6:08 PM). It came online ~10:56 PM EST and the full live pull completed 11:52 PM EST — 1,419 distinct contacts. The external drive is irrelevant to contacts — not touched.
- **Mac suffix-variant warning:** the live API returns 25 Mac records twice (same UUID with and without `:ABPerson`). Mac counts here use the 1,419 UUID-base-deduped set; raw platformId counting would say 1,444 with 31 exact-content groups / 32 extra copies. The same suffix pattern appears in the iPad cache — the iPad's 431 extra copies were NOT re-audited for it and may be overstated by the same effect. Flag for Phase 2.
- The older scan in `~/workspace/.jarvis/contacts-dedupe/dedupe-report.md` (1,601 scanned, 489 exact-duplicate groups, 1,035 removable) is from an earlier state — **superseded; do not use its recommendations.**

## 2. ⚠️ PROTECTED NAMES — Aaron Wharton, Christopher Snyder, Lindsay Sembrat

Standing rule: never merge or delete them without his say. Presence report only — no action proposed for any of them.

| Protected contact | iPhone | iPad | Google Contacts | Outlook | Mac |
|---|---|---|---|---|---|
| **Aaron Wharton** | **1** — `D761B1AD-…`, abwharton@yahoo.com, phones 412-821-2531 / 412-400-7696 | **2** — `53C6AB09-…`, `97B570A8-…:ABPerson`, same email + phones | **1** — `people/c4103753464680593076` | **1** — abwharton@yahoo.com | **1** — `E068DADC-…:ABPerson`, same email + phones |
| **Christopher Snyder** | **1** — `6068308D-…`, 7247416734, christopher.snyder@omnicell.com | **2** — `577DD6C1-…`, `A4AF59E6-…:ABPerson` ("Christopher Snyder Snyder"), same phone + email | **1** — `people/c1684391197107905132` | **1** — christopher.snyder@omnicell.com | **1** — `D15555C1-…:ABPerson`, same phone + email |
| **Lindsay Sembrat** | **1** — `3EB733D5-…`, "Lindsay Elyse Sembrat", 4125391433 + 4129045300, lindsay@synergystaffing.com | **3** — `30C2F4D5-…`, `B614466B-…:ABPerson` (same phones + email), `B7AD372E-…:ABPerson` ("Lindsay Elyse Sembrat Sembrat", one phone) | **0 — ABSENT** | **0 — ABSENT** | **1** — "Lindsay Elyse Sembrat", `182FA1DC-…:ABPerson`, same phones + email |

- **All three are back on the devices** — on Nov 16 they were gone from both devices (recovery file `~/workspace/contacts-cleanup-2026-11-16/protected-recovery.json`, 7 records from Oct 21 pulls, still on file). The Nov 17 restore brought them back; no recovery restore was needed.
- **The iPad holds duplicate copies of protected names (2–3 each).** Those copies are EXCLUDED from any batch; touching them needs his explicit tap per the standing protection.
- **Lindsay is absent from Google and Outlook** (matches the Nov 16 device finding). Her record lives on the devices only — the Mac pull (Nov 22, 11:52 PM EST) confirms her device record ×1 ("Lindsay Elyse Sembrat", same phones + email as iPhone).
- Contamination note: Christopher Snyder's work email also appears on a different contact (Jay Armstrong) in Google and Outlook — that is field contamination, not a second Snyder record.

## 3. Duplicate-signal groups (Nov 16 taxonomy)

Shared phone/email across DIFFERENT names is mostly field contamination, not duplication — never a delete signal on its own (Nov 16 rule, confirmed again tonight).

| Signal | iPhone (1,420) | iPad (2,444) | Google (1,329) | Outlook (1,330) | Mac (1,419) |
|---|---|---|---|---|---|
| Exact same name | 7 groups / 14 contacts | 753 groups (744 pairs, 9 triples) / 1,515 | 0 | 1 group / 3 contacts (all blank display names — shells, not a person) | 8 groups / 16 contacts |
| Same first+last name tokens | 32 groups / 65 | 766 groups / 1,721 | 29 groups / 59 | 25 groups / 51 | 32 groups / 65 |
| Exact same content (name + phones + emails) | **4 groups / 8 (4 extra copies)** | **429 groups (427 pairs, 2 triples) / 860 (431 extra copies)** | 0 | 0 | **7 groups / 14 (7 extra copies)** |
| Same phone on 2+ DIFFERENT contacts | 225 groups / 359 | 606 groups / 1,438 | 233 groups / 545 (junk-aware; naive 47 / 98) | **NOT COMPUTABLE — no phones exposed** | 219 groups / 353 |
| Same email on 2+ DIFFERENT contacts | 39 groups / 79 | 328 groups / 906 | 41 groups / 84 | 156 groups / 339 | 38 groups / 77 |

Detail:
- **iPhone exact-content pairs (4 extra copies):** Barron B. Mack, Jr. (×2, email only); Sandra Lane CPO (×2, one phone); John Kinyanjui PhD (×2, email only); Katie Clarke PMP CSM (×2, two phones + one email).
- **iPad exact-content (431 extra copies)** is the safest aggressive batch — keeping one copy per group. Was 117 on Nov 16; the restored set reintroduced the duplicates. No protected name sits in an exact-content group with a *different* person, but protected names DO appear as duplicate copies on the iPad (§2) — exclude them from any batch.
- **Google is flattened vs. the devices:** at most one phone and one email entry per contact, numbers semicolon-joined into a single value — hence zero exact-name / exact-content groups. Its 29 same-first+last groups include genuine variants (Ashley Manuel Connelly / Ashley Manuel-Connelly; Dr. Duke Thomas / Dr. Dr. Duke Thomas; MD David Provenzano ×3; Carol Woody / Carol and Robert Woody; Maggie Devlin-Manuel / Maggie Manuel).
- **Outlook first+last pairs (25):** mostly genuine variants with doubled tokens/titles (Carol Woody; Dr. Dr. Duke Thomas; MD David Provenzano ×3; Beth Markel Markel Funtal; Luke M. M. Wehner ×2). John Alexander Macdonald / John Z. MacDonald differ in middle name — review, not auto-merge.
- **Known FALSE pairs (do not merge, all sources):** The Good Feet Store / The UPS Store; The Buffer Team / The VMware Team; CleverWare In / CleverWare Stand Up Call In.
- **Mac exact-content pairs (7 extra copies):** Amrita Khatri; Barron B. Mack, Jr.; Carol Woody; Cathy Gregory; Chalapathi Rao; Katie Clarke PMP CSM; Luke M. M. Wehner. Barron, Katie Clarke, John Kinyanjui PhD, Sandra Lane CPO also appear as iPhone exact-content pairs — the Mac set largely mirrors the iPhone set. Raw platformId counting would say 31 groups / 32 extra copies, but 24 of those are `:ABPerson` suffix double-counts of a single record, not true duplicates (§1 note).
- **Mac first+last pairs (32 groups):** review-and-merge each in Phase 2; same count as iPhone (32), largely the same pairs.

### Cross-device overlap (iPhone ↔ iPad)
- **1,302 byte-identical contents** on both (1,306 iPhone rows / 1,727 iPad rows sit in shared contents — the iPad holds multiple copies). Expected under shared iCloud sync; no action.
- **114 iPhone-only** distinct contents; **711 iPad-only** distinct contents (iPad holds the older, larger set).
- **4,850 pairs share a phone but differ in content** across devices; **1,658 pairs share an email but differ** — contamination/divergence signal only.
- Cross-source overlap (devices ↔ Google ↔ Outlook) is a Phase 2 comparison — not done in this inventory.

### Cross-device overlap (Mac ↔ iPhone)
- **1,399 shared fingerprints** (Mac 1,412 / iPhone 1,416); Mac-only 13, iPhone-only 17. Mac contacts in common fingerprints: 1,406; iPhone: 1,403. The Mac set is essentially the iPhone set.
- PlatformIds shared: **0** (per-device-store IDs) — cross-device matching by fingerprint only.
- Mac-only fingerprint names include Dom AutoGlass, Hugging Face, Jay Armstrong, Jeff Rawn, Joel Veigas, Karessa Hinkle, Katie Ann Manuel, Lynn Zurbrick Sherman, Nikki Fetzick, Scott Morlock, Sheetz, Tony Zekas, William Kiser.

## 4. Field anomalies ("fields are messed up" — confirmed, all sources)

Counts are contacts affected. Examples masked.

| Anomaly | iPhone | iPad | Google | Outlook | Mac |
|---|---|---|---|---|---|
| vCard junk embedded in phone values | 192 | 336 | 139 | NOT SCANNABLE (no phones) | 188 |
| vCard junk inside an email value | — | — | — | 12 | — |
| Semicolon-packed multi-address in one email value | — | — | — | 214 | — |
| Duplicate phone label in one contact | 3 | 685 | 0 | NOT SCANNABLE | — |
| Duplicate email label in one contact | 15 | 0 | 0 | — | — |
| Same number under multiple labels in one contact | 5 | 110 | 118 (junk-aware) | NOT SCANNABLE | — |
| Doubled token in display name | 23 | 272 | 24 | 23 | 24 |
| Short / non-phone value in phone field | 47 | 134 | 1 real (junk-excluded; naive 126) | NOT SCANNABLE | 47 |
| Display name IS an email address | 52 | 85 | 35 | 35 | 52 |
| No phone and no email | 97 | 118 | 102 (all bare — no address/org/URL/birthday in pull) | 336 no-email (phones unknown — empty-shell status unverifiable) | 97 |
| Digits in display name | 10 | 22 | 7 | 7 | 9 |
| Slash in display name | 1 | 4 | 1 | 1 (`http://cheap-rx-pharm. com` — a display name, NOT a URL field) | 1 |
| Email-shaped value in phone field | 0 | 1 | 0 | NOT SCANNABLE | 4 |
| Letters in phone value (other) | 4 | 16 | 3 non-junk | NOT SCANNABLE | 4 |
| Malformed email | 1 | 0 | 0 | 1 (literal string `emails`) | 9 |
| Suffix corruption (`.comit` / `.comite`) | — | — | — | 3 | — |
| Empty display name | 0 | 0 | 3 | 3 | — |
| URL-like value in any exposed field | — | — | 0 | 1 (same display name above) | NOT SCANNABLE |

Format notes:
- **iPhone dup-phone-label collapsed vs Nov 16 (79 → 3):** the fresh iPhone cache now ';'-joins same-label numbers into one entry, so the signal moved into ';'-joined values; the stale iPad cache still shows the old per-entry format (685). The underlying mess is the same; the signal just moved. Same-number-under-multiple-labels reads low on iPhone (5) vs iPad (110) for the same reason.
- **Outlook emails arrive semicolon-packed:** 214 contacts cram several addresses into one value (994 raw strings → 1,297 unpacked addresses, 1,114 distinct). All Outlook email signals were computed on unpacked addresses.
- **Notable oddities (Outlook):** a contact named `Porn300`; `jeffrey_thomascaf1038d$97491c@reply.theladder` as both name and email; `Ryan Robinson - 502375`; a contact with display name `Landing` and no given name; `mackenzi_hermeier@oxfordcorp.comite` (corrupted twin of a valid address on the same record).
- **Method fix (device pull):** the first extraction pass mishandled formatted numbers like `(412) 821-2531` (digit runs split by punctuation); the extractor was rewritten to split on `;` and take digit runs broken by letters, then re-run — all device numbers above are from the corrected pass.

## 5. What could NOT be verified or fixed from here

1. **Outlook URLs: CANNOT be scanned or fixed from here — in any source.** URL/website fields are not exposed by any contacts command (device live search, cached store, Google Contacts API `urls` field returned empty for all 1,329, Outlook connector exposes no URL field). Removing Outlook URLs remains Robert's tap in the Contacts app on iPhone/iPad or iCloud.com / Outlook on the web. Never claim otherwise.
2. **Outlook phones: NOT EXPOSED AT ALL.** 0 of 1,330 Outlook contacts returned any phone field, in `list` or `get` (verified on 3 contacts). Same-phone signal and all phone-field anomaly scans are impossible in Outlook from here.
3. **Outlook notes/titles/addresses/birthdays not exposed.** Notes always empty; title on 0 contacts; organization on 1. The 336 no-email Outlook contacts cannot be confirmed as empty shells — verify in Outlook before any delete.
4. **Cache has no addresses, organizations, job titles, birthdays, or notes.** The 97 iPhone + 118 iPad "empty shells" may hold address-only data — verify on the device before deleting. Birthday corruption (year 4501) was seen live on Nov 16 but cannot be scanned at scale.
5. **iPad data is 5 days stale** (device offline since Nov 17). iPad findings describe the Nov 17 state. Re-pull after the iPad syncs before acting on iPad items.
6. **Mini iPad, second iPad: no data** (§1). Do not infer their contents from the sources that were pulled. (Mac data is now complete — see §1 addendum; the Mac's contacts have never synced to the cache, so the live pull is the only Mac source.)
7. **Gmail mail is disconnected** (reauthorization required) — untouched and not used; Google Contacts is a separate connector and worked.

## 6. History — previous contacts Jira and cleanup rounds

- **Previous contacts Jira: PMC-128** (Sep 20, 2026, maintenance bundle) — the contacts ticket on record before tonight. No other contacts Jira key was found in local records or memory.
- **Tonight's adjacent tickets (not contacts):** USS-1784 — iPhone 17 Pro storage full (Confluence 14647366); USS-1785 — bvFTD knowledge database (Confluence 14582927).
- **Nov 16, 2026 cleanup (groups A–I):** computed on iPhone 382 (fresh) + iPad 1,242 (stale Nov 5). Proposed: A. iPad exact duplicates 117 deletions; B. iPhone merge pair `Mike And Tony's`; C. iPhone first+last pairs (10); D. iPad differing same-name groups (15); E. field repair (vCard junk 93 iPhone + 116 iPad, etc.); F. protected recovery (7 records, Oct 21 pulls); G. email-as-name (8 + 92); H. iPad empty shells (65); I. Outlook URLs (his hands only). **Nothing was deleted or merged; all awaited his tap. Those groups are STALE and superseded by this inventory — re-run on fresh data was the order, and this report is that re-run.**
- **Nov 17, 2026 restore (closed, his doing):** iPhone 0 → 1,334 (sync 9:13:46 AM); iPad 1,110 → 2,444 (sync 8:49:11 AM, +1,334 — same restored set on both). All three protected names present on iPhone (×1 each). Confirmed his, Nov 17, 9:41 AM — closed, no loss, no action.
- **Nov 9–10:** iPhone held 5,379 contacts (Nov 9, 9:29 PM) — above the 2,298 pre-drop count, suggesting duplicates already then. iPad 1,242 (Nov 5).
- **Oct 19–21 pulls:** the baseline sets the Nov 16 report compared against; protected records present then (Aaron pair, Christopher 3 variants, Lindsay 4–5 variants on both devices).

## 7. Files (all under `~/workspace/contacts-dedupe/`)

- **This report:** `inventory-2026-11-22.md`
- **Device pulls:** `pulls/iphone-2026-11-22/` (8 pages, 1,420 rows) + `pulls/ipad-2026-11-22/` (13 pages, 2,444 rows) + `pulls/iphone-2026-11-22/live-spotcheck-first100.json`; `pulls/manifest.json`; `pulls/SHA256SUMS.txt`; `pulls/scan-results-2026-11-22.json`; `pulls/device-summary-2026-11-22.md`; per-device `summary.json`; `pulls/analyze-2026-11-22.py`
- **Google pull:** `pulls/google-contacts-2026-11-22/` (`page-01.json`, `page-02.json`, `all-contacts.json` sha256 `5b173781…`, `manifest.json`, `analysis.json`, `analysis-refined.json`); `pulls/google-summary-2026-11-22.md` + `.json`
- **Outlook pull:** `pulls/outlook-contacts-2026-11-22/` (`page-001.json` … `page-014.json`, `manifest.json`, `SHA256SUMS.txt` — all 17 checksums verified OK, `scan-summary.json`, `scan-detail.json`, `analyze.py`); `pulls/outlook-summary-2026-11-22.md`
- **Mac pull (COMPLETE Nov 22, 11:52 PM EST):** `pulls/mac-contacts-2026-11-22/` — `live/` (135 slice files, 3,267 rows), `batches/` (target-01…34.txt + `_index.json`), `mac-merged-2026-11-22.json` (1,419 deduped records), `mac-analysis-2026-11-22.json`, `analyze-mac.py`, `make-batches.py`, `pasted-list-2026-11-22.txt` (1,417 lines), `manifest.json`, `mac-summary-2026-11-22.md`; `pulls/mac-summary-2026-11-22.md` (same summary); all 178 Mac files checksummed in `pulls/SHA256SUMS.txt` (201 entries total, all verified OK)
- **Prior round:** `~/workspace/contacts-cleanup-2026-11-16/REPORT.md`, `scan-results.json`, `protected-recovery.json`; backup `~/workspace/contacts-backup/2026-11-16T2151Z/` (iphone 382, ipad 1,242, manifest + SHA256SUMS)

## 8. Proposed grouped action list — FOR ROBERT'S TAP ONLY (Phase 2, nothing executed)

Each group needs his explicit tap. Deletions on BOTH places (devices + mail contacts) per his order; Time Machine run is the safety net.

- **A. iPad exact-content duplicates (SAFEST aggressive batch):** delete **431 extra copies** across 429 exact-content groups, keeping one copy per group. EXCLUDES all protected-name copies (§2). Was 117 on Nov 16 — the restored set reintroduced the duplicates.
- **B. iPhone exact-content duplicates:** delete **4 extra copies** across 4 pairs (Barron B. Mack, Jr.; Sandra Lane CPO; John Kinyanjui PhD; Katie Clarke PMP CSM).
- **C. iPhone first+last pairs (32 groups):** review-and-merge each; keep the fuller record. Includes the Carol Woody, Katie Clarke, Lalit Bhatt, Lianne Lessard, Margaret Loya, Mary Jo Goodrich, MD David Provenzano pairs (Nov 16 list, re-verify against the fresh scan).
- **D. iPad same-name groups with differing content (≈324 groups):** 753 exact-name groups minus 429 exact-content groups — review-and-merge each. Includes the 5-copy Premier Technology Services set (backslash-corruption pattern) and the 4-copy Nancy set (Nov 16 list, re-verify against the fresh scan).
- **E. Field repair (no deletions):** strip vCard junk from phone values (iPhone 192 + iPad 336 + Google 139); collapse same-number-under-multiple-labels (iPhone 5 + iPad 110 + Google 118); fix doubled-name tokens (iPhone 23 + iPad 272 + Google 24 + Outlook 23); remove short/non-phone values (iPhone 47 + iPad 134 + Google 1 real); fix email-in-phone-field (iPad 1); unpack Outlook semicolon-packed emails (214). Each repair is an update to one contact — batch only on his tap per category.
- **F. ⚠️ Protected names (separate decision, his tap required):** iPad duplicate copies of Aaron (×2), Christopher (×2), Lindsay (×3) — merge/delete ONLY on his explicit tap. Lindsay absent from Google + Outlook — restore/confirm only on his tap (Nov 16 recovery file still on hand: 7 records from Oct 21 pulls).
- **G. Email-as-name contacts (iPhone 52 + iPad 85 + Google 35 + Outlook 35):** review list — mostly junk/noreply senders and mailing-list artifacts. Delete or rename per his tap; includes `captain_steve_7@hotmail.com` (a huddle contact — confirm before deleting).
- **H. Empty shells (iPhone 97 + iPad 118 + Google 102 bare):** verify on the device first (may hold addresses/notes invisible to the cache), then delete the truly empty ones on his tap. Outlook's 336 no-email contacts are unverifiable from here — verify in Outlook first.
- **I. Outlook URLs:** his hands only, in the Contacts app / Outlook on the web — cannot be done from here (§5.1).
- **J. Unblock before acting:** re-pull the iPad after it next syncs (current data is Nov 17); pair (or otherwise reach) the mini iPad and the second iPad — no data exists for them yet. **Mac part DONE Nov 22, 11:52 PM EST** — full live pull complete (1,419 contacts); item J's Mac leg is closed.
- **K. Mac exact-content duplicates (SAFEST Mac batch):** delete **7 extra copies** across 7 exact-content groups, keeping one copy per group (Amrita Khatri; Barron B. Mack, Jr.; Carol Woody; Cathy Gregory; Chalapathi Rao; Katie Clarke PMP CSM; Luke M. M. Wehner). EXCLUDES all protected-name copies (§2). Do NOT use the raw platformId count (31 groups / 32 extra) — 24 of those are `:ABPerson` suffix double-counts of a single record, not true duplicates.
- **L. Mac first+last pairs (32 groups):** review-and-merge each; keep the fuller record. Same count as iPhone (32), largely the same pairs.
- **M. Mac field repair + review (no deletions):** strip vCard junk from phone values (188); fix doubled-name tokens (24); remove short/non-phone values (47); fix email-in-phone-field (4); review email-as-name contacts (52); verify the 97 no-phone/no-email contacts on the Mac first (may hold address-only data invisible to the live format), then delete the truly empty ones on his tap. Each repair is an update to one contact — batch only on his tap per category.
- **NOT proposed:** any deletion based on shared phone/email across different names (contamination signal); any action on protected names beyond group F; any merge of the known false pairs (§3).
