#!/usr/bin/env python3
"""MS365 copy-only import harness. Reads via the hatch outlook-* CLIs only.
Never writes to the source. Stops a source's paging on first error and records it.
On a 429 / rate-limit error it stops ALL further calls to that provider CLI."""
import json, subprocess, sys, os, time

BASE = os.path.dirname(os.path.abspath(__file__))
BIN = "/opt/hatch/bin"
MAIL = f"{BIN}/outlook-mail"
CAL = f"{BIN}/outlook-calendar"
CON = f"{BIN}/outlook-contacts"
MAIL_ACCT = "d66114b5f549467d86d2b18612a2ed78"
CAL_ACCT = "fc0200af79d9422381eb774341e922bc"
CON_ACCT = "d3c3da12dedd4fa892a6661f7db3fc7d"

log = {"started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "calls": [], "errors": []}
rate_limited = set()

def call(cli, args, tag):
    if cli in rate_limited:
        log["errors"].append({"tag": tag, "error": "skipped: provider rate-limited earlier"})
        return None
    cmd = [cli] + args + ["--timeout-secs", "90"]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        out = p.stdout.strip()
        try:
            data = json.loads(out) if out else None
        except json.JSONDecodeError:
            data = None
    except Exception as e:
        log["errors"].append({"tag": tag, "error": f"exception: {e}"})
        return None
    if data is not None and data.get("ok") is True:
        log["calls"].append({"tag": tag, "ok": True})
        return data
    # Failure path only: inspect the ERROR text (never message content) for a 429.
    err_text = (p.stderr or "") + "\n" + (out if data is None else json.dumps(data)[:1000])
    low = err_text.lower()
    if "429" in err_text or "rate_limit" in low or "rate limit" in low or "too many requests" in low or "throttled" in low:
        rate_limited.add(cli)
        log["errors"].append({"tag": tag, "error": "RATE LIMITED (429) - provider stopped", "raw": err_text[:500]})
        return None
    log["errors"].append({"tag": tag, "error": "non-ok response", "raw": err_text[:500], "rc": p.returncode})
    return None

def save(name, obj):
    path = os.path.join(BASE, name)
    with open(path, "w") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
    return path

# ---------------- Contacts ----------------
def do_contacts():
    people, token, total, pages = [], None, None, 0
    while True:
        args = ["list", "--account", CON_ACCT, "--page-size", "100"]
        if token:
            args += ["--page-token", token]
        d = call(CON, args, f"contacts page {pages+1}")
        if d is None:
            break
        pages += 1
        if total is None:
            total = d.get("total_people")
        people.extend(d.get("contacts", []))
        token = d.get("next_page_token")
        if not token:
            break
    save("contacts.json", {"account": "pianomanuel@gmail.com", "total_people_reported": total,
                           "retrieved": len(people), "contacts": people})
    print(f"CONTACTS: reported={total} retrieved={len(people)} pages={pages}")
    return total, len(people)

# ---------------- Calendar ----------------
# API caps one request's range at 1825 days, so sweep in 1820-day chunks.
def do_calendar():
    from datetime import datetime, timedelta, timezone
    start = datetime(1990, 1, 1, tzinfo=timezone.utc)
    end = datetime(2036, 1, 1, tzinfo=timezone.utc)
    step = timedelta(days=1820)
    seen, events, chunks, cur = set(), [], 0, start
    while cur < end:
        nxt = min(cur + step, end)
        tmin = cur.strftime("%Y-%m-%dT%H:%M:%SZ")
        tmax = nxt.strftime("%Y-%m-%dT%H:%M:%SZ")
        token, pages = None, 0
        while True:
            args = ["list", "--account", CAL_ACCT, "--time-min", tmin, "--time-max", tmax, "--page-size", "100"]
            if token:
                args += ["--page-token", token]
            d = call(CAL, args, f"calendar {tmin}..{tmax} page {pages+1}")
            if d is None:
                break
            pages += 1
            for ev in d.get("events", []):
                eid = ev.get("id")
                if eid and eid in seen:
                    continue
                if eid:
                    seen.add(eid)
                events.append(ev)
            token = d.get("next_page_token")
            if not token:
                break
        chunks += 1
        cur = nxt
    save("calendar-events.json", {"account": "pianomanuel@gmail.com",
                                  "window": {"time_min": "1990-01-01T00:00:00Z", "time_max": "2036-01-01T00:00:00Z",
                                             "note": "Swept in 1820-day chunks; the API caps a single request's range at 1825 days."},
                                  "retrieved": len(events), "events": events})
    print(f"CALENDAR: retrieved={len(events)} chunks={chunks} window=1990..2036")
    return len(events)

# ---------------- Mail metadata ----------------
FOLDERS = ["inbox", "sentitems", "drafts", "junkemail", "deleteditems", "archive"]
def mail_folder(folder):
    msgs, token, total, pages = [], None, None, 0
    while True:
        args = ["list", "--account", MAIL_ACCT, "--folder", folder, "--page-size", "100", "--include-likely-spam"]
        if token:
            args += ["--page-token", token]
        d = call(MAIL, args, f"mail {folder} page {pages+1}")
        if d is None:
            break
        pages += 1
        if total is None:
            total = d.get("total_messages")
        msgs.extend(d.get("messages", []))
        token = d.get("next_page_token")
        if not token:
            break
    save(f"mail-{folder}.json", {"account": "pianomanuel@gmail.com", "folder": folder,
                                  "total_messages_reported": total, "retrieved": len(msgs), "messages": msgs})
    print(f"MAIL {folder}: reported={total} retrieved={len(msgs)} pages={pages}")
    return msgs, total

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "contacts"):
        do_contacts()
    if which in ("all", "calendar"):
        do_calendar()
    if which in ("all", "mail"):
        for f in FOLDERS:
            if MAIL in rate_limited:
                log["errors"].append({"tag": f"mail {f}", "error": "skipped: mail provider rate-limited"})
                continue
            mail_folder(f)
    log["finished_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    save(f"import-log-{which}.json", log)
    print(f"errors: {len(log['errors'])}")
    for e in log["errors"]:
        print("ERR:", e["tag"], str(e.get("error"))[:160])
