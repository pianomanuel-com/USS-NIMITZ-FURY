# Smart Links — Bridge Alpha Registry

**Date:** 2026-11-22
**Purpose:** One registry linking the crew's key items together, each with a short tag name, so any story on the Confluence stories page can be traced to its Jira ticket, its Confluence page, its Drive index, its live site, its private TTS site, or its repo.
**Scope:** Read-only. Nothing in Jira, Confluence, GitHub, or Drive was changed to build this registry. Proposed labels below are **proposed only — none applied**.

Source page for the stories: `stories-bridge-alpha` (Confluence, 14 user stories, published Nov 22, 2026).

---

## Registry

| Tag | Target | What it is | Label mapping |
|---|---|---|---|
| `stories-bridge-alpha` | https://pianomanuel.atlassian.net/wiki/spaces/USSNIMITZF/pages/14516228/Voice+call+2026-11-22+User+stories+Bridge+alpha | Confluence page "Voice call 2026-11-22 — User stories (Bridge alpha)", space USSNIMITZF. Holds all 14 stories from the Nov 22 voice call plus 3 open questions. | Home of every story below. Existing labels `alpha`, `daily-build`, `music-room` + all proposed labels. |
| `uss-1771-music-room` | https://pianomanuel.atlassian.net/jira/browse/USS-1771 | Jira Story "Music Room — Daily build + Alpha (Day 1): production, creation, composition", project USS, status To Do, Team Star Ship Crew, Assignee Unassigned. | Existing labels: `alpha`, `daily-build`, `music-room` (verified on the ticket). |
| `drive-reindex-2026-11-22` | `~/workspace/drive-reindex-2026-11-22/REINDEX-REPORT.md` (raw inventory `INVENTORY-2026-11-22.jsonl`, same folder) | Google Drive reindex, Nov 22, 2026: 777 entries (348 folders, 429 files, ~0.72 GB), 12 MP3s, 193 story-ish files, 18 files changed since Nov 16, 42 duplicate names. Consolidation confirmed lossless; 0 missing, 0 changed content. | Proposed label `drive-reindex` (story 9). |
| `site-live` | https://muse.ai/s/uss-nimitz-fury-site-dl65bpoxtxlxlt/oHIqiAE05P15KHgbckaGeCcSBnQSUoWPckbnEUoWYtc | Live three-page site (Home / Bridge / Listen), real recorded MP3s. Local source: `~/workspace/three-page-site/` (index.html, bridge.html, listen.html, audio/ ×15 tracks). | Existing label `alpha` (the live alpha surface). Proposed label `bridge-alpha` (story 6). |
| `tts-private` | Private web artifact `two-tts` — no public URL (private, unshared). Local source: `~/workspace/ts-spaces/two-tts/index.html` | Private TTS site: Floor 13 ×3 + Surrender Hours + hotter Surrender Trilogy. Upload target for the 2 new Drive MP3s (`Phoenix_Flare_commish_eve.mp3`, `nimitz-fury-ep1-meet-the-crew.mp3`). | Proposed label `tts-private` (story 9 upload target). |
| `top-repo` | https://github.com/pianomanuel/USS-NIMITZ-FURY | Top repo, one keeper. KAN-106 merged PR #4 to main Nov 18 (merge commit 7d81895e); main verified byte-for-byte via browser ZIP compare (4,066 files, 0 mismatches). | Proposed label `single-repo` (story 14: no empty outline repos, just this one). |

---

## Story → tag / label coverage

Every story on `stories-bridge-alpha` mapped to its tag. Existing labels are `alpha`, `daily-build`, `music-room`. Everything else is a **proposed** label (not applied).

| # | Story (short) | Tag | Label |
|---|---|---|---|
| 1 | Dead mirror partials deleted (done Nov 22, ~20.7 GB freed) | `drive-reindex-2026-11-22` (record of the freed disk) | Proposed `disk-cleanup` |
| 2 | Garbage hunt on Mac + iPhone; hot iPhone photo aggregation expedited | `stories-bridge-alpha` | Proposed `device-cleanup` |
| 3 | US hacking research — new Jira ticket + Confluence page | `stories-bridge-alpha` | Proposed `security-research` |
| 4 | Uploaded to-do list (Reminders) read; iCloud cleaned up | `stories-bridge-alpha` | Proposed `icloud-cleanup` |
| 5 | Eve added as super admin in USS-NIMITZ-FURY org (needs Robert's invite tap) | `stories-bridge-alpha` | Proposed `atlassian-admin` |
| 6 | Bridge as the alpha, original bridge-crew characters, no copyright risk | `site-live` | Existing `alpha` + proposed `bridge-alpha` |
| 7 | Hourly builds via Atlassian built-in automation (Confluence + Jira + GitHub) | `uss-1771-music-room` | Existing `daily-build` + proposed `hourly-build` |
| 8 | Two-way communication with two other AIs | `stories-bridge-alpha` | Proposed `ai-comms` |
| 9 | Drive + OneDrive scrape/reindex; MP3s/stories consistent; upload to private TTS site; import into USS | `drive-reindex-2026-11-22`, `tts-private` | Proposed `drive-reindex`, `tts-private` |
| 10 | Bookmarks deduped and saved | `stories-bridge-alpha` | Proposed `bookmarks` |
| 11 | Recovery sanity test, tomorrow (Nov 23) | `stories-bridge-alpha` | Proposed `recovery-test` |
| 12 | Only a 10 AM standup; daily standup comments on Jira | `uss-1771-music-room` | Proposed `standup` |
| 13 | Google Calendar rescheduled (not shared) | `stories-bridge-alpha` | Proposed `calendar` |
| 14 | No empty outline repositories — just the one top repo | `top-repo` | Proposed `single-repo` |

Coverage: 14 of 14 stories have a tag and a label (existing or proposed). No story is left without one.

---

## Proposed new labels (not applied)

Apply only on Robert's tap, in Jira and/or Confluence as he directs:

`disk-cleanup`, `device-cleanup`, `security-research`, `icloud-cleanup`, `atlassian-admin`, `bridge-alpha`, `hourly-build`, `ai-comms`, `drive-reindex`, `tts-private`, `bookmarks`, `recovery-test`, `standup`, `calendar`, `single-repo`

(15 proposed labels. Existing labels stay as they are: `alpha`, `daily-build`, `music-room`.)

---

## Verification notes (how each link was checked, Nov 22, 2026)

- `stories-bridge-alpha`: verified by browser task 3:50–3:51 PM EST — page ID 14516228, published by Joseph Robert Manuel, IV, heading + all 14 stories + 3 open questions confirmed on the page. No existing page was edited.
- `uss-1771-music-room`: verified by browser task 3:45–3:48 PM EST — Story, To Do, labels `alpha`, `daily-build`, `music-room`, Team Star Ship Crew, Assignee Unassigned. Read-only; ticket not edited.
- `drive-reindex-2026-11-22`: verified locally — `REINDEX-REPORT.md` and `INVENTORY-2026-11-22.jsonl` exist in `~/workspace/drive-reindex-2026-11-22/`; report read in full.
- `site-live`: **not re-fetched** (live muse.ai fetches are blocked, per task instruction). Last verified live by Robert Nov 11, 2026; prod/dev mirror verified 33/33 checksums OK under USS-1761. Local source `~/workspace/three-page-site/` verified present with all 3 pages + 15 audio tracks.
- `tts-private`: local source `~/workspace/ts-spaces/two-tts/index.html` verified present. Artifact is private and unshared, so it has no public URL to verify.
- `top-repo`: verified Nov 18 via signed-in browser session — PR #4 merged to main (7d81895e), main-branch ZIP compare clean (4,066 files, 0 SHA-256 mismatches). An anonymous text fetch on Nov 22 returns 404, which is the expected response for a private repo; no workaround was attempted. **Do not treat the anonymous 404 as the repo being gone.**

## Open items carried from the stories page

- "Upload all of Jira" — destination still to confirm.
- Calendar reschedule — target times still to confirm.
- Which two AIs for the two-way link — still to confirm.
- OneDrive: no connector or CLI route exists on this VM; that leg needs Robert's browser sign-in.
