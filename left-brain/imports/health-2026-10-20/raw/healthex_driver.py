#!/usr/bin/env python3
"""Page HealthEx category tools backwards per CONNECTOR.md protocol.
Saves each raw response; prints only counts/ranges (no clinical values)."""
import json, re, subprocess, sys, os
from datetime import date, timedelta

RAW = os.path.dirname(os.path.abspath(__file__))
TOOLS = ["get_conditions", "get_medications", "get_allergies", "get_labs",
         "get_vitals", "get_immunizations", "get_procedures", "get_visits",
         "get_clinical_notes"]

def call(tool, args, idx):
    path = os.path.join(RAW, f"healthex-{tool}-{idx}.json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f), path
    r = subprocess.run(["/opt/hatch/bin/healthex", "mcp-call", "--tool", tool,
                        "--args", json.dumps(args)],
                       capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        return {"ok": False, "error": r.stderr[:500], "args": args}, path
    try:
        d = json.loads(r.stdout)
    except Exception:
        d = {"ok": False, "error": "unparseable", "raw_head": r.stdout[:500], "args": args}
    with open(path, "w") as f:
        json.dump(d, f)
    return d, path

def text_of(d):
    try:
        return d["result"]["content"][0]["text"]
    except Exception:
        return ""

def parse(t):
    info = {}
    m = re.search(r"Total:\s*(\d+)", t)
    info["total"] = int(m.group(1)) if m else None
    m = re.search(r"Date Range:\s*(\d{4}-\d{2}-\d{2})\s*to\s*(\d{4}-\d{2}-\d{2})", t)
    info["range"] = (m.group(1), m.group(2)) if m else None
    info["more"] = "More data available: Yes" in t
    m = re.search(r'beforeDate:\s*\\?"(\d{4}-\d{2}-\d{2})\\?"', t)
    info["sugg_before"] = m.group(1) if m else None
    m = re.search(r"-\s*years:\s*(\d+)", t)
    info["sugg_years"] = int(m.group(1)) if m else None
    info["empty"] = (info["total"] == 0) or bool(re.search(r"^No .* found", t, re.M))
    return info

summary = {}
for tool in TOOLS:
    args = {}
    # get_allergies-1 was already fetched with years:10; get_medications-1 with {}
    total_records, windows, calls = 0, [], 0
    empty_streak = 0
    for idx in range(1, 11):
        d, path = call(tool, args, idx)
        calls += 1
        t = text_of(d)
        if not t:
            windows.append({"call": idx, "args": args, "error": d.get("error", "no text")})
            break
        info = parse(t)
        windows.append({"call": idx, "args": args, "total": info["total"],
                        "range": info["range"], "more": info["more"]})
        if info["total"]:
            total_records += info["total"]
        if info["empty"]:
            empty_streak += 1
        else:
            empty_streak = 0
        if empty_streak >= 2:
            break
        # next args
        if info["sugg_before"]:
            args = {"beforeDate": info["sugg_before"],
                    "years": info["sugg_years"] or 3}
        elif info["range"]:
            start = date.fromisoformat(info["range"][0])
            args = {"beforeDate": (start - timedelta(days=1)).isoformat(), "years": 3}
        else:
            break
    summary[tool] = {"total_records": total_records, "calls": calls, "windows": windows}
    print(f"{tool}: records={total_records} calls={calls}", flush=True)

with open(os.path.join(RAW, "healthex-summary.json"), "w") as f:
    json.dump(summary, f, indent=1)
print("DONE")
