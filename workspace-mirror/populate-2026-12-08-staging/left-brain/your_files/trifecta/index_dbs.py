#!/usr/bin/env python3
"""Index every SQLite database under ~/workspace (read-only, immutable).
Outputs ~/workspace/your_files/trifecta/db-index-raw-2026-12-02.json
Usage: python3 index_dbs.py
"""
import sqlite3, os, json, time, hashlib

WS = os.path.expanduser("~/workspace")
OUT = os.path.expanduser("~/workspace/your_files/trifecta/db-index-raw-2026-12-02.json")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

EXCLUDE_DIRS = {".git", "node_modules"}
EXTS = (".db", ".sqlite", ".sqlite3")

def find_dbs():
    found = []
    for root, dirs, files in os.walk(WS):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for f in files:
            if f.lower().endswith(EXTS):
                found.append(os.path.join(root, f))
    return sorted(found)

def file_hash(path, limit_mb=20):
    try:
        if os.path.getsize(path) > limit_mb * 1024 * 1024:
            return None
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()[:16]
    except Exception:
        return None

def index_one(path):
    rec = {"path": path, "size_bytes": None, "mtime": None,
           "integrity": None, "integrity_mode": None, "tables": [],
           "total_rows": 0, "error": None}
    try:
        st = os.stat(path)
        rec["size_bytes"] = st.st_size
        rec["mtime"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(st.st_mtime))
    except Exception as e:
        rec["error"] = f"stat failed: {e}"
        return rec
    rec["sha256_16"] = file_hash(path)
    try:
        con = sqlite3.connect(f"file:{path}?mode=ro&immutable=1", uri=True, timeout=15)
        try:
            mode = "integrity_check" if rec["size_bytes"] < 100 * 1024 * 1024 else "quick_check"
            rec["integrity_mode"] = mode
            rows = con.execute(f"PRAGMA {mode}").fetchall()
            vals = [r[0] for r in rows]
            rec["integrity"] = "ok" if vals == ["ok"] else ("; ".join(vals[:3]))
            objs = con.execute(
                "SELECT type, name FROM sqlite_master "
                "WHERE type IN ('table','view') AND name NOT LIKE 'sqlite_%' "
                "ORDER BY name").fetchall()
            total = 0
            for otype, name in objs:
                entry = {"name": name, "kind": otype, "rows": None, "count_error": None}
                if otype == "table":
                    try:
                        c = con.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
                        entry["rows"] = c
                        total += c
                    except Exception as e:
                        entry["count_error"] = str(e)[:120]
                rec["tables"].append(entry)
            rec["total_rows"] = total
        finally:
            con.close()
    except Exception as e:
        rec["error"] = f"{type(e).__name__}: {str(e)[:200]}"
    return rec

def main():
    paths = find_dbs()
    print(f"found {len(paths)} db files", flush=True)
    results = []
    t0 = time.time()
    for i, p in enumerate(paths):
        results.append(index_one(p))
        if (i + 1) % 50 == 0:
            print(f"{i+1}/{len(paths)} done, {time.time()-t0:.0f}s", flush=True)
    ok = sum(1 for r in results if r["integrity"] == "ok")
    err = sum(1 for r in results if r["error"])
    bad = sum(1 for r in results if r["integrity"] and r["integrity"] != "ok")
    summary = {"generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "db_count": len(results),
               "integrity_ok": ok, "integrity_bad": bad, "errors": err,
               "total_tables": sum(len(r["tables"]) for r in results),
               "total_rows": sum(r["total_rows"] for r in results),
               "databases": results}
    with open(OUT, "w") as fh:
        json.dump(summary, fh, indent=1)
    print(f"DONE {len(results)} dbs, ok={ok} bad={bad} err={err}, "
          f"tables={summary['total_tables']}, rows={summary['total_rows']}, "
          f"{time.time()-t0:.0f}s", flush=True)

if __name__ == "__main__":
    main()
