"""Validate the server's transfer-complete signal: expected checksum must match the stored file's hash."""
import sqlite3, os, sys, datetime
base = os.path.expanduser("~/workspace/game-data/file_transfers")
fid, expected = int(sys.argv[1]), sys.argv[2]
now = datetime.datetime.now().isoformat(timespec="seconds")
con = sqlite3.connect(os.path.join(base, "file_transfers.sqlite3"))
cur = con.cursor()
row = cur.execute("SELECT sha256,virus_scan_status FROM files WHERE id=?", (fid,)).fetchone()
if not row:
    print("no such file id"); sys.exit(1)
actual, scan = row
ok = actual == expected and scan == "clean"
if ok:
    cur.execute("UPDATE files SET transfer_signal=?,signal_validated=1,signal_validated_at=?,completed_at=? WHERE id=?",
                (expected, now, now, fid))
    con.commit(); print(f"file {fid}: transfer COMPLETE (signal validated, scan clean)")
else:
    print(f"file {fid}: NOT complete (hash_match={actual==expected} scan={scan})")
con.close()
