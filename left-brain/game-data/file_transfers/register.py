"""Register a stored file: hash it, virus-scan it (clamscan if installed), record it."""
import sqlite3, os, sys, hashlib, subprocess, datetime
base = os.path.expanduser("~/workspace/game-data/file_transfers")
path, direction = sys.argv[1], sys.argv[2]  # direction: upload|download
assert direction in ("upload", "download")
h = hashlib.sha256()
size = 0
with open(path, "rb") as f:
    for chunk in iter(lambda: f.read(65536), b""):
        h.update(chunk); size += len(chunk)
digest = h.hexdigest()
now = datetime.datetime.now().isoformat(timespec="seconds")
status, engine = "pending", None
try:
    r = subprocess.run(["clamscan", "--no-summary", path], capture_output=True, text=True, timeout=300)
    engine = "clamscan"
    status = "clean" if r.returncode == 0 else "infected"
except FileNotFoundError:
    status, engine = "engine-unavailable", None
except Exception as e:
    status, engine = "pending", f"scan-error: {e}"
con = sqlite3.connect(os.path.join(base, "file_transfers.sqlite3"))
cur = con.cursor()
cur.execute("""INSERT INTO files (filename,direction,size_bytes,sha256,stored_path,
               virus_scan_status,scan_engine,scan_at,notes)
               VALUES (?,?,?,?,?,?,?,?,?)""",
            (os.path.basename(path), direction, size, digest, path, status, engine, now,
             "Virus engine not installed; scan pending." if status == "engine-unavailable" else ""))
con.commit()
print(f"registered id={cur.lastrowid} sha256={digest[:16]}... scan={status}")
con.close()
