#!/usr/bin/env python3
"""Hardened DB indexer (run 2). Read-only, immutable opens.
- Per-file work runs in a child python process with a wall-clock timeout.
- Files >100 MB: integrity_check skipped (full scan stalls on this disk);
  V3 integrity is taken from combined-2026-11-26-v3.report.md (verified ok Nov 26)
  and its schema was re-read live Dec 2 by cross_extract.py.
- Results appended incrementally to db-index-raw-2026-12-02.jsonl (one JSON per line).
"""
import os, sys, json, subprocess, textwrap

WS = os.path.expanduser("~/workspace")
OUT = os.path.expanduser("~/workspace/your_files/trifecta/db-index-raw-2026-12-02.jsonl")
LOG = os.path.expanduser("~/workspace/your_files/trifecta/index_dbs2.log")
EXTS = (".db", ".sqlite", ".sqlite3")
V3 = os.path.expanduser("~/workspace/combined/combined-2026-11-26-v3.db")

CHILD = textwrap.dedent("""
    import sqlite3, os, sys, json
    path, big = sys.argv[1], sys.argv[2] == "1"
    rec = {"path": path, "size_bytes": os.path.getsize(path),
           "is_symlink": os.path.islink(path)}
    con = sqlite3.connect(f"file:{path}?mode=ro&immutable=1", uri=True, timeout=10)
    if big:
        rec["integrity"] = "skipped: file >100 MB; V3 integrity ok per combined-2026-11-26-v3.report.md (Nov 26, 2026)" if path.endswith("combined-2026-11-26-v3.db") else "skipped: file >100 MB (full integrity_check stalls on this disk)"
    else:
        try:
            rec["integrity"] = con.execute("PRAGMA integrity_check").fetchone()[0]
        except Exception as e:
            rec["integrity"] = f"error: {str(e)[:200]}"
    tabs = con.execute("SELECT type,name FROM sqlite_master WHERE type IN ('table','view') AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
    tables = []
    for typ, name in tabs:
        try:
            n = con.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
        except Exception as e:
            n = f"error: {str(e)[:120]}"
        tables.append({"type": typ, "name": name, "rows": n})
    rec["tables"] = tables
    rec["table_count"] = len(tables)
    con.close()
    print(json.dumps(rec))
""")

def log(msg):
    with open(LOG, "a") as fh:
        fh.write(msg + "\n")
    print(msg, flush=True)

def main():
    found = []
    for root, dirs, files in os.walk(WS):
        dirs[:] = [d for d in dirs if d not in (".git", "node_modules")]
        for f in files:
            if f.lower().endswith(EXTS):
                found.append(os.path.join(root, f))
    found.sort()
    log(f"found {len(found)} db files")
    done = 0
    with open(OUT, "w") as out:
        for i, path in enumerate(found, 1):
            try:
                size = os.path.getsize(path)
            except Exception as e:
                out.write(json.dumps({"path": path, "error": str(e)[:200]}) + "\n")
                out.flush()
                continue
            big = size > 100 * 1024 * 1024
            timeout = 240 if path == V3 else (60 if big else 25)
            try:
                r = subprocess.run([sys.executable, "-c", CHILD, path, "1" if big else "0"],
                                   capture_output=True, text=True, timeout=timeout)
                if r.returncode != 0:
                    rec = {"path": path, "size_bytes": size, "is_symlink": os.path.islink(path),
                           "error": (r.stderr.strip()[-300:] or f"child exit {r.returncode}")}
                else:
                    rec = json.loads(r.stdout.strip().splitlines()[-1])
            except subprocess.TimeoutExpired:
                rec = {"path": path, "size_bytes": size, "is_symlink": os.path.islink(path),
                       "error": f"timeout after {timeout}s — not indexed this run"}
            except Exception as e:
                rec = {"path": path, "size_bytes": size, "error": str(e)[:200]}
            out.write(json.dumps(rec) + "\n")
            out.flush()
            done += 1
            if done % 50 == 0:
                log(f"{done}/{len(found)} done")
    log(f"COMPLETE {done}/{len(found)}")

if __name__ == "__main__":
    main()
