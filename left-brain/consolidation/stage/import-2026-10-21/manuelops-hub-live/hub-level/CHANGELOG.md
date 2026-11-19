
## v2026.10.13.1 — 2026-10-13 (patch, DEV only)
- Added login splash (nimitz-fury-dev/splash.html, splash.js, splash.css): ~35 s black/gold zoom to the Bridge, skippable, prefers-reduced-motion honored, no external assets.
- Added cross-AI briefing DB (server/crossai_store.py, data/crossai.db) + authenticated GET/POST /api/crossai + nimitz-fury-dev/crossai.html/js. Rejects TTS/Surrender text.
- Added tests/test_demo_build.py (12/12 pass) and tests/login_loop.py (dev-only, >=30 s interval, not scheduled).
- crossai.db created: 2026-10-13 22:14:48 EDT.
- Commit time: NOT COMMITTED — ~/ManuelOps/hub is not a git repository.
- Ready-to-tag note (for Eve): tag v2026.10.13.1 once this build is committed; no tag/release created by Grok.
- Pre-build backup: backups/prebuild-20261013-221158-demo

## v2026.10.16.1 — 2026-10-16 (DEV only)
- Added nimitz-fury-dev/nav.js + nav.css (top menu + submenus), ci-lanes.html, stories.html (4-lane swim lane), carrier-pigeon.html (copy buttons), archive/ (index, captains-log, social-imports, INDEX.md, files/ with 7 artifacts).
- Added tests/test_bridge_menus.py (6/6 pass). Prod untouched. Not committed (hub is not a git repo).
- Backup: backups/pre-archive-menus-20261016-162510 (restore: tar xzf nimitz-fury-dev.tgz -C root after removing new files)
- private/contacts/build.py: 4 email-only records kept separate; 1,480 -> 1,343 unique, 137 would-delete. Nothing imported/deleted.
