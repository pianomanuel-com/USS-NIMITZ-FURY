# Audit: past work NOT yet uploaded to the ship repo
Date: Nov 26, 2026. Repo: pianomanuel/USS-NIMITZ-FURY, main, head ac35408.
Scope: read-only. Nothing pushed, deleted, or changed. Databases, contacts data,
secrets/keys, sync records, staging dirs, and personal photo files are excluded
throughout per the task rules.

## Method
- Baseline "already on main" = KAN-106 manifest (4,062 paths, Nov 18 push, verified
  byte-for-byte at the time) + Nov 26 pushes (21 text files, commit b619b329; 2 PNGs,
  commit ac35408) = 4,116 paths.
- Candidate set = 296 files modified Nov 18 18:00 – Nov 26 in the deliverable
  directories, cross-checked against that baseline by repo path (workspace dir maps
  to left-brain/<dir> or right-brain/<dir> per the KAN-106 manifest mapping).
- For 16 top-level dirs absent from the KAN-106 manifest entirely, each expected
  repo dir was checked live via get_file_contents: left-brain/tts EXISTS (only
  stories/, from the Nov 26 push); left-brain/sillytavern and left-brain/janitor-ai
  EXIST (Nov 26 push); eve-bot, anime-eve, combined, master-db, ship-db,
  ship-index, drive-reindex-2026-11-22, shopping, photos, avatars, imagine_media,
  bridge-alpha, voices, health all return NOT FOUND.
- Current head re-verified: ac35408 (Nov 26 PNGs) ← b619b329 (Nov 26 Nov-24 work) ←
  07c18cc (Nov 20). The 30 recent commits are all Nov 20 + the two Nov 26 pushes;
  nothing else landed in between.

## (a) Already on main — Nov 22–26 work
- All 23 Nov 24 files (b619b329 + ac35408): connectors, SillyTavern cards/persona,
  Janitor research, bookmarks restructure, Captain's Log story, both card PNGs.
- Bookmarks restructured set (6 files) and both connector sets (8 files) — same push.
- fury-build settings touched Nov 23 (2 small JSON files) — already in KAN-106 set.
- Older deliverables verified on main: native iOS app (NimitzFuryApp, 33+ files),
  three-page-site index/bridge/listen.html, revelation-site index.html +
  index-columns.html, your_files/ftd-research-brief-2026-11-16.md,
  your_files/gloria-score-export-checklist-2026-11-16.md,
  life-resume narration + script .txt files, fury-build (10 files), eve-self
  (right-brain, 3 files), tts-player (3 files), two-trunk-build (8 files).

## (b) NOT on main

### B1. Nov 22–26 work, known trunk (49 files)
| Group | Files | Local path | Suggested repo path |
|---|---|---|---|
| Bookmarks canonical set | 5 | bookmarks/bookmarks-canonical-2026-11-18.html (517 KB, Nov 18), .json (1.8 MB), bookmarks-conflicts-2026-11-18.json (10.6 MB), bookmarks-merge-report-2026-11-18.md (6 KB), merge-2026-11-18.py (13 KB) | left-brain/bookmarks/ |
| Custom skills (new) | 5 | custom-skills/phone_side_setup/SKILL.md + skill.yaml (Nov 25), voice_call_page_audio/SKILL.md + skill.yaml (Nov 23), stop_one_word_silence/.skill.yaml.pending (Nov 22) | left-brain/custom-skills/<skill>/ |
| Research notes, Nov 22–23 | 28 | research_notes/aphasia-companion-nejm-research-20261122-2056/ (8 files, incl. report.md 47 KB), amen-clinics-new-york-20261122-2106/ (7 files, report 25 KB), animates-local-tts-own-version-20261122-2107/ (5 files, report 32 KB), bvftd-research-20261123-0157/ (8 files, report 68 KB) | left-brain/research_notes/<bundle>/ |
| your_files drafts | 9 | your_files/animates-eve-robert-2026-11-22.json/.md/.py (approved character pack, 3 formats), email-elon-musk-draft-2026-11-18.md (UNSENT draft), email-all-information-draft-2026-11-22.md, eve-import-2026-11-22.md, jira-rule-draft-2026-11-22.md, standup-email-draft-2026-11-23.md, test-email-draft-2026-11-23.md, MEMORY-2026-11-22.md (39 KB) | left-brain/your_files/ — NOTE: the Elon draft and email drafts are unsent/private; Robert should confirm before any of these go up |

### B2. Nov 22–26 work, new dirs (156 files)
| Group | Files | Size | Suggested repo path |
|---|---|---|---|
| TTS (excl. the pushed story) | 52 | ~85 MB, mostly audio | left-brain/tts/ |
| — offline-pack | 12 | 57 MB | 11 MP3s + MANIFEST.md (2-hour offline allowance pack) |
| — drive-import-2026-11-22 | 22 | 12 MB | KAN user-story CSVs/XLSX, Surrender Hours Ch. 2 PDFs, SDLC/ship-design docs, Captain's Chair concept PDF/PPTX, Phoenix WAV/MP3, reindex report + manifest |
| — ambience | 2 | 10 MB | cabin-ambience-2026-11-22.mp3, chapter-one-test-mix-2026-11-22.mp3 |
| — two-way scene three | 4 | 1.4 MB | scene-three-the-chair-NSFW.mp3 + script + render notes/txt |
| — personas | 2 | 0.2 MB | eve-public-persona-2026-11-22.mp3, eve-private-persona-NSFW-2026-11-22.mp3 |
| — diary-job | 4 | 22 KB | lane1–lane4 JSON job files |
| — scripts/manifests | 6 | 42 KB | build-tts-database-2026-11-22.py, build-offline-pack-2026-11-22.sh, import-manifest-2026-11-22.md, offline-allowance-2026-11-22.md, offline-balance.json |
| Avatars | 62 | 24 MB | right-brain/avatars/ — live avatar avatar-1795395005088943929-16.webp (327 KB, the current Eve look) + 24 option/edit variants + 17 frames/thumbs + 12 MP4s. NOTE: avatars were deliberately excluded from KAN-106 (EXCLUSIONS.md §A). |
| imagine_media | 5 | 0.9 MB | right-brain/imagine_media/ — Room 13 cabin webp (464 KB) + generation json, Eve ship-interior webp (457 KB) + generation json |
| Shopping catalogs | 11 | 0.85 MB | left-brain/shopping/ — espresso catalogs (Ninja Luxe, Breville, open-box, super-auto) + U1 battery catalogs, Nov 18–20 |
| Combined DB build | 7 | 166 KB | left-brain/combined/ — combine-2026-11-18.py + v2.py, reports (incl. defective-pk-bug report), extra-152 list/md. NOTE: the .db files themselves are excluded per rules; these are the scripts + reports only. |
| Drive reindex | 3 | 762 KB | left-brain/drive-reindex-2026-11-22/ — INVENTORY-2026-11-22.jsonl, REINDEX-REPORT.md, SMART-LINKS.md |
| Ship DB | 3 | 91 KB | left-brain/ship-db/ — one-tb-fast-catalog-2026-11-22.jsonl (74 KB), one-tb-fast-import-2026-11-22.md, mac-home-ls-2026-11-18.txt |
| Ship index | 2 | 24 KB | left-brain/ship-index/ — pre-thought-load-2026-11-22.md, memory-ship-index-2026-11-22.md |
| Master DB | 2 | 23 KB | left-brain/master-db/ — build-master-2026-11-22.py, master-2026-11-22.report.md (scripts/report only; the .db is excluded) |
| Photos scripts | 3 | 28 KB | left-brain/photos/ — build-photos-db.py, photos-import-2026-11-22.report.md, supplement-photos-dirs.py. Photo files themselves are his personal library — NOT listed for the repo. |
| Bridge alpha | 2 | 13 KB | left-brain/bridge-alpha/ — ui-menu-tests-2026-11-22.sh + results.md |
| Eve bot | 1 | 16 KB | left-brain/eve-bot/eve-bot-spec-2026-11-22.md |
| Anime Eve | 1 | 14 KB | left-brain/anime-eve/anime-research-2026-11-22.md |
| Voices | 1 | 315 B | left-brain/voices/.voice_preview_line.json |

### B3. Older finished work (pre–Nov 18) NOT on main
| Item | Size/date | Suggested repo path |
|---|---|---|
| three-page-site audio — 15 MP3s (USS-NIMITZ-FURY-01..15) | 119 MB | right-brain/three-page-site/audio/ — the 3 HTML files ARE on main; audio was deliberately excluded from KAN-106 as media binaries |
| revelation-site package zips (2026-11-11 + columns 2026-11-16) | 42 KB each, Nov 11/16 | left-brain/revelation-site/package/ — index files ARE on main |
| life-resume-movie-narration.mp3 (362 s) | 2.8 MB, Nov 22 | left-brain/life-resume/ — narration/script .txt ARE on main |
| Artifact sources (ts-spaces index.html) | tts-room 57 KB (Nov 23), two-tts 6 KB (Nov 16), website-for-jim 14 KB (Nov 17), counselor-captain-s-log 21 KB (Nov 24), chosen-s6e1-bible-study 21 KB (Nov 16), bvftd-briefing 58 KB (Nov 23), eve-voice-companion 29 KB (Sep 20) | right-brain/<artifact>/ — placement is Robert's call; note the artifact dirs also hold heavy assets (tts-room 1.2 GB, two-tts 294 MB, website-for-jim 49 MB — mostly audio/images) and the artifact system may regenerate these files, so only the index.html sources are listed here |

## (c) Could not verify / caveats
- Nov 20 direct-on-GitHub commits (standing orders, Living Book entries, "Add verbose
  configuration template", "TTS integration options", etc.) created files in the repo
  that are NOT mappable to local workspace files. get_commit is a write-permission
  tool, so I did not enumerate them. They do not affect the local-side missing list.
- "Dir absent" verdicts rest on the contents API returning an error for 14 dirs
  (consistent pattern; the 3 existing dirs parsed fine) — not a full tree dump.
  The KAN-106 manifest is the baseline for pre–Nov 18 work; I verified the current
  head and the 30 recent commits, and no other pushes landed Nov 20–26 besides the
  two known Nov 26 ones.
- ts-spaces index.html files may be generated output of the artifact system rather
  than canonical sources — confirm before treating them as uploadable.
- Audio totals: ~204 MB of MP3s are missing (TTS 85 MB + three-page-site audio
  119 MB). push_files is text-only, so audio needs the browser-upload route like
  the card PNGs did. The Nov 26 text push was 21 files / 3.98 MB in one chunk;
  the missing text/small files above would fit a handful of similar chunks.
- Excluded from this audit per task rules (not counted as missing): all .db files,
  contacts data, secrets/keys, sync records, staging dirs, personal photo files
  (user/files, photos/imported), proactive_messages research notes, .write-lock /
  .b64 / .shm / .bak files, backups, and agent tool-output.
