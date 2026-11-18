# photos.db — Photo inventory (2026-09-21)
28 rows. Source: read-only scan of user/media_library/{camera,image,video} + canonical catalog game-data/photos/photos.sqlite3.
Schema: photos(id, filename, path, size_bytes, sha256, modified_at, in_catalog, catalog_sha256_match) + import_log.
11 files match the canonical Sep-20 catalog (sha256 verified); 17 newer arrivals (camera + image) ingested with live sha256.
Originals were never moved or modified. Integrity: PRAGMA integrity_check = ok. Rebuild: sqlite3 photos.db < photos.sql
