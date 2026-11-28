# Mac contacts inventory — Nov 22, 2026 (Phase 1, inventory only)

**Result: COMPLETE — 1,419 distinct Mac contacts pulled live. Read-only; nothing deleted, merged, or edited.**

## Status

- **Device:** "Macintosh HD" (`81fa8bcf-c36e-95d7-7241-608d7655d33c`, MacBookPro18,3, M1 MacBook Pro, macOS 13.1). Came online Nov 22, ~10:56 PM EST (last seen 2026-11-23T03:56:09Z); contacts permission granted.
- **Total:** **1,419 distinct contacts** (1,444 platformId rows; 25 are the same record returned twice — see suffix note below).
- **Freshness:** FRESH — live pull Nov 22, 10:59 PM – 11:52 PM EST (2026-11-23T03:59–04:52Z).
- **Cached fallback:** none — the Mac's contacts have never synced to Muse's cached store (`contacts_never_synced: true`); the live pull is the only source.

## How it was pulled

Live `contacts.search` caps at 100 per call with no offset, and its query is a substring/full-text match, not a first-letter filter. Two stages:

1. **Letter slices A–Z** (32 files, 2,500 rows): every slice except Q hit the 100 cap. Merged by platformId they yielded only 780 distinct contacts (~55%) — the same top-ranked contacts dominate every query.
2. **Targeted name batches** (34 batches × 20 names, 103 files): the 661 names in Robert's pasted list missing from the letter slices were queried one by one (`limit: 5` per name), closing the gap. 34 of 34 batches complete; batch 07 split into 7 part files, batch 10 into 4.

Total: **135 slice files, 3,267 rows**, merged to 1,419 distinct contacts.

## Pasted-list cross-check (Robert's list, Nov 22, 10:59 PM EST)

- Pasted: **1,417 lines, 1,412 unique normalized names**. Live pull: **1,411 unique normalized names**.
- **In paste but NOT in live: 1 name** — "luke m. wehner". The Mac holds it as "Luke M. M. Wehner" (×2 records) — a display-name variant, not a missing contact.
- **In live but NOT in paste: 0.** Every live name appears in the paste.
- First-letter distribution matches the paste on every letter (e.g. M 130/130, S 133/133, J 145/145; C 102 live vs 101 paste — the one Luke variant). Coverage is effectively complete. The paste was used as a cross-check only, never as authority over live data.

## Duplicate-signal groups (Nov 22 taxonomy)

| Signal | Mac (1,419) |
|---|---|
| Exact same name | 8 groups / 16 contacts |
| Same first+last name tokens | 32 groups / 65 contacts |
| Exact same content (name + phones + emails) | **7 groups / 14 contacts (7 extra copies)** |
| Same phone on 2+ DIFFERENT contacts | 219 groups / 353 contacts |
| Same email on 2+ DIFFERENT contacts | 38 groups / 77 contacts |

Exact-content pairs (7): Amrita Khatri; Barron B. Mack, Jr.; Carol Woody; Cathy Gregory; Chalapathi Rao; Katie Clarke, PMP, CSM; Luke M. M. Wehner. (Barron, Katie Clarke, John Kinyanjui PhD, Sandra Lane CPO also appear as iPhone exact-content pairs — the Mac set largely mirrors the iPhone set.) Shared phone/email across different names is mostly field contamination — never a delete signal on its own (Nov 16 rule).

**⚠️ Suffix-variant note — read before quoting the raw count:** the live API returns 25 macOS records twice, once as `<UUID>` and once as `<UUID>:ABPerson`. They are the same underlying record, not duplicates. Counting raw platformIds gives 1,444 and 31 exact-content groups / 32 extra copies; counting distinct records gives **1,419 and 7 groups / 7 extra copies**. All numbers in this summary use the deduped count. The same `:ABPerson` suffix pattern appears in the iPad cache — the iPad's Nov 22 counts were NOT re-audited for it, so the iPad's 431 extra copies may be overstated by the same effect. Flag for Phase 2.

## Field anomalies (contacts affected)

| Anomaly | Mac |
|---|---|
| vCard junk embedded in phone values | 188 |
| Display name IS an email address | 52 |
| No phone and no email | 97 |
| Short / non-phone value in phone field | 47 |
| Doubled token in display name | 24 |
| Malformed email | 9 |
| Digits in display name | 9 |
| Letters in phone value (other) | 4 |
| Email-shaped value in phone field | 4 |
| Slash in display name | 1 |

Not scanned on the Mac (live format has no such fields): addresses, organizations, job titles, birthdays, notes, URL/website fields. The 97 no-phone/no-email contacts may hold address-only data — verify on the Mac before any delete.

## Protected names — all three present, ×1 each

| Protected contact | Mac |
|---|---|
| **Aaron Wharton** | **1** — `E068DADC-…:ABPerson`, abwharton@yahoo.com, phones 412-400-7696 / 412-821-2531 |
| **Christopher Snyder** | **1** — `D15555C1-…:ABPerson`, christopher.snyder@omnicell.com, phones 724-741-1023 / 724-741-6734 |
| **Lindsay Sembrat** | **1** — "Lindsay Elyse Sembrat", `182FA1DC-…:ABPerson`, lindsay@synergystaffing.com, phones 412-539-1433 / 412-904-5300 |

No merge/delete proposed for any of them. Lindsay was absent from Google and Outlook — she lives on the devices only, and the Mac confirms her device record (her earlier absence from the letter-only pull was a coverage gap, not a true absence).

## Cross-device overlap (Mac ↔ iPhone)

- Fingerprints: Mac 1,412, iPhone 1,416, **common 1,399**; Mac-only 13, iPhone-only 17. Mac contacts in common fingerprints: 1,406; iPhone: 1,403.
- PlatformIds shared between Mac and iPhone: **0** (platformId is per-device-store) — cross-device matching works by fingerprint only.
- The Mac set is essentially the iPhone set: 1,399 of 1,412 Mac fingerprints are also on the iPhone. Mac-only fingerprint names include Dom AutoGlass, Hugging Face, Jay Armstrong, Jeff Rawn, Joel Veigas, Karessa Hinkle, Katie Ann Manuel, Lynn Zurbrick Sherman, Nikki Fetzick, Scott Morlock, Sheetz, Tony Zekas, William Kiser. (Some names appear on both devices' "only" lists with different content — same name, different record.)

## Fidelity caveats

- A few corrupted phone values contain very long backslash runs (Carissa Johnston, Ashley Holahan, Jena Gutshall, Lindsay Sembrat). Pull workers transcribed them approximately — exact backslash-run lengths may differ between pulls (e.g. Carissa Johnston's second phone: 753 chars in some slices vs 1,129 in others). Presence-based anomaly counts are unaffected; exact backslash lengths are not byte-verified.
- One S-batch worker stripped junk characters from some phone values keeping digits only; one worker spliced Carissa Johnston's record bytes from a sibling pull (same platformId). Bill and Jan Smith's dagger character rendered as mojibake in some pulls; the clean U+2020 † copy was used.
- 14 platformIds show more than one fingerprint variant across slices (transcription differences only).

## Files (all under `~/workspace/contacts-dedupe/pulls/mac-contacts-2026-11-22/`)

- `live/` — 135 slice files (`q-a.json` … `q-z.json`, O/S/T part files, `q-target-NN-pN.json` targeted parts)
- `batches/` — `target-01.txt` … `target-34.txt` + `_index.json`; `make-batches.py`
- `pasted-list-2026-11-22.txt` — Robert's pasted list (1,417 lines)
- `mac-merged-2026-11-22.json` — 1,419 deduped records
- `mac-analysis-2026-11-22.json` — full taxonomy output (groups, anomalies, protected, cross-check, iPhone overlap)
- `analyze-mac.py` — merge + taxonomy script (reuses the Nov 22 taxonomy)
- `manifest.json` — pull record
- `mac-summary-2026-11-22.md` — this file
