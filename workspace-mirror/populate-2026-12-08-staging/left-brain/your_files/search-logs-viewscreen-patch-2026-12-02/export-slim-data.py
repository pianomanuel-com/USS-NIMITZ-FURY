#!/usr/bin/env python3
"""Export the slim search index + ship's-log seed entries from V3 staging
into the JSON snapshots the dev-server patch bundles as client data.

READ-ONLY on V3: opens combined-2026-11-26-v3.db in immutable/URI read-only
mode, runs SELECT only, never writes to the database. Re-run to refresh the
snapshots after any V3 re-stage; the artifact never reads V3 at runtime
(the hosted dev-server cannot reach the VM filesystem, and the ship must
work offline — so the index ships inside the build as data).

Outputs (next to this script):
  slim-search-index.json  — 3,101 rows: kind, title, key (normalized),
                              stableKey, location, snippet (<=256), rankWeight
  shiplog-entries.json    — 18 rows: entity, mission, circle, logDate,
                              stardate, title, text, status
"""
import json
import sqlite3
import sys
from pathlib import Path

V3 = Path.home() / "workspace/combined/combined-2026-11-26-v3.db"
OUT = Path(__file__).resolve().parent


def main() -> int:
    if not V3.exists():
        print(f"V3 not found: {V3}", file=sys.stderr)
        return 1
    con = sqlite3.connect(f"file:{V3}?mode=ro", uri=True)
    try:
        rows = con.execute(
            "SELECT entity_kind, display_title, title_normalized, stable_key,"
            " top_location, snippet, rank_weight FROM dbmgmt_search_index"
            " ORDER BY rank_weight DESC, display_title ASC"
        ).fetchall()
        # Compact arrays, not objects: the snapshot is 1.27 MB as objects.
        # Column order (documented in code/slimSearch.ts):
        # [kind, title, key, stableKey, location, snippet, rankWeight]
        index = [
            [r[0], r[1], r[2], r[3], r[4], (r[5] or "")[:256], r[6]] for r in rows
        ]
        entries = con.execute(
            "SELECT Entity, EntityCode, MissionCode, MissionPhase,"
            " CircleNumber, CircleName, LogDate, Stardate, Title, LogText, Status"
            " FROM shiplog_v_entries ORDER BY EntityCode, CircleNumber"
        ).fetchall()
        logs = [
            {
                "entity": r[0],
                "entityCode": r[1],
                "missionCode": r[2],
                "missionPhase": r[3],
                "circleNumber": r[4],
                "circleName": r[5],
                "logDate": r[6],
                "stardate": r[7],
                "title": r[8],
                "text": r[9],
                "status": r[10],
            }
            for r in entries
        ]
    finally:
        con.close()

    assert len(index) == 3101, f"slim index rows: {len(index)} (expected 3101)"
    assert len(logs) == 18, f"log entries: {len(logs)} (expected 18)"
    assert max(len(r[5]) for r in index) <= 256, "snippet over 256 chars"
    (OUT / "slim-search-index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=0) + "\n", encoding="utf-8"
    )
    (OUT / "shiplog-entries.json").write_text(
        json.dumps(logs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    kinds: dict[str, int] = {}
    for r in index:
        kinds[r[0]] = kinds.get(r[0], 0) + 1
    print(f"slim-search-index.json: {len(index)} rows {kinds}")
    print(
        "shiplog-entries.json: %d rows (%d Eve, %d Ani)"
        % (len(logs),
           sum(1 for e in logs if e["entityCode"] == "EVE"),
           sum(1 for e in logs if e["entityCode"] == "ANI"))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
