#!/usr/bin/env python3
"""
Normalize share-safe databases into one standard JSON schema + per-table CSVs,
then package into a zip with a README.

Schema per datapoint:
  {entity, id, type, label, detail, source_db, exported_at}

SHARE-SAFE sources (synthetic/demo-safe only):
  crew, requirements, templates, mission-ops, patient-guidance, build-instructions

EXPLICITLY EXCLUDED (never read, never packaged):
  private-books, contacts*, health*, security/recovery, tts collection,
  iCloud/Apple device data, Gmail content, anything under backups/ of those.
"""
import csv
import json
import os
import sqlite3
import zipfile
from datetime import datetime, timezone

WS = os.path.expanduser("~/workspace")
OUT = os.path.join(WS, "ship-build", "shareable-data")
os.makedirs(OUT, exist_ok=True)
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

SOURCES = {
    "crew": "game-data/crew/crew.sqlite3",
    "requirements": "game-data/requirements/requirements.sqlite3",
    "templates": "templates/templates.sqlite3",
    "mission-ops": "game-data/mission-ops/mission_ops.sqlite3",
    "patient-guidance": "game-data/patient-guidance/patient_guidance.sqlite3",
    "build-instructions": "game-data/build-instructions/build_instructions.sqlite3",
}

# Preferred label column per table; fallback = first non-id text column.
LABEL_HINTS = {
    "crew_members": "name",
    "requirements": "title",
    "scenarios": "scenario",
    "follow_ups": "note",
    "assignments": "crew_member",
    "demo_requests": "requester_name",
    "daily_steps": "title",
    "routines": "name",
    "wins_log": "win",
    "guidance_notes": "note",
    "instructions": "instruction",
}


def table_cols(cur, table):
    return [r[1] for r in cur.execute(f"PRAGMA table_info({table})")]


def pick_label(cols, table):
    hint = LABEL_HINTS.get(table)
    if hint and hint in cols:
        return hint
    for c in cols:
        if c.lower() not in ("id", "rowid") and not c.lower().endswith("_at"):
            return c
    return cols[0]


records = []
csv_files = []
for source_db, rel in SOURCES.items():
    path = os.path.join(WS, rel)
    if not os.path.exists(path):
        print(f"SKIP (missing): {rel}")
        continue
    con = sqlite3.connect(f"file:{path}?immutable=1", uri=True)
    cur = con.cursor()
    tables = [r[0] for r in cur.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
    for table in tables:
        cols = table_cols(cur, table)
        label_col = pick_label(cols, table)
        rows = cur.execute(f"SELECT * FROM {table}").fetchall()
        csv_path = os.path.join(OUT, f"{source_db}__{table}.csv")
        with open(csv_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(cols)
            for row in rows:
                w.writerow(["" if v is None else v for v in row])
        csv_files.append(csv_path)
        for row in rows:
            d = dict(zip(cols, row))
            records.append({
                "entity": table,
                "id": str(d.get("id", d.get(cols[0]))),
                "type": table,
                "label": str(d.get(label_col, ""))[:200],
                "detail": {k: v for k, v in d.items()},
                "source_db": source_db,
                "exported_at": NOW,
            })
    con.close()
    print(f"{source_db}: {len(tables)} tables normalized")

json_path = os.path.join(OUT, "normalized-data.json")
with open(json_path, "w") as f:
    json.dump({"exported_at": NOW, "count": len(records), "datapoints": records}, f, indent=1)
print(f"datapoints: {len(records)} -> {json_path}")

README = f"""# Normalized Datapoints — shareable package

Exported: {NOW} (UTC)
Datapoints: {len(records)}

## Schema (normalized-data.json)
Each datapoint: entity, id, type, label, detail, source_db, exported_at.

## Contents
- normalized-data.json — all datapoints in one standard schema
- <source_db>__<table>.csv — per-table CSVs with original columns

## Sources (share-safe only)
crew, requirements, templates, mission-ops, patient-guidance, build-instructions.

## Explicitly excluded (never packaged)
private-books, contacts, health data, security recovery material,
TTS collections, device data, email content.

## Status
STAGED — NOT PUBLISHED. Sharing requires the Captain's explicit tap,
and demo approvals are one-by-one (see DEMO-APPROVAL-WORKFLOW.md).
"""
readme_path = os.path.join(OUT, "README.md")
open(readme_path, "w").write(README)

zip_path = os.path.join(OUT, "normalized-datapoints.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(json_path, "normalized-data.json")
    z.write(readme_path, "README.md")
    for cp in csv_files:
        z.write(cp, os.path.basename(cp))
print("zip:", zip_path, os.path.getsize(zip_path), "bytes")
with zipfile.ZipFile(zip_path) as z:
    for n in z.namelist():
        print("  -", n)
