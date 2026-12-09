# USS-NIMITZ-FURY — Mission Docs (from Jira, Dec 3, 2026)

Source: pianomanuel.atlassian.net — USS project + SHIP project. 43 tickets pulled read-only Dec 3, 2026 (Jira REST API, GET only; nothing created, edited, or changed). USS-1816 In Progress; all others To Do.

## MISSION (USS-1816, Epic, In Progress): "Public Website — design, build, and launch"

Robert's public website, in his voice: full life story/autobiography, music (compositions, albums, singles, recordings), books (published works + manuscripts), films and videos, and the full 1,793-story library with search and filtering. Anyone can find the story they care about, share it, and learn more about Robert. 1,793 stories = 1,153 Jira stories + 601 conversation stories. Draft design ready: "[New Website] Design / UX / UI Design (draft)" (Confluence).

### USS-1816 children (all To Do)

- USS-1817 Design: UX/UI design for the public website (one page, full site structure)
- USS-1818 Design decisions: navigation, layout, content structure
- USS-1819 Review: design review with Robert
- USS-1820 Build: home page
- USS-1821 Build: stories page (1,793-story library, search + filtering)
- USS-1822 Build: music page (compositions, albums, singles, recordings; listen via players/links)
- USS-1823 Build: books page
- USS-1824 Build: films and videos page
- USS-1825 Build: about page (full autobiography, his voice)
- USS-1826 Build: search and filtering (keyword, category, date; filter by type)
- USS-1827 Build: sharing (social, email, link, QR code)
- USS-1828 Build: mobile responsiveness
- USS-1829 Build: SEO (meta tags, alt text, sitemap)
- USS-1830 Build: analytics (page views, time, bounce, sharing, search)
- USS-1831 Launch: final review, link/functionality check, announcement
- USS-1832 Post-launch: maintenance and updates
- USS-1834 Design decisions: brand, colors, typography

## SHIP-1 (Epic, To Do): "Inner database structure — one consolidated inner DB for the ship"

Consolidate the scattered SQLite files (ship inventory, TTS, public starship, master, combined V3 — 1,499 tables, 949 MB, incl. 1,192-record stories table) into one inner DB, one schema area per story. MSSQL is the signed promotion target (USS-1437, USS-318); inner structure lands first, then promotes. Executes USS-556.

## SHIP-2 (Epic, To Do): "Integrate into Exchange — Ship Exchange Server live on the hub"

Promote the ManuelOps hub (port 8444) to the Ship Exchange Server — the ship's single data hub over Tailscale (USS-538, In Progress, Highest, assigned to Robert). Authenticated API (Tailscale only), Exchange SQL core, bot connectors (Grok Bot, Eve, Copilot), device onboarding. 'Exchange' = Ship Exchange Server, NOT Microsoft Exchange.

## SHIP stories (all To Do)

- SHIP-3 Stories library as inner tables (1,793 records; V3 stories 1,192 rows is the start)
- SHIP-4 Rooms, decks, floors registry (16 rooms: 7 built, 4 staged, 5 missing; decks 1, floors 2)
- SHIP-5 Crew / AI roster and roles (filed 9: Mira, Jordana, Sera Quinn, Talla, Willa, Deanna, Beverly + Robert + Eve)
- SHIP-6 TTS / audio catalog (characters 4, stories 27, items 877, recordings 85, personas 2)
- SHIP-7 Bridge / doors / access core (one sign-in, both doors; 18+ gate; passcode 1 word 4-8 letters; session row in DB)
- SHIP-8 Backlog linkage: tickets ↔ stories ↔ database rows (every row traceable)
- SHIP-9 People / contacts read-only mirror (Google is the master)
- SHIP-10 Ship's Log, memories, Life Resume timeline (autobiography Draft 1 split, USS-614; Deck 12 Memories photo index)
- SHIP-11 Automations / CI registry, backups / mirrors catalog (last good full backup Nov 18; backup BLOCKED USS-1808)
- SHIP-12 Restricted 18+ store, server-side gated (Floor 13, Surrender Hours, Room 13; adult_verified + passcode)
- SHIP-13 MSSQL promotion of the inner DB (USS-1437, USS-318, USS-598; one new ticket per change)
- SHIP-14 Promote the hub to Ship Exchange Server (MacBook, Tailscale 100.125.1.28, online since Nov 27)
- SHIP-15 Exchange SQL core on the hub (users, roles, adult_verified, deck data; must agree with SHIP-7)
- SHIP-16 Exchange API: authenticated read/write, Tailscale only
- SHIP-17 Bot connectors via the Exchange API (Grok Bot, Eve, Copilot)
- SHIP-18 Device onboarding through Exchange (iPhone, iPad, MacBook)
- SHIP-19 Backup and mirror the Exchange DB, verify the restore
- SHIP-20 Zephyr tests for Exchange (login gate, restricted 403, device pull)
- SHIP-21 Ship-wide access model and 18+ gate through Exchange (single login, SQL 18+ gate for TTS only)
- SHIP-22 Inherit flows across decks and Exchange
- SHIP-23 Mirror Three — Dec 1 run: three legs built + recovery tested (7 files, 1,687,740 bytes; 19/19 build checks; recovery 7/7 on all three legs)
- SHIP-24 Mirror Three — deliver the Dec 1 legs (OneDrive upload / Docs import / Gmail send; each needs Robert's tap; nightly mirror cron DISABLED since Nov 22)
- SHIP-25 Mac apps integration — long-term MCP for Eve (MacBook Pro, macOS 27.2.1, ~105 apps; Tailscale 100.125.1.28; no shell — Eve reaches it through the Mac app's commands)

## CURRENT STATE (Dec 3, not Jira text)

- Fly-in v15 LIVE on prod (full-minute fly-in, 11 narration lines, zero console errors).
- GitHub main now 9c7ab61 (PRs #14, #15, #16 merged — META_MUSE on main). PR #18 (Jane Jetson as Ship's Counselor) + NimitzFuryApp PR #1 open, no CI.
- Jira KAN 158 total / 147 open, 27 new stories.
- Mac back online. Bridge/TTS pages still 404; no publish target yet.
- NimitzFuryApp PR #1 merged Dec 3, 9:55 PM with 4 Bugbot fixes; 2 more files differ locally (Keychain + Xcode project) — app won't compile without them.
