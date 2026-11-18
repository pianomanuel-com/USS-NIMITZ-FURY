# Bookmarks Cleanup Report — 2026-09-29

Source: `~/workspace/user/files/Bookmarks.cleaned_copy.json` (1.3 MB Chrome bookmarks JSON).
Nothing was touched in any browser or live profile — files only, for Robert to import himself.

## Counts

| Measure | Value |
|---|---|
| Total URLs | 1,724 |
| Total folders | 949 |
| Roots used | bookmark_bar only (`other` and `synced` are empty) |
| Exact-duplicate URLs found | **0** |
| Exact-duplicate URLs removed | 0 (nothing to drop; see `dedupe-log.txt`) |
| Near-duplicate names (same name, different URL — all kept) | 43 groups (e.g. "Moises" ×5, "Google" ×4, "Meta AI" ×4, "reMarkable" ×3) |

## Folder structure

- One top-level folder on the bookmark bar: **ManuelOps-Clean**.
- Inside it, bookmarks are organized as **one folder per domain** (e.g. `youtube.com`, `google.com`, `icloud.com`), alphabetically ordered.
- 657 of the 949 folders hold exactly **1 URL** — this is why the collection feels like "1000+ bookmarks opening at once": it is ~950 tiny folders, not a handful of big ones.
- Largest folders: `youtube.com` (35), `google.com` (22), `share-intra.philips.com` (20), `omnitfs` (19), `confluence.omnicell.com` (17), `native-instruments.com` (14), `tfs2` (13), `uaudio.com` (12), `sds-inc.atlassian.net` (11).

## Files delivered (`~/workspace/bookmarks/`)

1. **`bookmarks-cleaned.json`** — Chrome-format JSON, same structure as the source. Zero exact-duplicate URLs existed, so content is identical to the source; re-serialized and re-validated (parses clean, 1,724 URLs / 949 folders). Chrome can import via Bookmark Manager → ⋮ → Import bookmarks (JSON must first be converted — see note below).
2. **`bookmarks-cleaned.html`** — Netscape bookmark format. Verified: 953 `<DL>` blocks balanced, all 1,724 URLs round-trip byte-exact. Imports into **Safari** and **Chrome**.
3. **`dedupe-log.txt`** — what was dropped (nothing) and the rule used (keep first, drop later exact-URL dupes; when in doubt, keep).
4. **`basics.html`** — draft start page of essential links, 4 groups: Daily (Gmail, Google Calendar, Drive, iCloud Mail, iCloud), Ship/Dev (Jira, GitHub ManuelOps), AI (Meta AI, Grok), Music (Newzik Web, YouTube). All URLs taken from his actual bookmarks except the Jira/GitHub URLs, which are his own stated workspace addresses. **Draft — tell Eve which to add/remove.**

## Import steps

**Safari:** File → Import From → Bookmarks HTML File… → choose `bookmarks-cleaned.html` → Import.
**Chrome:** ⋮ → Bookmarks and lists → Bookmark manager → ⋮ (top right) → Import bookmarks → choose `bookmarks-cleaned.html`.
(Note: Chrome does not import raw JSON bookmarks files — the HTML file is the import path for both browsers.)

## Notes

- The 43 near-duplicate *names* are different URLs (e.g. two "Avid" links to different Avid pages) — all kept per the when-in-doubt-keep rule.
- The collection includes private/internal hosts (10.x IPs, omnicell/philips intranet) — normal for his work bookmarks; the cleaned files stay local and private.
- If Safari still tries to open everything at once after import, the fix is on the Safari side (the earlier `clear_safari_cache.py` runbook covers the session-restore side of this).
