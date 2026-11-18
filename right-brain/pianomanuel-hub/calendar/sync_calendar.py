#!/usr/bin/env python3
"""Read-only incremental mirror of Robert's Google Calendar ("Google cal", pianomanuel@gmail.com).

STANDING RULES: never creates, modifies, or deletes any calendar event. Never touches
the iCloud Family Calendar (Robert manages it manually; shared with Maggie). Only
the Google Calendar "Google cal" is mirrored here.

Strategy:
  - First run: full pull of the configured window (past 90d + next 365d), page by page.
  - Later runs: incremental via `updatedMin` = watermark (max provider `updated` seen),
    same as a sync-token flow but re-runnable without stored tokens. Any event whose
    `updated` timestamp is newer than the watermark is re-pulled and upserted.
  - Upsert by provider event_id (INSERT ... ON CONFLICT DO UPDATE) — fully idempotent.
  - Cancelled events are NEVER hard-deleted. They are stored/upserted with
    status='cancelled' so the mirror keeps the historical record.
  - sync_state rows: last_sync_utc, watermark, builder_version, window_start, window_end.

Usage:
    python3 sync_calendar.py           # full window pull first time; incremental after
    python3 sync_calendar.py --full    # force a full-window re-pull (still upserts only)
"""
import json, sqlite3, subprocess, sys, datetime, os

CALENDAR_ID   = "pianomanuel@gmail.com"          # "Google cal"
WINDOW_PAST   = 90   # days before anchor
WINDOW_FUTURE = 365  # days after anchor
BUILDER_VERSION = "1.0"
DESC_TRUNC    = 2000
HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(HERE, "calendar.sqlite3")
SCHEMA  = os.path.join(HERE, "schema.sql")
CLI = ["hatch_gws_cli", "calendar", "events", "list"]
ANCHOR = datetime.date(2026, 9, 18)   # mirror anchor; window derived below

def _iso(d):
    return d.isoformat()

def window():
    start = _iso(ANCHOR - datetime.timedelta(days=WINDOW_PAST)) + "T00:00:00-04:00"
    end   = _iso(ANCHOR + datetime.timedelta(days=WINDOW_FUTURE)) + "T00:00:00-04:00"
    return start, end

def get_state(con, key, default=None):
    row = con.execute("SELECT value FROM sync_state WHERE key=?", (key,)).fetchone()
    return row[0] if row else default

def set_state(con, key, value):
    con.execute("INSERT INTO sync_state(key,value) VALUES(?,?) "
                "ON CONFLICT(key) DO UPDATE SET value=excluded.value", (key, value))

def fetch_events(updated_min=None, time_min=None, time_max=None):
    """Yield provider event dicts, paging through results."""
    items = []
    page_token = None
    while True:
        params = {"calendarId": CALENDAR_ID, "maxResults": 2500,
                  "singleEvents": False, "showDeleted": True, "orderBy": "updated"}
        if time_min: params["timeMin"] = time_min
        if time_max: params["timeMax"] = time_max
        if updated_min: params["updatedMin"] = updated_min
        if page_token: params["pageToken"] = page_token
        r = subprocess.run(CLI + ["--params", json.dumps(params)],
                           capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError("calendar events list failed: " + r.stderr[:500])
        d = json.loads(r.stdout)
        items.extend(d.get("items", []))
        page_token = d.get("nextPageToken")
        if not page_token:
            break
    return items

def to_utc(s):
    if not s:
        return None
    try:
        dt = datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            return None  # date-only (all-day), keep in raw fields
        return dt.astimezone(datetime.timezone.utc).isoformat()
    except Exception:
        return None

def row_of(e, now_utc):
    start = e.get("start", {}) or {}
    end   = e.get("end", {}) or {}
    desc = e.get("description") or ""
    if len(desc) > DESC_TRUNC:
        desc = desc[:DESC_TRUNC] + "…[truncated]"
    attendees = None
    if e.get("attendees"):
        attendees = json.dumps([{"email": a.get("email"),
                                 "displayName": a.get("displayName"),
                                 "responseStatus": a.get("responseStatus")}
                                for a in e["attendees"]])
    return {
        "event_id": e.get("id"),
        "ical_uid": e.get("iCalUID"),
        "calendar_id": CALENDAR_ID,
        "summary": e.get("summary"),
        "description": desc or None,
        "location": e.get("location"),
        "status": e.get("status") or "confirmed",
        "event_type": e.get("eventType"),
        "visibility": e.get("visibility"),
        "is_all_day": 1 if start.get("date") and not start.get("dateTime") else 0,
        "start_raw": start.get("dateTime") or start.get("date"),
        "end_raw": end.get("dateTime") or end.get("date"),
        "start_tz": start.get("timeZone"),
        "start_utc": to_utc(start.get("dateTime")),
        "end_utc": to_utc(end.get("dateTime")),
        "recurrence_json": json.dumps(e["recurrence"]) if e.get("recurrence") else None,
        "recurring_event_id": e.get("recurringEventId"),
        "updated": e.get("updated"),
        "created": e.get("created"),
        "etag": e.get("etag"),
        "attendees_json": attendees,
        "synced_at_utc": now_utc,
    }

UPSERT = """INSERT INTO events(
 event_id,ical_uid,calendar_id,summary,description,location,status,event_type,
 visibility,is_all_day,start_raw,end_raw,start_tz,start_utc,end_utc,
 recurrence_json,recurring_event_id,updated,created,etag,attendees_json,synced_at_utc)
VALUES(
 :event_id,:ical_uid,:calendar_id,:summary,:description,:location,:status,:event_type,
 :visibility,:is_all_day,:start_raw,:end_raw,:start_tz,:start_utc,:end_utc,
 :recurrence_json,:recurring_event_id,:updated,:created,:etag,:attendees_json,:synced_at_utc)
ON CONFLICT(event_id) DO UPDATE SET
 ical_uid=excluded.ical_uid, summary=excluded.summary, description=excluded.description,
 location=excluded.location, status=excluded.status, event_type=excluded.event_type,
 visibility=excluded.visibility, is_all_day=excluded.is_all_day,
 start_raw=excluded.start_raw, end_raw=excluded.end_raw, start_tz=excluded.start_tz,
 start_utc=excluded.start_utc, end_utc=excluded.end_utc,
 recurrence_json=excluded.recurrence_json, recurring_event_id=excluded.recurring_event_id,
 updated=excluded.updated, created=excluded.created, etag=excluded.etag,
 attendees_json=excluded.attendees_json, synced_at_utc=excluded.synced_at_utc"""

def sync(full=False):
    con = sqlite3.connect(DB_PATH)
    con.executescript(open(SCHEMA).read())
    now_utc = datetime.datetime.now(datetime.timezone.utc).isoformat()
    wmin, wmax = window()

    watermark = get_state(con, "watermark")
    if full or not watermark:
        # Full window pull
        events = fetch_events(time_min=wmin, time_max=wmax)
        mode = "full"
    else:
        # Incremental: re-pull anything updated since watermark, full window bounds
        events = fetch_events(updated_min=watermark, time_min=wmin, time_max=wmax)
        mode = "incremental"

    n = 0
    max_updated = watermark
    for e in events:
        con.execute(UPSERT, row_of(e, now_utc))
        n += 1
        u = e.get("updated")
        if u and (not max_updated or u > max_updated):
            max_updated = u

    set_state(con, "last_sync_utc", now_utc)
    set_state(con, "watermark", max_updated or watermark or "")
    set_state(con, "builder_version", BUILDER_VERSION)
    set_state(con, "window_start", wmin)
    set_state(con, "window_end", wmax)
    set_state(con, "calendar_id", CALENDAR_ID)
    con.commit()
    counts = dict(con.execute(
        "SELECT status, COUNT(*) FROM events GROUP BY status").fetchall())
    con.close()
    return {"mode": mode, "pulled": n, "counts": counts,
            "watermark": max_updated, "last_sync_utc": now_utc}

if __name__ == "__main__":
    res = sync(full="--full" in sys.argv)
    print(json.dumps(res, indent=2))
