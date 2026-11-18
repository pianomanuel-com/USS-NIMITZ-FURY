#!/usr/bin/env python3
"""Import all 19 pianomanuel GitHub repos into repos.db (reads only)."""
import json
import sqlite3
import subprocess
import sys
import time
from datetime import datetime, timezone

OWNER = "pianomanuel"
DB = "/home/hatch/workspace/game-data/repos/repos.db"
MAX_CONTENT_BYTES = 1_000_000  # skip content for files larger than 1MB

REPOS = [
    # Resume: starship-agent was partial (transport died), rest never imported
    "starship-agent",
    "Starship-Poenix-Ascent", "uss-nimitz-fury-fleet",
    "ani", "pianomanuel.github.io", "phoenix-flare-private",
    "revelation-study", "css-surrender-mirror", "css-surrender-backup",
    "TTS", "pianomanuel", "SQL",
]


def gh_read(name, args):
    """Call the GitHub connector read tool; return parsed result dict."""
    cmd = ["/opt/hatch/bin/github", "call-read-tool", "--name", name,
           "--arguments-json", json.dumps(args)]
    for attempt in range(3):
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if p.returncode != 0:
            print(f"  !! CLI error for {name} {args.get('repo')}/{args.get('path')}: "
                  f"{p.stderr[:200]}", flush=True)
            time.sleep(2)
            continue
        try:
            out = json.loads(p.stdout)
        except json.JSONDecodeError:
            print("  !! bad JSON", flush=True)
            time.sleep(2)
            continue
        if not out.get("ok"):
            print(f"  !! not ok: {str(out)[:200]}", flush=True)
            time.sleep(2)
            continue
        return out["result"]
    return None


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def init_db():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS repositories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        visibility TEXT,
        description TEXT,
        updated_at TEXT,
        imported_at TEXT
    )""")
    cur.execute("""CREATE TABLE IF NOT EXISTS files (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        repo_id INTEGER NOT NULL REFERENCES repositories(id),
        path TEXT NOT NULL,
        size INTEGER,
        sha TEXT,
        content TEXT,
        imported_at TEXT,
        UNIQUE(repo_id, path)
    )""")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_files_repo ON files(repo_id)")
    con.commit()
    return con


def repo_metadata():
    """Fetch metadata for all repos in one search call."""
    res = gh_read("search_repositories", {"query": f"user:{OWNER}", "perPage": 100})
    meta = {}
    if res:
        for item in res.get("content", []):
            if item.get("type") != "text":
                continue
            try:
                data = json.loads(item["text"])
            except json.JSONDecodeError:
                continue
            for r in data.get("items", []):
                meta[r["name"]] = {
                    "visibility": "private" if r.get("private") else "public",
                    "description": r.get("description"),
                    "updated_at": r.get("updated_at"),
                }
    return meta


def list_dir(repo, path):
    res = gh_read("get_file_contents", {
        "owner": OWNER, "repo": repo, "path": path,
        "fields": ["type", "name", "path", "size", "sha"],
    })
    if not res:
        return []
    entries = []
    for item in res.get("content", []):
        if item.get("type") != "text":
            continue
        try:
            data = json.loads(item["text"])
        except json.JSONDecodeError:
            continue
        if isinstance(data, list):
            entries.extend(data)
    return entries


def fetch_file_text(repo, path):
    """Return (text_or_None, is_binary)."""
    res = gh_read("get_file_contents", {"owner": OWNER, "repo": repo, "path": path})
    if not res:
        return None, True
    for item in res.get("content", []):
        if item.get("type") != "resource":
            continue
        r = item["resource"]
        if "text" in r:
            return r["text"], False
        if "blob" in r:
            return None, True
    return None, True


def import_repo(con, repo, meta):
    cur = con.cursor()
    ts = now_iso()
    m = meta.get(repo, {})
    cur.execute(
        "INSERT OR REPLACE INTO repositories (name, visibility, description, updated_at, imported_at)"
        " VALUES (?,?,?,?,?)",
        (repo, m.get("visibility"), m.get("description"), m.get("updated_at"), ts),
    )
    repo_id = cur.execute("SELECT id FROM repositories WHERE name=?", (repo,)).fetchone()[0]
    # Clear prior file rows for a clean re-import
    cur.execute("DELETE FROM files WHERE repo_id=?", (repo_id,))
    con.commit()

    file_count = 0
    skipped_dirs = 0
    stack = ["/"]
    while stack:
        path = stack.pop()
        entries = list_dir(repo, path)
        for e in entries:
            etype = e.get("type")
            if etype == "dir":
                stack.append(e["path"])
            elif etype == "file":
                size = e.get("size") or 0
                sha = e.get("sha")
                fpath = e["path"]
                content = None
                if size <= MAX_CONTENT_BYTES:
                    text, is_binary = fetch_file_text(repo, fpath)
                    if not is_binary:
                        content = text
                cur.execute(
                    "INSERT INTO files (repo_id, path, size, sha, content, imported_at)"
                    " VALUES (?,?,?,?,?,?)",
                    (repo_id, fpath, size, sha, content, ts),
                )
                file_count += 1
            else:
                skipped_dirs += 1  # submodule, symlink, etc.
        con.commit()
    return file_count, skipped_dirs


def main():
    con = init_db()
    meta = repo_metadata()
    print(f"Got metadata for {len(meta)} repos", flush=True)
    total_files = 0
    total_repos = 0
    for repo in REPOS:
        if repo not in meta:
            print(f"SKIP {repo}: not found in search results", flush=True)
            continue
        print(f"Importing {repo} ({meta[repo]['visibility']}) ...", flush=True)
        try:
            nfiles, nskip = import_repo(con, repo, meta)
        except Exception as ex:
            print(f"  !! FAILED {repo}: {ex}", flush=True)
            continue
        total_files += nfiles
        total_repos += 1
        print(f"  -> {nfiles} files ({nskip} non-file entries skipped)", flush=True)
    con.commit()
    con.close()
    print(f"DONE: {total_repos}/{len(REPOS)} repos, {total_files} files", flush=True)


if __name__ == "__main__":
    main()
