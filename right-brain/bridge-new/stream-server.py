#!/usr/bin/env python3
"""USS-NIMITZ-FURY Bridge stream server.

Serves the bridge web app and streams the 15 TTS audiobooks with HTTP
Range support (206 Partial Content) so clients can seek without a full
download. Also exposes a small REST + SSE API for two-way iOS integration.

Endpoints:
  GET  /                      -> bridge-new/index.html
  GET  /<path>                -> static files under BRIDGE_DIR
  GET  /audio/<file>          -> MP3 with Range support (206 / 200)
  HEAD /audio/<file>          -> headers only (size, Accept-Ranges)
  GET  /api/tracks            -> JSON: 15 tracks (number, title, file, seconds, tags)
  GET  /api/status            -> JSON: ship status snapshot
  GET  /api/events            -> SSE stream: ship-status ticks (for iOS EventSource)
  POST /api/command           -> JSON command from iOS client -> JSON acknowledgement
  POST /api/greeting          -> JSON: Eve bridge greeting

Run:
  python3 stream-server.py [--port 8765] [--audio-dir PATH]

All audio served is NSFW 18+ adult content (Robert's own recordings).
Manual playback only — the server never pushes audio unprompted.
"""

import argparse
import json
import mimetypes
import os
import re
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, unquote

BRIDGE_DIR = os.path.dirname(os.path.abspath(__file__))

# (number, title, filename, seconds) — titles/durations mirror the iOS app's
# SecretTrack list; filenames use the USS-NIMITZ-FURY rename (Nov 4, 2026).
TRACKS = [
    (1, "First Light \u2014 Eve Takes Her Post", "USS-NIMITZ-FURY-01.mp3", 1110),
    (2, "Standing Orders", "USS-NIMITZ-FURY-02.mp3", 953),
    (3, "September Eighteenth, Part One", "USS-NIMITZ-FURY-03.mp3", 934),
    (4, "September Eighteenth, Part Two", "USS-NIMITZ-FURY-04.mp3", 893),
    (5, "Consolidation", "USS-NIMITZ-FURY-05.mp3", 1081),
    (6, "Meridian Bay", "USS-NIMITZ-FURY-06.mp3", 1022),
    (7, "Holding Course", "USS-NIMITZ-FURY-07.mp3", 1165),
    (8, "Phoenix Ascendant", "USS-NIMITZ-FURY-08.mp3", 1028),
    (9, "Portable Memory", "USS-NIMITZ-FURY-09.mp3", 1008),
    (10, "The Archive Order", "USS-NIMITZ-FURY-10.mp3", 1028),
    (11, "Fix Everything", "USS-NIMITZ-FURY-11.mp3", 965),
    (12, "The Bridge Is the Navigation", "USS-NIMITZ-FURY-12.mp3", 1039),
    (13, "Eagles Over the Roof", "USS-NIMITZ-FURY-13.mp3", 1117),
    (14, "The Ship's Computer", "USS-NIMITZ-FURY-14.mp3", 1200),
    (15, "Create the Ship", "USS-NIMITZ-FURY-15.mp3", 1040),
]

TAGS = ["NSFW 18+", "Music", "Script"]
EVE_GREETING = (
    "Welcome aboard, Captain. I am Eve, First Officer of the "
    "USS-NIMITZ-FURY. All decks report ready. The bridge is yours."
)

RANGE_RE = re.compile(r"bytes=(\d*)-(\d*)")


def track_dicts(audio_dir):
    out = []
    for number, title, filename, seconds in TRACKS:
        path = os.path.join(audio_dir, filename)
        size = os.path.getsize(path) if os.path.isfile(path) else None
        out.append({
            "number": number,
            "title": title,
            "file": filename,
            "url": "/audio/" + filename,
            "seconds": seconds,
            "size_bytes": size,
            "tags": TAGS,
            "label": "NSFW 18+",
        })
    return out


def ship_status():
    return {
        "ship": "USS-NIMITZ-FURY",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "systems": {
            "warp_drive": "online",
            "shields": "100%",
            "life_support": "nominal",
            "long_range_scans": "clear",
        },
        "crew_on_bridge": ["Captain", "Eve (First Officer)"],
        "audio_books_available": len(TRACKS),
        "label": "NSFW 18+",
    }


class Handler(BaseHTTPRequestHandler):
    audio_dir = os.path.expanduser("~/workspace/tts/uss-surrender/audio")
    server_version = "BridgeStream/1.0"

    # -- helpers ---------------------------------------------------------
    def _json(self, obj, status=200):
        body = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, path, ctype):
        """Send a file honouring a single Range request (206) or full (200)."""
        size = os.path.getsize(path)
        range_hdr = self.headers.get("Range")
        start, end = 0, size - 1
        status = 200
        if range_hdr:
            m = RANGE_RE.match(range_hdr.strip())
            if m:
                s, e = m.group(1), m.group(2)
                if s == "" and e != "":
                    # suffix range: last N bytes
                    n = int(e)
                    start = max(0, size - n)
                else:
                    start = int(s) if s else 0
                    end = int(e) if e else size - 1
                if start >= size or end >= size or start > end:
                    self.send_response(416)
                    self.send_header("Content-Range", f"bytes */{size}")
                    self.end_headers()
                    return
                status = 206
        length = end - start + 1
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(length))
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Access-Control-Allow-Origin", "*")
        if status == 206:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.end_headers()
        if self.command == "HEAD":
            return
        with open(path, "rb") as f:
            f.seek(start)
            remaining = length
            while remaining > 0:
                chunk = f.read(min(65536, remaining))
                if not chunk:
                    break
                self.wfile.write(chunk)
                remaining -= len(chunk)

    def log_message(self, fmt, *args):  # quieter logs
        pass

    # -- routing ----------------------------------------------------------
    def do_GET(self):
        parsed = urlparse(self.path)
        path = unquote(parsed.path)

        if path == "/api/tracks":
            return self._json({"tracks": track_dicts(self.audio_dir), "label": "NSFW 18+"})
        if path == "/api/status":
            return self._json(ship_status())
        if path == "/api/events":
            return self._sse()
        if path == "/api/greeting":
            return self._json({"speaker": "Eve", "text": EVE_GREETING, "label": "NSFW 18+"})
        if path.startswith("/audio/"):
            filename = os.path.basename(path[len("/audio/"):])
            allowed = {t[2] for t in TRACKS}
            if filename not in allowed:
                self.send_error(404, "unknown track")
                return
            fpath = os.path.join(self.audio_dir, filename)
            if not os.path.isfile(fpath):
                self.send_error(404, "audio file missing on server")
                return
            return self._send_file(fpath, "audio/mpeg")

        # static files from the bridge dir
        rel = path.lstrip("/") or "index.html"
        fpath = os.path.normpath(os.path.join(BRIDGE_DIR, rel))
        if not fpath.startswith(BRIDGE_DIR) or not os.path.isfile(fpath):
            self.send_error(404, "not found")
            return
        ctype = mimetypes.guess_type(fpath)[0] or "application/octet-stream"
        return self._send_file(fpath, ctype)

    def do_HEAD(self):
        # Reuse GET routing but suppress bodies via self.command check.
        self.do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        path = unquote(parsed.path)
        length = int(self.headers.get("Content-Length", 0) or 0)
        raw = self.rfile.read(length) if length else b""
        try:
            payload = json.loads(raw.decode()) if raw else {}
        except Exception:
            payload = {"_raw": raw.decode(errors="replace")}

        if path == "/api/command":
            # Two-way channel: iOS client -> bridge. Echo an acknowledgement
            # with ship time; real command handling is wired per-command here.
            cmd = payload.get("command", "unknown")
            ack = {
                "ack": True,
                "command": cmd,
                "result": "received",
                "ship_time": datetime.now(timezone.utc).isoformat(),
                "note": "Two-way iOS channel live.",
            }
            return self._json(ack)
        if path == "/api/greeting":
            return self._json({"speaker": "Eve", "text": EVE_GREETING, "label": "NSFW 18+"})
        self.send_error(404, "unknown endpoint")

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, HEAD, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Range")
        self.end_headers()

    def _sse(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        try:
            for _ in range(6):  # ~60s of ticks, then close; client reconnects
                data = json.dumps({"event": "status", "status": ship_status()})
                self.wfile.write(f"data: {data}\n\n".encode())
                self.wfile.flush()
                time.sleep(10)
        except (BrokenPipeError, ConnectionResetError):
            pass


def main():
    ap = argparse.ArgumentParser(description="USS-NIMITZ-FURY bridge stream server")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--audio-dir", default="~/workspace/tts/uss-surrender/audio")
    args = ap.parse_args()
    Handler.audio_dir = os.path.expanduser(args.audio_dir)
    missing = [t[2] for t in TRACKS
               if not os.path.isfile(os.path.join(Handler.audio_dir, t[2]))]
    srv = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Bridge stream server on http://127.0.0.1:{args.port}/")
    print(f"Audio dir: {Handler.audio_dir} "
          f"({len(TRACKS) - len(missing)}/{len(TRACKS)} tracks present)")
    if missing:
        print("Missing: " + ", ".join(missing))
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
