# USS-NIMITZ-FURY Bridge NEW — Component Map

Every Captain's command mapped to the UI component it affects, with logical menu clicks.

## Menu flow

```
Login → Fly-in (45s) → Bridge → TTS Bay
  ↑        ↑              ↑          ↑
  │        │              │          └── Back to Bridge / Logout
  │        │              └── TTS / Logout
  │        └── Skip
  └── (3-attempt rule)
```

## Command → Component → Menu path → Expected result

| # | Command | Component | Menu path | Expected result |
|---|---------|-----------|-----------|-----------------|
| 1 | Login as test Admin | `login-standalone.html` / Login screen | Open app → Login | Passphrase gate; 3 failed attempts grant test access (by design); success fires `bridge-login-success` |
| 2 | 45-second fly-in | Fly-in canvas (index.html) | Login success → Fly-in | Animated POV starfield warp + ship approach, progress bar, countdown, Skip button |
| 3 | Arrive, take elevator to bridge | Bridge screen (index.html) | Fly-in complete / Skip → Bridge | Eve greeting with live typing effect; nav bar (TTS / Logout) |
| 4 | Greeted by Eve (live animatronic crew) | Eve greeting panel + `eve-animation.html` | Bridge | Typing-effect greeting; idle/breathing animation; crew roster (6) |
| 5 | Play TTS audiobook | TTS Bay (index.html) + `stream-server.py` | Bridge → TTS | 15-track list; manual ⏮ ▶/⏸ ⏭ only; HTTP 206 range streaming; NSFW 18+ labels |
| 6 | Check ship status | Status chips (index.html) | Bridge (always visible) | Live from `/api/status`, static fallback |
| 7 | iOS two-way command | `stream-server.py` REST/SSE | iOS app ↔ bridge | POST /api/command (iOS→bridge); GET /api/status, POST /api/greeting, SSE /api/events (bridge→iOS) |
| 8 | Logout | Nav bar | Bridge → Logout, TTS → Logout | Return to Login screen; session cleared |
| 9 | Back navigation | Back links (index.html) | TTS → Back to Bridge | Every screen links backwards; no dead ends |

## File → Component ownership

| File | Components |
|------|-----------|
| `index.html` | Login screen, Fly-in canvas, Bridge screen, TTS Bay, nav bar, back links |
| `login-standalone.html` | Standalone login (embeddable; fires `bridge-login-success`) |
| `stream-server.py` | Static serving, `/audio/*` range streaming, `/api/*` REST, `/api/events` SSE |
| `BRIDGE-API.md` | iOS integration contract (Swift snippets, endpoint table) |
| `TEST-RESULTS.md` | SQA evidence for all components |
| `eve-animation.html` (`~/workspace/eve-self/animation/`) | Eve Anime visual states (idle / greeting / thinking) |
| `live-eve.html` (`~/workspace/eve-self/`) | Live Eve console (greeting + status + command input) |

## SQA traceability

Each command above is covered by a Jira SQA story (labels: `sqa`, `nov4`):
USS-1713 (bulk unassign) · USS-1714 (TTS upload) · USS-1715 (Eve DB) ·
USS-1716 (500 test cases) · USS-1717 (sprint plans) · USS-1718 (Bridge NEW) ·
USS-1719 (two-way iOS) · USS-1720 (repo import) · USS-1721 (hourly triage) ·
USS-1722 (daily standup) · USS-1723 (Epic P1 migration)

Index: USS-1712. Storyline Epic: USS-1711.
