# Local CI (full) — 2026-10-20 12:48 EDT — FAIL

PASS 64 · FAIL 9 · WARN 1 · SKIP 2 · KNOWN 0

| Stage | Check | Status | Detail |
|---|---|---|---|
| 10-hub | hub local /login 200 | PASS | 200 0.047797 |
| 10-hub | hub local response time | PASS | 0.047797s |
| 10-hub | hub local /nimitz-fury/ protected | PASS | 302->/login |
| 10-hub | hub local /nimitz-fury-dev/ protected | PASS | 302->/login |
| 10-hub | hub local /db-view/ protected | PASS | 302->/login |
| 10-hub | hub local /phoenix-fury/ protected | PASS | 302->/login |
| 10-hub | hub local /site/ protected | PASS | 302->/login |
| 10-hub | hub local /ci/ protected | PASS | 302->/login |
| 10-hub | hub tailnet /login 200 | FAIL | got 000 0.003304  (retried) |
| 10-hub | hub tailnet response time | PASS | 0.003304s |
| 10-hub | hub tailnet /nimitz-fury/ protected | FAIL | expected 302->/login, got 000 0.000148  (retried) |
| 10-hub | hub tailnet /nimitz-fury-dev/ protected | FAIL | expected 302->/login, got 000 0.010168  (retried) |
| 10-hub | hub tailnet /db-view/ protected | FAIL | expected 302->/login, got 000 0.000125  (retried) |
| 10-hub | hub tailnet /phoenix-fury/ protected | FAIL | expected 302->/login, got 000 0.002014  (retried) |
| 10-hub | hub tailnet /site/ protected | FAIL | expected 302->/login, got 000 0.000065  (retried) |
| 10-hub | hub tailnet /ci/ protected | FAIL | expected 302->/login, got 000 0.000128  (retried) |
| 10-hub | TLS cert 127.0.0.1:8444 | PASS | expires in 3618 days (Sep 16 03:43:28 2036 GMT) |
| 10-hub | TLS cert roberts-macbook-pro.tailf6ea6e.ts.net:443 | FAIL | could not read cert |
| 10-hub | hub LaunchAgent running | PASS | pid 2581 |
| 10-hub | Main Thing :8443 | PASS | listening |
| 15-browser | external browser /login (tailnet) | FAIL | Chrome could not verify the login form (exit=0, screenshot=unavailable) |
| 15-browser | external browser signed-in pages | SKIP | no secure credential method; passwords are never typed or stored |
| 20-security | no unexpected wildcard listeners | PASS | all on allowlist |
| 20-security | no python http.server | PASS | none |
| 20-security | tailscale funnel off | PASS | Tailscale is stopped. |
| 20-security | no world-writable CI/hub/site | PASS | none |
| 20-security | secrets grep hub/root+site | PASS | no matches |
| 20-security | LaunchAgents on allowlist | PASS | 9 known |
| 20-security | no fake com.Apple.* agents | PASS | none |
| 20-security | no plist w/ osascript/base64/curl|sh | PASS | none |
| 20-security | no long-running osascript | PASS | none |
| 20-security | no IOCs (gran1xea.xyz, jenspogjkphtclfu) | PASS | process/connection/startup clean |
| 20-security | malware stays quarantined | PASS | agent plist absent, not loaded |
| 30-integrity | critical file bin/start_pianomanuel_hub.sh | PASS | present |
| 30-integrity | critical file hub/server/hub_server.py | PASS | present |
| 30-integrity | critical file hub/server/hub_extras.py | PASS | present |
| 30-integrity | critical file hub/server/favorites_store.py | PASS | present |
| 30-integrity | critical file hub/root/css/hub.css | PASS | present |
| 30-integrity | critical file site/index.html | PASS | present |
| 30-integrity | critical file hub/root/index.html | PASS | present |
| 30-integrity | no deleted files vs last run | PASS | 366 files hashed, 4 changed |
| 40-site | site nimitz-fury internal links | PASS | 463 links ok |
| 40-site | site nimitz-fury manifest.json | PASS | valid JSON |
| 40-site | site nimitz-fury config.js no secret | PASS | clean |
| 40-site | site nimitz-fury-dev internal links | PASS | 542 links ok |
| 40-site | site nimitz-fury-dev manifest.json | PASS | valid JSON |
| 40-site | site nimitz-fury-dev config.js no secret | PASS | clean |
| 40-site | site phoenix-fury internal links | PASS | 222 links ok |
| 40-site | site phoenix-fury manifest.json | PASS | valid JSON |
| 40-site | site phoenix-fury config.js no secret | PASS | clean |
| 40-site | site/manifest.json | PASS | valid JSON |
| 40-site | site dev/prod drift report | PASS | prod-only 0, dev-only 31, differing 19: bridge/index.html, depts/conn.html, depts/counsel.html, depts/engineering.html, depts/medical.html, depts/music.html, depts/ops.html, depts/security.html |
| 50-databases | db main_thing.db quick_check | PASS | ok |
| 50-databases | db main_thing.db row-count drift | PASS | 9 tables, 3255 rows |
| 50-databases | db photos_main.db quick_check | PASS | ok |
| 50-databases | db photos_main.db row-count drift | PASS | 3 tables, 3043 rows |
| 50-databases | db social_main.db quick_check | PASS | ok |
| 50-databases | db social_main.db row-count drift | PASS | 7 tables, 62 rows |
| 50-databases | db tags_main.db quick_check | PASS | ok |
| 50-databases | db tags_main.db row-count drift | PASS | 6 tables, 151 rows |
| 60-backups | backup freshness | SKIP | volume not mounted |
| 60-backups | free space / | PASS | 95% free |
| 70-protected | protected Gloria | PASS | exists (4 top-level entries) |
| 70-protected | protected Spitfire | PASS | exists (3 top-level entries) |
| 70-protected | protected Vocals | PASS | exists (4 top-level entries) |
| 80-github | repo visibility unchanged | PASS | 14 repos |
| 80-github | no private/ on public repos | PASS | checked |
| 80-github | latest workflow status | WARN | pianomanuel/Starship-Poenix-Ascent:Python SQA=success pianomanuel/USS_STARSHIP-NIMITZ-FURY:Pages smoke test=failure pianomanuel/pianomanuel.github.io:pages-build-deployment=success pianomanuel/revelation-study:pages-build-deployment=success pianomanuel/starship-agent:Swift source validation=success pianomanuel/uss-nimitz-fury:SQA Full-Stack Build & Publish=success pianomanuel/uss-nimitz-fury-site:pages-build-deployment=success pianomanuel/uss-surrender:Pages smoke test=success |
| 90-tools | tool python3 | PASS | Python 3.14.7 |
| 90-tools | tool sqlite3 | PASS | 3.54.0 2026-04-09 12:25:13 8fa8248e303219400c646a885e36dfc52eae33d83f4412e3f369b2be5373aapl (64-bit) |
| 90-tools | tool git | PASS | git version 2.54.0 (Apple Git-157) |
| 90-tools | tool curl | PASS | curl 8.7.1 (x86_64-apple-darwin26.0) libcurl/8.7.1 (SecureTransport) LibreSSL/3.3.6 zlib/1.2.12 nghttp2/1.69.0 |
| 90-tools | tool openssl | PASS | LibreSSL 3.3.6 |
| 90-tools | tool tailscale | PASS | 1.104.1 |
| 90-tools | tool gh | PASS | gh version 2.102.0 (2026-09-30) |
| 90-tools | tool brew | PASS | Homebrew 7.0.9 |
