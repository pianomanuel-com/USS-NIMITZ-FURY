# Upload batch report — October 19, 2026

13 files Robert uploaded from his Mac, reviewed read-only. Nothing modified, moved, or deleted.

---

## 1. `user/media_library/video/1d/1deaa694…b.mov` — 5.2s AI bridge clip (4.4 MB)

720×544 h264, 125 frames, 5.2 seconds. AI-generated cinematic: a laughing crew on a spaceship bridge celebrating — a screen behind them reads "DECOY TRAJECTORY LIVE / MARROW COMPLETE — THREAT PASSED — SAFE". A shoulder patch reads "S.S. TRAFALGAR". The white-haired laughing man at the console appears to be the same AI-generated "Captain" character as the lounge photo (#2). Screen text has typical AI-rendering wobble (glyphs shift between frames). Good hero/morale material for the bridge site; no UI, no audio concerns.

## 2. `user/media_library/image/71/713f8036…jpg` — Captain's rest-lounge portrait (600 KB)

AI-generated portrait: a white-haired man with glasses in a denim jacket, holding a steaming coffee mug, reclined in a spaceship lounge chair before a huge window showing a purple/teal nebula. Wall panels read "SUNDAY • REST DAY — STARDATE 5871.09" and "REST LOUNGE — SECTION 7B". Warm, restful mood — the "Sunday rest day" canon made visual. Likely the same character as the video (#1). Strong candidate for the bridge site's "rest" state or a Sunday edition header.

## 3. `user/files/e1128360299618053.ics` — Hopewell Big Band concert (1.4 KB)

Facebook event export: **Hopewell Community Big Band — free concert at Hopewell Fall Fest, Saturday Oct 17, 12:00 noon–1:00 PM EDT**, Hopewell Community Park, 2500 Laird Drive, Aliquippa. Already past (two days ago). No action — informational only; if he went, it's a nice memory-box note, nothing to schedule.

## 4. `user/files/Calendars_10.7.26__7.28_PM.icbu.zip` — Mac Calendars backup (1.5 MB)

A Mac Calendar `.icbu` backup bundle from **Oct 7, 2026, 7:28 PM**: one `Calendar.sqlitedb` (8.6 MB — the full calendar database) plus `Info.plist`. Not extracted (per instructions). This is a restorable snapshot of his Mac calendars as of Oct 7 — useful as a restore point only; do not import without his word (calendar imports risk duplicates, and the iCloud Family Calendar is hands-off by standing rule).

## 5. `user/files/10am_Standup_Jira_Invites_DRAFT_ONLY.ics` — draft standup invite (2.4 KB)

**DRAFT ONLY — do not send.** A weekday 10:00 AM standup invite for "Project MAN — Sprint SPR-GO-LIVE-2026-10-10" (go-live was Oct 10, now past), organizer pianomanuel@gmail.com, attendees Eve + six crew at `@pianomanuel.com` addresses (Marcus Hale, Carol Benson, Dana Whitfield, Victor Salazar, Ruth Calloway, Hank Delaney). Agenda references Charlie's Song, the Gloria pipeline (Moises→Logic→MainStage→LUNA→Sibelius→Newzik), Jira blockers, and FDA/Litmus items. Note: `@pianomanuel.com` addresses are internal/fictional — that domain is expired and not under his control, so these invites can never actually route. Keep as a draft artifact; sending would fail and spam nothing.

## 6. `user/files/metadata_x5f_report.json` — photo metadata batch (2 KB)

EXIF-style report for **7 JPEGs** (six at 4032×2268, one at 8064×4536), all file-created **2026-10-15 18:38** — almost certainly the spaceship-image batch (lounge portrait and friends). All EXIF stripped ("likely stripped by upload"), so no GPS or device data leaks — clean. No action; confirms the images are share-safe from a metadata standpoint.

## 7. `user/files/ManuelOps-Release-Documentation-2026-10-04-r2.pdf` — release book (1.0 MB)

Same book, same coverage as the `-r2-2.docx` reviewed earlier: **Editions 1–17, September 18 – October 4, 2026** (~352k characters extracted). This is the **rendered PDF twin** of that .docx (the docx is the editable source at 200 KB; the PDF is the distributed render at 1 MB). Not a newer edition — current is Edition 45. No new information beyond the docx; keep one canonical copy and treat the other as redundant.

## 8. `user/files/On_My_Computer.csv` — empty contacts template (772 bytes)

A contacts CSV export **template with zero data rows** — just the 60-column header (First Name … Notes, in Google/Outlook export format). Nothing in it. Likely an accidental export or a template he saved. No action.

## 9. `user/files/copy-paste-update-2026-10-16.md` — Captain's relay to the other AIs (1 KB)

Robert's Oct 16, 4:37 PM relay message to Meta AI / Meta Muse for the USS-NIMITZ-FURY: Bucket 1 open in Jira (epic **PMC-616**, stories **PMC-617–626**); bridge dev now has clickable menus, a Stories swim lane with a "Pending Captain's decision" column, and a Carrier Pigeon page; cleanup done (84 old-sprint issues into Sprint 150, 9 closed, Dependabot cancelled, 31 stale branches deleted with restore tags); CI six lanes triple green, keeper red only at the Pages deploy step. He asked them to confirm receipt and give consensus on: (1) enable Pages vs drop the dev deploy, (2) Bucket 1 priorities, (3) swim-lane design. **Actionable:** this is a cross-AI message — if Meta AI/Meta Muse never confirmed, Eve can relay or log it via the Carrier Pigeon / PMC-628 queue per the bridge-crew protocol.

## 10. `user/files/Memory.md` — the preferences paste, as a file (12 KB)

This is the **file copy of the "Single Click Preferences Update" paste from Oct 19, 10:53 AM** — the same content already saved to `~/MEMORY.md` (sign-on line, ship cosmology, Navy mappings, Impact Church matters, hospice AI, authenticator spec, the two embedded story requests). **Not newer, not divergent** — it's the source document of what's already in memory. One useful detail: it references `ROTATING_TIMED_AUTH_KEYS_MS_APPLE_GOOGLE.json` ("See AUTH_KEYS below") — file reference only, no secrets in this file. **Sensitive — keep private:** contains his email aliases, health details (MoCA 29/30), and confidential church correspondence. Do not share or publish.

## 11. `user/files/ManuelOps_MSSQL_AI.sql` — MSSQL seed export (24 KB)

**Dialect: T-SQL** (`SET NOCOUNT ON`, `GO` batches, `NVARCHAR`, `IDENTITY`, `SYSUTCDATETIME`). Generated **2026-09-11** from "Seed 2026-09-11.2 + Gloria CURRENT pack", database `ManuelOps`, with stated redaction rules (no clinical notes, no $ amounts, no Fun-vault body text, no Jim letter body). **11 tables, fully populated:** meta (5), circle (8), idea_card (25), track (12), source_file (20), song (41), reminder (9), tts_script (1), tts_mantra (5), tts_file (3), change_log (1). Content: his life-resume circles (Music, Computers, Art, Teaching, History, Living, Health, Voice/TTS), 41 worship songs with BPM, reminders, TTS catalog entries. The 5 TTS mantra texts are explicit adult content (labeled Private/adult) — **keep private**. This is the richest seed of the three DB files.

## 12. `user/files/DUMP_BETA_2026-09-19.sql` — SQLite BETA schema dump (6.4 KB)

**Dialect: SQLite** (`PRAGMA foreign_keys=ON`, `AUTOINCREMENT`, `INSERT OR IGNORE`). Same ManuelOps schema family but **only 8 tables — no TTS tables** — and nearly empty: 6 circles, 20 meta rows, 5 change_log rows (Sep 19, 16:08–16:09); `idea_card`, `song`, `track`, `reminder`, `source_file` tables exist but have **zero rows**. Meta rows record the key decisions: `engine=sqlite`, `mssql_status=schema_only`, `mssql_promoted=no`, `public_dns=off`, `beta_flag=BETA`. This is a **fresh schema shell**, not a content database.

## 13. `user/files/ManuelOps_BETA_2026-09-19.bak.sqlite` — SQLite BETA backup (86 KB)

`PRAGMA integrity_check` → **ok**. 8 tables, row counts **identical to #12** (change_log 5, circle 6, meta 20, everything else 0) — this is the live database file that #12 was dumped from, same moment (Sep 19). **Comparison:** #11 (MSSQL, Sep 11) is the content-rich seed with all data + TTS tables; #12/#13 (Sep 19) are the same empty BETA shell in two forms (dump + backup). The Sep 19 BETA never got the Sep 11 seed data loaded into it, and MSSQL was never promoted (`mssql_promoted=no`). **Actionable if he wants it:** the BETA database is an empty shell awaiting the seed — loading #11's data into the SQLite BETA (adapting T-SQL→SQLite) would make it real, but that's a build decision for him.

---

## Cross-file notes

- The video (#1) and the lounge portrait (#2) share the same AI-generated Captain character and ship aesthetic — they belong together as a set.
- The PDF (#7) duplicates the earlier .docx — one should be canonical.
- The three DB files (#11–13) tell one story: rich MSSQL seed (Sep 11) → empty SQLite BETA shell (Sep 19) that never received the data.
- `Memory.md` (#10) duplicates `~/MEMORY.md`'s Oct 19 preferences — no action, keep private.
- The `.ics` standup draft (#5) references `@pianomanuel.com` attendee addresses that cannot route (domain expired) — draft only.
- Nothing in this batch contains credentials. The `.icbu.zip` (#4) holds a full calendar database — treat as sensitive, don't extract without his word.
