# social-two-way

Two-way social media integration — test suite and master database for Robert's
primary platforms: **Instagram** (@pianomanuel), **Facebook** (Robert Manuel),
**Threads** (@pianomanuel).

## What this is

An executable SQA test suite that verifies the **read** direction (auth, profiles,
social-graph lists) and the **write** direction (capability presence only — the
suite never performs a write) of every usable command on the three platforms,
plus the Siri/Shortcuts alternative path via the paired iPhone.

## Layout

- `test_two_way.py` — the suite. Run: `python3 test_two_way.py`
- `results-2026-09-18.md` — latest run report
- `social_master.sqlite3` — master database: accounts, profiles, social graph,
  post metadata, capabilities, sync runs, and the ranked `follow_targets` (cap 200)
- `DATABASE.md` — database schema, sources, and refresh procedure

## Latest verdict (2026-09-18) — 15 PASS, 0 FAIL, 5 GAP

- **READ: full** on all three platforms (auth, profile, followers/following/friends).
- **WRITE (content): partial** — Instagram can publish stories/feed posts, update bio
  and profile picture; Facebook can manage Marketplace listings and saved collections;
  Threads publishing is employee-gated (unavailable).
- **WRITE (social graph): unavailable** — no follow/unfollow or friend-request command
  exists on any of the three CLIs (documented GAPs).
- **Siri/Shortcuts alternative: unavailable** — the paired iPhone exposes 36 commands,
  none for Siri, Shortcuts, or app launching (documented GAP).

Net: two-way is **partial**. Reads are complete; content writes exist where noted;
social-graph writes (follow / friend request) have no automation path from here today.
The follow effort is capped at a ranked **target 200** (`follow_targets` table).

## Running

Requires the authenticated companion CLIs (`instagram-cli`, `facebook-cli`,
`threads-cli`) on the host — this suite runs on Robert's VM, not on GitHub-hosted
runners. Write tests are dry-run capability probes; nothing is published, updated,
or sent.
