# Reindex report — TTS stories, Drive + Docs import — Nov 22, 2026 (evening)

Prepared by the approved import chain (Google Drive first, then Google Docs; OneDrive blocked).
Staging dir: `~/workspace/tts/drive-import-2026-11-22/` — manifest: `MANIFEST-2026-11-22.md` (20 files, 12,626,280 bytes).
Stage-only: NOTHING was written to the TTS database or the import manifest. No push, publish, send, or Jira/Confluence write from this job.

## 1. Local baseline (read-only queries, Nov 22 ~8:35 PM EST)

TTS database `~/workspace/tts/tts-database-2026-11-22.db`:
- recordings: **85** — total duration **55,763 s = 15 h 29 m 23 s**
- stories: **22** (Jira-story records story-516 … story-986, not audio files)
- personas: 2, characters: 4, items: 859
- diary_progress (diary coordinator's table, tonight): **25 rows, all verified** — backup 1, diary-ship-stories 7, surrender-hours 6, test-renders 11

Recordings by role (count / seconds):
- Bay track (TTS Bay / Listen): 15 / 15,583 — plus 15 byte-identical twins: 15 / 15,583
- Secret Room — compiled story: 8 / 4,146
- Surrender Hours — volume: 5 / 3,161; Surrender Hours — Chapter One: 1 / 1,165; combined compile (59:32): 1 / 3,572; Chapter One opening (fresh render): 1 / 265; Chapter One short NSFW: 1 / 192; Chapter One alternate: 1 / 1,165
- Floor 13: 3 / 1,222; Floor 13 — sample/test render: 4 / 208; speed test render: 4 / 72
- Two-way scene dialogue: 3 / 480
- Surrender Trilogy — original: 3 / 657; HOTTER: 3 / 1,093
- TTS master compile: 3 / 5,188
- Hold segment (duplicate pair): 2 / 56; Eve piece: 2 / 102
- Podcast ep1: 1 / 479; hypnosis intro: 1 / 45; Valentine sample: 1 / 5; Ani sample: 1 / 5; Eve live sample: 1 / 6
- TTS diary: 1 / 133 (2:13); Ship Stories: 1 / 686 (11:26)
- TTS-001: 1 / 372; TTS-002: 1 / 106; Phoenix Flare wav (already in DB): 1 / 16

## 2. What this import added (staged, not merged)

18 new files this job (13 Drive files + 5 Google Docs as text), plus 2 already-local files pre-staged in the dir:

| Kind | New staged | Notes |
|---|---|---|
| Audio (new) | 1 — Phoenix_Flare_commish_eve.wav (15.648 s, WAV master) | MP3 twin already local; wav already registered in DB recordings |
| Story texts (new) | 3 — Surrender Hours Chapter Two pdfs (1-page PDF; 9-page PDF; 1 PNG scan mislabeled .pdf) | Chapter Two text was NOT local before (only the .tts.txt of Ch2 existed) |
| Design docs | 2 — Captain's Chair concept (PDF + PPTX) | Not audio |
| Ship / SDLC docs | 2 — Ship_Design_draft.docx; SDLC draft docx (Sep 30) | Same title as the SDLC Google Doc; separate file |
| Backup note | 1 — USS-Surrender-backup-2026-10-23.md | Status + look-back; states no private scene text inside |
| User-story exports | 3 — KAN 2026-11-18 CSV (107 rows) + XLSX (107 rows, sheet2) + KAN 2026-11-16 XLSX (77 rows) | Jira issue lists, not TTS audio |
| Voice-model config | 1 — tts.json (v1.6.0) | Content stable across 2 fetches; Drive byte-md5 NOT verifiable (CLI JSON envelope) — see manifest |
| Google Docs as text | 5 — SDLC (930 w), Mission Control V2 (324 w), User Story (2,139 w), Ship & Crew Record v1 (634 w), Deck 13 Daily (520 w) | 4,547 words total; none previously saved locally as documents |

## 3. On-hand totals after staging (local + staged)

- Audio recordings: **85** in the DB (55,763 s / 15 h 29 m). The one new audio file is already a DB row, so the count does not rise.
- Surrender Hours: **6 volumes, 72:07** (coordinator-verified tonight).
- Diary-set audio (coordinator-verified): **19 items** — the "27 tracks" figure is STILL unmatched; no set of 27 found in Drive, Docs, or the local inventory.
- Test renders: **11 verified** (coordinator).
- Story records: 22 in the DB + 3 new Chapter Two documents staged + 5 Doc texts staged.
- User stories (KAN): Nov 18 export 107 issues; Nov 16 export 77 issues.
- Ship Stories: 1 audio (11:26) + script; Diary: 1 audio (2:13) + script — both backed up tonight (diary-ship-stories-2026-11-23T012448Z.tar.gz.enc, verified).

## 4. Duplicates flagged (do NOT import twice)

- Inside Drive, same md5 under multiple file IDs: TTS-001 ×3, Phoenix mp3 ×2, Eve hold segment ×2, Chapter One TTS pdf ×2, (Recovered) pdf ×2, Surrender-Training zip ×3, Robert_Mind_Surrender_TTS.txt ×3, USS-Surrender-backup ×2, Chapter Two pdf ×2, tts-database clone vs mirror (same md5), eve-import clone vs mirror (same md5). One copy staged where new; the rest left in Drive.
- tts-stories-compiled family: many near-identical variants with DIFFERENT md5s (copies 1–3, onedrive copies) — all already local; no dedupe decision made here (needs Robert's tap).
- Hold-segment pair (eve-hold-segment.mp3 / Eve-Hold-Segment.mp3, same md5): both already local; scope call still open.
- Chapter One 19:25 render: two files, different bytes (secret-room 9,323,173 B vs unmatched 9,333,626 B) — canonical pick still needs his listen-check.
- Drive audio total: only 14 audio files exist in all of Drive; 13 were already local, 1 (Phoenix wav) is new.

## 5. Blocked / needs Robert's tap

- **OneDrive / Microsoft Docs: BLOCKED.** No working OneDrive connector here; OneDrive needs his own browser sign-in. Not attempted, not worked around. His MD data in OneDrive is still un-imported.
- **tts.json md5:** content verified stable, Drive byte-md5 unverifiable through this CLI path. If he wants a byte-exact copy, it needs a different fetch route.
- **Chapter Two (1).pdf is really a PNG scan** — needs a look to confirm what page it shows.
- **"27 tracks" vs 19 verified diary-set audio items** — still unmatched; if the 27 lives in OneDrive, it stays blocked until his sign-in.
- **"1,200 stories" estimate** — verified on-hand is 85 recordings + 22 story records + 107 KAN issues (Nov 18) + staged texts. The 1,200 figure is not verified anywhere in Drive, Docs, or the local inventory.
- **Push to prod/dev:** NOT done by this job — happens after verification, per the approved chain. Note: the TTS Room was republished then made private tonight (~8:30 PM, share off); anything pushed should go to the private room first.
- **USS-1782** (five-day starship-ready ticket + Confluence page 14549031) already exists — this reindex feeds into it.
