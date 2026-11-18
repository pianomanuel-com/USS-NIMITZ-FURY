# MANIFEST — Microsoft 365 Import, Edition 2026-10-20 v1

- **Edition:** 2026-10-20 v1 — the first import in this folder. No earlier import existed here and nothing was overwritten from a prior edition. (One zero-record stub file produced by a failed first mail attempt *within this same build* was replaced by the successful run; see Incidents.)
- **Account:** pianomanuel@gmail.com — the single linked, default account on each of the three connectors (Outlook Mail, Outlook Calendar, Outlook Contacts). All three verified `connected`, `needs_reauth: false`, before any data was read.
- **Method:** COPY-ONLY reads through the connectors' own permissions (`/opt/hatch/bin/outlook-mail`, `outlook-calendar`, `outlook-contacts`). Nothing at the source was modified, moved, or deleted. Nothing was sent.
- **Harness:** `run_import.py` (contacts / calendar / mail metadata) and `run_bodies.py` (mail bodies), both preserved in this folder. Paging followed each connector's `next_page_token` chain to its end in every source.

## 1. Contacts — Outlook Contacts

- **Retrieved: 538 contacts** (6 pages × 100), all fields the connector returns per record (names, emails, phones, organization, title, notes where set).
- **Reported total:** the connector's `list` response carries no total count field (verified keys: `contacts`, `count`, `next_page_token`, `ok`), so there is no source-reported total to reconcile against. Completeness rests on paging to the end of the token chain.
- **File:** `contacts.json` (217,266 bytes).

## 2. Calendar — Outlook Calendar

- **Retrieved: 17 events**, spanning 2018–2026 (2018: 4, 2019: 1, 2021: 1, 2023: 2, 2026: 9).
- **Window swept: 1990-01-01 → 2036-01-01 UTC** — the widest practical coverage.
- **Limit hit and worked around:** the API rejects any single request whose range exceeds **1825 days** (first attempt failed with HTTP 400 `ErrorInvalidRequest`). The sweep therefore ran in 10 chunks of 1820 days, paging within each chunk, deduplicated by event id.
- **Connector limits to note:** the connector exposes no calendar-enumeration command, and returned events carry no calendar identifier — events are imported at account level, unattributed to a named calendar.
- **File:** `calendar-events.json` (16,118 bytes).

## 3. Mail — Outlook Mail

- Listed with `--include-likely-spam` so bulk mail addressed to 25+ people was **not** silently excluded (the connector's default filter). All six standard folders were swept; paging ran to the end of each token chain.
- **Reported totals:** the connector's `list` response carries no total-count field (verified keys: `count`, `messages`, `next_page_token`, `ok`, `retrieved_at`), so counts below are retrieved counts with chain-exhaustion as the completeness test.
- **Bodies:** the brief's cap was the 500 most recent per folder. Every folder is below 500, so **full bodies were imported for all 290 messages — the cap never bit. 290 attempted, 290 saved, 0 failed.**

| Folder | Metadata | Bodies | Date range (UTC) | Metadata file | Bodies file |
|---|---|---|---|---|---|
| inbox | 204 | 204 | 2019-07-09 .. 2026-10-14 | `mail-inbox.json` (158,981 B) | `mail-bodies-inbox.json` (1,619,854 B) |
| sentitems | 71 | 71 | 2016-05-31 .. 2019-07-09 | `mail-sentitems.json` (55,747 B) | `mail-bodies-sentitems.json` (448,052 B) |
| drafts | 6 | 6 | 2020-04-15 .. 2026-10-19 | `mail-drafts.json` (3,840 B) | `mail-bodies-drafts.json` (11,456 B) |
| archive | 9 | 9 | 2020-03-19 .. 2026-07-01 | `mail-archive.json` (8,564 B) | `mail-bodies-archive.json` (767,130 B) |
| junkemail | 0 | 0 | — (empty at source) | `mail-junkemail.json` (131 B) | `mail-bodies-junkemail.json` (136 B) |
| deleteditems | 0 | 0 | — (empty at source) | `mail-deleteditems.json` (134 B) | `mail-bodies-deleteditems.json` (139 B) |
| **Total** | **290** | **290** | | | |

- Bodies are stored per folder as `messages_by_id` (full message as returned by `get`, including `cc`, `body`, `body_type`). The `mail-bodies-*.jsonl` files are the per-message checkpoints the bodies run wrote as it went (same content, append format); `mail-bodies-report.json` and `bodies-run.log` record the run: 290 attempted / 290 saved / 0 failed per folder.

## Incidents (both recovered, disclosed for the audit trail)

1. **Calendar range cap** — first calendar call failed HTTP 400 (range > 1825 days). Recovered by the chunked sweep above. No data lost.
2. **Mail attempt 1 false alarm** — the first mail run's harness flagged "RATE LIMITED (429)" and stopped before writing data. Root cause was in *my harness*, not the provider: it substring-scanned the whole response payload, and the text "429"/"rate limit" appeared inside an ordinary message's preview text. The provider never returned a 429. The harness was fixed to inspect only the error path of non-ok responses, and the rerun completed with **0 errors**. The failed attempt's log is preserved as `import-log-mail-attempt1.json`; the successful mail run's log is `import-log-mail.json` (8 calls, 0 errors). No genuine rate limit was hit anywhere in this import.

## Errors outstanding

None. No source is blocked; no cap silently truncated anything. The only structural limits are the connector's own: no source-reported totals for contacts/mail lists, no calendar enumeration or per-event calendar attribution, and the 1825-day per-request calendar range (chunked around, above).

## Full file list (this folder)

| File | Bytes |
|---|---|
| MANIFEST.md | (this file) |
| contacts.json | 217,266 |
| calendar-events.json | 16,118 |
| mail-inbox.json | 158,981 |
| mail-sentitems.json | 55,747 |
| mail-drafts.json | 3,840 |
| mail-archive.json | 8,564 |
| mail-junkemail.json | 131 |
| mail-deleteditems.json | 134 |
| mail-bodies-inbox.json | 1,619,854 |
| mail-bodies-sentitems.json | 448,052 |
| mail-bodies-drafts.json | 11,456 |
| mail-bodies-archive.json | 767,130 |
| mail-bodies-junkemail.json | 136 |
| mail-bodies-deleteditems.json | 139 |
| mail-bodies-inbox.jsonl | 1,610,612 |
| mail-bodies-sentitems.jsonl | 444,729 |
| mail-bodies-drafts.jsonl | 11,121 |
| mail-bodies-archive.jsonl | 766,599 |
| mail-bodies-junkemail.jsonl | 0 |
| mail-bodies-deleteditems.jsonl | 0 |
| mail-bodies-report.json | 482 |
| bodies-run.log | 245 |
| import-log-mail.json | 563 |
| import-log-mail-attempt1.json | 1,191 |
| run_import.py | 6,588 |
| run_bodies.py | 2,703 |
