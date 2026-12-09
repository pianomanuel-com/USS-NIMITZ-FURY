# USS Nimitz Fury – iOS Build Plan (from main ship)
Oct 14 2026 · Source: pianomanuel/uss-nimitz-fury main f654569 · Author: Grok Bot (Bones)
Scope: planning only. Eve owns the NimitzFury/BridgeApp code; real sign-in is on fury/PMC-auth-real-signin. No Surrender/TTS or private-deck content is included or mapped.

## 1. Baseline
- native/BridgeApp: SwiftPM, iOS 16 / macOS 13, three files (BridgeApp.swift, SplashView.swift, BridgeView.swift). Splash with Apple/Google/GitHub; Apple currently lets users in on failure (fix in auth branch).
- Web ship (bridge/Starship-Phoenix-Ascent/site + hub): index, main, app, board, captains-chair, memory, bookmarks/bookmark-manager, ci-status, pcs-dashboard, crossroads, counselor-console, dns, beta-environments, legal, login, ios, resume; data JSON (ci_status, daily_tasks, memory); PWA manifest + service worker; hub server with nimitz_auth/nimitz_gate.
- Decks: bridge, comms, sickbay, engineering, science, security, templates, docs.

## 2. Deck → SwiftUI screen map
| Deck / web feature | iOS screen | Notes |
|---|---|---|
| Splash / login.html | `SplashView` | Apple (primary), Google, GitHub; failure/cancel stays on splash |
| Bridge / index, main, captains-chair | `BridgeHomeView` (Level 1) | Today card, daily_tasks, status tiles |
| Elevator (deck switcher) | `ElevatorView` + `DeckRouter` | Sheet or TabView+list; deep links `nimitz://deck/<name>` |
| board.html, jira-open-3d | `BoardView` | Read-only PMC board summary (Jira REST, cached) |
| ci-status.js / ci_status.json | `CIStatusView` | Repo checks, pass/fail badges |
| memory.html / memory.json | `MemoryHomeView` | Entry to Memory App (PMC-428) |
| bookmarks, bookmark-manager | `BookmarksView` | List, search, favorites (favorites_store) |
| comms deck (piano-man) | `CommsView` | Messages/briefings inbox, read-only |
| sickbay deck | `SickbayView` | Wellness, meds reminders (links to caregiver schedules) |
| engineering deck | `EngineeringView` | Projects list, SQL/schema status, read-only |
| science deck | `ScienceView` | Thesis (PMC-429) and research notes |
| security deck | `SecurityView` | Alerts, credential-rotation checklist (PMC-407/408), no secrets shown |
| templates / docs | `DocsView` | Markdown reader (public docs only) |
| pcs-dashboard, crossroads, counselor-console | `DashboardsView` | Grouped tiles |
| legal.html | `LegalView` | Privacy, terms, licenses (Inter OFL) |
| resume (public, non-TTS) | `ResumeView` | PDF viewer, Rated E |
| Help Now | `HelpNowButton` (global overlay) | Works signed-in or out |
| Settings | `SettingsView` | Account, sign out, accessibility, offline cache, caregiver role |

## 3. Navigation
- Root: `NavigationStack` with `DeckRouter`; Elevator opens from a persistent toolbar button and lists all public/assigned decks with current-deck indicator.
- Deep links and Universal Links; unauthenticated deep link → sign in → return to target.
- State restoration of last deck; back stack never reveals private pages after sign-out.

## 4. Data
- Models: Deck, Task, CIRun, BoardIssue, Bookmark, MemoryEntry, Person, Schedule, Medication, Alert.
- Sources: bundled JSON seeds, hub API (via Tailscale when available), GitHub REST (CI), Jira REST (board). All read-only in v1 except Memory App and bookmarks.
- Storage: SwiftData (iOS 17) or Core Data fallback for iOS 16; tokens in Keychain only; file protection Complete.

## 5. Offline
- Cache-first repository layer; last-synced timestamp banner; queued writes with retry; conflict = last-writer-wins plus caregiver review for memory data.
- Help Now and Memory App daily orientation work fully offline.

## 6. Sign-in (consumes auth branch, no duplicate code)
- Sign in with Apple (ASAuthorization), Google & GitHub via ASWebAuthenticationSession + PKCE.
- 12-hour session, Keychain tokens, sign-out clears tokens/caches, "You're signed out." Roles: Captain, Caregiver, Viewer.
- Covers TC-AUTH-01..20.

## 7. Help Now
- Always-visible button (header + lock-screen widget later); one tap → call/text emergency contact, show location, medical ID summary; confirmation to avoid accidental calls; works offline and signed out.

## 8. Accessibility
- VoiceOver labels/hints/traits and logical order; Dynamic Type up to AX5 and 200% with no truncation of critical text; Reduce Motion disables splash/elevator animation; 44×44pt minimum targets; contrast ≥ 4.5:1; Voice Control names; haptics optional.

## 9. Memory App (epic PMC-428) and caregiver mode
- Screens: Today orientation (date, place, who's here), Life Story, People (photos+names), Routines, Medications, Reminders, Journal, Stage settings (early → moderate → Alzheimer's-ready), Help Now.
- Caregiver mode: role-gated; manage schedules (daily by stage, weekly, respite handoffs), med logs, handoff notes, alerts; caregiver name configurable (Maggie optional, pending Captain).
- Simplified UI per stage: fewer choices, larger type, voice prompts.

## 10. Thesis (PMC-429)
- App is the demonstration artifact; usage metrics are opt-in and anonymized.

## 11. Release path
1. Local Xcode builds + unit/UI tests (XCTest/XCUITest).
2. CI on GitHub Actions (macOS runner, free tier).
3. Internal build → **TestFlight only after the Captain explicitly approves.** No App Store submission, tags or merges without the Captain. Eve owns releases and tags.

## 12. Exclusions
- No Surrender/TTS content, no private decks, no secrets in app bundle. Public surfaces stay Rated E.

## 13. Tests
- 500 cases: /workspace/ios-test-cases-2026-10-14.csv (TC-IOS-001..500).
