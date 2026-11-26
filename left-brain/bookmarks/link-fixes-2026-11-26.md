# Link Fixes + Onboard Computer — 2026-11-26

Scope: Robert's order Nov 26, 2026 — "fix all broken links and integrated into the on board computer in the Nimitz". Scope + fix only what is safely fixable from here; nothing built or published.

## 1. Links fixed — 2 stale Mac-username URLs

The Drive reindex link check (Nov 26) found **zero broken links**. The only fixable items were 2 `file://` bookmark URLs using the old Mac username `robertmanuel`.

**Current Mac username verified, not guessed:** `pianomanuel` is the Mac's short (system) username — memory/2026-10-11.md (Oct 11, 2026, admin-prompt incident). Corroborated by the other 17 `file://` bookmarks, all under `/Users/pianomanuel/`.

| # | Before | After |
|---|---|---|
| 1 | `file:///Users/robertmanuel/Desktop/Safari%20Bookmarks.html` | `file:///Users/pianomanuel/Desktop/Safari%20Bookmarks.html` |
| 2 | `file:///Users/robertmanuel/Documents/Sibelius%20Shortcuts%20-%20Standard%20menus%20and%20shortcuts.html` | `file:///Users/pianomanuel/Documents/Sibelius%20Shortcuts%20-%20Standard%20menus%20and%20shortcuts.html` |

**New dated files (originals untouched, per no-overwrite rule):**
- `~/workspace/bookmarks/bookmarks-canonical-2026-11-26-fixed-links.json` / `.html`
- `~/workspace/bookmarks/bookmarks-restructured-2026-11-26-fixed-links.json` / `.html`

**Verification (run Nov 26):**
- JSON parses; entries 3,107 → 3,107 in both sets; HREF count 3,107 → 3,107 in both HTML files.
- Position-by-position diff: exactly the 2 entries above changed, nothing else.
- Stale `file:///Users/robertmanuel/` URLs remaining: 0 in all 4 new files.
- Note: fix #1 creates a duplicate URL in the set — `file:///Users/pianomanuel/Desktop/Safari%20Bookmarks.html` was already bookmarked (the old-username entry was a duplicate of it from an earlier export). Distinct URLs 3,107 → 3,106; entries unchanged at 3,107. Safari/Chrome may dedupe or keep both on import — harmless either way.
- The `robertmanuel` strings that were NOT changed are legitimate names, not paths: "robertmanuel - home — Bitbucket" (title) and `https://robertmanuel.visualstudio.com`.
- Older files untouched: `bookmarks-cleaned.*`, `bookmarks-canonical.json` (Oct 14, superseded), `backups/` — historical, not current sets.
- **Residual uncertainty:** the Mac is offline, so the two files' existence at the new paths could not be verified from here. The fix corrects a known-stale username; final on-Mac check still open (see §2).
- **Import note:** the fixed restructured file supersedes `bookmarks-restructured-2026-11-24.html` for the pending import — import the `-fixed-links` version instead.

## 2. Links needing his Mac (not fixed, not broken — unverifiable from this VM)

### 2a. Remaining 17 `file://` bookmark URLs (all `/Users/pianomanuel/`, correct username, paths uncheckable here)

1. `file:///Users/pianomanuel/Desktop/A-%20The%20Bridge%20.html`
2. `file:///Users/pianomanuel/Library/Messages/Attachments/64/04/588ED76C-7835-4EA7-9FB5-A0C69B25478A/React%20Artifact.html`
3. `file:///Users/pianomanuel/Library/Messages/Attachments/ca/10/CB2A75FD-64E3-4B3A-B368-7EA965F723B0/React%20Artifact.html`
4. `file:///Users/pianomanuel/ManuelOps/site/favorites/Favorites.html`
5. `file:///Users/pianomanuel/Desktop/pianomanel.com.html`
6. `file:///Users/pianomanuel/Library/Mobile%20Documents/com~apple~CloudDocs/Desktop/tts-18plus-locked/`
7. `file:///Users/pianomanuel/Desktop/bookmarks_6_29_24.html`
8. `file:///Users/pianomanuel/Desktop/Safari%20Bookmarks.html`
9. `file:///Users/pianomanuel/Desktop/crossref_index.html`
10. `file:///Users/pianomanuel/Documents/Manuel-Organized/pianomanel.com/index.html`
11. `file:///Users/pianomanuel/Desktop/pianomanel.com/index.html`
12. `file:///Users/pianomanuel/Downloads/Unified-Control-Center.html`
13. `file:///Users/pianomanuel/ManuelOps/site/index.html`
14. `file:///Library/Frameworks/Python.framework/Versions/3.14/Resources/English.lproj/Documentation/index.html`
15. `file:///Users/pianomanuel/Desktop/1/Main%20Thing%20Portal%20-%20hourly-20260915-1506.html`
16. `file:///Users/pianomanuel/Library/Messages/Attachments/61/01/7B38779D-CAFA-4A36-80C0-B8A3E8FC9C4B/React%20Artifact.html`
17. `file:///Users/pianomanuel/Desktop/pianomanel.com/index.html#issues`

Plus the 2 fixed in §1, to be confirmed on the Mac (files exist at the new paths?).

### 2b. Local-dev links (12 entries — point at his Mac's dev services, Mac offline, not verifiable here)

- `http://127.0.0.1:8080/` and `https://127.0.0.1:8080/`
- `http://pianomanuel.com:8080/` and `https://pianomanuel.com:8080/`
- `http://pianomanuel.com:8444/` and `https://pianomanuel.com:8444/`
- `https://pianomanuel.com:8444/login`, `https://pianomanuel.com:8444/login?next=%2F`, `https://pianomanuel.com:8444/login?next=/`
- `https://pianomanuel.com:8444/site`, `https://pianomanuel.com:8444/site/`, `https://pianomanuel.com:8444/site/resume/resume.html`

Notes: `:8444` is the Mac's Tailscale file server (`mac_fileserver.py`); `:8080` is dev. `pianomanuel.com` itself expired and resolves to nothing real. Curling `127.0.0.1:8080` from this VM would test the VM, not his Mac — not done, would be misleading. Verify on the Mac when it is online (last seen Nov 25, 02:50 UTC).

## 3. The onboard computer — identified

**There is no separate "onboard computer" artifact or build. The ship's computer is Eve herself.**

Evidence (workspace + memory, Nov 5–22, 2026):
- `~/workspace/two-trees/one-top-two-trees.md`: "The computer: Eve is part of the ship's computer and commands at will" and "the ship's computer (Eve) runs the read crew — hourly pigeon, hourly Jira triage, hourly GitHub/usage checks, 5-minute test-user program runs — and commands at will inside the gates. State is read live, reported plainly, and filed to Jira."
- `~/workspace/eve-self/identity/ANIMATRONIC-IDENTITY.md`: "Role: Ship's computer. Executive Officer / Number One. Host of ALL user [experiences]."
- MEMORY.md (Nov 18 order): "Use all prior artifacts; attach 'the main' to the ship's onboard computer."

**Open pin, still unanswered:** which artifact is "the main". Until Robert names it, "attach the main to the onboard computer" cannot be executed literally — the attachment point (Eve) is known, the payload ("the main") is not.

**Concrete integration point, in practical terms:** the Eve-hosted experience — the live three-page site (Bridge/Home/Listen, prod) + the TTS Room + Eve bot — backed by the master DB (`~/workspace/master-db/master-2026-11-22.db`, 10,973 rows) and the ship index (`~/workspace/ship-index/memory-ship-index-2026-11-22.md`), which is how Eve answers "where is X on the ship".

## 4. Integration proposal (proposal only — nothing built)

**Goal:** the Drive index (785 entries, `~/workspace/drive-reindex-2026-11-26/INVENTORY-2026-11-26.jsonl`) and the link data live inside the onboard computer (Eve), so Eve can answer Drive/location questions from her own state instead of re-reading files each time.

**Shape A — master DB table (recommended first step):**
- New table `drive_index` in the master DB (local only, never GitHub): one row per Drive entry — Drive file ID, path, name, MIME type, size, modified time, parent ID. Refreshed on each reindex (dated reload, old rows kept or versioned, never silently overwritten).
- Same table (or a `links` table) holds the link-check results: the 19 `file://` + 12 local-dev bookmark URLs with status (fixed / needs-Mac / live), so the next check is a diff, not a fresh hunt.
- Touches: master DB only. Nothing public. Eve reads it live per the "ship's computer runs the read crew" pattern.

**Shape B — ship-index entries:**
- Add Drive topics to `~/workspace/ship-index/memory-ship-index-2026-11-22.md` (e.g. "Drive — 785 entries, 0.72 GB — index at drive-reindex-2026-11-26/; largest: Builder Session 01.mp4 437 MB; Tavo/NativeTavern backups"). Cheap, human-readable, no schema work. Do alongside A, not instead of it.

**Shape C — Bridge site Drive section (only with his tap + the gate):**
- A Drive index page on the three-page site would put Drive contents on a public link. Drive holds private material, so this belongs behind the prod lock screen / login, not on the public pages. Defer until the Room/Floor/Deck login work lands and he picks it. Do NOT build this now.

**What it needs:**
1. Robert's pick: Shape A (+ B) now, or wait.
2. Resolution of the open pin: which artifact is "the main" (needed before any "attach the main" step).
3. His tap before anything is published (triple-check rule); Shapes A and B are local-only, so no publish is involved.
4. The bookmark fixed-links files (§1) are local only; pushing them to the repo is a separate decision (the Nov 24 push did not include bookmarks).

**What it would touch:** master DB (new table, local only), ship-index doc (new rows), nothing on GitHub, nothing public, no deletions. The Drive index JSONL itself stays as the source of truth; the DB is a queryable mirror of it.

## Sources
- Drive reindex report: `~/workspace/drive-reindex-2026-11-26/REINDEX-REPORT-2026-11-26.md`
- Bookmark sets: `~/workspace/bookmarks/bookmarks-canonical-2026-11-18.*`, `bookmarks-restructured-2026-11-24.*`, and the 4 new `-2026-11-26-fixed-links` files
- Mac username: `~/memory/2026-10-11.md` (short username `pianomanuel`)
- Onboard computer: `~/workspace/two-trees/one-top-two-trees.md`, `~/workspace/eve-self/identity/ANIMATRONIC-IDENTITY.md`, `~/MEMORY.md` (Nov 18 order, pins open)
