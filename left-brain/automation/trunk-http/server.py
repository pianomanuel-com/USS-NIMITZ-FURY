#!/usr/bin/env python3
"""trunk-http — read-only HTTP API for the trunk.

Robert's directive: "Use http to the max." This server speaks HTTP so the
Mac, iPhone, iPad, browsers, and the Chrome/Safari trunk extension can all
reach trunk data over a uniform interface.

SECURITY BOUNDARY (read this before touching anything):
  - Binds 127.0.0.1 ONLY. Never 0.0.0.0. Nothing on this machine is exposed
    to the LAN, let alone the internet.
  - GET only. Any other method returns 405.
  - EXCLUDED from this API: contacts, inbox, photos, health, and ANY private
    row contents anywhere. The API serves only counts/status plus the
    approved public content rows (aliases, caretaker material).
  - No auth on localhost by design. Exposing beyond localhost (for iPhone /
    iPad over LAN) requires Robert's explicit say-so PLUS a bearer token.
    That is a future step (see README.md); it is NOT built or enabled here.

Stdlib only: http.server + sqlite3 + json + pathlib.
"""

import json
import re
import sqlite3
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8463

WORKSPACE = Path.home() / "workspace"
DB_ROOTS = [WORKSPACE / "game-data", WORKSPACE / "pianomanuel-hub"]
RUN_LOG_DIR = WORKSPACE / "automation" / "microsoft-db-sync" / "hidden_files"

# Databases never served by this API. Matched against the sqlite filename stem.
EXCLUDED_DB_STEMS = {"contacts", "inbox", "photos", "health"}

ALIAS_DB = WORKSPACE / "game-data" / "alias" / "alias.sqlite3"
CARETAKER_DB = WORKSPACE / "game-data" / "caretaker" / "caretaker.sqlite3"


def is_excluded(db_path: Path) -> bool:
    return db_path.stem.lower() in EXCLUDED_DB_STEMS


def find_databases():
    """All trunk sqlite3 files, minus -shm/-wal journals. Excluded DBs are
    returned too, so callers can filter them explicitly."""
    found = []
    for root in DB_ROOTS:
        if not root.is_dir():
            continue
        for path in sorted(root.rglob("*.sqlite3")):
            if path.suffix in (".sqlite3",) and not path.name.endswith(("-shm", "-wal")):
                found.append(path)
    return found


def open_ro(path: Path):
    return sqlite3.connect("file:%s?mode=ro" % path, uri=True)


def db_info(path: Path):
    """Public metadata + table counts for one database. No row contents."""
    info = {
        "name": path.stem,
        "dir": path.parent.name,
        "integrity": "unknown",
        "release_status": None,
        "release_version": None,
        "tables": {},
    }
    try:
        conn = open_ro(path)
        try:
            cur = conn.cursor()
            cur.execute("PRAGMA integrity_check")
            info["integrity"] = cur.fetchone()[0]
            cur.execute(
                "SELECT name FROM sqlite_master WHERE type='table' "
                "AND name NOT LIKE 'sqlite_%'"
            )
            tables = [row[0] for row in cur.fetchall()]
            for table in tables:
                cur.execute('SELECT COUNT(*) FROM "%s"' % table.replace('"', '""'))
                info["tables"][table] = cur.fetchone()[0]
            if "meta" in tables:
                cur.execute("SELECT key, value FROM meta")
                meta = dict(cur.fetchall())
                info["release_status"] = meta.get("release_status")
                info["release_version"] = meta.get("release_version")
        finally:
            conn.close()
    except Exception as exc:  # never leak tracebacks; report the failure
        info["integrity"] = "error"
        info["error"] = str(exc)
    return info


def latest_run_log():
    logs = sorted(RUN_LOG_DIR.glob("run-*.log"))
    return logs[-1] if logs else None


def parse_run_log(path: Path):
    status = {
        "runId": None,
        "runAt": None,
        "mode": None,
        "enabled": None,
        "databases": [],  # per-DB integrity, private DBs excluded
        "summary": None,
        "errors": [],
        "logFile": path.name,
    }
    ts_re = re.compile(r"^(\S+)\s+(.*)$")
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line:
            continue
        m = re.match(r"^#\s*microsoft-db-sync run (\S+)", line)
        if m:
            status["runId"] = m.group(1)
            continue
        m = ts_re.match(line)
        if not m:
            continue
        ts, rest = m.group(1), m.group(2)
        if rest.startswith("INTEGRITY "):
            m2 = re.match(r"INTEGRITY\s+(.+?)\s*->\s*(\S+)\s*$", rest)
            if m2:
                db_path = Path(m2.group(1).strip())
                if is_excluded(db_path):
                    continue  # private DB: never served
                status["databases"].append(
                    {"db": db_path.stem, "result": m2.group(2).lower()}
                )
        elif rest.startswith("MODE "):
            status["mode"] = rest[len("MODE "):].strip()
            if not status["runAt"]:
                status["runAt"] = ts
        elif rest.startswith("ENABLED_FLAG "):
            status["enabled"] = rest[len("ENABLED_FLAG "):].strip()
        elif rest.startswith("SUMMARY "):
            try:
                status["summary"] = json.loads(rest[len("SUMMARY "):].strip())
            except json.JSONDecodeError:
                status["errors"].append("SUMMARY line was not valid JSON")
        elif re.search(r"error|traceback|exception", rest, re.I):
            status["errors"].append(rest)
    if status["summary"] is None and status["runId"]:
        status["errors"].append("no SUMMARY line in log")
    # Mirror state in plain words.
    summary = status["summary"] or {}
    if str(status["enabled"]).lower() == "true" and summary.get("uploaded", 0) > 0:
        status["mirror_state"] = "mirrors current"
    elif str(status["enabled"]).lower() == "true":
        status["mirror_state"] = "enabled; last run uploaded 0"
    else:
        status["mirror_state"] = "staged (OneDrive sync not enabled)"
    return status


def fetch_rows(db_path: Path, table: str):
    """Read approved public-content rows. Used ONLY for the alias and
    caretaker databases, whose content is explicitly approved for sharing."""
    conn = open_ro(db_path)
    try:
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()
        # No ORDER BY: meta-style tables may not have an id column.
        cur.execute('SELECT * FROM "%s"' % table.replace('"', '""'))
        return [dict(row) for row in cur.fetchall()]
    finally:
        conn.close()


INDEX_HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Trunk HTTP — localhost API</title>
<style>body{font-family:system-ui,sans-serif;max-width:42rem;margin:2rem auto;
padding:0 1rem;line-height:1.5}code{background:#f0f0f0;padding:0 .3rem}
li{margin:.4rem 0}.note{color:#555;font-size:.9rem}</style></head>
<body>
<h1>Trunk HTTP API</h1>
<p>Read-only trunk data over HTTP. Localhost only (<code>127.0.0.1:8463</code>).
Contacts, inbox, photos, health, and all other private row contents are
never served here.</p>
<ul>
<li><a href="/status"><code>GET /status</code></a> — last db-sync run: per-DB integrity, mirror state</li>
<li><a href="/api/databases"><code>GET /api/databases</code></a> — trunk databases: name, version, table counts, integrity</li>
<li><a href="/api/alias"><code>GET /api/alias</code></a> — approved alias registry rows</li>
<li><a href="/api/caretaker"><code>GET /api/caretaker</code></a> — approved caretaker content (principles, scripts, routines, identity card)</li>
</ul>
<p class="note">Built for the trunk extension's status card, the Mac, and (later,
with Robert's say-so) iPhone/iPad over a private network.</p>
</body></html>
"""


class TrunkHandler(BaseHTTPRequestHandler):
    server_version = "TrunkHTTP/1.0"

    def log_message(self, fmt, *args):  # quieter logs
        pass

    def _send(self, code, body: bytes, content_type: str):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        # Localhost-only server; allow the trunk extension and local pages
        # to fetch freely.
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj, code=200):
        self._send(code, json.dumps(obj, indent=2).encode("utf-8"),
                   "application/json; charset=utf-8")

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path.rstrip("/") or "/"
        try:
            if path == "/":
                self._send(200, INDEX_HTML.encode("utf-8"),
                           "text/html; charset=utf-8")
            elif path == "/status":
                log = latest_run_log()
                if log is None:
                    self._json({"error": "no run logs found"}, 503)
                else:
                    self._json(parse_run_log(log))
            elif path == "/api/databases":
                dbs = [db_info(p) for p in find_databases() if not is_excluded(p)]
                self._json({"databases": dbs, "excluded": sorted(EXCLUDED_DB_STEMS)})
            elif path == "/api/alias":
                if not ALIAS_DB.is_file():
                    self._json({"error": "alias database not found"}, 503)
                else:
                    self._json({
                        "aliases": fetch_rows(ALIAS_DB, "aliases"),
                        "meta": fetch_rows(ALIAS_DB, "meta"),
                    })
            elif path == "/api/caretaker":
                if not CARETAKER_DB.is_file():
                    self._json({"error": "caretaker database not found"}, 503)
                else:
                    self._json({
                        "care_principles": fetch_rows(CARETAKER_DB, "care_principles"),
                        "interaction_scripts": fetch_rows(CARETAKER_DB, "interaction_scripts"),
                        "routines": fetch_rows(CARETAKER_DB, "routines"),
                        "robot_notes": fetch_rows(CARETAKER_DB, "robot_notes"),
                        "identity_card": fetch_rows(CARETAKER_DB, "identity_card"),
                    })
            else:
                self._json({"error": "not found"}, 404)
        except Exception as exc:
            self._json({"error": "internal error", "detail": str(exc)}, 500)

    # Anything that is not a read is refused.
    def do_POST(self): self._json({"error": "read-only API"}, 405)
    def do_PUT(self): self._json({"error": "read-only API"}, 405)
    def do_DELETE(self): self._json({"error": "read-only API"}, 405)
    def do_PATCH(self): self._json({"error": "read-only API"}, 405)


def main():
    if HOST not in ("127.0.0.1", "localhost"):
        raise SystemExit("refusing to bind to a non-localhost address")
    server = ThreadingHTTPServer((HOST, PORT), TrunkHandler)
    print("trunk-http listening on http://%s:%d (localhost only)" % (HOST, PORT))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
