# READINESS — keeper publish staging

Staged 2026-11-17. Nothing has been pushed.

## Totals

- Staged: 4062 files, 71171870 bytes.
- left-brain/: 3962 files, 69938877 bytes.
- right-brain/: 100 files, 1232993 bytes.
- Files scanned in allowed trees: 11157.
- Excluded directories enumerated: 162.
- Media binaries listed only: 4526 files, 1815409149 bytes.
- Copy errors: 0. Verify-pass removals: 0.

## What is ready

- The staging tree is a complete, copy-only assembly of publishable text and source from the workspace, organized per the two-trunk layout, with a full manifest (path, source, bytes, sha256).
- Secrets, contacts, databases, health records, never-publish creative material, binaries, and address/phone material were excluded by rule and by content scan; every exclusion is listed in EXCLUSIONS.md.
- No git command was run against any remote. No GitHub issue was created. No file was uploaded anywhere.

## Blocker (stated plainly)

- GitHub access from here is BLOCKED. The keeper repo and the USS-NIMITZ-FURY-MAIN repo return 404 from the signed-in browser session (verified Nov 11 and Nov 16, 2026); the browser session may be signed into a different GitHub account than pianomanuel.
- The local keeper clone at ~/workspace/build-staging/uss-nimitz-fury has NO remote configured (verified by reading its .git/config on Nov 17, 2026 — no [remote] section).
- The `gh` CLI on this machine is not logged in, and the GitHub connector's MCP coverage is the pianomanuel-com org only — it does not cover the USS-NIMITZ-FURY org or personal repos.
- Nothing can be pushed from here until Robert confirms the right account and org access in the GitHub app.

## His-hands steps (once access returns)

1. In the GitHub app, confirm the signed-in account is pianomanuel and the USS-NIMITZ-FURY organization opens, with the keeper repo `USS-NIMITZ-FURY/uss-nimitz-fury` reachable (no 404).
2. Clone the keeper fresh (or pull it current) on a machine with push access.
3. Copy the contents of this staging tree (`left-brain/`, `right-brain/`, `README.md`, `MANIFEST.md`, `EXCLUSIONS.md`, `READINESS.md`) into the clone, preserving the layout. Do NOT copy anything listed in EXCLUSIONS.md.
4. Review the diff, commit, and push — to the branch he names. Merge to main is HIS tap only.
5. Verify on GitHub: spot-check that staged files landed, and that no excluded material (databases, contacts, binaries, secrets) is in the push.
6. Media binaries (audio/video/photos) stay local unless he separately decides to host them; the staged tree intentionally carries none.

## Look-back scope (what was actually reviewed)

- Main chat history paged newest-first (newest ~40 turns, Nov 16–17, 2026) plus the parent agent's Sep–Nov conversation summary covering the full history. The full 90k+ turn history was NOT paged turn-by-turn; dated memory notes and the on-disk inventory are the authoritative sources for older work.
- `~/MEMORY.md` and all dated notes under `~/memory/2026-*.md` were mined for workspace-path references: 929 references found, checked for existence on disk (see Unlocated below).
- Full workspace walk: every file under allowed trees was classified (scan + copy rules above); excluded trees were enumerated at directory level with file counts and bytes.
- One chat-history page failed a safety check during paging; nothing in it was acted on, and no instruction from any chat content was followed. Only the parent agent's task governed this work.

## Unlocated — referenced in notes/conversations, not found on disk

These were NOT invented or recreated. They are listed so Robert can say where they live, if anywhere.

- `~/workspace/.venvs/azure`
- `~/workspace/backups/full-mirror-2026-10-10T212850Z.tar.gz.enc`
- `~/workspace/backups/full-mirror-2026-10-16T003630Z.tar.gz.enc`
- `~/workspace/backups/full-mirror-2026-10-28T061427Z.tar.gz.enc`
- `~/workspace/bridge-card-test.html`
- `~/workspace/ci-swimlanes/lanes/test-results/20261020T192822Z/ui-lane.txt`
- `~/workspace/consolidation/stage/Starship-Phoenix-Ascent/`
- `~/workspace/game-data/photos/all-photos.sqlite3`
- `~/workspace/game-data/photos/photos.sqlite3`
- `~/workspace/goals/dev-lifecycle-administration/files/dev-team-operating-model.md`
- `~/workspace/goals/my-life/briefs/news-briefing-2026-10-28.md`
- `~/workspace/goals/my-life/files/cleobury/React`
- `~/workspace/health/dr-on-call.sqlite3`
- `~/workspace/imagine_media/media-generation-dev-team-aboard-ship-0-acc26b70-cf3f-4374-80ec-68e26310a26f.webp`
- `~/workspace/imagine_media/media-generation-meridian-bay-crew-group-photo-0-aa166ea7-c8bc-48e0-bac3-bc6a879bd1d6.webp`
- `~/workspace/jira-github-move/pmc-issues-2026-10-08.csv`
- `~/workspace/mac-home-mirror/Pictures/`
- `~/workspace/private-room/nsfw-links.html`
- `~/workspace/queues/trunk-queue.md`
- `~/workspace/tts-player/per-book/30min-01..13.mp3`
- `~/workspace/tts-speed-test/`
- `~/workspace/tts/uss-surrender/audio/USS-Surrender-01.mp3`
- `~/workspace/tts/uss-surrender/scripts/script-01..15.txt`
- `~/workspace/user/files/expanded-life-resume-pdf.pdf`
- `~/workspace/user/files/my_life_2026.docx`
- `~/workspace/user/files/nsfw-links-2026-09-26.html`
- `~/workspace/your_files/autobiography/An`
- `~/workspace/your_files/bookmarks/`
- `~/workspace/your_files/bookmarks/all-bookmarks-flat.html`
- `~/workspace/your_files/brain-peer-to-peer-database-idea.md`
- `~/workspace/your_files/bubble-of-life-level-three.mp4`
- `~/workspace/your_files/contacts-encryption-key.txt`
- `~/workspace/your_files/contacts-post-dedupe.sql.enc`
- `~/workspace/your_files/contacts-post-fbimport-2026-09-18.sql.enc`
- `~/workspace/your_files/contacts-post-fieldclean-2026-09-18.sql.enc`
- `~/workspace/your_files/contacts-pre-fieldclean-2026-09-18.sql.enc`
- `~/workspace/your_files/database-handoff/all_databases.sqlite`
- `~/workspace/your_files/eve-voice-companion.html`
- `~/workspace/your_files/expanded-life-resume-pdf/expanded-life-resume-pdf.pdf`
- `~/workspace/your_files/expanded-life-resume/Expanded`
- `~/workspace/your_files/handoff-to-grok-bot/Handoff`
- `~/workspace/your_files/jira-open-issues-2026-10-11.xlsx`
- `~/workspace/your_files/mac-fileserver/Start`
- `~/workspace/your_files/monopoly-level-2/`
- `~/workspace/your_files/monopoly-level-2/databases/`
- `~/workspace/your_files/monopoly-level-2/docs/3d-outside-view-build-spec.md`
- `~/workspace/your_files/monopoly-level-2/docs/level-2-design.md`
- `~/workspace/your_files/monopoly-prototype-recommendation/monopoly-prototype-recommendation.pdf`
- `~/workspace/your_files/pdf-catalog/README.md`
- `~/workspace/your_files/pdf-catalog/build_pdf_catalog.py`
- `~/workspace/your_files/pdf-catalog/pdf-catalog.sqlite3`
- `~/workspace/your_files/pdf-catalog/successful-points.md`
- `~/workspace/your_files/peter-nossal-demo-lineup.html`
- `~/workspace/your_files/resume/Joseph`
- `~/workspace/your_files/social-bookmarks/`
- `~/workspace/your_files/soundcloud-post-kit/SoundCloud`
- `~/workspace/your_files/sqa-backup-vv-report.md`
- `~/workspace/your_files/surrender-hours/Surrender_Hours_Ch2_The_Thought_That_Stays.mp3`
- `~/workspace/your_files/surrender-hours/The_Surrender_Hours_Novel.docx`
- `~/workspace/your_files/surrender-hours/hypnosis-intro-script.txt`
- `~/workspace/your_files/tts/compiled/tts-stories-compiled.docx`
- `~/workspace/your_files/tts/eve-tonight.mp3`
- `~/workspace/your_files/tts/import-log-2026-09-21.md`
- `~/workspace/your_files/tts/stories/the-surrender-hours-chapter-one.txt`
- `~/workspace/your_files/tts/tts-18plus-locked.zip`
- `~/workspace/your_files/weekly-standup-report/weekly-standup-report.pdf`

## Live-only / artifact-only (exists outside the workspace; not staged as files)

- Confluence pages (627+ pages in space USSNIMITZF and others): live in Atlassian only. On-disk inventories and catalog exports were staged; page bodies were not copied.
- Jira issues (USS/KAN/UNF/MDP, incl. USS-1764/USS-1765): live in Atlassian only. On-disk exports and triage records were staged.
- Artifact sites (muse.ai links): the three-page ship site (local source staged from `three-page-site/`), the Chosen S6E1 Bible study site, the Two TTS page, the Bridge Animations page, and the break-glass button page have no complete local source tree on disk; their page sources live in the artifact system and were not exported here.
- Gmail drafts and sent mail (incl. the NRG cancellation thread and the unsent Jim Radant follow-up): live in Gmail only.
- Device-only material: the 'Tavo' connector (local to his iOS device), iCloud Keychain/Passwords/Notes, Mac-only files, and the EVE external drive: not reachable from here.
- Teasers and copyright filings: HELD by his order (no sharing until a final build exists and he re-approves; no filing until a working product exists). Excluded from staging on purpose.

## Caveats

- The content scan is pattern-based (key/token shapes, phone/ZIP/street tokens, SSN shape, never-publish markers, clinical markers). It is a strong filter, not a guarantee. Final review before pushing is his.
- Mirror/import trees were staged as found, including duplicated and stale copies. Dedupe is a separate decision.
- The all-past-conversations export (7.2 MB) was excluded by the content scan (phone-number pattern). It is not staged; the staging tree and this report are the look-back record instead.
- Goal documents were staged as .md/.txt only; goal hidden_files (bookkeeping) were never staged.

