#!/usr/bin/env python3
"""Retry the timed-out DB files with a 120s budget; update the JSONL in place."""
import json, os, subprocess, sys, textwrap

TRI = os.path.expanduser("~/workspace/your_files/trifecta")
JL = f"{TRI}/db-index-raw-2026-12-02.jsonl"
CHILD = textwrap.dedent(open(f"{TRI}/index_dbs2.py").read().split('CHILD = textwrap.dedent("""')[1].split('""")')[0])

recs = [json.loads(l) for l in open(JL) if l.strip()]
todo = [r["path"] for r in recs if "error" in r and "timeout" in r["error"]]
print(f"retrying {len(todo)} timed-out files with 120s each", flush=True)
fixed = 0
for path in todo:
    try:
        size = os.path.getsize(path)
        big = size > 100 * 1024 * 1024
        r = subprocess.run([sys.executable, "-c", CHILD, path, "1" if big else "0"],
                           capture_output=True, text=True, timeout=120)
        if r.returncode == 0:
            new = json.loads(r.stdout.strip().splitlines()[-1])
            for i, rec in enumerate(recs):
                if rec["path"] == path and "error" in rec:
                    recs[i] = new
                    break
            fixed += 1
            print(f"  OK {path} ({new.get('table_count')} tables)", flush=True)
        else:
            print(f"  STILL FAILING {path}: {r.stderr.strip()[-120:]}", flush=True)
    except subprocess.TimeoutExpired:
        print(f"  STILL TIMEOUT {path}", flush=True)
    except Exception as e:
        print(f"  ERR {path}: {e}", flush=True)
with open(JL, "w") as fh:
    for rec in recs:
        fh.write(json.dumps(rec) + "\n")
print(f"fixed {fixed}/{len(todo)}", flush=True)
