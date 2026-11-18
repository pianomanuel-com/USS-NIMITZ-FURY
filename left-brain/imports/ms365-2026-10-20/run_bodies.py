#!/usr/bin/env python3
"""Fetch full bodies for imported mail metadata, newest-first, cap 500/folder.
Checkpoints each result to a JSONL file so an interruption loses nothing.
Stops ALL mail calls on a genuine error-path 429."""
import json, subprocess, os, sys, time

BASE = os.path.dirname(os.path.abspath(__file__))
MAIL = "/opt/hatch/bin/outlook-mail"
ACCT = "d66114b5f549467d86d2b18612a2ed78"
CAP = 500
FOLDERS = ["inbox", "sentitems", "drafts", "junkemail", "deleteditems", "archive"]
stopped = False
report = {}

def get_one(mid):
    global stopped
    p = subprocess.run([MAIL, "get", "--account", ACCT, mid, "--timeout-secs", "90"],
                       capture_output=True, text=True, timeout=180)
    out = p.stdout.strip()
    try:
        data = json.loads(out) if out else None
    except json.JSONDecodeError:
        data = None
    if data is not None and data.get("ok") is True:
        return data.get("message"), None
    err = ((p.stderr or "") + "\n" + (out if data is None else json.dumps(data)[:800]))
    low = err.lower()
    if "429" in err or "rate_limit" in low or "rate limit" in low or "too many requests" in low or "throttled" in low:
        stopped = True
        return None, "RATE LIMITED (429): " + err[:300]
    return None, err[:300]

for folder in FOLDERS:
    meta_path = os.path.join(BASE, f"mail-{folder}.json")
    ckpt = os.path.join(BASE, f"mail-bodies-{folder}.jsonl")
    done_ids = set()
    if os.path.exists(ckpt):
        with open(ckpt) as f:
            for line in f:
                try:
                    done_ids.add(json.loads(line)["id"])
                except Exception:
                    pass
    meta = json.load(open(meta_path))
    msgs = meta["messages"][:CAP]
    got, failed = 0, []
    with open(ckpt, "a") as f:
        for m in msgs:
            if stopped:
                break
            mid = m["id"]
            if mid in done_ids:
                got += 1
                continue
            msg, err = get_one(mid)
            if msg is not None:
                f.write(json.dumps({"id": mid, "message": msg}, ensure_ascii=False) + "\n")
                f.flush()
                got += 1
            else:
                failed.append({"id": mid, "error": err})
                if stopped:
                    break
    report[folder] = {"attempted": len(msgs), "bodies_saved_total": got, "failed": failed}
    print(f"{folder}: attempted={len(msgs)} saved={got} failed={len(failed)}", flush=True)
    if stopped:
        print("STOPPED: provider rate limit")
        break

with open(os.path.join(BASE, "mail-bodies-report.json"), "w") as f:
    json.dump(report, f, indent=1, ensure_ascii=False)
print("done")
