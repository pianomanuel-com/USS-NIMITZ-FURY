#!/usr/bin/env python3
"""Mac file server: kills anything already on port 8444, then serves
your home directory over HTTP so the mirror/archive can pull files.

Run it with:  python3 mac_fileserver.py
Stop it with: Ctrl+C in the Terminal window.
Log file: ~/mac-fileserver.log
"""
import os
import signal
import socket
import subprocess
import sys
import time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

PORT = 8444
HOME = os.path.expanduser("~")
LOG = os.path.join(HOME, "mac-fileserver.log")


def log(msg):
    line = "%s %s" % (time.strftime("%Y-%m-%dT%H:%M:%S"), msg)
    print(line, flush=True)
    try:
        with open(LOG, "a") as f:
            f.write(line + "\n")
    except OSError:
        pass


def kill_listeners(port):
    """Terminate any process currently listening on the port."""
    try:
        out = subprocess.run(
            ["lsof", "-ti", ":%d" % port],
            capture_output=True, text=True, timeout=10,
        )
    except Exception as e:
        log("lsof failed (%s); continuing without kill step" % e)
        return
    me = os.getpid()
    pids = [int(p) for p in out.stdout.split()
            if p.strip().isdigit() and int(p) != me]
    if not pids:
        log("port %d is free, nothing to stop" % port)
        return
    for pid in pids:
        try:
            os.kill(pid, signal.SIGTERM)
            log("stopping old server (PID %d)" % pid)
        except ProcessLookupError:
            pass
    deadline = time.time() + 5
    while time.time() < deadline and pids:
        time.sleep(0.5)
        still = []
        for pid in pids:
            try:
                os.kill(pid, 0)
                still.append(pid)
            except ProcessLookupError:
                pass
        pids = still
    for pid in pids:
        try:
            os.kill(pid, signal.SIGKILL)
            log("force-stopped PID %d" % pid)
        except ProcessLookupError:
            pass


def main():
    kill_listeners(PORT)
    probe = socket.socket()
    try:
        probe.bind(("0.0.0.0", PORT))
    except OSError as e:
        log("port %d still busy after stop attempts: %s" % (PORT, e))
        sys.exit(1)
    probe.close()
    handler = partial(SimpleHTTPRequestHandler, directory=HOME)
    server = ThreadingHTTPServer(("0.0.0.0", PORT), handler)
    log("serving %s on port %d (PID %d) - press Ctrl+C to stop"
        % (HOME, PORT, os.getpid()))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    log("server stopped")


if __name__ == "__main__":
    main()
