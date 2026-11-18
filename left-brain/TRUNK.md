# The Trunk

**"The entire trunk is Microsoft."** — Robert, 2026-09-18

This file is the standing declaration for Robert's data backbone. Everything
below it inherits this.

## 1. The backbone

- **OneDrive (2+ TB) + Microsoft Graph is the trunk.** All mirrors, encrypted
  backups, and cross-device sync flow through it.
- **Encrypted mirrors:** `~/workspace/automation/microsoft-db-sync/` —
  nightly 2:00 AM America/New_York: integrity-check every database → encrypt
  (AES-256-CBC, Robert holds the keys) → upload to OneDrive
  `ManuelOps/db-mirrors/`. Stages everything, activates on his sign-in.
- **iCloud Photos remains canonical for photos;** OneDrive is the encrypted
  backup and hub-mirror target. iCloud 2TB is the fluid second store.
- **Known blocker:** his personal (non-Omnicell) Microsoft sign-in is not yet
  connected. Nothing uploads until he completes the secure sign-in.

## 2. Compatibility matrix

| Surface | State (2026-09-18) |
|---|---|
| **Mac** | Not reachable from here yet. Safari extension conversion is documented for his Mac (Xcode `safari-web-extension-converter`). Teams + OneDrive via native apps/browser once signed in. |
| **iPhone** | Online and accessible — the live device. Teams/OneDrive native apps pending his Microsoft sign-in. |
| **iPad** | Live device. Network reachability verification was in progress as of the evening of 2026-09-18; result pending. |
| **Browser — Chrome** | Trunk companion extension at `~/workspace/browser-extension/` (load-unpacked). Web artifacts as before. |
| **Browser — Safari** | Native via the Safari conversion on his Mac; the same extension then runs on iPhone/iPad (iOS 15+). |

## 3. The rule

**New trunk pieces default to Microsoft-native.** Anything that isn't —
a non-Microsoft store, a third-party sync — needs Robert's explicit call.
Compatibility is designed in from the start: Mac, iPhone, iPad, and browser,
not bolted on later.

## 4. Boundaries (unchanged, trunk-wide)

- Private data — contacts, health, inbox, notes, photos, Pianoamble/Amble
  data, databases — is **never** published. The public host holds only what
  Robert authored or approved.
- Encryption keys live only on the big-three clouds (Google Drive, OneDrive,
  iCloud). Robert holds them.
- Nothing goes to the Chrome Web Store or App Store unless he says otherwise.
  Unpacked / sideloaded only.
- Human approval still gates: credentials, verification codes, spending,
  destructive actions, anything public-facing.

---

© 2026 Joseph Robert Manuel, IV. All rights reserved.
