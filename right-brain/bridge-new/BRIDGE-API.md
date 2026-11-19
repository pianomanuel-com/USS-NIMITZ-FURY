# Bridge API — iOS Two-Way Integration

Server: `stream-server.py` (default `http://127.0.0.1:8765/`).
Companion web app: `index.html` (Login → 45s fly-in → Bridge → TTS Bay).

All audio endpoints serve NSFW 18+ adult content (Robert's own recordings).
Playback is manual-only on every client; the server never pushes audio.

## REST endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/` | Bridge web app (`index.html`) |
| GET | `/api/tracks` | JSON list of the 15 audiobooks: `number`, `title`, `file`, `url`, `seconds`, `size_bytes`, `tags`, `label` |
| GET | `/api/status` | JSON ship status: `systems` (warp_drive, shields, life_support, long_range_scans), `crew_on_bridge`, `audio_books_available` |
| GET | `/api/greeting` | JSON Eve bridge greeting (`speaker`, `text`) |
| GET | `/api/events` | Server-Sent Events stream: `status` tick every 10s (~60s per connection; client reconnects) |
| GET | `/audio/USS-NIMITZ-FURY-NN.mp3` | MP3 bytes. Supports `Range: bytes=start-end` → `206 Partial Content` with `Content-Range`; `HEAD` returns size + `Accept-Ranges: bytes` |
| POST | `/api/command` | Two-way channel, iOS → bridge. Body `{"command": "<name>", ...}` → `{"ack": true, "command", "result", "ship_time"}` |
| POST | `/api/greeting` | Same as GET greeting (for clients that prefer POST) |

## iOS integration points (NimitzFuryApp)

Reference tree: `~/workspace/native/NimitzFuryApp/NimitzFuryApp/`

| App file | Integration |
|---|---|
| `Views/LoginView.swift` | Keep Sign in with Apple / Google mock. After auth, optionally `GET /api/status` to confirm the bridge is reachable before showing `BridgeView`. |
| `Views/BridgeView.swift` | Replace static status chips with `GET /api/status` (poll 30s or subscribe to `/api/events` via `EventSource`). Crew roster already matches the bridge web UI. |
| `Views/SecretRoomView.swift` | Replace placeholder audio: stream `track.url` from `GET /api/tracks` with `AVPlayer` (handles HTTP Range seeks natively). Filenames changed `USS-Surrender-NN` → `USS-NIMITZ-FURY-NN` — update `SecretTrack.bundleStem` or, better, add a `streamURL` field sourced from the API. |
| `Auth/AuthSession.swift` | Session stays on-device. The bridge web login (passphrase gate) is a separate web-only gate; do not sync the passphrase to the app. |
| `Models/ShipContent.swift` | `secretTracks` durations/titles mirror `/api/tracks`. Treat the API as the source of truth; the Swift list is the offline fallback. |

## Swift snippets

**Fetch tracks (URLSession):**
```swift
struct BridgeTrack: Decodable { let number: Int; let title: String; let url: String; let seconds: Int }
URLSession.shared.dataTask(with: URL(string: "http://127.0.0.1:8765/api/tracks")!) { data, _, _ in
    let tracks = try? JSONDecoder().decode([String: [BridgeTrack]].self, from: data!)["tracks"]
}.resume()
```

**Stream a track (AVPlayer — Range seeks automatic):**
```swift
let player = AVPlayer(url: URL(string: "http://127.0.0.1:8765/audio/USS-NIMITZ-FURY-01.mp3")!)
// play/pause/next/previous only — never call player.play() without a user tap.
```

**Live status (EventSource / URLSession streaming):**
```swift
// GET /api/events with "Accept: text/event-stream"; parse `data:` lines as JSON.
```

**Send a command (two-way):**
```swift
var req = URLRequest(url: URL(string: "http://127.0.0.1:8765/api/command")!)
req.httpMethod = "POST"; req.setValue("application/json", forHTTPHeaderField: "Content-Type")
req.httpBody = try? JSONSerialization.data(withJSONObject: ["command": "ping"])
```

## Notes

- Base URL is configurable: LAN testing uses the Mac's Tailscale IP; App Store builds must use HTTPS (ATS) — terminate TLS in front of the Python server.
- CORS is open (`Access-Control-Allow-Origin: *`) for local dev; restrict in production.
- The 15 MP3s (~119 MB) are too large to bundle comfortably; streaming is the recommended iOS path. If bundling, Robert drops the files into `AudioAssets/` in Xcode himself.
