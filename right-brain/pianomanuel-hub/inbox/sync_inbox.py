#!/usr/bin/env python3
"""sync_inbox.py — incremental Gmail metadata mirror (READ-ONLY).

Makes NO mailbox changes: never sends, replies, forwards, labels, archives,
trashes, or deletes. Only users.messages.list / users.messages.get /
users.history.list / users.getProfile.

Usage: python3 sync_inbox.py [--window-days N] [--max-backfill N]

First run: backfills message METADATA for the window (default 90 days),
then stores the mailbox historyId as the incremental watermark.
Later runs: pulls users.history.list since the stored watermark and applies
adds / label changes / deletes, then advances the watermark.
All writes are idempotent upserts keyed on Gmail message id.
"""
import json, sqlite3, subprocess, sys, datetime, argparse
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE / "inbox.sqlite3"
SCHEMA = HERE / "schema.sql"
BUILDER_VERSION = "1.0.0"
CLI = ["hatch_gws_cli", "gmail"]

RATE_LIMIT_MARKERS = ("connector_rate_limited", "terminal_for_attempt")


def gws(*args):
    p = subprocess.run(CLI + list(args), capture_output=True, text=True, timeout=300)
    out = p.stdout.strip()
    if any(m in out for m in RATE_LIMIT_MARKERS):
        raise RuntimeError("Gmail rate limit hit (connector_rate_limited, terminal). Stopping.")
    return out


def gws_json(*args):
    return json.loads(gws(*args))


def db_connect():
    con = sqlite3.connect(DB, timeout=60.0)
    con.execute("PRAGMA busy_timeout = 60000")
    con.executescript(SCHEMA.read_text())
    return con


def get_state(con, key):
    r = con.execute("SELECT value FROM sync_state WHERE key=?", (key,)).fetchone()
    return r[0] if r else None


def set_state(con, key, value):
    con.execute("INSERT INTO sync_state(key,value) VALUES(?,?) "
                "ON CONFLICT(key) DO UPDATE SET value=excluded.value", (key, value))


def utcnow():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def list_window_ids(window_days):
    """All message ids newer_than window_days, all pages."""
    ids, page_token = [], None
    while True:
        params = {"userId": "me", "q": f"newer_than:{window_days}d",
                  "maxResults": 500, "fields": "messages(id),nextPageToken"}
        if page_token:
            params["pageToken"] = page_token
        d = gws_json("users", "messages", "list", "--params", json.dumps(params))
        ids.extend(m["id"] for m in d.get("messages", []))
        page_token = d.get("nextPageToken")
        if not page_token:
            break
    # de-dupe while preserving order
    return list(dict.fromkeys(ids))


def get_metadata(mid):
    params = {"userId": "me", "id": mid, "format": "metadata",
              "metadataHeaders": ["From", "To", "Subject", "Date"],
              "fields": "id,threadId,internalDate,labelIds,snippet,sizeEstimate,payload/headers"}
    d = gws_json("users", "messages", "get", "--params", json.dumps(params))
    hdrs = {h["name"].lower(): h.get("value", "")
            for h in d.get("payload", {}).get("headers", [])}
    return {
        "id": d["id"],
        "thread_id": d.get("threadId", ""),
        "internal_date": int(d["internalDate"]) if d.get("internalDate") else None,
        "date_header": hdrs.get("date", ""),
        "sender": hdrs.get("from", ""),
        "recipient": hdrs.get("to", ""),
        "subject": hdrs.get("subject", ""),
        "snippet": d.get("snippet", ""),
        "labels": json.dumps(d.get("labelIds", [])),
        "size_estimate": d.get("sizeEstimate"),
        "fetched_at": utcnow(),
    }


def upsert(con, m):
    con.execute("""INSERT INTO messages
        (id, thread_id, internal_date, date_header, sender, recipient, subject,
         snippet, labels, size_estimate, fetched_at)
        VALUES (:id, :thread_id, :internal_date, :date_header, :sender, :recipient,
                :subject, :snippet, :labels, :size_estimate, :fetched_at)
        ON CONFLICT(id) DO UPDATE SET
            thread_id=excluded.thread_id, internal_date=excluded.internal_date,
            date_header=excluded.date_header, sender=excluded.sender,
            recipient=excluded.recipient, subject=excluded.subject,
            snippet=excluded.snippet, labels=excluded.labels,
            size_estimate=excluded.size_estimate, fetched_at=excluded.fetched_at""", m)


def backfill(con, window_days, max_backfill):
    ids = list_window_ids(window_days)
    if max_backfill:
        ids = ids[:max_backfill]
    n = 0
    for i, mid in enumerate(ids, 1):
        try:
            upsert(con, get_metadata(mid))
            n += 1
        except Exception as e:
            print(f"  [skip {mid}] {e}", file=sys.stderr)
        if i % 50 == 0:
            con.commit()
            print(f"  backfill {i}/{len(ids)} ...")
    con.commit()
    return n, len(ids)


def incremental(con, start_history_id):
    """Apply Gmail history deltas since the stored watermark."""
    page_token, added, changed, removed = None, 0, 0, 0
    while True:
        params = {"userId": "me", "startHistoryId": start_history_id,
                  "historyTypes": ["messageAdded", "messageDeleted", "labelAdded", "labelRemoved"]}
        if page_token:
            params["pageToken"] = page_token
        d = gws_json("users", "history", "list", "--params", json.dumps(params))
        for rec in d.get("history", []):
            for m in rec.get("messagesAdded", []):
                upsert(con, get_metadata(m["message"]["id"]))
                added += 1
            for m in rec.get("messagesDeleted", []):
                con.execute("DELETE FROM messages WHERE id=?", (m["message"]["id"],))
                removed += 1
            for chg in rec.get("labelsAdded", []) + rec.get("labelsRemoved", []):
                upsert(con, get_metadata(chg["message"]["id"]))
                changed += 1
        page_token = d.get("nextPageToken")
        if not page_token:
            break
        con.commit()
    con.commit()
    return added, changed, removed


def current_history_id():
    return gws_json("users", "getProfile", "--params", '{"userId":"me"}')["historyId"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--window-days", type=int, default=90)
    ap.add_argument("--max-backfill", type=int, default=0)
    a = ap.parse_args()

    con = db_connect()
    wm = get_state(con, "history_id")
    if wm is None:
        print(f"First run: backfilling metadata, window newer_than:{a.window_days}d")
        n, total = backfill(con, a.window_days, a.max_backfill or None)
        hid = current_history_id()
        set_state(con, "history_id", hid)
        set_state(con, "window_days", str(a.window_days))
        set_state(con, "last_sync_utc", utcnow())
        set_state(con, "builder_version", BUILDER_VERSION)
        con.commit()
        print(f"Backfilled {n}/{total} messages. Watermark historyId={hid}.")
    else:
        print(f"Incremental sync from historyId={wm}")
        added, changed, removed = incremental(con, wm)
        hid = current_history_id()
        set_state(con, "history_id", hid)
        set_state(con, "last_sync_utc", utcnow())
        set_state(con, "builder_version", BUILDER_VERSION)
        con.commit()
        print(f"Added {added}, label-changed {changed}, deleted {removed}. "
              f"New watermark historyId={hid}.")
    con.close()


if __name__ == "__main__":
    main()
