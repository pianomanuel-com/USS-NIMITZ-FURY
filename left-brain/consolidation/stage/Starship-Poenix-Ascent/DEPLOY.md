# Deploying the Bridge (USS-NIMITZ-FURY)

The Bridge is static `site/`, served by the hub (`hub/server/hub_server.py`, HTTPS :8444) from `$HUB_ROOT` (default `~/ManuelOps/hub/root`) on Robert's Mac.

| Env  | URL | NIMITZ auth (Memory page) |
|------|-----|---------------------------|
| dev  | https://pianomanuel.com:8444/nimitz-fury-dev/ | on |
| prod | https://pianomanuel.com:8444/nimitz-fury/     | off until Robert flips `PROD_AUTH=1` |

## On the Mac
```
cd <repo> && scripts/deploy_bridge.sh          # pull main, run tests, dev -> smoke -> prod
scripts/deploy_bridge.sh dev                   # dev only
PROD_AUTH=1 scripts/deploy_bridge.sh prod      # prod with auth on
```
If `hub/server/` changed (e.g. the NIMITZ gate), restart the hub: `bin/start_pianomanuel_hub.sh`.
The server-side two-factor gate is separate: `NIMITZ_AUTH_ENABLED=1` in the hub's environment (see docs/SECURITY-AUTH.md); default off.

## Private data
`site/data/memory.json`, `site/memory.*` and `site/data/ci_status.json` are hub-only. `site/_redirects`/`_headers` block them on any public static host; `robots.txt` disallows all. No public Pages (see site/MIRROR.md).
