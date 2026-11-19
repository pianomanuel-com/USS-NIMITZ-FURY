import sqlite3, os
base = os.path.expanduser("~/workspace/game-data/submissions")
db_path = os.path.join(base, "submissions.sqlite3")
con = sqlite3.connect(db_path)
cur = con.cursor()
cur.executescript(open(os.path.join(base, "schema.sql")).read())
cur.execute("DELETE FROM meta")
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
 ("version", "1.0"),
 ("created", "2026-09-18"),
 ("policy.no_phi", "No Protected Health Information (PHI) will be used or stored. Every submission row carries phi_attestation='NO_PHI'. Anything found to contain PHI is rejected and purged, recorded in deletion_log."),
 ("policy.auto_delete", "Submissions and uploads are deleted automatically when deemed appropriate: when auto_delete_at passes, or on a review decision. purge.py performs deletion; every deletion is recorded in deletion_log."),
 ("note", "No sample submissions are seeded. Rows appear only when real submissions arrive; the verifier reports honest counts."),
])
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
print("submissions:", cur.execute("SELECT COUNT(*) FROM submissions").fetchone()[0])
print("uploads:", cur.execute("SELECT COUNT(*) FROM uploads").fetchone()[0])
con.close()
