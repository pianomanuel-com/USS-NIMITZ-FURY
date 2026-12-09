#!/usr/bin/env python3
"""Build one sqlite database per social platform from the master social DB.

Reads ONLY from the master database (~/workspace/social-two-way/social_master.sqlite3).
Never writes to the master. Each per-platform DB gets that platform's rows
from all master tables, with the same schema.

Output: ~/workspace/social-two-way/db-per-platform/<platform>.sqlite3
Platforms: instagram, facebook, threads, soundcloud, tiktok.

Repeatable: safe to re-run; each per-platform DB is rebuilt from scratch.

Slicing rules:
  platforms, accounts, profiles, social_graph, posts, follow_targets:
      exact platform match
  capabilities: platform match, plus 'iphone' rows (device control surface,
      relevant to every platform's automation story)
  sync_runs: platform match, plus platform='all' rows (global runs)
"""
import argparse
import os
import sqlite3

MASTER = "/home/hatch/workspace/social-two-way/social_master.sqlite3"
OUTDIR = "/home/hatch/workspace/social-two-way/db-per-platform"
PLATFORMS = ["instagram", "facebook", "threads", "soundcloud", "tiktok"]

SCHEMA = """
CREATE TABLE platforms(
  name TEXT PRIMARY KEY, username TEXT, display_name TEXT, status TEXT, checked_at TEXT);
CREATE TABLE accounts(
  platform TEXT, account_id TEXT, username TEXT, is_professional INTEGER,
  raw_json TEXT, fetched_at TEXT,
  UNIQUE(platform, account_id));
CREATE TABLE profiles(
  platform TEXT, account_id TEXT, display_name TEXT, bio TEXT,
  follower_count INTEGER, following_count INTEGER, fetched_at TEXT,
  UNIQUE(platform, account_id));
CREATE TABLE social_graph(
  platform TEXT, account_id TEXT, relation TEXT, handle TEXT,
  display_name TEXT, user_id TEXT, fetched_at TEXT,
  dedup_key TEXT GENERATED ALWAYS AS
    (platform || '|' || relation || '|' || COALESCE(user_id, handle, '')) STORED,
  UNIQUE(dedup_key));
CREATE TABLE posts(
  platform TEXT, account_id TEXT, post_id TEXT UNIQUE, posted_at TEXT,
  like_count INTEGER, comment_count INTEGER, media_type TEXT);
CREATE TABLE capabilities(
  platform TEXT, direction TEXT, capability TEXT, status TEXT,
  evidence TEXT, checked_at TEXT,
  UNIQUE(platform, direction, capability));
CREATE TABLE sync_runs(
  id INTEGER PRIMARY KEY, started_at TEXT, direction TEXT, platform TEXT,
  command TEXT, status TEXT, rows_written INTEGER, detail TEXT);
CREATE TABLE follow_targets(
  rank INTEGER PRIMARY KEY, platform TEXT, account_id TEXT, handle TEXT,
  display_name TEXT, user_id TEXT, relation_source TEXT,
  status TEXT DEFAULT 'pending', notes TEXT, added_at TEXT);
"""

TABLES = ["platforms", "accounts", "profiles", "social_graph", "posts",
          "capabilities", "sync_runs", "follow_targets"]


def copy_table(mcur, dcur, table, platform):
    """Copy one platform's slice of a table. Returns row count copied."""
    if table == "platforms":
        rows = mcur.execute("SELECT * FROM platforms WHERE name = ?", (platform,)).fetchall()
        dcur.executemany("INSERT OR REPLACE INTO platforms VALUES(?,?,?,?,?)", rows)
    elif table == "accounts":
        rows = mcur.execute("SELECT platform,account_id,username,is_professional,raw_json,fetched_at"
                            " FROM accounts WHERE platform = ?", (platform,)).fetchall()
        dcur.executemany("INSERT OR REPLACE INTO accounts VALUES(?,?,?,?,?,?)", rows)
    elif table == "profiles":
        rows = mcur.execute("SELECT platform,account_id,display_name,bio,follower_count,following_count,fetched_at"
                            " FROM profiles WHERE platform = ?", (platform,)).fetchall()
        dcur.executemany("INSERT OR REPLACE INTO profiles VALUES(?,?,?,?,?,?,?)", rows)
    elif table == "social_graph":
        rows = mcur.execute("SELECT platform,account_id,relation,handle,display_name,user_id,fetched_at"
                            " FROM social_graph WHERE platform = ?", (platform,)).fetchall()
        dcur.executemany(
            "INSERT OR IGNORE INTO social_graph(platform,account_id,relation,handle,display_name,user_id,fetched_at)"
            " VALUES(?,?,?,?,?,?,?)", rows)
    elif table == "posts":
        rows = mcur.execute("SELECT * FROM posts WHERE platform = ?", (platform,)).fetchall()
        dcur.executemany("INSERT OR REPLACE INTO posts VALUES(?,?,?,?,?,?,?)", rows)
    elif table == "capabilities":
        rows = mcur.execute("SELECT * FROM capabilities WHERE platform = ? OR platform = 'iphone'",
                            (platform,)).fetchall()
        dcur.executemany("INSERT OR REPLACE INTO capabilities VALUES(?,?,?,?,?,?)", rows)
    elif table == "sync_runs":
        rows = mcur.execute("SELECT * FROM sync_runs WHERE platform = ? OR platform = 'all'",
                            (platform,)).fetchall()
        dcur.executemany("INSERT OR REPLACE INTO sync_runs VALUES(?,?,?,?,?,?,?,?)", rows)
    elif table == "follow_targets":
        rows = mcur.execute("SELECT * FROM follow_targets WHERE platform = ?", (platform,)).fetchall()
        dcur.executemany("INSERT OR REPLACE INTO follow_targets VALUES(?,?,?,?,?,?,?,?,?,?)", rows)
    else:
        rows = []
    return len(rows)


def build_one(mcur, platform, outdir):
    path = os.path.join(outdir, f"{platform}.sqlite3")
    if os.path.exists(path):
        os.remove(path)
    dcon = sqlite3.connect(path)
    dcur = dcon.cursor()
    dcur.executescript(SCHEMA)
    counts = {}
    for t in TABLES:
        counts[t] = copy_table(mcur, dcur, t, platform)
    dcon.commit()
    ok = dcur.execute("PRAGMA integrity_check").fetchone()[0]
    dcon.close()
    return path, counts, ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--master", default=MASTER)
    ap.add_argument("--outdir", default=OUTDIR)
    ap.add_argument("--platforms", nargs="*", default=PLATFORMS)
    args = ap.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    mcon = sqlite3.connect(args.master)
    mcur = mcon.cursor()

    for plat in args.platforms:
        path, counts, ok = build_one(mcur, plat, args.outdir)
        total = sum(counts.values())
        print(f"{plat}: {path} integrity={ok} total_rows={total}")
        for t, n in counts.items():
            if n:
                print(f"    {t}: {n}")
    mcon.close()
    print("done:", args.outdir)


if __name__ == "__main__":
    main()
