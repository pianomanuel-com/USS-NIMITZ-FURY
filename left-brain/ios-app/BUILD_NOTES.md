# Mental Canvas — iOS App Scaffold

Built 2026-09-18. A complete, hand-written Xcode project scaffold for Robert's
"Mental Canvas" iOS companion app. SwiftUI + WKWebView only, no third-party
dependencies, no secrets or credentials anywhere in the code.

## What was built

`mental-canvas/` — standard Xcode project structure:

- `MentalCanvas.xcodeproj/project.pbxproj` — valid project file (bundle id
  `com.pianomanuel.mentalcanvas`, iOS 17+, Swift 5, Debug/Release configs)
- `MentalCanvas/MentalCanvasApp.swift` — app entry (`@main`, SwiftUI lifecycle)
- `MentalCanvas/ContentView.swift` — root view: shows `LoginView` until
  authenticated, then a tab view (`MainTabView`); holds the `AuthState` session
- `MentalCanvas/LoginView.swift` — secure login prompt: username/password
  fields, Face ID / Touch ID option via LocalAuthentication, credentials posted
  to Robert's auth backend over HTTPS. No hardcoded credentials.
- `MentalCanvas/CanvasView.swift` — WKWebView loading the 3-D mental canvas
  start page (mirrors the website's opening page)
- `MentalCanvas/DatabaseView.swift` — links to the new database and its mirror,
  plus mirror/backup status (placeholder until wired to a health endpoint)
- `MentalCanvas/Info.plist` — `NSFaceIDUsageDescription` and standard keys
- `MentalCanvas/Assets.xcassets/AppIcon.appiconset/Contents.json` — icon set
  stub (add a 1024×1024 icon in Xcode to silence the warning)

Not compiled — there is no Xcode on this machine. The project is structurally
complete and should open cleanly in Xcode on Robert's Mac.

## How to open in Xcode

1. Copy `~/workspace/ios-app/mental-canvas/` to the Mac
   (AirDrop, iCloud Drive, or USB — your choice).
2. Double-click `MentalCanvas.xcodeproj`.
3. Select the "MentalCanvas" target, go to **Signing & Capabilities**, and pick
   your Apple Developer team (automatic signing).
4. Press ⌘R to run on a simulator or a connected iPhone.

## What Robert must supply

These are marked `TODO(Robert)` in the code — the app will not do anything
real until they are set:

1. **Hosted start-page URL** — `CanvasView.swift`, `startPageURL`. The HTTPS
   address of the 3-D mental canvas start page (e.g. `https://pianomanuel.com/canvas`).
2. **Auth backend** — `LoginView.swift`, `authEndpoint`. An HTTPS endpoint that
   accepts `{username, password}` JSON and returns a session token on HTTP 200.
   The token validation is stubbed — wire it to your real session check.
3. **Database + mirror URLs** — `DatabaseView.swift`, `databaseURL` / `mirrorURL`.
4. **Mirror/backup health endpoint** — `DatabaseView.swift`, `refreshStatus()`.
   Currently returns "Unknown"; point it at your backend health check.
5. **Biometric session unlock** — `LoginView.swift`, `authenticateWithBiometrics()`.
   Face ID is offered only after a password sign-in has established a server
   session; the TODO requires validating the stored token server-side first.
   Never let biometrics bypass server validation.
6. **App icon** — add a 1024×1024 PNG to the AppIcon set in Xcode.

## On-device testing

Requires Robert's Mac with Xcode installed. Connect the iPhone via USB (or use
Wi-Fi debugging), select it as the run destination, and press ⌘R. Face ID
testing needs a physical device — the simulator cannot do real biometrics.

## Security notes

- No credentials, tokens, or API keys are in the source. Keep it that way.
- All backend calls must stay HTTPS. Do not add `NSAllowsArbitraryLoads`.
- The login screen is a gate, not a vault: real security lives in the backend
  session validation, not in the app UI.
