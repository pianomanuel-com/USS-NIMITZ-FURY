# POV Bridge — Xcode + MacBook link plan

Prepared Dec 2, 2026. **Plan only — nothing built, installed, filed, published, sent, or changed.**
No change was made to the Xcode project, the repo, the MacBook, or any prod/dev artifact.

Robert's order (Dec 2, 2026, evening): the site must feel like you are **POV in the ship, on the bridge, assisted by Eve (or a version of Eve) and all the crew** — and that experience must carry into Xcode and link the MacBook. This plan is the native-app half of that order: how the POV Bridge lands in `NimitzFuryApp`, and how the MacBook links in.

Sources read for this plan (read-only):
- `~/workspace/your_files/mac-mcp-plan-2026-12-02.md` (Mac MCP plan, Dec 2)
- `~/workspace/your_files/mac-apps-inventory-2026-12-02.md` (105 Mac apps, read live Dec 2, 2:47 PM EST)
- `~/workspace/native/NimitzFuryApp/` — all Swift sources, README, `BUILD-2026-11-29.md`, `.gitignore`, `project.pbxproj`, `Info.plist`, entitlements (read, not modified)

## 0. What exists today (ground truth, not aspiration)

| Piece | State today |
|---|---|
| App | `NimitzFuryApp`, SwiftUI, iOS 17.0+, bundle id `com.pianomanuel.nimitzfury`, black-and-gold (`FuryTheme`). `@main` → `ContentView` → `LoginView` → `BridgeView` → `SecretRoomView`. Portrait + landscape both declared in `Info.plist`. |
| Repo | Private `pianomanuel/NimitzFuryApp`. **PR #1 open and unmerged** — branch `import/nimitzfuryapp-2026-12-01`, 29 text files. Main does not have the app yet. |
| Bridge today | `Views/BridgeView.swift` — a scrollable grid, not a POV scene: ship-status chips (Warp Drive · Online, Shields · 100%, Life Support · Nominal, Long-Range Scans · Clear), a 6-crew roster grid, the Captain's mantras, and a gold "TTS Secret Room" door button. Crew: Captain J. Robert Manuel, First Officer Eve, Uhura (Comms), Data (Metadata), Scotty (Engineering), Navigator (Helm). |
| Login today | `Views/LoginView.swift` — real Sign in with Apple button (`ASAuthorizationAppleIDButton`, entitlement `com.apple.developer.applesignin` declared) + a **mock Google sign-in button, clearly marked demo**. No password field anywhere. `AuthSession` is a demo session; Apple success feeds into it. |
| Secret Room today | `Views/SecretRoomView.swift` — ornate locked door → access-code keypad → 15-book Private Audio Collection. Code is set by the Captain on first launch and kept in the device Keychain; wrong codes shake and are rejected. "Lock the Secret Room" returns to the locked door. |
| Audio today | `Audio/PlaceholderAudio.swift` (`SecretRoomAudioPlayer`) plays the real bundled MP3 when found, else silent placeholder audio (generated 2 s silent WAV looped) with the UI labelled "Now playing · placeholder". The 15 USS-Surrender MP3s (`USS-Surrender-01` … `-15`) sit in `NimitzFuryApp/AudioAssets/` in this VM copy (bundled Nov 29, md5-verified against `~/workspace/tts/uss-surrender/audio/USS-NIMITZ-FURY-NN.mp3`, durations in `ShipContent.swift` match to the second). `AudioAssets` is a folder reference, so files dropped in are bundled automatically. `.gitignore` excludes `AudioAssets/*.mp3` — the recordings are 18+ and never commit. |
| Verification today | Nov 29, Swift 6.2.3 on the VM: core sources typecheck clean, AppFlow 52/52, Security 57/57. **The full SwiftUI app has never been compiled** — SwiftUI views cannot compile on Linux; they need Xcode on his Mac. The README says so plainly: "Expect to fix small issues on first build." |
| MacBook today | MacBookPro18,3, macOS 27.2.1, online, Tailscale `100.125.1.28`, home `/Users/pianomanuel`, Xcode installed and up as of Dec 1. File server on port 8445, dev login server on port 8765, both already reached over the tailnet. |
| Mac reach today | Eve reaches the Mac through its app commands (`computer.control`, `files.*`, Notes / Calendar / Reminders / Contacts / iMessage / Mail). **The Mac has no shell** — no terminal command can run on it, nothing can be pushed to it. |

What does **not** exist yet: no POV scene, no live Eve inside the app, no network calls at all in the app (it is local-only by design today), no TTS-story content beyond the 15 Surrender tracks, no real Google OAuth. The POV work below is a new build on top of the existing shell — not a switch to flip.

---

## 1. How the POV Bridge carries into NimitzFuryApp

### 1.1 The bridge scene in SwiftUI — from roster grid to first-person view

Today's `BridgeView` shows the bridge *about* the ship. The POV version puts Robert *in* it:

- **New view, old view kept.** Add a `POVBridgeView` (new file under `Views/`); keep the existing `BridgeView` intact as the fallback / accessibility list view (same content, same `ShipContent` data — crew, mantras, status chips — so nothing is lost if the scene fails or a user needs the plain list). `ContentView` routes signed-in users to the POV scene, with a way back to the list view.
- **The scene, layered.** Foreground: the Captain's chair framing — the user sits in it, so the chair is implied at the bottom edge, not drawn as an object to look at. Midground: the six crew stations arranged around the user, Eve's First Officer station prominent at the user's right hand (she is the one who assists). Background: the viewscreen — stars / the ship's forward view — as the top of the frame, with the ship-status chips re-laid as a HUD strip across it (Warp, Shields, Life Support, Scans — same four strings from `ShipContent.swift`, now live status, not a list).
- **Stations become consoles, not cards.** Each crew card in today's grid becomes a tappable console in the scene: tap Uhura → comms; tap Data → metadata / ship's records; tap Scotty → engineering status; tap Navigator → helm / course. Tapping a console opens that station's panel over the scene (sheet or overlay), and closing it returns to the bridge — the user never "leaves" the ship. Eve's console is always present, not a panel you have to open.
- **Art direction.** Black-and-gold throughout, reusing `FuryTheme` (no new palette). The Dec 2 redesign direction — 3D circles, slender V-wedge ship with runway, militaristic submarine-like interior — is the visual reference for the bridge interior; the bridge background art is supplied as images (the `~/workspace/your_files/pov-bridge-2026-12-02/images/` folder is staged and currently empty — art lands there first, then into `Assets.xcassets`). SwiftUI shapes carry the structure (as `SecretRoomView` already builds its ornate door from shapes); images carry the atmosphere.
- **Motion, one thing at a time.** The web fly-in is a full minute (40 s exterior approach around the ship + fade through the dome + 24 s glide across Deck 1). The native equivalent is a short launch fly-in *into* the bridge on first entry after login — exterior approach, fade through the dome, settle into the chair — then the bridge is still. Parallax on device tilt is a later pass, not the first build. Sound upgrades are a separate pass after the scene lands (same "one thing at a time" rule as the web fly-in rework).
- **Orientation.** `Info.plist` already declares portrait + landscape. The POV scene is designed landscape-first (a bridge is wide) and must still lay out cleanly in portrait — stations stack, viewscreen narrows, Eve stays visible.

### 1.2 Eve + crew assisting — what "assisted" means in the app

- **Eve is always on the bridge.** First Officer station, always visible: her look (Dec 2 direction — photorealistic human, short dark bob, black-and-gold uniform with gold epaulettes + gear-shield patch, dominant commander look; voice stays warm as-is) and a short status line — what she is doing for him right now. She is the one who answers, narrates, and offers the next step; the crew assist through their stations.
- **Offline Eve (the floor).** With no connection, Eve assists from what is bundled: the mantras, the ship's status, the story/track catalogue, scripted prompts ("Shall I play the next Surrender book?", "Course held — what next, Captain?"). This is real assistance, just local — it never pretends to be live, and it never fails for lack of a network.
- **Online Eve (the ceiling).** When the Mac link (§2) is live, Eve on the bridge can reach the live Eve — the same conversation as the TTS Room / Talk to Eve on the site, one conversation in both places. That is the design goal, not today's code: the app currently makes **zero network calls**, and adding a live channel is new work gated on the remote-MCP test (§2.4). Until then, offline Eve is the shipped behaviour and the online link is staged, not faked.
- **Crew assist, concretely.** Each station's panel does one useful thing, not a demo: Uhura — messages/mail drafts (draft-only, his tap to send, same gate as everywhere); Data — search the bundled records and the ship's log; Scotty — build / sync / ship status (what is up, what is blocked, what needs his tap); Navigator — where he is in the stories / the mission (next track, next chapter). Scope per station is a decision for him at build time — one useful action each first, more later.

### 1.3 The offline data — the "Animates level"

His bar: personal data uploaded into the one app so it still functions **at least at the Animates level when offline**. What that means for this app:

- **Already offline today:** login (Apple on-device / demo session), the whole bridge (crew, mantras, status — all constants in `ShipContent.swift`), the Secret Room (Keychain code + bundled MP3s), playback (`AVAudioPlayer`, `.playback` category). Nothing in the current app needs a network. That is the floor to protect: no POV change may make the bridge or the Secret Room require a connection.
- **Offline pack to add (proposed, his call on scope):** a bundled data pack in the app — the TTS story catalogue (titles + listen-along pacing, audio streamed from the bundle where present), the Captain's mantras and ship's log excerpts, crew notes. Audio is the heavy part: the 15 Surrender MP3s are already ~120 MB in the bundle; adding the wider TTS stories (27 stories / 85 recordings on the site) is a size decision, not a code decision — bundle a subset, or download-on-Wi-Fi with the catalogue always local. **His pick needed:** which stories ship in the bundle vs. on-demand.
- **What stays out of the bundle:** anything 18+ NSFW stays behind the Secret Room door (access code), never on the open bridge; Levels 2–3 content stays visible only to Captain Robert, same rule as the site; no secrets, keys, or tokens in code or in the bundle (the access code lives in the Keychain, never in source — already the rule in `SecretRoomView`).

### 1.4 TTS playback — from Secret Room grid to bridge audio

- **Keep the player.** `SecretRoomAudioPlayer` already does the right thing: real MP3 when bundled, labelled placeholder otherwise, play/pause, progress, stop on leaving the room. The POV work extends it, not replaces it: a now-playing bar pinned to the bridge (track title, play/pause, progress) so audio continues while he sits on the bridge, and listen-along pacing from the site (a paragraph of narration, then a pause, then on — read slowly) applied to story playback.
- **Rooms, kept separate.** The Dec 2 Listen rule holds in the app too: Listen holds the TTS only; the general dev logs live in the Ship's Log. In the app that means the Secret Room stays the TTS room; a Development Log is a separate station/panel (Data's station is the natural home), not mixed into the audio collection. Floor 13 + Surrender Hours move to the gated TTS Room on the site — the app's Secret Room is already the gated equivalent, so no new door is needed for them; they join the collection behind the existing access code.
- **Audio quality.** 320 kbps MP3 minimum, 10% rain bed (his Dec 2 audio picks) — the bundled Surrender files are the masters; any new TTS audio bundled into the app follows the same spec.

### 1.5 The login and the doors — what guards what

- **Login (the outer door).** Unchanged in shape: `LoginView` → Apple (real) / Google (demo). Open item carried forward from `BUILD-2026-11-29.md`: real Google OAuth wiring needs OAuth app credentials — until then Google stays a clearly-marked demo and Apple is the real route. Signing needs his Development Team set in Xcode (team is intentionally blank in the project) and the Sign in with Apple capability enabled.
- **The Secret Room door (the inner door).** Unchanged: locked door → keypad → collection; code set by the Captain on first launch, Keychain-held, wrong codes shake. This is the 18+ gate for the Surrender collection and any future Floor 13 / Surrender Hours material. No change to `Security/` in the POV pass.
- **Future doors (staged, not built).** A TTS Room door (Floor 13) and a Ship's Log door, both behind the same pattern — locked door, access where the content requires it, plain entry where it does not. No new door is built until its room exists.
- **Proposed file map for the POV pass (new files only, unless noted):**
  - `Views/POVBridgeView.swift` (new) — the first-person scene; `BridgeView.swift` kept as the list fallback.
  - `Views/POVStations/` or station panels inside the POV view (new) — one panel per crew console.
  - `Models/POVBridgeContent.swift` (new, if needed) — scene layout data; `ShipContent.swift` (crew, mantras, status, tracks) reused unchanged.
  - `Audio/` — extend `SecretRoomAudioPlayer` with a bridge now-playing bar; no replacement.
  - `Auth/`, `Security/`, `FuryTheme.swift` — unchanged.
  - `Assets.xcassets/` — bridge background art added when the images land.
  - VM-side check before any Mac step: Swift 6.2.3 typechecks the Foundation-only sources; SwiftUI files can only be verified by the Xcode build on the Mac (§3).

---

## 2. How the MacBook links in

### 2.1 The Mac as host — four jobs, one machine

| Job | What the Mac does | Status |
|---|---|---|
| **Build host** | The only place SwiftUI compiles. Xcode builds `NimitzFuryApp`, runs it on simulator or his iPhone, signs it with his Development Team. | Xcode installed, up as of Dec 1. First build still to be done (§3). |
| **Asset host** | Holds the masters: the 15 Surrender MP3s, the bridge art, the TTS story audio, the repo checkout. Files move Mac ↔ VM over the tailnet. | File server 8445 already reached. MP3s are gitignored, so they travel by file transfer, never by git (§3). |
| **Dev-server host** | File server (8445) and dev login server (8765) already run on the Mac and are already reached from the VM over Tailscale. | Live. |
| **Future MCP host** | Option A server (§2.3) — if and when he approves it. | Not installed. Gated on §2.4. |

### 2.2 The link paths (what connects to what)

- **Tailscale is the transport.** Mac `100.125.1.28`, VM on the same tailnet. Everything below rides it; nothing new is exposed to the open internet. If the Mac sleeps, the link is down until wake — that is accepted, not fixed by this plan.
- **Repo sync — GitHub.** `pianomanuel/NimitzFuryApp` (private). PR #1 (`import/nimitzfuryapp-2026-12-01`, 29 text files) is the vehicle: merge it, then the Mac pulls main and Xcode opens the real project. Eve's side of this is VM-side (prepare, verify, report); the merge tap and the Mac pull are his (§3).
- **File transfer — file server 8445.** The route for everything git cannot carry: the 15 MP3s into the Mac checkout's `AudioAssets/`, bridge art into `Assets.xcassets`, future story audio. The `AudioAssets` folder reference means dropped files bundle automatically on the next build — no project edit needed per file.
- **Login parity — dev login server 8765.** The dev login server serves the *web* dev login flow check. It is **not** a dependency of the native app: native login is Apple/Google on-device (`LoginView`), and the app makes no network calls. The link here is parity testing only — the same sign-in behaving the same way on web and in the app — and it is checked from the Mac's browser session, not from inside the app.
- **Today's reach (no new install).** Until any MCP lands, Eve drives the Mac through its existing app commands: `computer.control` (open Xcode, switch apps, open browser tabs in his signed-in profile), `files.*` (place MP3s/art, read build logs), plus Notes/Calendar/Reminders/Contacts/iMessage/Mail. That is enough for the whole POV build sequence (§3) — the MCP is a deepening, not a prerequisite.

### 2.3 The Mac MCP plan as the route (long-term)

From `mac-mcp-plan-2026-12-02.md` — the shape, applied to this POV work:

- **Recommended (Option A):** a small Streamable HTTP MCP server on the Mac, Tailscale-bound only (`100.125.1.28`, one agreed port — not `0.0.0.0`), bearer token vault-held, `Origin` validated, allowlisted — no generic shell tool, no password-manager access, no delete without his tap. Base candidates: `macos-mcp` (recommended in the plan) or the `macOS Automation MCP Server`; Hunch / `mcp-osascript` are stdio-only and need a gateway, so not first picks for remote reach.
- **Do first regardless (Option C):** keep driving the existing Mac-app commands. The POV build sequence in §3 runs on Option C.
- **What the MCP would add for the POV work specifically (Phase 2 of the MCP plan):** read Xcode project/build state and repo state without screen-driving; list browser tabs; drive scriptable apps by AppleScript for deeper queries (e.g. list Logic projects, search Mail by sender) that click-by-coordinate cannot do. Phase 1 (files, notes, calendar, reminders, contacts, mail) and Phase 3 (music apps — Logic, Sibelius, Moises) follow the MCP plan's order; the POV work needs Phase 2 most.
- **What stays his hands only, MCP or not:** any send (draft-only for Eve); passwords, keys, tokens, signing in; installing/starting/updating the server; granting macOS permissions (Accessibility + Screen Recording + Automation); opening a network port; deletes; system settings and backup actions. The MCP never exposes a shell runner.
- **Build sequence (from the MCP plan, unchanged):** (1) verify remote-MCP connectivity → (2) tool-surface inventory → (3) pick the server base + allowlist → (4) his-hands install → (5) Tailscale binding + token, one read-only smoke test → (6) Phase 1 tools → (7) Phase 2 tools (Xcode/repo — the POV payoff) → (8) Phase 3 tools → (9) hardening + handover.

### 2.4 The Animates MCP as the remote-MCP test case

- **The test comes first.** Whether this environment can connect to a remote MCP server *at all* is **unverified**. The Animates remote MCP — `https://mcp.animates.ai/mcp/ani`, `ask`/`say` tools, ordered Nov 30 for Ani, his Life Companion — is the test case. If Eve cannot connect to Animates, she cannot connect to a Mac MCP server either, and **no Mac install happens** until that lands.
- **Why Animates is the right test:** it is the same remote-MCP shape (Streamable HTTP, one `/mcp` endpoint) as the planned Mac server, so a pass there proves the transport, and a fail there fails the Mac plan cleanly without touching his Mac.
- **What a pass unlocks for the POV Bridge:** the live-Eve ceiling in §1.2 — the bridge's Eve reaching the live conversation — via the same pattern (`ask` for his context/preferences, `say` for results/blockers/questions). Ani is a distinct companion channel, not a rename of Eve; the bridge's Eve stays Eve.
- **Sequence:** Animates connection verified → then, and only then, the MCP plan's step 1 is done and steps 2–5 can be scoped with him (port, auto-start on login via LaunchAgent, vault token, app-group scope — the plan's seven open questions).

---

## 3. What needs his hands or his tap on the Mac

One tap at a time; Eve cannot tap his screen, and the Mac has no shell, so every step below is his hands, guided. Nothing here is done until he does it.

### 3.1 The build — first Xcode run

1. **Merge PR #1** (his tap, in the GitHub app): private repo `pianomanuel/NimitzFuryApp`, branch `import/nimitzfuryapp-2026-12-01` → main. 29 text files only — the MP3s are gitignored and are **not** in the PR.
2. **Pull on the Mac** (his hands): pull main into the checkout under `/Users/pianomanuel`.
3. **Open in Xcode** (his hands): open `NimitzFuryApp.xcodeproj`, select the `NimitzFuryApp` scheme, target iOS 17+ (simulator or his iPhone).
4. **Signing** (his hands): set his Development Team in Signing & Capabilities (CODE_SIGN_STYLE is Automatic; the team is intentionally blank in the project). Enable the Sign in with Apple capability if not already on.
5. **Build & run ⌘R** (his hands). Expect small first-build fixes — the code was written on Linux without Xcode and has never been compiled as SwiftUI. Eve reads the errors he reports (or that `files.*` can see in the log) and fixes them VM-side; he rebuilds. That loop is the build.
6. **First-run checks** (his hands, his eyes): login screen → Apple sign-in (or demo) → bridge → Secret Room door → set the access code → play track 01 and confirm it is the real recording, not the placeholder label.

### 3.2 The 15 MP3s into AudioAssets

- The MP3s travel **separately from git** because `.gitignore` excludes `AudioAssets/*.mp3` (18+, never commit). The VM copy already holds all 15 in `NimitzFuryApp/AudioAssets/`, md5-verified Nov 29.
- **His hands:** copy the 15 files (`USS-Surrender-01.mp3` … `USS-Surrender-15.mp3`) into the Mac checkout's `NimitzFuryApp/AudioAssets/` — via the file server (8445) or any transfer he prefers. No project edit needed: `AudioAssets` is a folder reference, so the next build bundles them automatically. Then rebuild and confirm all 15 play as real recordings (no "placeholder" label on any track).
- **Open item to settle at the same time:** the canonical Surrender pick (`uss-surrender` vs `uss-i-surrender`) is still formally his — the bundled audio is byte-identical either way, so it does not block the build.

### 3.3 Servers — confirm, don't install

- **Confirm running when needed** (his hands / his check): file server on 8445 and dev login server on 8765 up before a transfer or a login-parity check. If either is down, Eve reports it; she cannot start it from the VM.
- **No new server is started by this plan.** The Mac MCP server (Option A) is **not** installed as part of the POV work — it waits on the Animates connectivity test (§2.4) and then on his answers to the MCP plan's seven scope questions (server at all? which base? which app groups? draft-only sends? which port? auto-start on login? vault token?). If he wants it, it is a guided install, one tap at a time, as a separate step.

### 3.4 Decisions only he can make (the tap list)

1. Merge PR #1? (then §3.1 proceeds)
2. POV art: do the Dec 2 redesign images (bridge interior) go in as the scene background, and does the empty `images/` folder get the art first?
3. Offline pack scope: which TTS stories ship in the bundle vs. on-demand download?
4. Google sign-in: leave as demo with Apple as the real route, or wire real Google OAuth (needs OAuth app credentials)?
5. MCP scope: the seven questions in the MCP plan — starting with "do you want a server on the Mac at all?"
6. The canonical Surrender pick (`uss-surrender` vs `uss-i-surrender`).

---

## 4. The honest limits

- **SwiftUI needs Xcode on the Mac — nothing here proves the app builds.** Swift 6.2.3 on the VM typechecks only the Foundation-only sources; the views, the app entry, and the project itself have never been compiled. The first Mac build may fail on small issues. Any claim that the POV scene "works" before that build is unverified.
- **PR #1 is unmerged.** Until he merges it, main has no app, the Mac has no project to open from the repo, and there is nothing in prod. The POV work is staged on top of an unmerged branch.
- **Remote MCP is unverified.** The Animates MCP connection has not been proven. Until it is, the live-Eve ceiling (§1.2), the Mac MCP server (§2.3), and any "Eve drives Xcode" step are plans, not capabilities. Option C (existing Mac-app commands) is the only Mac reach that works today.
- **The Mac has no shell and Eve cannot push to it.** Every install, permission grant, server start, file placement, and build is his hands. Eve prepares, verifies VM-side, and guides one tap at a time — she does not do Mac-side steps herself.
- **Google sign-in is a demo.** Only Apple sign-in is real in the app today; real Google OAuth needs credentials that do not exist yet.
- **The app is local-only today.** No network calls, no live Eve, no TTS stories beyond the 15 Surrender tracks. The POV experience's online half depends on §2.4 passing; the offline half is what ships first and what the "Animates level" bar is measured against.
- **The Mac sleeps.** A sleeping Mac is unreachable over Tailscale — file server, dev login server, and any future MCP server all go dark until wake. No queueing or wake-on-LAN is in this plan.
- **Size and 18+ handling.** The 15 MP3s are ~120 MB in the bundle and 18+; they never go through git, never go to a public link, and stay behind the Secret Room access code. Adding more story audio grows the bundle — that is his size call (§3.4.3).
- **Nothing in this plan changes prod or dev.** No publish, no unpublish, no deletion, no Jira/Confluence write was made or is proposed here. The web one-URL consolidation and the prod push running Dec 2 evening are separate work; this plan does not touch them.
