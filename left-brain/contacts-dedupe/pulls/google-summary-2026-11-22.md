# Google Contacts — inventory summary (Phase 1, read-only)

**Account:** pianomanuel@gmail.com · **Pull:** Nov 22, 2026, ~9:05 PM EST · **Connector:** Google Contacts — connected, no blocker
**Total contacts pulled:** 1,329 (2 pages: 1,000 + 329; API `totalItems` = 1,329 — complete, no gap)
**Nothing was deleted, merged, or edited.**

## Duplicate signals (same taxonomy as Nov 16 device report)

| Signal | Groups | Contacts involved |
|---|---|---|
| Exact same name | 0 | 0 |
| Same first+last name tokens | 29 | 59 |
| Exact same content (name + phones + emails) | 0 | 0 |
| Same phone on 2+ different contacts (naive) | 47 | 98 |
| Same phone on 2+ different contacts (**junk-aware**) | **233** | **545** |
| Same email on 2+ different contacts | 41 | 84 |

The junk-aware phone count is the honest one: Google stores multiple numbers semicolon-joined inside a single phone entry, often with embedded vCard junk, so naive normalization hides most sharing. Spot-checked — the sharing is real, and mostly **contamination, not duplication** (e.g. the Omnicell main number sits on Gregg Campanyo and Lianne Lessard; Christopher Snyder's work email sits on Jay Armstrong). Same rule as Nov 16: never delete on shared-phone/email alone.

Notable same-first+last pairs: Ashley Manuel Connelly / Ashley Manuel-Connelly; Luke M. M. Wehner / Luke M. Wehner; Dr. Duke Thomas / Dr. Dr. Duke Thomas; MD David Provenzano ×3 variants; Carol Woody / Carol and Robert Woody; Maggie Devlin-Manuel / Maggie Manuel. Known false pair present: The Good Feet Store / The UPS Store — do not merge.

## Field anomalies (contacts affected)

| Anomaly | Count |
|---|---|
| vCard junk embedded in phone values (`itemN.X-ABLabel…`, `X-SOCIALPROFILE…`) | 139 |
| Short / non-phone value in phone field (naive, incl. junk) | 126 |
| Short / non-phone value, junk excluded (real) | 1 (`first middle last`, value `phones`) |
| Letters in phone value, non-junk | 3 |
| Same number under multiple labels (junk-aware) | 118 |
| Duplicate phone label in one contact | 0 |
| Duplicate email label in one contact | 0 |
| Doubled token in display name | 24 |
| Display name IS an email address | 35 |
| No phone and no email | 102 — all 102 bare (no address, org, URL, or birthday in the pull) |
| Digits in display name | 7 |
| Slash in display name | 1 |
| Email-shaped value in phone field | 0 |
| Malformed email | 0 |
| Empty display name | 3 |

## Protected names

| Name | Google Contacts records |
|---|---|
| Aaron Wharton | **1** — `people/c4103753464680593076` (2 phones in one junk-joined value, abwharton@yahoo.com) |
| Christopher Snyder | **1** — `people/c1684391197107905132` (christopher.snyder@omnicell.com) |
| Lindsay Sembrat | **0 — ABSENT** (no record in Google Contacts) |

No merge/delete proposed for any protected name. Note: Aaron and Christopher are present here in Google even though the Nov 16 device report found them gone from both devices; Lindsay is absent everywhere checked so far.

## Blockers / limits

- **No connector blocker.** Google Contacts connector is connected and the full set pulled cleanly. (Gmail mail remains disconnected — untouched, not used.)
- **Outlook URLs: NOT verifiable from this pull.** The `urls` field returned empty for all 1,329 contacts, and zero `outlook.com` email addresses were found. Same practical limitation as the device contacts.
- Google's set is flattened vs. the devices: at most one phone entry and one email entry per contact; zero exact-name / exact-content duplicate groups, unlike the iPad's 127 / 115 on Nov 16.

## Files

- Raw pages + merged export + manifest: `~/workspace/contacts-dedupe/pulls/google-contacts-2026-11-22/` (`page-01.json`, `page-02.json`, `all-contacts.json`, `manifest.json`)
- Machine-readable analysis: `analysis.json`, `analysis-refined.json` (same folder)
- This summary (JSON twin): `~/workspace/contacts-dedupe/pulls/google-summary-2026-11-22.json`
