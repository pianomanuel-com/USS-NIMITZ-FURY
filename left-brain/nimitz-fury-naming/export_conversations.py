#!/usr/bin/env python3
"""
export_conversations.py — get all past conversations out of MEMORY-USS-NIMITZ-FURY.db
and into readable files. Copy-paste ready. Needs only Python 3 (sqlite3 is built in).

Usage:
    python3 export_conversations.py                       # export everything to ./conversations-export/
    python3 export_conversations.py --db /path/to.db       # use a different database file
    python3 export_conversations.py --format json          # one big JSON dump instead of Markdown
    python3 export_conversations.py --search "keyword"     # print every message containing keyword
    python3 export_conversations.py --stats                 # conversation/message counts only

The database itself was built from the agent's own conversation records
(main chat + side chats, Sep 2026 onward). This script only READS it.
"""
import argparse, json, os, re, sqlite3, sys
from datetime import datetime

DEFAULT_DB = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "MEMORY-USS-NIMITZ-FURY.db")

def connect(db_path):
    if not os.path.exists(db_path):
        sys.exit(f"Database not found: {db_path}")
    con = sqlite3.connect(db_path)
    con.row_factory = sqlite3.Row
    return con

def safe_name(s, maxlen=60):
    s = re.sub(r"[^\w\- ]", "", (s or "untitled")).strip().replace(" ", "-")
    return (s[:maxlen] or "untitled")

def cmd_stats(con):
    convs = con.execute(
        "SELECT id, title, started_at, source,"
        " (SELECT COUNT(*) FROM messages m WHERE m.conversation_id = c.id) AS n"
        " FROM conversations c ORDER BY started_at").fetchall()
    total = sum(r["n"] for r in convs)
    print(f"Conversations: {len(convs)}   Messages: {total}")
    for r in convs:
        print(f"  [{r['id'][:8]}] {r['title']} — {r['n']} msgs — {r['started_at']} ({r['source']})")

def cmd_export_md(con, outdir):
    os.makedirs(outdir, exist_ok=True)
    convs = con.execute("SELECT id, title, started_at FROM conversations ORDER BY started_at").fetchall()
    for i, c in enumerate(convs, 1):
        msgs = con.execute(
            "SELECT sent_at, role, text FROM messages"
            " WHERE conversation_id = ? ORDER BY sent_at", (c["id"],)).fetchall()
        fname = f"{i:02d}-{safe_name(c['title'])}.md"
        with open(os.path.join(outdir, fname), "w", encoding="utf-8") as f:
            f.write(f"# {c['title']}\n\nStarted: {c['started_at']}  |  Messages: {len(msgs)}\n\n---\n\n")
            for m in msgs:
                who = "Robert" if m["role"] == "user" else "Eve"
                f.write(f"## {who} — {m['sent_at']}\n\n{m['text'] or ''}\n\n---\n\n")
        print(f"wrote {fname} ({len(msgs)} msgs)")
    print(f"\nDone: {len(convs)} files in {outdir}/")

def cmd_export_json(con, outpath):
    convs = con.execute("SELECT id, title, started_at, source FROM conversations ORDER BY started_at").fetchall()
    data = []
    for c in convs:
        msgs = con.execute(
            "SELECT sent_at, role, text FROM messages"
            " WHERE conversation_id = ? ORDER BY sent_at", (c["id"],)).fetchall()
        data.append({"id": c["id"], "title": c["title"], "started_at": c["started_at"],
                     "source": c["source"],
                     "messages": [dict(m) for m in msgs]})
    with open(outpath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    n = sum(len(c["messages"]) for c in data)
    print(f"wrote {outpath} ({len(data)} conversations, {n} messages)")

def cmd_search(con, keyword):
    kw = keyword.lower()
    rows = con.execute(
        "SELECT m.sent_at, m.role, substr(m.text,1,300) AS snippet, c.title"
        " FROM messages m JOIN conversations c ON c.id = m.conversation_id"
        " WHERE lower(m.text) LIKE ? ORDER BY m.sent_at", (f"%{kw}%",)).fetchall()
    print(f"{len(rows)} matches for {keyword!r}\n")
    for r in rows:
        who = "Robert" if r["role"] == "user" else "Eve"
        print(f"[{r['sent_at']}] {who} ({r['title']}):\n  {r['snippet']}\n")

def main():
    ap = argparse.ArgumentParser(description="Export all past conversations from MEMORY-USS-NIMITZ-FURY.db")
    ap.add_argument("--db", default=DEFAULT_DB)
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--out", default="conversations-export")
    ap.add_argument("--search", default=None, metavar="KEYWORD")
    ap.add_argument("--stats", action="store_true")
    a = ap.parse_args()
    con = connect(a.db)
    if a.stats:
        cmd_stats(con)
    elif a.search:
        cmd_search(con, a.search)
    elif a.format == "json":
        cmd_export_json(con, a.out if a.out.endswith(".json") else a.out + ".json")
    else:
        cmd_export_md(con, a.out)

if __name__ == "__main__":
    main()
