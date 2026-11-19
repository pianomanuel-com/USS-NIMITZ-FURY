#!/usr/bin/env python3
"""Build the master social database for two-way social integration work.

READ-ONLY: only invokes read commands on instagram-cli, facebook-cli,
threads-cli. Never invokes any write command.

Usage: python3 build_master_db.py [--db PATH]
Idempotent: safe to re-run; unique constraints + INSERT OR REPLACE/IGNORE.
"""
import argparse
import datetime
import json
import re
import sqlite3
import subprocess
import sys
import time

IG_ACCT = "17841400175472883"
TH_ACCT = "17841471240179760"
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

parser = argparse.ArgumentParser()
parser.add_argument("--db", default="/home/hatch/workspace/social-two-way/social_master.sqlite3")
args = parser.parse_args()

con = sqlite3.connect(args.db)
con.execute("PRAGMA journal_mode=WAL")
cur = con.cursor()

SCHEMA = """
CREATE TABLE IF NOT EXISTS platforms(
  name TEXT PRIMARY KEY, username TEXT, display_name TEXT, status TEXT, checked_at TEXT);
CREATE TABLE IF NOT EXISTS accounts(
  platform TEXT, account_id TEXT, username TEXT, is_professional INTEGER,
  raw_json TEXT, fetched_at TEXT,
  UNIQUE(platform, account_id));
CREATE TABLE IF NOT EXISTS profiles(
  platform TEXT, account_id TEXT, display_name TEXT, bio TEXT,
  follower_count INTEGER, following_count INTEGER, fetched_at TEXT,
  UNIQUE(platform, account_id));
CREATE TABLE IF NOT EXISTS social_graph(
  platform TEXT, account_id TEXT, relation TEXT, handle TEXT,
  display_name TEXT, user_id TEXT, fetched_at TEXT,
  dedup_key TEXT GENERATED ALWAYS AS
    (platform || '|' || relation || '|' || COALESCE(user_id, handle, '')) STORED,
  UNIQUE(dedup_key));
CREATE TABLE IF NOT EXISTS posts(
  platform TEXT, account_id TEXT, post_id TEXT UNIQUE, posted_at TEXT,
  like_count INTEGER, comment_count INTEGER, media_type TEXT);
CREATE TABLE IF NOT EXISTS capabilities(
  platform TEXT, direction TEXT, capability TEXT, status TEXT,
  evidence TEXT, checked_at TEXT,
  UNIQUE(platform, direction, capability));
CREATE TABLE IF NOT EXISTS sync_runs(
  id INTEGER PRIMARY KEY, started_at TEXT, direction TEXT, platform TEXT,
  command TEXT, status TEXT, rows_written INTEGER, detail TEXT);
CREATE TABLE IF NOT EXISTS follow_targets(
  rank INTEGER PRIMARY KEY, platform TEXT, account_id TEXT, handle TEXT,
  display_name TEXT, user_id TEXT, relation_source TEXT,
  status TEXT DEFAULT 'pending', notes TEXT, added_at TEXT);
"""
con.executescript(SCHEMA)
con.commit()


def log_run(direction, platform, command, status, rows, detail=""):
    cur.execute(
        "INSERT INTO sync_runs(started_at,direction,platform,command,status,rows_written,detail)"
        " VALUES(?,?,?,?,?,?,?)",
        (datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
         direction, platform, command, status, rows, detail[:2000]))
    con.commit()


def cli(cmd, timeout=60):
    """Run a CLI read command. Retry once on transient failure. Returns parsed JSON or None."""
    last_err = ""
    for attempt in (1, 2):
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
            if p.returncode == 0 and p.stdout.strip():
                try:
                    return json.loads(p.stdout)
                except json.JSONDecodeError:
                    last_err = "json-parse-fail"
            else:
                last_err = (p.stderr or p.stdout)[:200]
        except subprocess.TimeoutExpired:
            last_err = "timeout"
        except FileNotFoundError as e:
            last_err = str(e)
            break
        time.sleep(2)
    return None


def scrub(o):
    """Remove pic/token-ish URLs from stored JSON."""
    if isinstance(o, dict):
        return {k: scrub(v) for k, v in o.items()
                if not any(s in k.lower() for s in ("pic_url", "picture_url", "thumbnail"))}
    if isinstance(o, list):
        return [scrub(v) for v in o]
    return o


def as_int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


# ---------------- Instagram ----------------
print("== instagram ==")
d = cli(["instagram-cli", "accounts"])
if d:
    a = (d.get("accounts") or [{}])[0]
    cur.execute("INSERT OR REPLACE INTO accounts VALUES(?,?,?,?,?,?)",
                ("instagram", a.get("user_fbid"), a.get("username"),
                 1 if a.get("is_professional") else 0,
                 json.dumps(scrub(a)), NOW))
    cur.execute("INSERT OR REPLACE INTO platforms VALUES(?,?,?,?,?)",
                ("instagram", "pianomanuel", a.get("username"), "connected", NOW))
    log_run("read", "instagram", "accounts", "ok", 1)
    con.commit()
else:
    log_run("read", "instagram", "accounts", "failed", 0, "no response after retry")

d = cli(["instagram-cli", "profile", "--account-id", IG_ACCT])
if d:
    p = (d.get("profiles") or [{}])[0]
    if isinstance(p, dict) and p.get("username"):
        cur.execute("INSERT OR REPLACE INTO profiles VALUES(?,?,?,?,?,?,?)",
                    ("instagram", IG_ACCT, p.get("name"), (p.get("bio") or "")[:500],
                     as_int(p.get("follower_count")), as_int(p.get("following_count")), NOW))
        log_run("read", "instagram", "profile", "ok", 1,
                f"followers={p.get('follower_count')} following={p.get('following_count')}")
        con.commit()
    else:
        log_run("read", "instagram", "profile", "failed", 0, "empty profile")
else:
    log_run("read", "instagram", "profile", "failed", 0, "no response after retry")


def ig_paged_graph(cmd_base, relation, page_cap=40, per_page=200):
    total, pages, after = 0, 0, None
    while pages < page_cap:
        cmd = cmd_base + ["--count", str(per_page)] + (["--after", after] if after else [])
        d = cli(cmd, timeout=90)
        if not d:
            log_run("read", "instagram", f"{relation} page {pages+1}", "failed", total, "no response")
            break
        users = d.get("users") or []
        rows = [("instagram", IG_ACCT, relation, u.get("username"), u.get("full_name"),
                 str(u.get("id")) if u.get("id") else None, NOW)
                for u in users if isinstance(u, dict)]
        cur.executemany(
            "INSERT OR IGNORE INTO social_graph(platform,account_id,relation,handle,display_name,user_id,fetched_at)"
            " VALUES(?,?,?,?,?,?,?)", rows)
        con.commit()
        total += len(rows)
        pages += 1
        nxt = d.get("next_max_id")
        if not d.get("has_more") or not nxt or nxt == after:
            break
        after = nxt
        time.sleep(1)
    log_run("read", "instagram", relation, "ok", total, f"{pages} page(s)")
    return total


ig_paged_graph(["instagram-cli", "followers", "--account-id", IG_ACCT], "follower")
ig_paged_graph(["instagram-cli", "following", "--account-id", IG_ACCT], "following")

# posts: latest 50, metadata only (never captions/bodies)
d = None
posts_total, after, pages = 0, None, 0
while posts_total < 50 and pages < 5:
    cmd = ["instagram-cli", "posts", "--account-id", IG_ACCT, "--limit", "50"] + (["--after", after] if after else [])
    d = cli(cmd, timeout=90)
    if not d:
        break
    for it in d.get("posts") or []:
        if not isinstance(it, dict) or not it.get("post_id"):
            continue
        cur.execute("INSERT OR REPLACE INTO posts VALUES(?,?,?,?,?,?,?)",
                    ("instagram", IG_ACCT, str(it.get("post_id")), str(it.get("created_at") or ""),
                     as_int(it.get("likes")), as_int(it.get("comments")), it.get("media_type")))
        posts_total += 1
        if posts_total >= 50:
            break
    con.commit()
    pages += 1
    after = d.get("next_cursor")
    if not d.get("has_next_page") or not after:
        break
    time.sleep(1)
log_run("read", "instagram", "posts", "ok", posts_total, "latest 50, metadata only")

d = cli(["instagram-cli", "close-friends", "--account-id", IG_ACCT])
n_cf = len(d.get("users", [])) if d else -1
log_run("read", "instagram", "close-friends", "ok" if d else "failed", max(n_cf, 0),
        "close-friends list empty" if n_cf == 0 else "")

# ---------------- Facebook ----------------
print("== facebook ==")
d = cli(["facebook-cli", "me"])
if d:
    cur.execute("INSERT OR REPLACE INTO accounts VALUES(?,?,?,?,?,?)",
                ("facebook", str(d.get("fb_user_id") or d.get("agent_fbid")), d.get("name"), None,
                 json.dumps(scrub({k: d.get(k) for k in ("fb_user_id", "agent_fbid", "name")})), NOW))
    cur.execute("INSERT OR REPLACE INTO platforms VALUES(?,?,?,?,?)",
                ("facebook", d.get("name"), d.get("name"), "connected", NOW))
    log_run("read", "facebook", "me", "ok", 1, d.get("name"))
    con.commit()
else:
    log_run("read", "facebook", "me", "failed", 0, "no response after retry")

FB_ID = None
row = cur.execute("SELECT account_id FROM accounts WHERE platform='facebook'").fetchone()
FB_ID = row[0] if row else None

fb_total, pages, after = 0, 0, None
while pages < 100:
    cmd = ["facebook-cli", "me", "friends", "--limit", "20"] + (["--after", after] if after else [])
    d = cli(cmd, timeout=90)
    if not d:
        log_run("read", "facebook", f"friends page {pages+1}", "failed", fb_total, "no response")
        break
    rows = []
    for f in d.get("data") or []:
        if not isinstance(f, dict):
            continue
        uid = str(f.get("friend_id")) if f.get("friend_id") else None
        handle = None
        pu = f.get("profile_url") or ""
        m = re.search(r"facebook\.com/([^/?]+)", pu)
        if m and not m.group(1).isdigit():
            handle = m.group(1)
        rows.append(("facebook", FB_ID, "friend", handle, f.get("name"), uid, NOW))
    cur.executemany(
        "INSERT OR IGNORE INTO social_graph(platform,account_id,relation,handle,display_name,user_id,fetched_at)"
        " VALUES(?,?,?,?,?,?,?)", rows)
    con.commit()
    fb_total += len(rows)
    pages += 1
    after = ((d.get("paging") or {}).get("cursors") or {}).get("after")
    if not after:
        break
    time.sleep(1)
log_run("read", "facebook", "friends", "ok", fb_total, f"{pages} page(s)")

d = cli(["facebook-cli", "saved", "collections", "list"])
if d:
    names = [c.get("name") for c in d.get("data", []) if isinstance(c, dict) and c.get("name")]
    log_run("read", "facebook", "saved collections", "ok", len(names),
            "names: " + json.dumps(names)[:1500])
else:
    log_run("read", "facebook", "saved collections", "failed", 0, "no response after retry")

# ---------------- Threads ----------------
print("== threads ==")
d = cli(["threads-cli", "accounts"])
if d:
    accts = d if isinstance(d, list) else d.get("accounts", d.get("data", []))
    a = accts[0] if accts else {}
    cur.execute("INSERT OR REPLACE INTO accounts VALUES(?,?,?,?,?,?)",
                ("threads", str(a.get("id")), a.get("username"),
                 None, json.dumps(scrub(a)), NOW))
    cur.execute("INSERT OR REPLACE INTO platforms VALUES(?,?,?,?,?)",
                ("threads", "pianomanuel", a.get("username"), "connected", NOW))
    log_run("read", "threads", "accounts", "ok", 1)
    con.commit()
else:
    log_run("read", "threads", "accounts", "failed", 0, "no response after retry")

d = cli(["threads-cli", "profile", "--account-id", TH_ACCT])
if d:
    p = (d.get("profiles") or [{}])[0]
    if isinstance(p, dict) and p.get("username"):
        cur.execute("INSERT OR REPLACE INTO profiles VALUES(?,?,?,?,?,?,?)",
                    ("threads", TH_ACCT, p.get("name"), (p.get("bio") or "")[:500],
                     as_int(p.get("follower_count")), as_int(p.get("following_count")), NOW))
        log_run("read", "threads", "profile", "ok", 1,
                f"followers={p.get('follower_count')} following={p.get('following_count')}")
        con.commit()
    else:
        log_run("read", "threads", "profile", "failed", 0, "empty profile")
else:
    log_run("read", "threads", "profile", "failed", 0, "no response after retry")


def th_paged_graph(subcmd, relation, page_cap=40, per_page=50):
    total, pages, after = 0, 0, None
    while pages < page_cap:
        cmd = ["threads-cli", subcmd, "--account-id", TH_ACCT, "--user-id", TH_ACCT,
               "--first", str(per_page)] + (["--after", after] if after else [])
        d = cli(cmd, timeout=90)
        if not d:
            log_run("read", "threads", f"{relation} page {pages+1}", "failed", total, "no response")
            break
        rows = [("threads", TH_ACCT, relation, u.get("username"), u.get("name"),
                 str(u.get("user_id")) if u.get("user_id") else None, NOW)
                for u in (d.get("users") or []) if isinstance(u, dict)]
        cur.executemany(
            "INSERT OR IGNORE INTO social_graph(platform,account_id,relation,handle,display_name,user_id,fetched_at)"
            " VALUES(?,?,?,?,?,?,?)", rows)
        con.commit()
        total += len(rows)
        pages += 1
        pi = d.get("page_info") or {}
        nxt = pi.get("end_cursor")
        if not pi.get("has_next_page") or not nxt or nxt == after:
            break
        after = nxt
        time.sleep(1)
    log_run("read", "threads", relation, "ok", total, f"{pages} page(s)")
    return total


th_paged_graph("followers", "follower")
th_paged_graph("following", "following")

# profile-threads: latest 20, metadata only (never caption text)
t_total = 0
d = cli(["threads-cli", "profile-threads", "--account-id", TH_ACCT, "--user-id", TH_ACCT,
         "--first", "20"], timeout=90)
if d:
    for p in d.get("posts") or []:
        if not isinstance(p, dict):
            continue
        pid = p.get("media_id") or p.get("id")
        if not pid:
            continue
        cur.execute("INSERT OR REPLACE INTO posts VALUES(?,?,?,?,?,?,?)",
                    ("threads", TH_ACCT, str(pid), str(p.get("post_creation_time") or ""),
                     as_int(p.get("like_count")), as_int(p.get("comment_count")), p.get("media_type")))
        t_total += 1
    con.commit()
    log_run("read", "threads", "profile-threads", "ok", t_total, "latest 20, metadata only")
else:
    log_run("read", "threads", "profile-threads", "failed", 0, "no response after retry")

# ---------------- capabilities from test results ----------------
print("== capabilities ==")
res_path = "/home/hatch/workspace/social-two-way/results-2026-09-18.md"
cap_rows = 0
try:
    with open(res_path) as f:
        for line in f:
            line = line.strip()
            if not line.startswith("|") or line.startswith("| Platform") or line.startswith("|---"):
                continue
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) >= 5:
                plat, direction, cap, status, ev = parts[0], parts[1], parts[2], parts[3], parts[4][:500]
                cur.execute("INSERT OR REPLACE INTO capabilities VALUES(?,?,?,?,?,?)",
                            (plat, direction, cap, status, ev, NOW))
                cap_rows += 1
    con.commit()
    log_run("read", "all", "capabilities import", "ok", cap_rows, "from results-2026-09-18.md")
except Exception as e:
    log_run("read", "all", "capabilities import", "failed", 0, str(e)[:200])

# follow_targets stays EMPTY by design: population awaits Robert's family list.
# (family first, then mutuals/interaction rank — see DATABASE.md)

print("== verify ==")
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
for t in ("platforms", "accounts", "profiles", "social_graph", "posts",
          "capabilities", "sync_runs", "follow_targets"):
    print(f"{t}: {cur.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]}")
print("graph by platform/relation:")
for r in cur.execute("SELECT platform, relation, COUNT(*) FROM social_graph GROUP BY 1,2 ORDER BY 1,2"):
    print(" ", r)
print("sync failures:")
for r in cur.execute("SELECT platform, command, status, detail FROM sync_runs WHERE status='failed'"):
    print(" ", r)
con.close()
print("done:", args.db)
