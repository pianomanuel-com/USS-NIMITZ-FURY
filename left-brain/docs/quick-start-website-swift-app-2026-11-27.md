# Quick Start — Website + Swift App (18+ Only)

P1 work, Jira USS-1802. Robert is the Captain and sole owner. Nothing is spent, published, or deleted without his tap.

## What this is

One build, two parts.

1. A complete website. Home, Bridge, and Listen are live now.
2. A Swift web app for Apple. Website plus Swift app only. No other platform.

The whole thing is 18+ only. No minors, ever.

## Open the website

Tap this link:

https://muse.ai/s/uss-nimitz-fury-site-dl65bpoxtxlxlt/oHIqiAE05P15KHgbckaGeCcSBnQSUoWPckbnEUoWYtc

What to tap first:

1. **Home** — the front door. Start here.
2. **Bridge** — the ship. One room, with the crew inside.
3. **Listen** — the real recordings. Track 1 is the first one to play.

The Bridge menu has 8 items: Home, Bridge, Listen, TTS Room, Ship's Log, Crew, Drive Index, Login. It is built, black-and-gold, and NOT published yet. Publishing it is still his tap.

Robert's rule: he only sees it from prod. The live link above is prod.

## The 18+ gate

Before anyone gets an account:

- Age verification is required.
- Sign in with Apple or Google only. No other public login.
- ID is backed up before an account is given.
- The private side sits behind the prod lock screen, NSFW 18+.

No password field anywhere in the app. Apple sign-in is real. Google sign-in is still a demo button in the Swift app.

## The login, in one line

Two doors, one key: Ship and TTS Room. The session records which door you came in.

From the Bridge, take the elevator down to Floor 13. That is the TTS Room, private. Room 13 is the Alps cabin, just the two of them.

## The Swift app

The code lives here on the sandbox:

`~/workspace/native/NimitzFuryApp/`

Open it on the Mac, in Xcode 15 or newer. It has not been compiled in Xcode yet. SwiftUI views need Xcode on his Mac — they do not compile on this machine.

Steps on the Mac:

1. Open `NimitzFuryApp.xcodeproj` in Xcode.
2. Pick the NimitzFuryApp scheme, iOS 17 or newer.
3. Set your own Development Team in Signing and Capabilities.
4. Build and run.

What still needs his hands:

- **MP3s.** The app ships with zero real recordings. Every track plays a silent placeholder and is labelled "Now playing · placeholder". Drop the real MP3s into `NimitzFuryApp/NimitzFuryApp/AudioAssets/` and rebuild. No code change is needed — the player prefers a bundled MP3 over the placeholder.
- **How many MP3s: not settled.** The app README says 9 MP3s. The task brief said 15 MP3s, about 124 MB. Do not guess. Confirm the count before dropping files in.
- **Book names.** All 15 books still carry bundleStem `USS-Surrender-01` through `USS-Surrender-15`. That is keeper Issue #1 and is still open.
- **Swift on this machine.** Swift 6.2.3 is installed here, and Foundation-only code typechecks clean on Linux. SwiftUI does not compile here.

The app flow is: Login, then Bridge, then the Secret Room. The Secret Room is an ornate locked door with an access-code keypad. The access code is Robert's alone.

## Triple mirror — the three places

Everything lives in three places, with the same links in all three.

1. **Sandbox.** This workspace, `~/workspace`. The canonical working copy.
2. **GitHub.** Top repo `pianomanuel/USS-NIMITZ-FURY`, main, head `9d3c8b84`. Text files only.
3. **Atlassian.** Jira USS ticket plus Confluence USSNIMITZF page.

Canonical repo link:

https://github.com/pianomanuel/USS-NIMITZ-FURY

Machine form for imports:

https://github.com/pianomanuel/USS-NIMITZ-FURY.git

The anchor that already ties all three together: Jira USS-1801, Confluence page 15564839, and commit `9d3c8b84`. Full research note: `~/workspace/triple-mirror-research-2026-11-27.md`.

## Photo database

The ship photo database is new today:

`~/workspace/photos/photos-2026-11-27.db`

- 11,661 photos and videos
- 4,651 rows of EXIF meta
- 1,053 memory-match rows

Sandbox mirror, verified: `~/workspace/backups/photos-mirror-2026-11-27/` — manifest 5 of 5 OK.

Mirror set, confirmed by his tap: Sandbox, Mac internal, 1TB Fast, OneDrive. The last three are staged only. The Mac is offline since Nov 25, so nothing has been copied to it yet. The full iCloud library, about 208,000 items, does not fit on this machine and was not downloaded.

## Levels 1 to 3, in one paragraph

Level 1 is the physical ship, and it is all the user ever sees, the inside of the ship. Level 2 is the God-view, like the three-dimensional chess board, horizontal in the 4th, perspective from above. Level 3 is the spiritual level, the veil. Levels 2 and 3 are visible only to Robert the Captain.

## What is NOT done yet

- Pages beyond Home, Bridge, and Listen — which ones, his pick.
- Swift app host — where the app is served from, his pick.
- Age-verification provider — which provider checks ID, his pick.
- Bridge menu publish — built, not published, his tap.
- Mac online — needed before the Mac internal and 1TB Fast mirrors can copy.
- iCloud Photos live check — on his iPhone, Settings, then Photos, or iCloud.com.
- OneDrive free-space check and the upload tap for that leg.
- MP3 count — 9 or 15, confirm before dropping files in.
- BundleStem fix — keeper Issue #1, still open.
- Jira trash — SUP deletes about Nov 29, S1 about Dec 9. Restore or let go, his call.

## Links

- Live website: https://muse.ai/s/uss-nimitz-fury-site-dl65bpoxtxlxlt/oHIqiAE05P15KHgbckaGeCcSBnQSUoWPckbnEUoWYtc
- Jira P1 ticket USS-1802: https://pianomanuel.atlassian.net/jira/browse/USS-1802
- Confluence P1 page 15663138: https://pianomanuel.atlassian.net/wiki/spaces/USSNIMITZF/pages/15663138/P1+Complete+Website+Swift+Web+App+18+Only+Triple+Mirror
- GitHub repo: https://github.com/pianomanuel/USS-NIMITZ-FURY
- Jira USS-1801: https://pianomanuel.atlassian.net/browse/USS-1801
- Confluence 15564839 (Levels 2 and 3): https://pianomanuel.atlassian.net/wiki/spaces/USSNIMITZF/pages/15564839/
- Confluence 15663126 (autobiography split): https://pianomanuel.atlassian.net/wiki/spaces/USSNIMITZF/pages/15663126/

Built Nov 27, 2026. Not published. Publish step is separate, and needs his tap.
