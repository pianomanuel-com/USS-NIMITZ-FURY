# Repo Structure Audit — 2026-11-22

**Order:** "All the repos should be inside the folder structure of USS-NIMITZ-FURY. Correct in GitHub."
**Mode:** AUDIT ONLY. Nothing was pushed, merged, deleted, or changed on GitHub. Nothing in the keeper was modified. This report is the plan; Robert taps it before anything moves.
**Audited:** Sun 2026-11-22, ~16:03–16:10 EST (21:03–21:10 UTC), via the GitHub connector MCP (`/opt/hatch/bin/github`, signed in as `pianomanuel`), the local verified keeper copy, and the master database.
**Keeper local copy:** `~/workspace/keeper-publish-staging/` — main @ `c433a533`, 4,066 files (verified Nov 18).
**Master DB:** `~/workspace/master-db/master-2026-11-22.db` (trunk_app 8,769 / trunk_tts 859 / trunk_bridge 1,345 rows).

## Verdict in one paragraph

Three repositories are visible through the connected GitHub App, all under `pianomanuel`. One of them IS the keeper. The other two sit outside it: `TTS-i-SURRENDER` (a Grok project repo holding 14 iPhone photos and one bridge video — no TTS text or audio at all) and `pixel-frost-delta-prism` (a generic Grok app-builder sandbox scaffold — no ship content). Four more names from the record — `star-ship`, `USS-PHOENIX-FURY`, `uss-nimitz-fury-docs`, `uss-nimitz-fury-wiki` — could NOT be found anywhere through any route tried; they are not correctable until Robert says where they live. The keeper on GitHub has also moved ahead of the local copy: live main is at least 30 commits past `c433a533`, so any import must be re-based on a fresh pull first. The first import batch (TTS / i-surrender) has a complete plan in §7 below — recommended as a **reference import** (manifest only), because the keeper's own staging rules forbid photo/video binaries.

## 1. Repositories visible via the GitHub App

`search_repositories` with `user:pianomanuel` returns **3 repos total**. These are the only repos the connected GitHub App installation can see.

| Repo | Visibility | Default branch | Created | Last push (UTC) | Size | Description |
|---|---|---|---|---|---|---|
| `pianomanuel/USS-NIMITZ-FURY` | private | `main` | 2026-11-17 | 2026-11-22 19:56:08 | 18,385 KB | "Top-level home of the USS-NIMITZ-FURY ship." — **the keeper** |
| `pianomanuel/TTS-i-SURRENDER` | private | `main` | 2026-11-19 23:56 | 2026-11-19 23:56:27 | 13,226 KB | (none) |
| `pianomanuel/pixel-frost-delta-prism` | private | `main` | 2026-11-20 00:53 | 2026-11-20 00:53:39 | 689 KB | (none) |

## 2. The orgs: USS-NIMITZ-FURY and uss-nimitz-fury

- There is **one** org, not two. GitHub org logins are case-insensitive: `github.com/USS-NIMITZ-FURY` and `github.com/uss-nimitz-fury` both resolve to the same org page, display name **USS-STARSHIP-NIMITZ-FURY**.
- The org page states: **"This organization has no public repositories."**
- `search_repositories` with `org:USS-NIMITZ-FURY` / `org:uss-nimitz-fury` fails with Validation Failed — "the resources do not exist or you do not have permission to view them." The GitHub App is not installed on the org (or has no permission there), so **private org repos, if any exist, are unverifiable through this route**. That is a visibility limit, not proof the org is empty.
- Consequence: this audit can only correct what is visible under `pianomanuel`. Anything living only under the org needs either the App installed on the org or a browser check by Robert.

## 3. Named repos that could NOT be found

| Name | Evidence | Status |
|---|---|---|
| `pianomanuel/star-ship` | Public page `github.com/pianomanuel/star-ship` → **HTTP 404**. `user:pianomanuel` search lists only the 3 repos in §1. `repo:pianomanuel/star-ship` → Validation Failed (not visible to the App). | **NOT FOUND.** The earlier record ("star-ship is PUBLIC") cannot be verified. It may have been deleted, renamed, moved under the org, or created under a different account. Do not treat it as a repo to correct until its location is confirmed. |
| `pianomanuel/USS-PHOENIX-FURY` | Public page → **HTTP 404**. Bare-name search `USS-PHOENIX-FURY` → **0 results**. `repo:` query → Validation Failed. | **NOT FOUND.** Record says "created Nov 19" — no trace of it under `pianomanuel` or in global search. Possibly created under the org (unverifiable, §2) or never actually created. |
| `uss-nimitz-fury-docs` | Bare-name search → **0 results**. `repo:pianomanuel/uss-nimitz-fury-docs` → Validation Failed. | **NOT FOUND** as a standalone repo. |
| `uss-nimitz-fury-wiki` | Bare-name search → **0 results**. `repo:` query → Validation Failed. | **NOT FOUND** as a standalone repo. Note: these two may be a repo's docs/wiki feature rather than repos (a GitHub wiki lives in `<repo>.wiki.git`). Needs Robert's clarification. |

**Privacy flag (carried, not acted on):** the earlier record says ChatGPT flagged `star-ship`'s README/database-seed reference as a P0 privacy item. Since `star-ship` cannot be found, nothing was moved or published from it. If it resurfaces, that privacy review must happen BEFORE anything from it is imported or published.

## 4. Keeper status: the local copy is behind live main

- Local staging copy: main @ `c433a533` (PR #5 merge, Nov 18).
- Live main head: `07c18cc9` — "Add verbose configuration template for ship builds and Living Book continuity" (2026-11-20 06:18 UTC).
- The newest **30 commits on live main are all Nov 20** (a Grok-side burst: Living Book continuity entries — Judo green belt age 8, Trinitaria/Diamanté homes — standing orders, Firebase Hosting config, digital-signature footers, TTS integration options). `c433a533` is not among them. The local copy is **at least 30 commits stale**.
- Live `pushed_at` is 2026-11-22 19:56 UTC (14:56 EST, during today's voice call), but the newest commit on main is Nov 20 06:18 UTC — so the Nov 22 push went to some other ref/branch, not main. Unexplained; worth one check before any import.
- **Rule for the import:** re-pull live main and re-verify the tree before executing any plan in §7. The folder targets below are grounded on the local copy's structure (which matches live main's top level: `README.md`, `MANIFEST.md`, `READINESS.md`, `EXCLUSIONS.md`, `left-brain/`, `right-brain/`), but file-level facts must be re-checked after the pull.

## 5. Inside vs outside the keeper

| Repo | Inside the keeper's folder structure? | Basis |
|---|---|---|
| `pianomanuel/USS-NIMITZ-FURY` | **Yes — it IS the keeper** | Top level: `left-brain/` (Logic) + `right-brain/` (creative hull), 4,066 files locally. |
| `pianomanuel/TTS-i-SURRENDER` | **No** | Nothing from it exists in the keeper (verified: zero filename matches for any of its 19 files). |
| `pianomanuel/pixel-frost-delta-prism` | **No** | Nothing from it exists in the keeper. |
| `star-ship`, `USS-PHOENIX-FURY`, `uss-nimitz-fury-docs`, `uss-nimitz-fury-wiki` | **Cannot be determined — repos not found** | See §3. |

**Totals: 3 repos visible. 1 inside (the keeper itself). 2 outside. 4 named repos not found.**

## 6. The two repos outside the keeper

### 6.1 `pianomanuel/TTS-i-SURRENDER` — TTS-trunk content by name, media by content

- **What it holds (19 files, ~13.7 MB):** 14 JPEG photos + 1 MP4 video, all under `attachments/`; plus 3 tiny text files at root (`.gitignore` 51 B, `AGENTS.md` 141 B, `AGENTS.project.md` 262 B) and `.grok/status` (90 B).
  - Photos: `IMG_3585.jpg`, `IMG_3587.jpg`, `IMG_3606.jpg`, `IMG_3695.jpg`, `IMG_3703.jpg`, `IMG_3704.jpg`, `IMG_3705.jpg`, `IMG_3706.jpg`, `IMG_3707.jpg`, `IMG_3708.jpg`, `IMG_3728.jpg`, `IMG_3732.jpg`, `IMG_3733.jpg`, and `25FABB09-FB39-4F3B-A9FA-430DDA382FEE` (259,502 B, no extension — confirmed JPEG by JFIF magic bytes). iPhone photo series; **subjects unverified — never publish or describe their content without review**.
  - Video: `attachments/bridge-intro-video.mp4` (7,140,842 B).
- **What it does NOT hold:** no TTS text, no MP3 audio, no scripts, no Floor 13 or Surrender Hours material. The name says TTS; the content is photos + one bridge video. (Its `AGENTS.project.md` says "This conversation belongs to a Grok project" — it is a Grok project repo holding files Robert uploaded in that project.)
- **Duplicates vs the keeper:** NONE by filename (checked: no `IMG_35*`/`IMG_36*`/`IMG_37*`, no `bridge-intro-video*`, no `25FABB09*` anywhere in the 4,066-file keeper tree).
- **Related-but-different keeper content (NOT duplicates):** `right-brain/uss-surrender-bridge/` (the Surrender bridge site); `left-brain/consolidation/stage/TTS/` and `css-surrender-backup/` / `css-surrender-mirror/` (Surrender web-player HTML/txt, duplicated 3–4× inside the keeper — 171 git-trunk rows in the master DB's `trunk_tts`); `left-brain/tts-player/` (player code); `left-brain/your_files/tts/` (`TAGS.md`, `tags.yaml` only). The keeper deliberately EXCLUDES Surrender trilogy/Floor 13 texts and audio and all audio/video/photo binaries (keeper `README.md`, "What is NOT here"; `EXCLUSIONS.md` lists the Surrender MP3s, chapter texts, vol 2–5 scripts and the Floor 13 zip as "denied filename pattern" / "personal street token" / "never-share/never-publish").
- **Recommendation:** **Import — as the first batch (§7).** It is TTS-trunk content by Robert's own label (see §6.3), it is private, and it is small. But the binaries collide with the keeper's no-binaries staging rule, so the recommended form is a reference import (Option A).

### 6.2 `pianomanuel/pixel-frost-delta-prism` — Grok tooling, not ship content

- **What it holds (~689 KB):** a generic Grok "App Builder" workspace scaffold. `package.json` name is `app-builder-workspace` (private, TanStack Start + React + Vite + PGlite + better-auth). Root: `AGENTS.md` (19 KB — "The single source of truth for the App Builder sandbox contract. You are Grok Build, in an isolated Linux sandbox…"), `src/` (`components/`, `lib/` only), `server/`, `scripts/` (26 Grok harness scripts: `grok-pwa-plugin`, `check-auth-invariant`, `browser-smoke`, `brand-check`…), `migrations/auth/`, `public/__grok/`, `artifacts/browsed_files/`, `screenshots/` (empty, `.gitkeep` only), `vercel.json`. No README, no ship/TTS/Bridge content of any kind.
- **Duplicates vs the keeper:** none.
- **Recommendation:** **Leave standalone. Do NOT import.** It is Grok build tooling, not Robert's content, and importing a Node scaffold (with `package-lock.json`, 261,937 B) would bloat the keeper for no ship value. If it ever becomes the home of a real app, revisit then. No action now.

### 6.3 The "i-surrender" label — recorded

Per Robert, Nov 22, 2026 (now in `MEMORY.md`): **"i-surrender" is his internal label for the TTS (trunk)** — repos named `i-surrender`, `TTS-i-SURRENDER`, `USS-I-SURRENDER`, `uss-surrender` are TTS-trunk content. Of those four names, **only `TTS-i-SURRENDER` exists as a repo** (verified above). `USS-I-SURRENDER` and `uss-surrender` return 0 search results; no `i-surrender` repo exists. So the TTS / i-surrender import batch is exactly one repo: `TTS-i-SURRENDER`.

## 7. IMPORT PLAN — first batch: TTS / i-surrender into the keeper (Robert taps before anything is pushed)

**Batch:** 1 repo — `pianomanuel/TTS-i-SURRENDER` @ `main` (19 files, ~13.7 MB).
**Target structure:** the keeper's two trunks — `left-brain/` (Logic) for text/manifests, `right-brain/` (creative hull) for media, if media is imported at all.

### 7.1 What duplicates content already inside the keeper

- **Nothing.** Zero filename matches between the repo's 19 files and the keeper's 4,066 files. The repo's media does not duplicate the keeper's Surrender HTML/txt, the `uss-surrender-bridge` site, the TTS player code, or anything else.
- The closest keeper relatives are the Surrender web-player copies (`consolidation/stage/TTS/`, `css-surrender-backup/`, `css-surrender-mirror/`) — different files (HTML/txt), not the same content as the photos/video.

### 7.2 What stays out (both options)

- `.gitignore` (repo-specific) and `.grok/status` (Grok tooling state) — never imported.
- Any file whose subject, on review, turns out to be non-ship personal material — held for Robert's say, not imported blind. (Photo subjects are unverified.)

### 7.3 Option A — RECOMMENDED: reference import (manifest only, binaries stay in the source repo)

Respects the keeper's Nov 17 staging rule ("No audio, video, or photo binaries") and keeps the keeper text-only.

| # | Step | Source → target |
|---|---|---|
| A1 | Re-pull live keeper main; re-verify the target folders exist and no name collisions appeared in the Nov 20 commits. | — |
| A2 | Copy the 2 text files as provenance. | `TTS-i-SURRENDER/AGENTS.md` + `AGENTS.project.md` → `left-brain/tts/imports/tts-i-surrender/AGENTS.md`, `AGENTS.project.md` |
| A3 | Write the import manifest (new file, ~2 KB). | → `left-brain/tts/imports/tts-i-surrender/manifest.md` — lists all 19 source files with size + sha256, source repo URL + commit, and the note "binaries held in source repo; not copied into the keeper". Get each file's sha256 from the GitHub blob SHAs already recorded (root listing) or re-fetch at execution time. |
| A4 | Record the hold-out in the keeper's exclusion accounting. | Append one row to `EXCLUSIONS.md`: the 14 photos + 1 video, "held in source repo `pianomanuel/TTS-i-SURRENDER`, referenced by manifest, not copied — binaries rule". |
| A5 | Push as one small snapshot-push (a few KB, one call, ≤4 MiB limit easily met), then verify on main. | Branch per the snapshot-push procedure; Robert's tap for the merge (merges are always his tap). |

**Result:** the keeper's folder structure gains a complete, verifiable record of the TTS / i-surrender repo; the media stays where it is; nothing is duplicated; the no-binaries rule stands.

### 7.4 Option B — full file import (only on Robert's explicit override of the no-binaries rule)

| # | Step | Source → target |
|---|---|---|
| B1 | Same re-pull and re-verify as A1. | — |
| B2 | Import the 2 AGENTS text files. | → `right-brain/tts-i-surrender/AGENTS.md`, `AGENTS.project.md` |
| B3 | Import the 14 JPEGs. | → `right-brain/tts-i-surrender/media/` (14 files, ~6.6 MB total; largest 911,306 B — fits the ≤4 MiB-per-call snapshot-push chunks) |
| B4 | Import the video. | → `right-brain/tts-i-surrender/media/bridge-intro-video.mp4` (7,140,842 B) — **constraint:** this single file exceeds the ~4 MiB per-call push limit, so it CANNOT go through the MCP `push-files` route in one call. It needs Git LFS, a browser upload, or another route — flag and decide at execution time. Do not split a video. |
| B5 | Write a README in the new folder noting source repo, date, and that photo subjects are unverified. | → `right-brain/tts-i-surrender/README.md` |
| B6 | Push in ≤4 MiB chunks per the snapshot-push procedure, verify each chunk on the branch, then Robert's tap for the merge. | — |

**Alternative home if the photos turn out to be bridge art:** `right-brain/uss-surrender-bridge/media/` instead of a new `right-brain/tts-i-surrender/` folder — decide after the photo subjects are reviewed, not before.

**Privacy note for both options:** the keeper is private and `TTS-i-SURRENDER` is private, so nothing in this batch becomes public either way. The photo subjects are still unverified — review before any public use, and never move this media to a public repo.

## 8. What "correct" means for each repo outside the keeper

| Repo | Recommendation | Why |
|---|---|---|
| `TTS-i-SURRENDER` | **Import — Option A (reference) recommended; Option B only on his override** (§7) | TTS-trunk content by his label; small; private; no duplicates; binaries rule governs the form. |
| `pixel-frost-delta-prism` | **Leave standalone** | Grok tooling scaffold, not ship content; importing adds bloat, no value. |
| `star-ship` | **Cannot correct — locate first** | Not found anywhere. Ask Robert where it lives (or whether it was deleted/renamed). If it resurfaces, run the P0 privacy review on its README/database-seed reference BEFORE importing anything from it. |
| `USS-PHOENIX-FURY` | **Cannot correct — locate first** | Not found anywhere. Possibly under the org (App has no org access) or never created. |
| `uss-nimitz-fury-docs` / `uss-nimitz-fury-wiki` | **Cannot correct — clarify first** | Not found as standalone repos. May be a repo's docs/wiki feature, not repos at all. |

## 9. Open questions for Robert's tap

1. **TTS import form:** Option A (manifest only — recommended) or Option B (full files, overriding the no-binaries rule)?
2. **Photo subjects:** the 14 photos in `TTS-i-SURRENDER` are unverified — are they bridge/crew art (home: `right-brain/…`) or personal photos (home: elsewhere / stay in the source repo)?
3. **`star-ship`:** where does it live — org, another account, renamed, or deleted?
4. **`USS-PHOENIX-FURY`:** where was it created — org, or not actually created?
5. **`uss-nimitz-fury-docs` / `uss-nimitz-fury-wiki`:** standalone repos, or the docs/wiki of another repo?
6. **`pixel-frost-delta-prism`:** confirm leaving it standalone.
7. **Org access:** install the GitHub App on the `USS-NIMITZ-FURY` org so future audits can see org repos — his hands (org admin), not executable from here.

## Appendix — evidence log

- GitHub status: `connected`, account `pianomanuel` (default, `0d7667c9…`), MCP `github-mcp-server/remote-15f22585…`.
- `user:pianomanuel` search → total 3 (raw: `/tmp/repos-user.json`).
- `org:USS-NIMITZ-FURY` / `org:uss-nimitz-fury` search → Validation Failed, no permission / does not exist (raw: `/tmp/repos-org_*.json`).
- Bare-name searches: `star-ship` → 1,162 global, none `pianomanuel`; `i-surrender` → 62 global, only `pianomanuel/TTS-i-SURRENDER` his; `USS-I-SURRENDER`, `uss-surrender`, `USS-PHOENIX-FURY`, `uss-nimitz-fury-docs`, `uss-nimitz-fury-wiki` → 0.
- `repo:` queries for all four missing names → Validation Failed.
- Public pages: `github.com/pianomanuel/star-ship` → 404; `github.com/pianomanuel/USS-PHOENIX-FURY` → 404; `github.com/USS-NIMITZ-FURY` and `github.com/uss-nimitz-fury` → org exists, display name USS-STARSHIP-NIMITZ-FURY, "no public repositories".
- Root listings via `get_file_contents`: `TTS-i-SURRENDER` (5 entries), `attachments/` (15 files), `.grok/` (1 file); `pixel-frost-delta-prism` (18 entries), `src/` (2 dirs), `server/`, `scripts/` (26 files), `artifacts/`, `screenshots/`, `public/`, `migrations/`.
- `TTS-i-SURRENDER` unknown file `25FABB09-FB39-4F3B-A9FA-430DDA382FEE` fetched as binary — base64 opens `/9j/4AAQSkZJRg` (JPEG/JFIF).
- Keeper live commits via `list_commits` (`pianomanuel/USS-NIMITZ-FURY`, main): head `07c18cc9` (2026-11-20 06:18 UTC); newest 30 all Nov 20; `c433a533` not among them.
- Keeper local tree: `find` 4,066 files; duplicate check for all 15 media filenames → 0 matches.
- Master DB: `trunk_tts` 859 rows (git-trunk files 171, incl. Surrender web-player copies); `trunk_app` 8,769; `trunk_bridge` 1,345.
- Keeper `README.md` ("What is NOT here") and `EXCLUSIONS.md` (Surrender MP3s/texts/Floor 13 zip excluded) cited for the binaries rule.
- **Nothing was pushed, merged, or deleted.** No GitHub write call was made at any point in this audit.
