# Outlook contacts — INVENTORY ONLY (Phase 1)

**Date:** Sunday, November 22, 2026, ~9:05–9:07 PM EST (pull 2026-11-23T02:06Z)
**Account:** Microsoft 365 — pianomanuel@gmail.com (default; `needs_reauth: false`, connector healthy)
**Order:** Robert — aggressive contacts clean/dedupe across all sources, including Outlook.
**This is INVENTORY ONLY. Nothing was deleted, merged, or edited.**

## 1. Pull — complete

- **Total: 1,330 contacts**, 1,330 unique resource_names.
- Pagination: 14 pages × 100, last page 30, followed `next_page_token` to exhaustion (empty token on page 14).
- The connector returned **no `total_people`** on any page, so completeness rests on the pagination + unique-ID check, not a server total.
- Raw export: `~/workspace/contacts-dedupe/pulls/outlook-contacts-2026-11-22/` — `page-001.json` … `page-014.json`, plus `manifest.json`, `SHA256SUMS.txt`, `scan-summary.json`, `scan-detail.json`.
- **⚠️ Connector blockers (read before acting):**
  1. **No phones at all.** 0 of 1,330 contacts returned any phone field, in `list` or in `get` (verified on 3 contacts including the one org-bearing record). The same-phone duplicate signal **cannot be computed**, and vCard junk / duplicate labels / same-number-under-multiple-labels / email-in-phone-field **cannot be scanned** in Outlook from here.
  2. **No URL/website fields exposed.** Outlook URL removal remains **Robert-only, by hand** in the Contacts app / Outlook on the web. No URL field was scanned or claimed. (The single "URL-like" hit below is a display name, not a URL field.)
  3. **Notes / titles / addresses / birthdays not exposed.** `notes` is always an empty string; `title` appears on 0 contacts; `organization` on 1. The "no phone and no email" empty-shell check cannot be completed — phones are unknown.
  4. **Emails are packed.** 214 contacts carry several addresses crammed into one semicolon-joined string in a single email value (e.g. `'a@x.com; b@y.com'`). Analysis unpacked them (994 raw strings → 1,297 addresses, 1,114 distinct). Same-email and exact-content signals below are computed on the **unpacked** addresses.

## 2. Duplicate signals (Nov 16 taxonomy, adapted for what Outlook exposes)

| Signal | Groups | Contacts involved |
|---|---|---|
| Exact same display name | 1 | 3 |
| Same first+last name tokens | 25 | 51 |
| Exact same content (name + unpacked emails) | 0 | 0 |
| Same unpacked email on 2+ DIFFERENT names | **156** | **339** |
| Same phone on 2+ different contacts | — | **NOT COMPUTABLE (no phones exposed)** |

- **Exact-name group (1):** three contacts with a **blank display name** — one with no email, one `Do***@wvumedicine.org`, one `in***@ststephenschurch.net`. Blank-name shells, not a person duplicated.
- **First+last pairs (25):** mostly genuine same-person variants with doubled tokens / titles: Carol Woody / Carol and Robert Woody; Dr. Dr. Duke Thomas / Dr. Duke Thomas; MD David Provenzano ×3; Beth Markel Markel Funtal / Beth Markel Funtal; Luke M. M. Wehner ×2; Corinne Hughes Hughes Dlugonski / Corinne Hughes Dlugonski; David R. Richard Sykut / David Richard Sykut; Apurva Kasala (TC) Kasala / Apurva Kasala; John Alexander Macdonald / John Z. MacDonald (different middle — review, not auto-merge). **FALSE pairs — do not merge:** `The Good Feet Store` / `The UPS Store`; `The Buffer Team` / `The VMware Team`; `CleverWare In` / `CleverWare Stand Up Call In`.
- **Same-email / different-name (156 groups, 339 contacts):** as on the devices, mostly **field contamination, not duplication** — e.g. `christopher.snyder@omnicell.com` on Christopher Snyder **and** Jay Armstrong; `chip.setser@omnicell.com` on Chip Setser **and** Scott Jubeck; `marym@omnicell.com` on Mary Mcgivern **and** Fine Wine & Good Spirits; `timothyamanuel@gmail.com` on Tim Manuel **and** Erie Roofing; `james.jennings@pesi.net` on Jim Jennings **and** Premier Technology Services Inc. Deleting on shared-email signal alone would delete different people. Genuine same-person pairs also sit inside this set (e.g. Carol Woody variants sharing `ccwoody@att.net`, where one record's display name is itself the email).
- **Exact-content duplicates: none.** No two Outlook contacts share both name and full unpacked email set.

## 3. Field anomalies ("fields are messed up" — confirmed in Outlook too)

Counts are contacts affected. Examples masked (first 2 chars of local part only).

| Anomaly | Contacts |
|---|---|
| Semicolon-packed multi-address in one email value | **214** |
| No email (phones unknown — see §1) | 336 |
| Display name IS an email address | 35 |
| Doubled token in display name | 23 |
| vCard junk inside an email value (`itemN.X-ABLabel…`) | 12 |
| Digits in display name | 7 |
| Suffix corruption (`.comit` / `.comite`) in an email | 3 |
| Empty display name | 3 |
| Slash in display name | 1 (`http://cheap-rx-pharm. com` — a display name, **not** a URL field) |
| Truly malformed unpacked email | 1 (the literal string `emails` as an email value) |
| URL-like value in any exposed field | 1 (same `http://cheap-rx-pharm. com` display name) |
| vCard junk in phone values / duplicate labels / same number under multiple labels / email in phone field / short non-phone values | **NOT SCANNABLE — no phones exposed** |

Notable oddities: a contact named `Porn300`; `jeffrey_thomascaf1038d$97491c@reply.theladder` as both name and email; `Ryan Robinson - 502375`; a contact with display name `Landing` and no given name; `mackenzi_hermeier@oxfordcorp.comite` (corrupted twin of a valid address on the same record).

## 4. ⚠️ PROTECTED NAMES — report only, no merge/delete proposed

| Protected contact | Outlook records |
|---|---|
| **Aaron Wharton** | **1** — `Aaron Wharton`, email `ab***@yahoo.com` |
| **Christopher Snyder** | **1** — `Christopher Snyder`, email `ch***@omnicell.com` |
| **Lindsay Sembrat** | **0 — ABSENT from Outlook** |

No protected name appears in any duplicate group. Note: Christopher Snyder's email also appears on a different contact (Jay Armstrong) — that is the contamination pattern in §2, not a second Snyder record. Lindsay Sembrat's absence here matches the Nov 16 device finding (gone from iPhone, 1 record on stale iPad); recovery still awaits Robert's tap per the Nov 16 report §7F.

## 5. What this inventory does NOT establish

- Whether the Outlook set matches the device sets (cross-source overlap is a Phase 2 comparison; device pulls are a separate workstream).
- Whether any contact has a phone, address, birthday, or URL — the connector hides all of those.
- Whether the 336 no-email contacts are empty shells — they may hold phones/addresses invisible here. **Verify in Outlook before any delete.**

## 6. Files

- Raw pull + manifest + checksums: `~/workspace/contacts-dedupe/pulls/outlook-contacts-2026-11-22/` (`page-001.json` … `page-014.json`, `manifest.json`, `SHA256SUMS.txt`)
- Machine-readable summary: `~/workspace/contacts-dedupe/pulls/outlook-contacts-2026-11-22/scan-summary.json`
- Machine-readable groups + anomaly IDs (for the tap workflow): `~/workspace/contacts-dedupe/pulls/outlook-contacts-2026-11-22/scan-detail.json`
- Analysis script (reproducible): `~/workspace/contacts-dedupe/pulls/outlook-contacts-2026-11-22/analyze.py`
- This summary: `~/workspace/contacts-dedupe/pulls/outlook-summary-2026-11-22.md`
