"""Prove actual data exists beyond titles across all trunk databases."""
import sqlite3, os, glob
base = os.path.expanduser("~/workspace/game-data")
TITLE_COLS = {"title", "name", "key"}
for db in sorted(glob.glob(os.path.join(base, "*", "*.sqlite3"))):
    label = os.path.relpath(db, base)
    try:
        con = sqlite3.connect(db); cur = con.cursor()
    except Exception as e:
        print(f"{label}: UNREADABLE ({e})"); continue
    tables = [r[0] for r in cur.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
    if not tables:
        print(f"{label}: no tables"); con.close(); continue
    for t in tables:
        tq = '"' + t.replace('"', '""') + '"'
        cols = [c[1] for c in cur.execute(f"PRAGMA table_info({tq})")]
        sub_cols = [c for c in cols
                    if c.lower() != "id" and not c.lower().endswith("_id")
                    and c.lower() not in TITLE_COLS]
        try:
            rows = cur.execute(f"SELECT * FROM {tq}").fetchall()
        except Exception as e:
            print(f"  {label} :: {t}: READ ERROR ({e})"); continue
        n = len(rows)
        if n == 0 or not sub_cols:
            verdict = "EMPTY" if n == 0 else "TITLE-ONLY (no substantive columns)"
            print(f"  {label} :: {t}: rows={n} substantive=0 -> {verdict}")
            continue
        idx = [cols.index(c) for c in sub_cols]
        substantive = sum(1 for r in rows
                          if any(r[i] is not None and str(r[i]).strip() != "" for i in idx))
        verdict = "OK" if substantive > 0 else "TITLE-ONLY"
        print(f"  {label} :: {t}: rows={n} substantive={substantive} -> {verdict}")
    con.close()
