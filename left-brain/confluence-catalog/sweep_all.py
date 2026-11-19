#!/usr/bin/env python3
"""Sweep all Confluence pages (all spaces) and save an index + full content.
Reads ATL_TOKEN from environment only. Never writes the token anywhere.
Output: ~/workspace/confluence-catalog/all-pages-index.jsonl and content files.
"""
import os, sys, json, base64, urllib.request, time

TOKEN = os.environ.get("ATL_TOKEN")
if not TOKEN:
    sys.exit("ATL_TOKEN not set")
CREDS = base64.b64encode(f"pianomanuel@gmail.com:{TOKEN}".encode()).decode()
OUTDIR = os.path.expanduser("~/workspace/confluence-catalog/full-read-2026-11-04")
os.makedirs(OUTDIR, exist_ok=True)

def api(path):
    url = f"https://pianomanuel.atlassian.net/wiki{path}"
    req = urllib.request.Request(url, method="GET")
    req.add_header("Authorization", f"Basic {CREDS}")
    req.add_header("Accept", "application/json")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())

# Page through all pages (search has no totalSize; paginate until empty)
seen = set()
index_path = os.path.join(OUTDIR, "index.jsonl")
start = 0
limit = 100
total = 0
with open(index_path, "w") as idx:
    while True:
        r = api(f"/rest/api/content/search?cql=type=page&limit={limit}&start={start}")
        results = r.get("results", [])
        if not results:
            break
        for p in results:
            pid = p.get("id")
            if pid in seen:
                continue
            seen.add(pid)
            rec = {
                "id": pid,
                "title": p.get("title"),
                "space": (p.get("space") or {}).get("key"),
                "version": (p.get("version") or {}).get("number"),
                "updated": ((p.get("version") or {}).get("when") or ""),
            }
            idx.write(json.dumps(rec) + "\n")
            total += 1
        print(f"indexed {total} pages (start={start})", flush=True)
        if len(results) < limit:
            break
        start += limit
        time.sleep(0.2)

print(f"DONE index: {total} pages -> {index_path}", flush=True)

# Fetch full content (storage format) for each page, batched
count = 0
with open(index_path) as idx:
    for line in idx:
        rec = json.loads(line)
        pid = rec["id"]
        out = os.path.join(OUTDIR, f"{pid}.json")
        if os.path.exists(out):
            count += 1
            continue
        try:
            full = api(f"/rest/api/content/{pid}?expand=body.storage,version,space")
            body = ((full.get("body") or {}).get("storage") or {}).get("value", "")
            with open(out, "w") as f:
                json.dump({"id": pid, "title": full.get("title"),
                           "space": (full.get("space") or {}).get("key"),
                           "version": (full.get("version") or {}).get("number"),
                           "body": body}, f)
            count += 1
            if count % 50 == 0:
                print(f"fetched {count}/{total}", flush=True)
            time.sleep(0.15)
        except Exception as e:
            print(f"ERROR {pid}: {e}", flush=True)
print(f"DONE content: {count}/{total}", flush=True)
