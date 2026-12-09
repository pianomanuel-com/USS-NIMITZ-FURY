# NimitzFury — iOS app scaffold (v0.1)

Single patient-centered app. Minimal black-and-gold bridge UI.
© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

## Open it
1. Unzip on the MacBook.
2. Open `NimitzFury/NimitzFury.xcodeproj` in Xcode.
3. Set your Development Team (Signing & Capabilities).
4. Pick your iPhone (or a simulator) and hit **Build** (⌘B), then Run (⌘R).

Built blind on Linux — never compiled. Xcode is the source of truth;
fix whatever it flags and tell Eve what changed.

## What's inside
- **SplashView** — 35-second fly-in zoom toward the ship, tap to skip.
  The full cinematic (laughing-crew finale) drops in as a video asset.
- **LoginView** — the door. Biometric hookup point marked
  (`LocalAuthentication` import commented in; MY.UPMC-grade next).
- **BridgeView** — the control panel: 1 · Login, 2 · Bridge,
  3 · AI Characters, plus the patient companion card
  ("Today, one step" — one calm thing per screen).
- **CrewView** — the ten crew with portrait slots; the black-and-gold
  portraits and laughing-crew MP4s drop into these slots.
- **Theme** — `voidBlack` + `shipGold` (#E8C566), the ship's one button shape.

## Still stubbed (your call next)
- Biometric login (Face ID + fallback).
- Crew portraits + laughing-crew video in CrewView.
- The 35s cinematic video replacing the animated glyph.
- Bundle ID `com.pianomanuel.nimitzfury` — change it if you want another.
