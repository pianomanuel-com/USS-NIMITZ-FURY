#!/usr/bin/env python3
"""Build the PDF catalog database: local workspace PDFs + Google Drive PDFs."""
import json, os, sqlite3, subprocess, hashlib, shutil

DB = os.path.expanduser("~/workspace/Root/All my Files Robert/pdf-catalog/pdf-catalog.sqlite3")
os.makedirs(os.path.dirname(DB), exist_ok=True)
if os.path.exists(DB):
    os.remove(DB)

con = sqlite3.connect(DB)
cur = con.cursor()
cur.execute("""CREATE TABLE sources(
    id INTEGER PRIMARY KEY, name TEXT UNIQUE, note TEXT)""")
cur.execute("""CREATE TABLE pdfs(
    id INTEGER PRIMARY KEY,
    source TEXT NOT NULL,
    source_id TEXT,
    name TEXT NOT NULL,
    location TEXT,
    size_bytes INTEGER,
    modified_at TEXT,
    created_at TEXT,
    pages INTEGER,
    title TEXT,
    author TEXT,
    sha256 TEXT,
    note TEXT)""")
cur.execute("CREATE INDEX idx_pdfs_source ON pdfs(source)")
cur.execute("CREATE INDEX idx_pdfs_name ON pdfs(name)")
for s, n in [("local", "PDFs in the local workspace"),
             ("google_drive", "PDFs in Google Drive (pianomanuel@gmail.com)"),
             ("onedrive", "PDFs in OneDrive (pending scan)")]:
    cur.execute("INSERT INTO sources(name, note) VALUES (?,?)", (s, n))

def pdfinfo_pages_title(path):
    try:
        out = subprocess.run(["pdfinfo", path], capture_output=True, text=True, timeout=30).stdout
        info = {}
        for line in out.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                info[k.strip()] = v.strip()
        pages = int(info.get("Pages", 0) or 0)
        return pages, info.get("Title", ""), info.get("Author", "")
    except Exception:
        return None, "", ""

def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

# --- local PDFs ---
local_root = os.path.expanduser("~/workspace")
for dirpath, _, filenames in os.walk(local_root):
    for fn in filenames:
        if fn.lower().endswith(".pdf"):
            p = os.path.join(dirpath, fn)
            st = os.stat(p)
            pages, title, author = pdfinfo_pages_title(p)
            cur.execute("""INSERT INTO pdfs(source, name, location, size_bytes, modified_at,
                           pages, title, author, sha256)
                           VALUES ('local',?,?,?,?,?,?,?,?)""",
                        (fn, p, st.st_size,
                         __import__("datetime").datetime.fromtimestamp(st.st_mtime).isoformat(),
                         pages, title, author, sha256_of(p)))

# --- Google Drive PDFs ---
drive_files = json.load(open("/tmp/drive_pdfs.json"))["files"]
tmpdir = "/tmp/pdfscan"
os.makedirs(tmpdir, exist_ok=True)
for f in drive_files:
    fid, name = f["id"], f["name"]
    dest = os.path.join(tmpdir, fid + ".pdf")
    r = subprocess.run(["hatch_gws_cli", "drive", "files", "get",
                        "--params", json.dumps({"fileId": fid, "alt": "media"}),
                        "--output", dest], capture_output=True, text=True, timeout=120)
    pages, title, author, digest = None, "", "", ""
    if os.path.exists(dest):
        pages, title, author = pdfinfo_pages_title(dest)
        digest = sha256_of(dest)
        os.remove(dest)
    cur.execute("""INSERT INTO pdfs(source, source_id, name, location, size_bytes,
                       modified_at, created_at, pages, title, author, sha256)
                       VALUES ('google_drive',?,?,?,?,?,?,?,?,?,?)""",
                (fid, name, f.get("webViewLink"), int(f.get("size", 0) or 0),
                 f.get("modifiedTime"), f.get("createdTime"),
                 pages, title, author, digest))
shutil.rmtree(tmpdir, ignore_errors=True)

con.commit()
n_local = cur.execute("SELECT COUNT(*) FROM pdfs WHERE source='local'").fetchone()[0]
n_drive = cur.execute("SELECT COUNT(*) FROM pdfs WHERE source='google_drive'").fetchone()[0]
print(f"local={n_local} drive={n_drive} total={n_local+n_drive}")
for row in cur.execute("SELECT source, name, size_bytes, pages FROM pdfs ORDER BY source, name"):
    print(row)
con.close()
print("DB:", DB)
