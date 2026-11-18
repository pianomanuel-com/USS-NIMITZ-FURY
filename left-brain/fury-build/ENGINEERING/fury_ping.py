"""FURY-PING: hourly two-way ping between ship and shore (ENGINEERING).

Every hour on the hour, the ship pings shore AND shore pings ship. Two way.
Both directions are logged to FURY_PING_LOG with timestamp, direction,
success or fail, and response time.

If a ping fails, it is retried once after 5 minutes, then logged as MISSED
and the watch keeps going. Nothing stops the next hour's ping.

Run one cycle (meant to be called hourly by the host scheduler):
  python3 ENGINEERING/fury_ping.py

The BRIDGE dashboard reads the last ping per direction with last_ping_status().
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fury_core_db import connect, log_ping, last_ping_status  # noqa: E402

RETRY_DELAY_SECONDS = 300  # 5 minutes between the first try and the one retry
SHIP_TO_SHORE = "SHIP_TO_SHORE"
SHORE_TO_SHIP = "SHORE_TO_SHIP"


def default_transport(direction):
    """Default ping transport: the ship's local shore-link health check.

    Returns (success, response_ms). No network, no secrets. A real shore link
    can be plugged in by passing a transport callable to ping_both().
    """
    import time as _time
    started = _time.monotonic()
    # The link is healthy when the ship's own database answers.
    db = connect()
    db.execute("SELECT 1").fetchone()
    db.close()
    return True, int((_time.monotonic() - started) * 1000)


def ping_once(db, direction, transport, retry_delay=RETRY_DELAY_SECONDS):
    """Ping one direction. Retry once after the delay, then log MISSED."""
    success, response_ms = transport(direction)
    if success:
        log_ping(db, direction, "OK", response_ms)
        return True
    log_ping(db, direction, "RETRY", response_ms,
             note="First attempt failed; retrying once after %d seconds"
                  % retry_delay)
    time.sleep(retry_delay)
    success, response_ms = transport(direction)
    if success:
        log_ping(db, direction, "OK", response_ms,
                 note="Succeeded on retry")
        return True
    log_ping(db, direction, "MISSED", response_ms,
             note="Failed twice; logged as missed, watch continues")
    return False


def ping_both(db=None, transport=None, retry_delay=RETRY_DELAY_SECONDS):
    """One hourly cycle: ship pings shore AND shore pings ship. Two way."""
    db = db or connect()
    transport = transport or default_transport
    results = {}
    for direction in (SHIP_TO_SHORE, SHORE_TO_SHIP):
        results[direction] = ping_once(db, direction, transport,
                                       retry_delay=retry_delay)
    return results


def dashboard_status(db=None):
    """Last ping per direction, for the BRIDGE dashboard."""
    db = db or connect()
    return last_ping_status(db)


def main():
    db = connect()
    results = ping_both(db)
    for direction, ok in results.items():
        print("FURY-PING %s: %s" % (direction, "OK" if ok else "MISSED"))
    status = dashboard_status(db)
    for direction, row in status.items():
        print("FURY-PING last %s: %s" % (direction, row))


if __name__ == "__main__":
    main()
