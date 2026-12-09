#!/usr/bin/env python3
"""Extract cross-tag keys (read-only, immutable) for the trifecta index.
Outputs ~/workspace/your_files/trifecta/cross-extract-2026-12-02.json
"""
import sqlite3, os, json, re

OUT = os.path.expanduser("~/workspace/your_files/trifecta/cross-extract-2026-12-02.json")
V3 = os.path.expanduser("~/workspace/combined/combined-2026-11-26-v3.db")

def norm(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower())

def ro(path):
    return sqlite3.connect(f"file:{path}?mode=ro&immutable=1", uri=True, timeout=30)

data = {"stories": {}, "rooms": {}, "tracks": {}, "people_v3_tables": [], "v3_story_tables": {}}

# --- TTS DB stories ---
con = ro(os.path.expanduser("~/workspace/tts/tts-database-2026-11-22.db"))
for sid, name in con.execute("SELECT id, name FROM stories ORDER BY id"):
    data["stories"].setdefault(norm(name), {"title": name, "locations": []})
    data["stories"][norm(name)]["locations"].append({"db": "tts-database-2026-11-22.db", "table": "stories", "key": sid})
tts_chars = [r[0] for r in con.execute("SELECT name FROM characters ORDER BY id")]
tts_items = con.execute("SELECT COUNT(*) FROM items").fetchone()[0]
con.close()

# --- ship-inventory stories + rooms + tracks ---
con = ro(os.path.expanduser("~/workspace/ship-inventory/ship-inventory-2026-11-27.db"))
for sid, name in con.execute("SELECT story_id, name FROM stories ORDER BY story_id"):
    data["stories"].setdefault(norm(name), {"title": name, "locations": []})
    data["stories"][norm(name)]["locations"].append({"db": "ship-inventory-2026-11-27.db", "table": "stories", "key": sid})
for rid, name in con.execute("SELECT room_id, name FROM rooms ORDER BY room_id"):
    data["rooms"].setdefault(norm(name), {"title": name, "locations": []})
    data["rooms"][norm(name)]["locations"].append({"db": "ship-inventory-2026-11-27.db", "table": "rooms", "key": rid})
for tid, title in con.execute("SELECT track_id, title FROM tracks ORDER BY track_id"):
    data["tracks"].setdefault(norm(title), {"title": title, "locations": []})
    data["tracks"][norm(title)]["locations"].append({"db": "ship-inventory-2026-11-27.db", "table": "tracks", "key": tid})
con.close()

# --- stories JSONs ---
for path, src in [("~/workspace/stories-board/site-stories-2026-12-01.json", "site-stories-2026-12-01"),
                  ("~/workspace/stories-board/site-stories-lpm1200-2026-12-02.json", "site-stories-lpm1200-2026-12-02")]:
    with open(os.path.expanduser(path)) as fh:
        recs = json.load(fh)
    n = 0
    for r in recs:
        title = r.get("title") or r.get("name") or r.get("Title")
        if not title:
            continue
        key = r.get("id") or r.get("ID") or r.get("story_id") or ""
        data["stories"].setdefault(norm(title), {"title": title, "locations": []})
        data["stories"][norm(title)]["locations"].append({"db": src + ".json", "table": "records", "key": str(key)})
        n += 1
    print(f"{src}: {n} titled records", flush=True)

# --- V3: find story/room/people/photo/track tables and sample keys ---
con = ro(V3)
tables = [r[0] for r in con.execute(
    "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
print(f"V3 tables: {len(tables)}", flush=True)
pats = {"story": ["stor", "catalog", "narrat", "surrender", "tts"],
        "room": ["room", "deck", "floor"],
        "people": ["people", "person", "contact", "crew", "roster"],
        "photo": ["photo", "image", "picture"],
        "track": ["track", "audio", "recording"],
        "drive": ["drive", "file_index", "link"]}
for group, subs in pats.items():
    hits = [t for t in tables if any(s in t.lower() for s in subs)]
    print(f"V3 {group} tables: {hits}", flush=True)
    data.setdefault("v3_tables_by_group", {})[group] = hits

# pull titles from V3 story-ish tables (cap 3000 rows each) and match against known stories
for t in data["v3_tables_by_group"].get("story", []):
    try:
        cols = [r[1] for r in con.execute(f'PRAGMA table_info("{t}")')]
        # pick a title-ish column
        tcol = next((c for c in cols if c.lower() in ("title", "name", "story_title", "story_name")), None)
        if not tcol:
            data["v3_story_tables"][t] = {"columns": cols, "rows": None, "note": "no title column"}
            continue
        n = con.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
        rows = con.execute(f'SELECT "{tcol}" FROM "{t}" LIMIT 3000').fetchall()
        matched = 0
        for (v,) in rows:
            if v and norm(v) in data["stories"]:
                matched += 1
                data["stories"][norm(v)]["locations"].append({"db": "combined-2026-11-26-v3.db", "table": t, "key": v})
        data["v3_story_tables"][t] = {"columns": cols, "rows": n, "title_column": tcol,
                                       "sampled": len(rows), "matched_known_stories": matched}
        print(f"V3 {t}: {n} rows, {matched} matched known stories", flush=True)
    except Exception as e:
        data["v3_story_tables"][t] = {"error": str(e)[:200]}

# V3 rooms tables: pull names
for t in data["v3_tables_by_group"].get("room", []):
    try:
        cols = [r[1] for r in con.execute(f'PRAGMA table_info("{t}")')]
        ncol = next((c for c in cols if c.lower() in ("name", "room_name", "title")), None)
        if ncol:
            for (v,) in con.execute(f'SELECT "{ncol}" FROM "{t}" LIMIT 200'):
                if v and norm(v) in data["rooms"]:
                    data["rooms"][norm(v)]["locations"].append({"db": "combined-2026-11-26-v3.db", "table": t, "key": v})
        data.setdefault("v3_room_tables", {})[t] = {"columns": cols}
    except Exception as e:
        data.setdefault("v3_room_tables", {})[t] = {"error": str(e)[:200]}

# V3 people tables: just record schema + row counts (no person-name dump)
for t in data["v3_tables_by_group"].get("people", []):
    try:
        cols = [r[1] for r in con.execute(f'PRAGMA table_info("{t}")')]
        n = con.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
        data["people_v3_tables"].append({"table": t, "rows": n, "columns": cols})
    except Exception as e:
        data["people_v3_tables"].append({"table": t, "error": str(e)[:200]})
con.close()

# summary counts
multi = {k: v for k, v in data["stories"].items() if len(v["locations"]) > 1}
data["summary"] = {
    "distinct_story_titles": len(data["stories"]),
    "stories_in_more_than_one_location": len(multi),
    "distinct_rooms": len(data["rooms"]),
    "rooms_in_more_than_one_location": sum(1 for v in data["rooms"].values() if len(v["locations"]) > 1),
    "distinct_tracks": len(data["tracks"]),
    "tts_characters": tts_chars,
    "tts_items_rows": tts_items,
}
with open(OUT, "w") as fh:
    json.dump(data, fh, indent=1)
print("SUMMARY", json.dumps(data["summary"]), flush=True)
print(f"wrote {OUT}", flush=True)
