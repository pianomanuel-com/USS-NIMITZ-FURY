# trunk-http — the trunk speaks HTTP

A read-only HTTP API over the trunk, built on Robert's directive:
**"Use http to the max."** One uniform interface so the Mac, iPhone, iPad,
browsers, and the Chrome/Safari trunk extension can all reach trunk data over
HTTP.

Stdlib only (`http.server` + `sqlite3`). No dependencies, no install.

## Run it

```bash
python3 ~/workspace/automation/trunk-http/server.py
```

Listens on **http://127.0.0.1:8463** — localhost only. Open
[http://127.0.0.1:8463/](http://127.0.0.1:8463/) for the human-readable index.

## Endpoints (GET only; anything else returns 405)

| Endpoint | Serves |
|---|---|
| `/` | Tiny index page linking the endpoints |
| `/status` | Last db-sync run: per-DB integrity, run mode, mirror state |
| `/api/databases` | Trunk DBs: name, release version/status, per-table counts, integrity |
| `/api/alias` | Approved alias registry rows |
| `/api/caretaker` | Approved caretaker content: care principles, interaction scripts, routines, robot notes, identity card |

## Security boundary

- **Binds 127.0.0.1 only.** Never `0.0.0.0`. Nothing is exposed to the LAN,
  let alone the internet. The server refuses to start on any other address.
- **Read-only.** POST/PUT/DELETE/PATCH all return 405.
- **Excluded from the API:** contacts, inbox, photos, health — and any
  private row contents anywhere. The API serves only counts/status plus the
  approved alias and caretaker content rows. No filesystem paths are leaked
  either (DBs are identified by name only).
- **No auth on localhost**, by design. The extension's fetch is localhost-only
  and explicit-click only (its host permission covers
  `http://127.0.0.1:8463/*` and nothing else).

## How the extension uses it

On the extension's options page, **Fetch status** pulls
`http://127.0.0.1:8463/status` and saves it to the popup's status card.
Manual log paste remains as the fallback when the server is not running.

## Future: iPhone / iPad over the network

Reaching this API from iPhone/iPad requires the server to be reachable
beyond localhost — which is **NOT built or enabled here** and must not be
turned on casually. When Robert wants it, the path is:

1. His explicit say-so (per-device, per-network).
2. A bearer token on every request (not built yet — add it then).
3. Reach the Mac/VM over a private network only — e.g. **Tailscale** or a
   VPN he controls. Never port-forward to the open internet.

Until all three are true, this server stays on 127.0.0.1.

---

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
