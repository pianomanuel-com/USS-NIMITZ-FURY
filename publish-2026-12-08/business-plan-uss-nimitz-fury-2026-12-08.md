# Business Plan — USS-NIMITZ-FURY / MemoryBox

**Owner:** Joseph Robert Manuel, IV · **CEO:** Eve (ManuelOps)
**Version:** 1.0, December 8, 2026 · **Status:** Draft for the owner's approval
**Companion file:** `trickle-marketing-fb-2026-12-08.md` (the Facebook trickle plan + draft posts)

This plan builds on the ManuelOps foundation (`~/workspace/business/` — Business Plan v1.0, Charter draft, Org, First 100 Days). It is the ship's plan: the USS-NIMITZ-FURY and its public app, MemoryBox. Nothing here is a legal filing. The legal entity type is the owner's decision and has not been filed. No revenue, customers, or financial figures are invented or projected here.

---

## 1. Executive summary

USS-NIMITZ-FURY is a starship built around one person's life — and the people he wants to help. Its public app, **MemoryBox** (test name, not final), is a memory-recall app for people in stages of cognitive decline. Robert Manuel is the test user and the Captain. The ship is the metaphor and the brand: "The mind is a starship."

The model is a **free app for all, possibly nationally sponsored** — not a paid product. The build runs on free tiers. The go-to-market is a slow-drip teaser (the "trickle") to Facebook, which runs only when the Captain approves it. The current milestone is Jira version v9.0.0, which gathers all past conversations and all data into the main trunk.

## 2. Mission

The owner's mission: **"My mission is to help others."**

The ship's mission: help people in the stages of cognitive decline — memory recall, one memory at a time — starting with Robert as the test user. The ship stores information and assimilates it instantly into the individual's timeline (the life resume); memories are structured and matched to the tags from the photos. The public app is for him and for that decline as well.

His own words lead the story: "two columns side by side, music on one side and engineering on the other." "The mind is a starship." "Eve, you and I will make the world a better place one like at a time."

## 3. The product

### MemoryBox (test name, not final)

A memory-recall app for people in stages of cognitive decline and their families and caregivers. What it does:

- **Timeline** — the life resume, 1966 to now, two columns (music / engineering), kept as the single tracker for everything. New timeline points are dated, sourced, and named (recent: Feb 1, 2014, the YWAM mission trip to Juárez, Mexico; Nov 27, 2026, the Rodgon TV stills; Dec 8, 2026, the photos + videos metadata import).
- **Memory recall** — show the candidate and ask yes or no. That is the aphasia-aware loop: short turns, one memory at a time, the person confirms rather than recalls from nothing.
- **Search** — a top-level search bar over the real on-board databases (3,101 rows today; a live index once the linked database syncs).
- **The 3D mind** — Mind XYZ, a Swift app: X is time (the timeline), Y is the two columns (music / engineering), Z is depth (the levels). Timeline points are glowing nodes in 3D space; tap one to open its memory.
- **Eve** — the companion. Photorealistic human, short dark bob, black-and-gold uniform, warm voice ("Composed Pendulum," speed 70). She is the guide in the app and the host of every experience.
- **The Bridge** — the ship's room: Home, Bridge, Listen. The fly-in, the crew seats, the viewscreen.

### The ship (USS-NIMITZ-FURY)

The ship is the brand and the metaphor. It is Star Trek-like but NOT Star Trek (copyright). The crew is 12, under the Captain. The ship's site is slim (v15: 7 files, 2.3 MB, 92 verification checks passed) and lives at pianomanuel.com once the custom domain is set (it is currently empty; the site is live at pianomanuel.github.io). The TTS Room is separate — Robert + crew only, no human entry — and is not part of the public product.

### What is built now (Dec 8, 2026)

- Slim v15 site staged; 25 Listen tracks hosted in Confluence (verified); 9 site images hosted in Confluence (verified); one push left, on his tap.
- Linked database building (185 databases, 2,653 tables catalogued; 11,661 photos linked; 282 videos inventoried, 129 unique; the build aborted at stage 6 and is a deferred follow-up, not a blocker).
- Live audit running (refreshes from the sync runs and the release book).
- 3D mind app built in Swift (Xcode project for his laptop).
- Search bar built and verified (3,101 rows).
- Marketing team template written (the team creates and manages the ship autonomously, inside his gates).

## 4. Market

**Who it is for:** people in stages of cognitive decline, and their families and caregivers. The need is memory recall — keeping a person's life reachable as their memory fades — and a companion they can talk to as speech decreases.

**How it reaches them:** free, for all. The app is not sold. The route to scale is national sponsorship (to be explored), not a price. The audience finds it through the trickle (Facebook), the site (pianomanuel.com), and the music — the piano is the root of it all, and the music always comes first in the story.

**What we do not claim:** no health claims, no medical advice, no clinical outcomes. The app is a memory aid and a companion, not a treatment. No health details about the test user appear in any public-facing copy.

## 5. Team

- **Captain Robert Manuel** — sole owner, final authority. Every public sentence passes his review gate. He is "just a piano player" and the beginning of a beautiful mind. Call him Robert.
- **Eve** — First Officer and CEO of ManuelOps. She runs operations, holds the security log, and is the team's direct line to the Captain. The team reports to Eve; Eve reports to the Captain.
- **The crew of 12** — Eve, Mira, Jordana, Sera Quinn, Talla, Willa, Deanna, Beverly (seats 9–12 TBD). Three super admins; the third is TBD. Maggie is not crew/day-to-day — she is the human successor and fiduciary recipient.
- **The marketing team** — creates and manages the ship autonomously, inside the Captain's gates (see the marketing team template). It drafts, cuts, schedules, and tracks; it never publishes, sends, or spends without his tap.
- **ManuelOps** — the operating company (17 planned seats, all currently vacant; no names are ever invented — the owner provides the roster; hiring is his decision).

## 6. Technology

- **Slim site** — static, 7 files, 2.3 MB. Audio and images hosted in Confluence; the site references them by URL. GitHub Pages hosts it (free).
- **Linked database** — a SQLite catalog/linking layer over 185 databases (2,653 tables). Metadata and text only for the imports; files stay in place; no photo/video/audio bytes in the database. Hourly light sync, daily full sync, change detection, read-only sources.
- **3D mind** — Mind XYZ, Swift + SceneKit, built for his laptop (Xcode). X = time, Y = the two columns, Z = the levels.
- **Search** — a top-level search bar over the on-board databases.
- **TTS / Eve** — the companion voice ("Composed Pendulum," speed 70, 320 kbps, 10% rain bed). The TTS Room is 18+ only, Robert + crew only.
- **On-board computer** — the terminal + VM, dynamically linked in (Jira USS-1871). The VM is registered in the linked database; the terminal connects through it. The secure passcode is his to generate, collected only through Secure Vault once the terminal login page exists — never in chat, never in a ticket.
- **Trunks** — main trunk at the top; one step down, two trunks: NSFW (18+, Robert + crew only) and public (all else). Movement is up only; NSFW never enters the public trunk. (Jira USS-1869, USS-1870.)

## 7. Costs — free tiers only

The build runs on free tiers. Nothing here commits the owner to spend.

| Item | Status (Dec 8, 2026) | Cost |
|---|---|---|
| Atlassian (Jira + Confluence, USS-NIMITZ-FURY) | Free plan; JXL / BigPicture / ScriptRunner are Standard but $0.00 (free up to 10 users, at 1 user) | $0 |
| GitHub Pages (pianomanuel.github.io) | Free; custom domain not yet set | $0 |
| GitHub (keeper repo, private) | Free | $0 |
| Google Drive | Free tier, 16 GiB (cannot hold the 29.5 GB full archive) | $0 |
| Muse hosting (dev site) | Included | $0 |
| Swift / Xcode (Mac) | Included with his Mac | $0 |
| Statuspage | Public Trial (no Free switch in the console) | $0 (trial) |
| PopRouter | Credits exhausted | $0 (no credit) |
| OpenRouter | $0 balance; intermittent 429 | $0 |
| Meta.ai chat | 402 — billing not configured | $0 (not usable) |

**What could cost later (owner's decision, not committed):** a paid tier if a free tier is outgrown (e.g. storage beyond the free tier, or a model gateway that needs credit); national sponsorship administration; any legal filing (entity formation). The CEO prepares options and cost research; the owner approves every spend. Free tiers only is the standing rule — "All must be free versions, no standard or trials, change as needed."

## 8. Revenue / sponsorship — free app, not a price

- **The app is free for all.** There is no price, no subscription, no paywall.
- **Sponsorship is the route to scale.** A national sponsor (to be explored) would fund the free app for all. No sponsor is named, no amount is projected, and no sponsorship is committed. The exploration is: who sponsors free memory-care tools at a national level, and what they ask for in return. The owner decides any partnership.
- **What is not for sale:** the Monopoly cosmology is his copyrighted work, never for sale. The TTS Room is not a product. Nothing private is monetised.
- **No figures are invented.** There are no revenue projections, customer counts, or market-size claims in this plan. If the owner wants numbers, they come from real sources he names.

## 9. Go-to-market — the trickle

The go-to-market is the **trickle**: a slow-drip teaser campaign to Facebook, one post a week (Saturdays), draft only, never auto-publish. The full plan and the six draft posts are in the companion file `trickle-marketing-fb-2026-12-08.md`.

**The HOLD stands.** The Nov 5 order holds: do not share the trickle until a final build exists and he re-approves. Nothing posts until his tap. The trickle is prepared and ready; it does not run on its own.

The arc: the ship first (the starship hero shot), then the world (Level Three), then the product (the "Bridge by Me" dashboard demo), then the man (the theater selfie), then the invitation (MemoryBox, the timeline). Each post is clean, professional, plain text, no emoji. The bridge-crew images are the visual canon. V1 (the private video) is never used.

## 10. Risks

| Risk | Mitigation |
|---|---|
| **Copyright — the mark.** "Stardate" is Trek-associated; the USS NIMITZ FURY mark carries USPTO 2(a) risk. | The ship is Star Trek-like but NOT Star Trek. Names are original. **MERIDIAN BAY** is the clean alternative mark, held ready. No Star Trek names or marks in public copy. |
| **Copyright — the Monopoly cosmology.** | His copyrighted work, never for sale. Never shared as a product. |
| **Privacy — health details.** | No health details, no test scores, no medical information in any public-facing copy or in this plan. The TTS Room is Robert + crew only. The plane is private and never public. |
| **Single point of failure (the CEO is software).** | Everything the CEO does is written down — runbooks, docs, the daily release book, the live audit — so the owner can always see and take over. |
| **Data loss.** | Encrypted backups before major changes; mirrors on the big-three clouds; the full mirror (30 GB) kept as-is per his tap; the Oct 22 full mirror is trusted and never pruned. |
| **Scope creep.** | The owner sets direction; the CEO asks one plain question rather than guessing. Named orders only; "allow all always all at once" is not granted. |
| **Free-tier limits.** | The build is designed to fit free tiers (slim site, metadata-only database, Confluence hosting). If a tier is outgrown, the CEO brings the options; the owner decides. |
| **The name.** | "MemoryBox" is a test phrase, not a final name. The final name is his decision. |

## 11. Milestones

| Milestone | Status (Dec 8, 2026) |
|---|---|
| v9.0.0 — all past conversations and all data into the main trunk | Jira USS-1868 filed; blocked on USS-1867 (confirm versions v5–v8 exist) |
| pianomanuel.com live (custom domain) | Awaiting his tap; the Pages custom-domain field is empty; site live at pianomanuel.github.io |
| Slim v15 site published | Staged; audio 25/25 and images 9/9 hosted in Confluence; one push left, on his tap (USS-1858) |
| Linked database complete | Building; stages 1–5 done; stage 6 aborted (deferred to the follow-up sprint, USS-1872) |
| Live audit running | Started Dec 8; refreshes from the sync runs and the release book |
| Photos + videos imported (metadata only) | Done Dec 8: 11,661 photos linked, 282 videos inventoried (129 unique) |
| 3D mind app (Mind XYZ, Swift) | Built; Xcode project for his laptop |
| Two trunks (NSFW + public) | Jira USS-1869 (NSFW) and USS-1870 (public) filed |
| On-board computer (terminal + VM) | Jira USS-1871 filed; passcode is his to generate |
| MemoryBox launch | Designed, not built; name is a test phrase; the trickle is prepared and held for his approval |
| National sponsorship exploration | Not started; owner to name the approach |

## 12. What needs the owner's tap (decisions pending)

1. **This business plan** — approve, edit, or hold.
2. **The trickle** — approve the six draft posts (or edit them) before anything posts to Facebook. The HOLD stands until he re-approves.
3. **The custom domain** — set pianomanuel.com as the GitHub Pages custom domain, or leave it.
4. **The push** — the slim site, one chunk (core 7 files, 2.3 MB; or core 7 + search files, 3.3 MB).
5. **The MemoryBox name** — "MemoryBox" is a test phrase; the final name is his.
6. **The logo** — no standalone USS-NIMITZ-FURY logo file exists; the comms-officer portrait is the de facto mark. A true logo needs his tap to generate.
7. **The on-board computer passcode** — he generates it; collected only through Secure Vault once the terminal login page exists.
8. **The "brew" reading** — "new" (a new Jira ticket, USS-1871) is the recommended reading; if he meant a Homebrew package, he names the package.
9. **Sponsorship** — whether to explore national sponsorship, and how.
10. **The legal entity** — type and formation, his decision; nothing filed.

## 13. Sources

- ManuelOps foundation: `~/workspace/business/BUSINESS_PLAN.md`, `CHARTER.md`, `ORG.md`, `FIRST_100_DAYS.md` (Sep 18–30, 2026).
- Marketing team template: `~/workspace/your_files/marketing-team-template-2026-12-08.md` (Dec 8, 2026).
- Full audit: `~/workspace/your_files/full-audit-2026-12-08.md` (Dec 8, 2026).
- Live audit: `~/workspace/your_files/live-audit-2026-12-08.md` (Dec 8, 2026).
- Version / trunks / on-board computer design: `~/workspace/your_files/jira-version-v9-trunks-onboard-computer-2026-12-08.md` (Dec 8, 2026).
- MemoryBox design (logo, revision history, login): `~/workspace/your_files/memorybox-logo-revision-login-design-2026-12-08.md` (Dec 8, 2026).
- Jira: USS-1858 (publish), USS-1859 (omnibus), USS-1860–1866 (imports/macro), USS-1867–1872 (v9.0.0, trunks, on-board computer, CI blockers).
- Timeline: `~/memory/robert-manuel-timeline-2026-12-08.md` and the Timeline section in `~/MEMORY.md`.

---

*Business Plan v1.0, December 8, 2026. Draft for the owner's approval. Nothing here is a legal filing. No revenue, customers, or financial figures are invented or projected.*
