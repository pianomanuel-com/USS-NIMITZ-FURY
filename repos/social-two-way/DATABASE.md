# Social Master Database

Master SQLite database for Robert's two-way social integration work.
Primary platforms: **Instagram** (@pianomanuel), **Facebook** (Robert Manuel),
**Threads** (@pianomanuel).

- Database: `social_master.sqlite3` (this directory)
- Builder: `build_master_db.py` — **read-only**; invokes only read commands on
  `instagram-cli`, `facebook-cli`, `threads-cli`. Never invokes a write command.
- Capability test suite: `test_two_way.py` → `results-2026-09-18.md`
  (15 PASS, 0 FAIL, 5 GAP)

## Schema

| Table | Purpose |
|---|---|
| `platforms` | One row per connected platform: name, username, display_name, status, checked_at |
| `accounts` | Authenticated account records: platform, account_id, username, is_professional, raw_json (scrubbed of pic/token URLs), fetched_at |
| `profiles` | Profile snapshot: display_name, bio (truncated 500 chars), follower_count, following_count, fetched_at |
| `social_graph` | Followers / following / friends: platform, account_id, relation (`follower`\|`following`\|`friend`), handle, display_name, user_id, fetched_at. Deduped by generated `dedup_key` = platform\|relation\|COALESCE(user_id, handle) — re-runs are idempotent |
| `posts` | Post **metadata only**: post_id, posted_at, like_count, comment_count, media_type. Never captions or bodies |
| `capabilities` | Capability matrix imported from the test-suite results: platform, direction (read/write), capability, status (PASS/GAP), evidence, checked_at |
| `sync_runs` | Audit log of every pull: started_at, direction, platform, command, status, rows_written, detail |
| `follow_targets` | Ranked follow/friend-request target list, ranks 1–200. **Intentionally empty** until Robert names who counts as family (see Population rule below) |

## Sources

- `instagram-cli accounts` → accounts; `profile` → profiles (441 followers, 2312 following at last snapshot)
- `instagram-cli followers|following --count N --after <cursor>` → social_graph (paginated via `next_max_id`/`has_more`)
- `instagram-cli posts --limit 50` → posts (latest 50, metadata only); `close-friends` → sync_runs note
- `facebook-cli me` → accounts; `me friends --limit 20 --after <cursor>` → social_graph relation `friend` (paginated via `paging.cursors.after`)
- `facebook-cli saved collections list` → sync_runs detail (collection **names only**)
- `threads-cli accounts` → accounts; `profile` → profiles (59 followers, 907 following at last snapshot)
- `threads-cli followers|following --user-id <id> --first N --after <cursor>` → social_graph (paginated via `page_info.end_cursor`)
- `threads-cli profile-threads --first 20` → posts (latest 20, metadata only — caption text is never stored)

## Refresh procedure

```sh
cd ~/workspace/social-two-way
python3 build_master_db.py            # re-pulls everything; idempotent
python3 build_master_db.py --db /path/to/other.sqlite3
```

- Each CLI call has a 60–90s timeout and **one retry** on transient failure; a
  second failure is recorded in `sync_runs` (status `failed`) and the run continues.
- 1s sleep between paginated calls; page caps (IG 40, FB 100, Threads 40) guard
  against runaway pagination. Server-side truncation is possible (Instagram
  returned fewer than the full follower list on an earlier pull) — compare
  `social_graph` counts against `profiles` counts in `sync_runs` detail.
- Verify after refresh: `sqlite3 social_master.sqlite3 "PRAGMA integrity_check;"`
- No writes are ever executed against the platforms by this builder.

## Known GAPs (from the capability test suite)

1. **No follow/unfollow automation on any CLI.** `instagram-cli` has no `follow`
   subcommand (verified: `unknown instagram-cli command 'follow'`); `threads-cli`
   has no `follow` (only `followers`/`following` reads); `facebook-cli` has no
   `friend-request` (only `friends` read). Social-graph writes must be done
   manually or via a future path.
2. **Threads publish is employee-gated.** `threads-cli publish-post` exists but
   the skill gates it to Meta employees — unavailable to Robert.
3. **iPhone exposes no Siri/Shortcuts/app-launch command.** The paired iPhone
   exposes 36 device commands (contacts, calendar, reminders, HomeKit, etc.)
   but nothing for Siri, Shortcuts, or opening apps/URLs — so the
   Siri/Shortcuts alternative path is not actionable from here.
4. Content writes that **do** exist: Instagram can publish stories/feed
   posts/reels, update bio, set profile picture; Facebook can manage
   Marketplace listings and saved collections. (Capability-presence only —
   never exercised by the builder.)

## `follow_targets` population rule

Robert capped the follow/friend-request effort at **TARGET 200 people**
(bulk-following ~2,000 contacts would trip platform spam detection).

Population order once he supplies the list:
1. **Family first** — only Maggie is confirmed as family so far; do not infer
   family from surnames, calendars, or contacts.
2. Then mutuals / interaction rank (people who follow Robert and whom he
   follows back, then frequent interactors), drawn from `social_graph`.

Rules: ranks 1–200, `status` starts `pending`; `relation_source` records where
the handle came from (e.g. `family`, `instagram-mutual`); `notes` for anything
Robert says about the person. Never invent entries — every row must trace to
Robert's explicit list or a verified mutual. The table is empty until then.
