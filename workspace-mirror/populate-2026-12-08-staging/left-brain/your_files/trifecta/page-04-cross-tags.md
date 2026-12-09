# Database cross-tags (Dec 2, 2026)

Method: a logical entity is keyed by a stable key — normalized title or ID (lowercased, whitespace-collapsed) — never by row position. Each entity is listed once with every location it appears in (database, table, key). Full machine-readable map: `left-brain/trifecta/database-cross-tags-2026-12-02.json` on the keeper repo (import/trifecta-2026-12-02 branch).

## Summary
- Distinct story titles: 3,019. In more than one location: 1,218.
- Distinct rooms: 16. In more than one location: 0 — see the gap below.
- Distinct tracks: 27 (ship-inventory track list).
- TTS characters: Eve, Robert, Ani, Valentine. TTS items: 877 rows.

## Stories
- The 1,192-row story catalog appears in four places: the live stories library JSON (site-stories-2026-12-01.json, 1,793 records) and three V3 mirror tables (`data_ship_data_db__stories`, `data_ship_data_backup_2026_11_04_203800_db__stories`, `data_ship_data_backup_2026_10_21_20261021_1558_registry_db__stories`) — 1,190 titles match in all four; 2 differ by normalization.
- The 27 TTS stories appear in seven places: the TTS database (`stories`, 27 rows), the ship-inventory stories table (27 rows), the V3 TTS mirror (`tts_tts_database_2026_11_22_db__stories`, 27 rows), the V3 TTS items tables, and the recoverable backup mirror (22 rows — older, pre-Nov-22 state).
- "Rovo" appears in 8 locations — the known duplicate pair (PMC-174 + PMC-246), kept both per the Oct 27 manifest.
- The LPM 1,200 stories (site-stories-lpm1200-2026-12-02.json) have zero overlap with the 1,793-record library. If Robert approves merging them, this map must be re-run (combined 2,993).

## Rooms — gap
- The 16 ship rooms exist ONLY in `ship-inventory-2026-11-27.db` (rooms table). V3 has no rooms table at all — its only "room" tables are the quarantined `secret_room` emails/documents/attachments, which are unrelated. Ticket J3 covers staging the rooms into V3.

## Tracks
- The 27 ship-inventory tracks are the canonical track list. TTS recordings (85 rows) mirror across the TTS database, its V3 mirror, and the recoverable backup (same 85). The starship-public TTS table holds 19 series titles.

## People
- The filed nine-person ship roster (Mira, Jordana, Sera Quinn, Talla, Willa, Deanna, Beverly + 2 names not on record here) appears in NO V3 crew table. V3 crew tables hold different names: SANDBOX quarantine `crew_members` (19 rows), `nimitz_fury_naming` crew (10), cross-comms crew (8), ship's-world crew profiles (0). The roster lives only in Jira/Confluence (see SQA-082–088: the Bridge lists generic names instead).
- One roster first name, Beverly, appears as "Beverly Semich" in the hub contacts (`pianomanuel_hub_contacts_contacts__contacts`, 3,071 rows) — a real-world contact, not verified as the ship's Beverly.
- Contacts sources in V3: hub contacts (3,071 rows + emails/phones/sync_state), contacts-inventory 2026-09-29 (device_contacts 996 rows + messenger + overlap). Contact values are NOT copied into the map (PII); names were matched only against the filed roster above.

## Photos
- Cross-tag at table level by sha256 (photos.sha256 — stable across mirrors; filename is a fallback only). Canonical: `photos/photos-2026-11-27.db` — photos (11,661 rows), photo_meta (4,651), memory_match (1,053), sources (8). V3 mirrors: `photos_photos_2026_11_22_db__photos`, the Oct 10 photo archive tables, the pre-aggressive catalog files tables, the SANDBOX all_photos tables, and the Nov 5 backup-mirror iCloud photos tables.
- Row-level map (all 11,661 photos) is a follow-up job (ticket J4), not done here.

## Drive
- Canonical: `master-db/master-2026-11-22.db` — drive_index (785 rows), links (37), trunk_app (8,769), trunk_bridge (1,345), trunk_tts (859). V3 mirrors: `master_db_master_2026_11_22_db__drive_index` and `__links`. Key: drive_id (Google Drive file ID).

## Notes on the index
- 559 database files under ~/workspace: 403 regular files + 156 symlinks to .db files. Most are archive copies (.jarvis mac-archive-pull with "copy 2" duplicates, backup-mirror snapshots, SANDBOX quarantine).
- V3 integrity was NOT re-run this pass: the full 949 MB integrity_check stalls on this disk (folio wait, killed and retried with a bounded indexer). Integrity "ok" is taken from the Nov 26 verification report; the V3 schema was re-read live on Dec 2 (1,499 tables confirmed by listing). A full re-check needs another route or a quieter disk window — see decision D5 in the filing plan.
