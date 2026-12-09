# Per-platform social databases

One sqlite database per platform, rebuilt from the master database
(`../social_master.sqlite3`) by `../build_per_platform_dbs.py`.
Re-run that script any time to regenerate all five from current master data.
Nothing here writes back to the master.

All five verified `PRAGMA integrity_check = ok` on 2026-09-18.

## Databases and row counts (2026-09-18)

### instagram.sqlite3 — 1,314 rows
| table | rows | notes |
|---|---|---|
| platforms | 1 | pianomanuel, connected |
| accounts | 1 | professional account 17841400175472883 |
| profiles | 1 | 441 followers / 2,312 following / 410 posts (fresh 2026-09-18) |
| social_graph | 620 | 427 followers + 193 following (server-paginated; profile count shows 2,312 following — server returned a bounded subset) |
| posts | 50 | latest 50, metadata only (no captions/bodies) |
| capabilities | 9 | platform rows + shared iphone control-surface rows |
| sync_runs | 12 | this platform's runs + platform='all' global runs |
| follow_targets | 620 | ranked follow list slice (status pending) |

### facebook.sqlite3 — 3,932 rows
| table | rows | notes |
|---|---|---|
| platforms | 1 | Robert Manuel, connected |
| accounts | 1 | identity record |
| profiles | 0 | no separate profile row stored for facebook |
| social_graph | 1,958 | friends (fresh re-sync 2026-09-18 confirmed 1,958) |
| posts | 0 | no post metadata collected |
| capabilities | 7 | platform rows + shared iphone rows |
| sync_runs | 7 | this platform's runs + platform='all' global runs |
| follow_targets | 1,958 | all marked already-connected (friends need no follow) |

### threads.sqlite3 — 1,877 rows
| table | rows | notes |
|---|---|---|
| platforms | 1 | pianomanuel, connected |
| accounts | 1 | account 17841471240179760 |
| profiles | 1 | 59 followers / 907 following (fresh 2026-09-18) |
| social_graph | 926 | 58 followers + 868 following (bounded subsets of profile counts) |
| posts | 5 | latest threads, metadata only |
| capabilities | 6 | platform rows + shared iphone rows |
| sync_runs | 11 | this platform's runs + platform='all' global runs |
| follow_targets | 926 | ranked follow list slice (status pending) |

### soundcloud.sqlite3 — 7 rows
| table | rows | notes |
|---|---|---|
| platforms | 1 | pianomanuel, **public-read-only** (no CLI/skill exists) |
| accounts | 1 | profile_url https://soundcloud.com/pianomanuel, Moon Twp US |
| profiles | 1 | 7 followers / 13 following; bio "Joseph Robert Manuel, IV / Copyright 2026" |
| social_graph | 0 | no social-graph reads possible without API |
| posts | 0 | 24 tracks known from public read; per-track rows not stored |
| capabilities | 1 | shared iphone rows only |
| sync_runs | 3 | public-profile read + verification runs |

### tiktok.sqlite3 — 10 rows
| table | rows | notes |
|---|---|---|
| platforms | 1 | pianomanuel88, **public-read-only** (no CLI/skill exists) |
| accounts | 1 | profile_url https://www.tiktok.com/@pianomanuel88 |
| profiles | 1 | 6 followers / 30 following / 5 likes; bio empty ("No bio yet.") |
| social_graph | 0 | no social-graph reads possible without API |
| posts | 3 | 3 videos, metadata only (1 pinned; 61 / 1 / 171 views) |
| capabilities | 1 | shared iphone rows only |
| sync_runs | 3 | profile+bio+videos public read (2026-09-18, no sign-in) |

## Slicing rules (see build_per_platform_dbs.py)

- `platforms`, `accounts`, `profiles`, `social_graph`, `posts`, `follow_targets`:
  exact platform match.
- `capabilities`: platform match **plus** `platform='iphone'` rows — the iPhone
  control-surface findings (Siri/Shortcuts GAPs) apply to every platform's
  automation story, so they ride along in each DB.
- `sync_runs`: platform match **plus** `platform='all'` rows (global runs such
  as the capabilities import).

## Known gaps (unchanged from master)

- No follow/unfollow, friend-request, or like/follow commands exist on any
  platform CLI — `follow_targets` rows are plans, not executed actions.
- Threads publishing is employee-gated; unavailable.
- SoundCloud and TikTok have no CLI/skill: public reads only, no follows,
  no uploads, no automated writes of any kind.
- Instagram/Threads follower/following lists are server-bounded subsets of
  the profile counts (see DATABASE.md).
