# Push Instructions — Bridge NEW

**Date:** 2026-11-04
**For:** Robert's hands in the GitHub app (Eve cannot push from VM — no auth)

## Target

- **Repo:** `pianomanuel/uss-nimitz-fury` (the keeper, private)
- **Branch:** `dev`
- **Path:** `right-brain/bridge/`

## Files to add

Copy these 5 files from this package into `right-brain/bridge/`:

| File | Size | Purpose |
|------|------|---------|
| `index.html` | 19 KB | Bridge NEW app — login → 45s fly-in → bridge → TTS Bay |
| `login-standalone.html` | 4 KB | **PRIORITY** — standalone login page (passphrase gate, 3-attempt rule, NSFW 18+ banner) |
| `stream-server.py` | 10 KB | HTTP server with audio range-request streaming |
| `BRIDGE-API.md` | 4 KB | iOS integration docs (endpoints, Swift snippets) |
| `TEST-RESULTS.md` | 3 KB | Full test report (server 10/10, UI 10/10, iOS mock 6/6) |

## Steps (GitHub app)

1. Open the keeper repo `pianomanuel/uss-nimitz-fury`
2. Switch to the `dev` branch (create it from `main` if it doesn't exist)
3. Navigate to `right-brain/` (create the folder if needed)
4. Create folder `bridge/` inside `right-brain/`
5. Add/upload the 5 files above into `right-brain/bridge/`
6. Commit with message: `Bridge NEW: login → fly-in → bridge → TTS + standalone login (2026-11-04)`

## Notes

- The bridge is NSFW 18+ content (right-brain = Spaceship Hull, behind prod lock screen per the two-trunk plan)
- `index.html` contains the test passphrase in the site file only — never paste it in chat
- The 15 MP3s are NOT in this package (too large for the 16 MiB route) — they stream from Confluence or get bundled in Xcode via `AudioAssets`
- After push, verify: `https://github.com/pianomanuel/uss-nimitz-fury/tree/dev/right-brain/bridge/`

## Rollback

To undo: delete the `right-brain/bridge/` folder from the `dev` branch.
