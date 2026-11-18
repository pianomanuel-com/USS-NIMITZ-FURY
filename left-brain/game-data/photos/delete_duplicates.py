#!/usr/bin/env python3
"""Delete byte-identical duplicate photo files (pass 1).
Robert's order 2026-10-10: "Delete all duplicates."

Safety rules:
- Only deletes a file if its SHA-256 matches the recorded hash AND the
  canonical file still exists.
- NEVER deletes under: profile-images/ (identity reference),
  drawing/ (Rodgon worksheet originals), user/media_library/ (media-library
  DB references), your_files/ (Robert's deliverables).
- Logs every decision to delete_duplicates_2026-10-10.log
- Removes deleted rows from the duplicates table.
"""
import hashlib, os, sqlite3, sys

WS = os.path.expanduser("~/workspace")
DB = os.path.join(WS, "game-data/photos/unified-photos.sqlite3")
LOG = os.path.join(WS, "game-data/photos/delete_duplicates_2026-10-10.log")
PROTECTED = ("profile-images/", "drawing/", "user/media_library/", "your_files/")

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    log = open(LOG, "w")
    def say(m):
        print(m); log.write(m + "\n")
    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys=ON")
    rows = con.execute("""
        SELECT d.id, d.dup_path, d.canonical_file_id, f.sha256 AS canon_hash, f.path AS canon_path
        FROM duplicates d JOIN files f ON f.id = d.canonical_file_id
    """).fetchall()
    say(f"duplicate rows: {len(rows)}")
    deleted, skipped, errors = 0, 0, 0
    for did, rel, cid, chash, cpath in rows:
        full = os.path.join(WS, rel)
        canon_full = os.path.join(WS, cpath)
        reason = None
        if rel.startswith(PROTECTED):
            reason = f"protected prefix ({rel.split('/')[0]}/)"
        elif not os.path.isfile(full):
            reason = "already gone"
        elif full == canon_full:
            reason = "is the canonical itself"
        elif not os.path.isfile(canon_full):
            reason = "canonical missing — keeping as safety copy"
        else:
            try:
                if sha256(full) != chash:
                    reason = "hash mismatch — content changed, keeping"
            except OSError as e:
                reason = f"read error: {e}"; errors += 1
        if reason:
            say(f"SKIP {rel} — {reason}")
            skipped += 1
            continue
        try:
            os.remove(full)
            con.execute("DELETE FROM duplicates WHERE id=?", (did,))
            say(f"DELETED {rel} (canonical kept: {cpath})")
            deleted += 1
        except OSError as e:
            say(f"ERROR deleting {rel}: {e}"); errors += 1
    con.commit()
    left = con.execute("select count(*) from duplicates").fetchone()[0]
    say(f"done: deleted={deleted} skipped={skipped} errors={errors} duplicates_remaining={left}")
    say(f"integrity: {con.execute('pragma integrity_check').fetchone()[0]}")
    con.close(); log.close()

if __name__ == "__main__":
    main()
