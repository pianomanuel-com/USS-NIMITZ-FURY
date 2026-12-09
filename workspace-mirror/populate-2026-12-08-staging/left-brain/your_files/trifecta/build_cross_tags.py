#!/usr/bin/env python3
"""Build the final cross-tag map deliverable from the extraction outputs.
Read-only; writes ~/workspace/your_files/database-cross-tags-2026-12-02.json
"""
import json, os

TRI = os.path.expanduser("~/workspace/your_files/trifecta")
ex = json.load(open(f"{TRI}/cross-extract-2026-12-02.json"))
crew = json.load(open(f"{TRI}/crew-check-2026-12-02.json"))

out = {
    "generated": "2026-12-02",
    "method": "Stable key = normalized title / ID (lowercased, whitespace-collapsed), never row position. "
              "A logical entity is listed once with every location it appears in.",
    "summary": ex["summary"],
    "stories": ex["stories"],
    "rooms": ex["rooms"],
    "tracks": ex["tracks"],
    "people": {
        "finding": "The filed nine-person ship roster (Mira, Jordana, Sera Quinn, Talla, Willa, Deanna, "
                   "Beverly + 2 names not on record here) appears in NO V3 crew table. V3 crew tables hold "
                   "different names: SANDBOX quarantine crew_members (19 rows), nimitz_fury_naming crew (10), "
                   "cross_comms crew (8), ship's-world crew_profiles (0). The roster lives only in Jira/Confluence "
                   "(see SQA-082-088: the Bridge lists generic names instead). One roster first name, Beverly, "
                   "appears as 'Beverly Semich' in the hub contacts (pianomanuel_hub_contacts_contacts__contacts, "
                   "3,071 rows) — a real-world contact, not verified as the ship's Beverly.",
        "v3_crew_tables": {t: {"rows": v["rows"], "known_roster_hits": v["known_roster_hits"]}
                           for t, v in crew.items()},
        "contacts_sources": {
            "hub_contacts_in_v3": "pianomanuel_hub_contacts_contacts__contacts (3,071 rows) + contact_emails / contact_phones / sync_state",
            "contacts_inventory_2026_09_29": "device_contacts (996 rows) + messenger_contacts + overlap_name_match",
            "note": "Contacts data itself is NOT copied into this map (PII). Names are matched only against the filed roster above."
        },
        "tts_characters": ex["summary"]["tts_characters"],
    },
    "photos": {
        "finding": "Photos cross-tag at table level by sha256/filename. Row-level map (11,661 photos) is a follow-up job, not done here.",
        "canonical": "photos/photos-2026-11-27.db — photos (11,661 rows), photo_meta (4,651), memory_match (1,053), sources (8)",
        "v3_mirrors": ["photos_photos_2026_11_22_db__photos",
                       "backups_photo_db_archive_2026_10_10_all_photos__photos",
                       "backups_photos_catalog_pre_aggressive_2026_09_20T2035Z__files",
                       "SANDBOX_quarantine_...__all_photos__photos",
                       "backup_mirror_mirror_2026_11_05T014141Z_game_data_icloud_phase2_photos__photos"],
        "key": "sha256 (photos.sha256) — stable across mirrors; filename is a fallback only"
    },
    "drive": {
        "canonical": "master-db/master-2026-11-22.db — drive_index (785 rows), links (37), trunk_app (8,769), trunk_bridge (1,345), trunk_tts (859)",
        "v3_mirrors": ["master_db_master_2026_11_22_db__drive_index", "master_db_master_2026_11_22_db__links"],
        "key": "drive_id (Google Drive file ID) — stable across mirrors"
    },
    "rooms_note": "The 16 ship rooms exist ONLY in ship-inventory-2026-11-27.db. V3 has no rooms table "
                  "(its only 'room' tables are the quarantined secret_room emails/documents/attachments, unrelated). "
                  "Rooms are a V3 gap: stage them into V3 (or the MSSQL main DB) before the trifecta filing.",
    "tts_items_note": "TTS items (877 rows) appear in the TTS DB, its V3 mirror, and the recoverable backup mirror "
                      "(859 rows in the older backup — 18 fewer, pre-Nov-22 state). Recordings (85) mirror the same way.",
    "v3_story_tables": ex.get("v3_story_tables", {}),
}

with open(os.path.expanduser("~/workspace/your_files/database-cross-tags-2026-12-02.json"), "w") as fh:
    json.dump(out, fh, indent=1)
print("stories:", len(out["stories"]), "| multi-location:", out["summary"]["stories_in_more_than_one_location"])
print("rooms:", len(out["rooms"]), "| tracks:", len(out["tracks"]))
print("wrote ~/workspace/your_files/database-cross-tags-2026-12-02.json")
