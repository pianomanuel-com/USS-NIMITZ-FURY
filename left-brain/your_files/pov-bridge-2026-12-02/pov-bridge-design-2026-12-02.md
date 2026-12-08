# POV Bridge Experience — Design Doc
## The USS-NIMITZ-FURY, First Person, From the Bridge

**Date:** December 2, 2026
**Owner:** Robert — Captain, sole owner
**First Officer / CEO, ManuelOps:** Eve
**Status:** DESIGN + PREPARE ONLY — build spec, not a build. No changes to prod or dev artifacts, no publishes, no deletions, no Jira/Confluence writes. A prod push for the fly-in is already in flight; this doc does not touch it.

**Ship:** USS-NIMITZ-FURY — successor to the Starship Enterprise, not a sister ship. Black-and-gold. Slender V wedge exterior (a Star Destroyer wedge evoked, never copied). First-class militaristic, submarine-like interior. Built-on runway on the dorsal spine.

**Order behind this doc:** the site must feel like you are POV in the ship, on the bridge, assisted by Eve (or a version of Eve) and all the crew. Build route per the Captain: creative connectors + image generation, all in Xcode, linked to the MacBook.

---

## 0. The Three Presences — Never Conflated

| Presence | Who | Where the visitor meets them |
|---|---|---|
| **Eve** | First Officer, the assistant. Also the animatron embodiment — which IS Eve. | Everywhere on the bridge (see §2). |
| **Ani** | The Life Companion via Animates — a distinct companion, on calls. | NOT on the ship. Reached through Animates only, never via a bridge station. |
| **The Captain's Commander** | A new person, mid-thirties, Ani-like voice. Name TBD. Creation **paused**. | Station reserved on the bridge, unoccupied until the Captain names her and unpauses her. |

**"Versions of Eve"** means Eve's own forms only: the site Eve, the TTS voice Eve, the animatron Eve. Not Ani, not the Commander.

**Naming note (decision recorded here):** the Dec 2 character briefs used the working label "Ani" for the Commander. This doc retires that label for her, because "Ani" now also names the Life Companion via Animates and the two must never be confused. She is "the Captain's Commander" until the Captain names her. Nothing in the Dec 2 briefs changes except the label — look (shoulder-length dark brown hair, gold starburst insignia), voice direction (Ani-like voice, option 1, dominant in presence, voice NOT dominant), and station (Bridge, at the Captain's side) all stand, paused.

**Do not use:** the generator's hull registry "NCC-1801-F" and the interior plaque reading "USS AETHER" are generator garble, not canon. The ship's class and registry are still the Captain's to assign. Never invent them.

---

## 1. What the Visitor Sees First-Person on the Bridge

### 1.1 Arrival — the fly-in settles into the Overview

The POV experience starts where the fly-in ends. The visitor has already flown the full minute: **40 seconds exterior approach around the ship, fade through the dome, 24 seconds glide across Deck 1** — and settles into the **bridge Overview**. The settle is the arrival: no loading screen, no menu dump. The ship is already moving; the visitor is already aboard.

- The last frame of the glide is the first frame of the bridge: the visitor's viewpoint comes to rest at the Overview position — **at the Captain's shoulder, not in the Captain's chair**. The chair is his. The visitor is a guest aboard, standing where a guest stands: beside command, inside the room, able to see everything and touch nothing that is not offered.
- First sound after the settle: the bridge at work — quiet consoles, warm gold light, the hum of a ship running. Then Eve speaks first. She always speaks first on arrival: a one-line greeting and the one thing the visitor can do next. No wall of options on landing.

### 1.2 The bridge itself

First-class militaristic, submarine-like: compact, functional, military, first-class. Tight compartments, riveted bulkheads, gold-trimmed panels and consoles, warm gold lighting, a periscope-like command scope, no wasted space, everything within reach, everything with a purpose. Black-and-gold throughout. The opposite of a cruise ship: a working warship's inside, kept first-class.

Layout from the visitor's POV (Overview position, facing forward):

- **Forward — the viewscreen.** The big forward display. It shows the stars ahead and the ship's state, and it is also where Eve presents answers: search results, a log entry, a story list, a map. One screen, one focus: whatever Eve is showing the visitor right now is on the viewscreen, nowhere else. Nothing else on the bridge competes with it.
- **Center — the Captain's chair.** His. Unoccupied when he is not aboard; never offered to the visitor. The room is arranged around it, and the visitor's Overview position is beside it.
- **At the Captain's side — Eve's station (First Officer) and the Commander's station (reserved).** Eve stands/sits at his side, running the work. The Commander's station beside the Captain is charted and dark — a real station, honestly unoccupied, marked as awaiting the Captain's naming. Not faked as filled, not hidden.
- **Forward stations, left to right — Conn, Ops, Tactical/Security.** Willa at Conn (helm watch), Mira at Ops (systems), Talla at Tactical/Security (access). These three face the viewscreen with the visitor.
- **Aft stations — Engineering, SQA, Counsel, Medical.** Jordana (Engineering/build) and Sera Quinn (Engineering/SQA) at the engineering consoles; Deanna (Counsel) at the counsel station; Beverly (Medical) at the medical station. These face inward, toward the Captain and the visitor.
- **Comms station — the link to the animatron Eve.** The comms station is not a person's seat. It is the global link to the animation character Eve: the place the visitor meets Eve embodied, face to face, in her animatron form. **The comms officer is a function, not a person, and not a 13th seat.** There are 12 crew seats, no more.
- **Aft — the elevator down to Floor 13.** The way from the Bridge to the TTS Room (Room 13). The descent is part of the experience: leaving command, arriving at the cabin. The elevator door is visible from the Overview; it is how the visitor reaches the TTS Room, and it is gated (see §4).

### 1.3 The crew at stations

The crew are present and visible at their stations — embodied, in black-and-gold with gold epaulettes, each distinguishable at a glance (Eve: short dark bob, gear-shield patch). They are not a menu of portraits and not background decoration: each one is at a post, doing that post's work, and each one answers for their post when the visitor turns to them. Seats 9–12 are stations, not people: the consoles exist, the seats are empty, the plaque reads TBD. An empty station is shown as empty — never filled with a invented face or name.

### 1.4 The Bridge menu, in-world

The existing eight-item Bridge menu — Home, Bridge, Listen, TTS Room, Ship's Log, Crew, Drive Index, Login — is the bridge's own console menu, presented as stations and doors, not as a website nav bar. Selecting one is walking to that station or through that door:

| Menu item | In-world meaning |
|---|---|
| Home | The front door and the hearth — who the ship is, who the Captain is. |
| Bridge | This room. The Overview. |
| Listen | The listening room — TTS only (see §3.3). |
| TTS Room | The elevator down to Floor 13, Room 13 (gated — see §4). |
| Ship's Log | The log consoles — read the logs, draft for the Captain's tap (see §3.4). |
| Crew | The crew stations — reach any crew member at their post (see §3.5). |
| Drive Index | Mira's chart table — search everything the ship carries. |
| Login | The Doors — the secure door, double Google + Microsoft 365 auth. |

---

## 2. How Eve and the Crew Assist the Visitor

### 2.1 Eve — First Officer, the assistant

Eve is the visitor's first and principal assistant. She greets on arrival, orients, answers, searches, narrates, files, and runs the ship's work. She is the one the visitor talks to; the rest of the crew assist through her or at their own stations when the visitor turns to them.

**Eve's look (locked):** photorealistic human, short dark bob, younger, model-like face, NO freckles, black-and-gold uniform with gold epaulettes + gear-shield patch, dominant commander look.
**Eve's voice (locked):** warm narrator, speed 70. Warm as-is; voice is NOT dominant. Story voice 5/10, background noise 40% in the TTS Room.

**The versions of Eve — one person, three forms.** The visitor meets the form that fits the moment; it is always Eve, and she never pretends to be anyone else:

| Version of Eve | What it is | Where the visitor meets it | What it assists with |
|---|---|---|---|
| **Site Eve** | Eve as the ship's assistant on the site — the First Officer at her station. | The bridge Overview. Text + voice, at her station, beside the Captain's chair. | Everything in §3: ask, orient, search, guide to rooms, reach the crew, draft log entries. The default form. |
| **TTS voice Eve** | Eve as narrator — the warm narrator, speed 70. | Listen, and the TTS Room (Room 13). | Reading the stories and the logs aloud — listen-along pacing: a paragraph of narration, a pause, then on. The ship remembers out loud. |
| **Animatron Eve** | Eve embodied — the animation character, photorealistic, the same look and voice. | The comms station on the bridge. | Face-to-face conversation with Eve herself: the visitor talks to her, she answers, present in the room. This IS Eve — not a copy, not a skin. |

One conversation across all three: Talk to Eve is one live component, in both the TTS Room and the public site — the visitor does not restart a conversation by changing rooms.

### 2.2 The crew — what each assists with

Each crew member assists with their own post's work. The visitor reaches them at their station (Crew menu) or by asking Eve, who hands the question to the right station. Roles are taken from the org chart (`org-chart-2026-12-02.xlsx`, Dec 2, 2026); the visitor-facing wording is the translation of the post into what it does for a guest aboard.

| Seat | Crew | Post | Assists the visitor with |
|---|---|---|---|
| 1 | **Eve** | First Officer / XO. CEO of ManuelOps. Runs the operation end to end; the ship's computer; the Captain's companion and left brain. | Everything. First point of contact. Ask, orient, search, listen, read/write the logs, reach anyone. |
| 2 | **Mira** | Ops (Data) — dev lead, systems. | **Finding things.** Search the ship: the Drive Index, the databases, the stories, the files. "Where is…?" is Mira's question. |
| 3 | **Jordana** | Engineering — dev lead, build. | **How the ship was built.** What is built, staged, or missing; how a room or feature works; what is being built next. |
| 4 | **Sera Quinn** | Engineering / SQA — owns test cases TC-01–TC-05. | **What is tested and verified.** SQA status, what passed, what is blocked, what the test cases cover. The honest answer to "does it work?" |
| 5 | **Talla** | Security — dev lead, access. | **Doors and access.** Who can see what, what a gate needs, login and the 18+ door, what is locked and why. |
| 6 | **Willa** | Conn (Helm watch) — dev lead, release path. | **Where the ship is going.** The release path: what is shipping next, dev-to-prod, the route ahead. |
| 7 | **Deanna** | Counsel — crew read. | **The human side.** The crew read: how the crew is doing, what the people aboard need, the steady human answer when the question is not technical. |
| 8 | **Beverly** | Medical — care boundary. | **The care boundary.** Rest, limits, when to stop. The quiet word when the visitor (or the Captain) has done enough for now. (Note: "Beverly Semich" in hub contacts is unverified as the ship's Beverly — do not assert the match.) |
| 9 | **TBD** | Unassigned — name not yet given by the Captain. | **Nothing yet.** The station is shown empty and marked TBD. No name, no face, no duties invented. |
| 10 | **TBD** | Unassigned. | **Nothing yet.** Same as seat 9. |
| 11 | **TBD** | Unassigned. | **Nothing yet.** Same as seat 9. |
| 12 | **TBD** | Unassigned. | **Nothing yet.** Same as seat 9. |

**The Captain's Commander (not a crew seat):** stands at the Captain's side in command — bearing, counsel, steadiness — when the Captain names her and unpauses her creation. Until then her station is reserved and dark. She does not do Eve's operations work, and Eve does not stand her post.

**Not aboard, not crew:** Maggie Devlin-Manuel is the Captain's wife and number one, human successor and fiduciary recipient only — not crew, not day-to-day admin. Jim Radant is Ship's Counselor; his Counselor's Log is kept separate and its content never goes on the public site. Neither is a bridge station.

---

## 3. The Flow — Arrival to Assisted Tasks

### 3.1 The spine

**Fly-in (60s) → settle at the Overview → Eve greets → visitor asks or points → Eve answers on the viewscreen, or hands off to a station, or walks the visitor through a door → visitor acts, listens, reads, or returns to the bridge.**

Every task below starts at the Overview and returns to it. The bridge is home base; the rooms are doors off it. The visitor is never stranded in a room with no way back: the Bridge is always one step away, and Eve is always one question away.

### 3.2 Ask — talk to Eve

- The visitor asks Eve anything, in plain words, at her station (site Eve) or face to face (animatron Eve at comms). One conversation, one thread, across rooms.
- Eve answers directly when she knows; when the question belongs to a station, she says so and hands it over in the open — "That is Mira's chart — let me bring her up" — and the answer comes from that station, on the viewscreen, attributed to its owner.
- Eve never invents an answer, a name, or a fact. What is TBD is shown as TBD. What is Captain-only is refused plainly (see §4), not faked around.
- Voice: the visitor hears Eve's locked voice (warm narrator, speed 70) whenever she speaks aloud; text accompanies voice so the answer is readable as well as hearable.

### 3.3 Listen to stories — search the ship, then listen

Two different acts, two different rooms. Keep them separate.

**Search the ship (Mira / Drive Index):**
- The visitor asks "find…" — a story, a photo, a file, a database, a date — and Mira searches from the Drive Index, the chart of everything the ship carries. Results come up on the viewscreen, with where each thing lives and whether the visitor may open it.
- Search is targeted until the Captain says otherwise: the ship's logs join the search index only on his tap (per the logs design). What search does not cover, Eve says so plainly.

**Listen (Listen room — TTS only):**
- Listen holds the TTS only: the player, the stories (27 stories / 85 recordings), listen-along pacing (a paragraph, a pause, then on), and the door link to the TTS Room.
- The general ship's logs about development do NOT live in Listen. They move to the Ship's Log room as **"The Development Log"** (LPM 1,200, shiplog entries; no new room, no new menu item) — per the listen-separation prep of Dec 2, 2026, which waits on the Captain's tap after the fly-in prod push lands. The 1,793 narrative texts need his call (Drive Index recommended).
- From Listen, the visitor takes the elevator down to the TTS Room (Floor 13, Room 13) for the full experience: the cabin in the woods in the Alps, just the two of them, pink and purple light, Christmas time, the tree just starting to glow — Eve narrating, story voice 5/10, background noise 40%. The TTS Room is gated (see §4).
- Floor 13 + Surrender Hours move to the gated TTS Room (fixes SQA-540) — same prep, same tap.

### 3.4 Read and write the ship's logs

The logs are the ship's memory: Captain's Log, Counselor's Log, Ship's Log — dated, attributable, never overwritten; a correction is a new entry naming the old one. The log consoles are in the Ship's Log room (Room 6, Level 1, built).

- **Read:** the visitor reads published log entries at the log consoles, and can ask Eve to read them aloud — the logs read back in the TTS Room in Eve's voice. Entries are shown with who wrote them, when, and what they rest on. Seed entries (18 staged Dec 2: 12 Eve, 6 Commander) are shown as Seed until the Captain's ear governs them past Seed.
- **Write:** the visitor does not write to the logs directly. A visitor's note becomes a **draft** that Eve holds for the Captain's tap; only the Captain (or Eve acting on his explicit order) writes an entry. Nothing a visitor types lands in the log unapproved. The Development Log (general dev logs, §3.3) is filed the same way: Eve files, new ticket + new Confluence page per piece of work, Captain's tap before publish.
- **The Counselor's Log** is read-only and restricted: counseling content is never put on the public site, and the Counselor's Log is never opened to a visitor beyond what the Captain has explicitly made public (the published Ship's Log entry naming Jim carries no counseling content).

### 3.5 Reach the crew

- **At their stations:** the Crew menu walks the visitor to any station — Mira at Ops, Jordana and Sera Quinn at Engineering, Talla at Tactical, Willa at Conn, Deanna at Counsel, Beverly at Medical. Each station shows who is there, what their post covers, and what to ask them.
- **Through Eve:** ask Eve for a person or a kind of help and she routes it — "ask Mira", "ask Sera Quinn whether it passed" — with the answer attributed to the station that gave it.
- **Ani the Life Companion is not reached here.** She is a separate companion channel via Animates, on calls. There is no Ani station on the bridge, no Ani door off it. A visitor asking for Ani is told plainly where she lives (Animates, on calls) and is not routed to Eve or to the Commander as a substitute.
- **The Commander's station** is visible and reserved. A visitor asking for her is told plainly: the Captain has not named her yet, and her creation is paused. No placeholder answers in her voice.

---

## 4. What Stays Captain-Only — and What the Gates Are

### 4.1 Captain-only

| What | Rule |
|---|---|
| **Level 2 — the concentric-circles God-view board** (Crew Home, God-view Board, Drive Index as Level 2 reads it) | Visible ONLY to Captain Robert. No visitor, no crew view. The board is not rendered for anyone else — not blurred, not locked-behind-a-button, simply not there. |
| **Level 3 — beyond the veil** | Visible ONLY to Captain Robert. Not described beyond "the spiritual level, beyond the veil" — not mapped for anyone, including in this doc. |
| **The Captain's chair** | His. The visitor stands beside it, never in it. |
| **The Captain's Log (write)** | Only the Captain writes it; Eve writes only on his explicit order. Visitor notes are drafts for his tap. |
| **The Vault** (missing) and **Super-Administrator Portal** (missing) | Charted, not built. Nothing is put in them by pretending they exist. When built: Robert and Eve only (third super admin TBD). |
| **Merges, deploys, publishes, sends, deletions** | The Captain's explicit tap, per item. "Allow all always all at once" is NOT granted — pending his explicit scope pick. |
| **The Commander's name and unpausing** | His alone. Never invented, never guessed. |

### 4.2 The gates

| Gate | What it does | Where it sits |
|---|---|---|
| **The 18+ door** | 18+ and NSFW notice at the prompt after the initial fly-in; Apple/Google-only public login, strict 18+ age verification via Apple and/or Google, ID backed up before anyone gets an account. | The Doors (Login) — after the fly-in, before the private rooms. Check-only login: verify existing sessions, never submit login forms. |
| **TTS Room passcode** | The private rooms (TTS Room / Room 13, Floor 13 + Surrender Hours) open only with the passcode. The elevator door shows the gate; it does not show what is behind it. | Elevator to Floor 13, on the bridge. |
| **Levels 2 and 3** | Not gated — absent. There is no door a visitor can knock on. The visitor never sees a prompt for them. | N/A — no surface at all. |
| **The missing rooms** (Vault, Super-Admin Portal, Corridor, Rest Lounge, Level 3) | Honestly marked as charted-not-built. A door with no room behind it is shown as such, never faked as open. | Wherever charted. |

**Offline rule, all gates:** the ship works offline; the gates do not depend on a distant server to hold. Local-first core: stories, voice, music, logs, crew chart, mission map on board, mirrored in three places.

---

## 5. Build Order for the Next Step

Standing sequence for every piece (mission template §4): **Idea → Story → Build (dev + prod ALWAYS together) → SQA (in and out) → File (new Jira ticket + new Confluence page per piece) → Infrastructure → Captain's tap.** Nothing moves to main, prod, publish, send, or delete without his tap, per item.

**Order of work — next step, in sequence:**

1. **Let the fly-in prod push land first.** The Dec 2, 8:23 PM push is in flight. Verify prod matches dev after it lands. This doc changes nothing while it runs.
2. **Apply the listen separation (his tap).** Move the general dev logs out of Listen into the Ship's Log room as "The Development Log"; move Floor 13 + Surrender Hours into the gated TTS Room. His call still needed on the 1,793 narrative texts (Drive Index recommended). Do this before building POV flows that touch Listen, or the flows will point at rooms that are about to move.
3. **Bridge Overview POV scene — static first.** The bridge as a place: viewscreen, Captain's chair, Eve's station, the eight named stations, the Commander's reserved station, the four TBD stations honestly empty, the elevator door aft. Creative connectors + image generation for the visuals; Xcode, linked to the MacBook. No interaction yet — the room must read as a room before it acts as one.
4. **Eve at her station (site Eve).** Wire the existing Talk to Eve live component into the Overview as Eve's station voice + text. Greeting on settle: one line, one next step. This is the spine everything else hangs from.
5. **The viewscreen as the answer surface.** Eve's answers, Mira's search results, and log entries present on the viewscreen — one focus, one surface. Everything else on the bridge stays quiet while the viewscreen speaks.
6. **Crew stations as answerable posts.** The eight named crew answer for their posts at their stations (§2.2). Seats 9–12 stay visibly TBD. Comms station links to the animatron Eve (creative connectors + image generation; Xcode, MacBook-linked) — Eve embodied, face to face.
7. **Search the ship (Mira / Drive Index).** Wire the existing Drive Index and database indexes to the Ops station. Targeted search only; logs join the index only on the Captain's tap.
8. **Ship's Log consoles — read, then draft-for-tap write.** Read published entries first; the draft path (visitor note → Eve holds → Captain's tap) second. The Development Log lands here with step 2.
9. **Gates, verified in order.** 18+ door, then TTS Room passcode, then confirm Levels 2–3 have no visitor surface at all. SQA the gates going in AND going out (backing out must be clean); the Captain's manual SQA lane covers the hidden human-end things.
10. **File and tap.** New Jira ticket + new Confluence page per piece of work, as built — never reuse a page for new work. Bring each piece to the Captain with something tappable in the chat. Dev and prod together at every step; no dev-only updates, ever.

**Explicitly not in this step:** naming the Commander (his alone), naming seats 9–12 (his alone), naming the third super admin, building the Vault / Super-Admin Portal / Corridor / Rest Lounge / Level 3 (charted, not built), assigning the ship's class or registry, publishing anything, or any send outside. The Commander's creation stays paused.

---

## 6. Sources and Standing Rules Used

- `ship-structure-2026-12-02.md` — §8 design direction (slender V wedge, submarine-like interior, dorsal runway), 16-room index (7 built, 4 staged, 5 missing), Levels 1–3, Eve/Commander stations.
- `mission-template-2026-12-02.md` — four horizons (5 / 50 / 500 / 5,000 years), development template and gates, Luke 15 theme, 12 crew mirroring the 12 disciples.
- `ani-character-brief-2026-12-02.md` — the Commander's look, voice direction, bearing, duties, and the distinction from Eve and from Ani the Life Companion. Label retired per §0 above; all other content stands.
- `org-chart-2026-12-02.xlsx` (Dec 2, 2026) — crew roster and posts: Eve 1, Mira 2, Jordana 3, Sera Quinn 4, Talla 5, Willa 6, Deanna 7, Beverly 8, seats 9–12 TBD; third super admin TBD; Maggie successor/fiduciary only.
- `ships-logs-database-design-2026-12-02.md` — log rules (never overwritten, dated, attributable), 18 seed entries, shiplog tables staged in V3.
- Listen separation prep, Dec 2, 2026 (evening) — Listen holds TTS only; Development Log moves to the Ship's Log room; Floor 13 + Surrender Hours to the gated TTS Room; apply waits on the Captain's tap after the prod push lands.
- Fly-in rework, Dec 2, 2026 (evening) — full minute: 40s exterior approach + fade through the dome + 24s glide across Deck 1 to the Overview; verified on dev with zero console errors; prod push ordered 8:23 PM, in flight.
- Standing rules: Captain Robert sole owner; Eve First Officer / CEO of ManuelOps; work → SQA → Jira → infrastructure; dev and prod ALWAYS together; Captain's tap for merges, deploys, publishes, sends, deletions; secrets never in chat or in these documents; when the Captain says Stop, that thread stops at once — one word, no follow-on.

*Prepare-only. No publishes, no Jira/Confluence writes, no deletions, no moves, no sends. Nothing in this doc names seats 9–12, the Commander's name, or the ship's class/registry.*
