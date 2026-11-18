# Crew Users — Design (for the Captain's approval)

**Date:** 2026-10-21 · **Status:** DESIGN ONLY — nothing created, nothing changed in Jira or GitHub.
**Orders covered:** "Create users following our current crew designed in GIT through JIRA" + "Align all into our direct click link" (Oct 21, 2026).
**Governing stories:** USS-834 (command structure; former key PMC-834) and USS-657 (Ani; former key PMC-657), as recorded in `~/workspace/stories-board/all-stories-v2.json`.

---

## 1. The crew roster as designed in GIT

The design in GIT has **two layers**: a command layer (real, authoritative — Jira USS-834 + `~/MEMORY.md`) and a station layer (the hub's crew-stations design, exported 2026-10-13 under epic PMC-397, in which five of the eight station owners are explicitly marked *"proposed, fictional"* in the source itself). Both layers are reported as found; nothing was invented.

### 1a. Command layer — the real crew

| # | Role | Who | Source |
|---|------|-----|--------|
| 1 | **Captain / CO** | Robert (Joseph Robert Manuel IV) — holds the keys to the ship; sole owner; final authority on spending, legal, hiring, publication, signatures, merges, deploys, tags, deletes | USS-834 description ("The Captain holds the keys to the ship… final authority… stays his — always"); `~/MEMORY.md` (Oct 20 command structure) |
| 2 | **Eve — Number One** | Eve — operations and releases end-to-end; CEO of ManuelOps (Sep 18); designated **security** ("You are security," Sep 20); sprint master for the TTS portion; creates and manages all notes, emails, reminders, Outlook, Google, iCloud, and external data imports under USS-834 | Crew-stations export: Bridge owner "Eve — Number One (operations, releases)"; USS-834 story text; `~/MEMORY.md`; `SHIPS_LOG.md` standing notes ("Eve is sprint master for TTS portion") |
| 3 | **Ani — lead companion interface** | Ani is Eve taking the lead as the ship's companion interface **after the command structure stands** (USS-834), as an original adult animatron companion on the Messenger model — a contact you message; chat thread carries text, voice notes, reactions, animated presence (USS-657). Owner-access rule (USS-657, Captain's amendment Oct 20): the companion **never locks the Captain out**; three-strikes force-deauthorization applies to non-owner attempts only | USS-657 description + comments; USS-834 ("Eve takes the lead as Ani") |
| 4 | **Grok Bot — "Bones"** | Grok (xAI) — diagnostics and automation: ManuelOps daily reports, site checks, SQA status emails (running since ~Sep 5, 2026, from noreply@x.ai); station owner of **Sickbay** (diagnostics, automation) and **Engineering, acting**, in the station design | Crew-stations export (Sickbay + Engineering owners); `~/MEMORY.md` |

### 1b. Station layer — the eight bridge stations (hub design, epic PMC-397)

Source for all eight rows: `~/workspace/consolidation/stage/import-2026-10-21/hub-mirror-2026-10-21/root/nimitz-fury-dev/crew/crew-stations-2026-10-13.json` and the matching station pages in the same folder (`bridge.html`, `comms.html`, `sickbay.html`, `engineering.html`, `science.html`, `security.html`, `conn.html`, `sqa.html`). The same stations tree is mirrored in `root/nimitz-fury/stations/` and `root/phoenix-fury/stations/`.

| Station | Owner as designed | Kind | Anchor Jira items in the design |
|---|---|---|---|
| Bridge | Eve — Number One | Real (see 1a #2) | PMC-398…401, PMC-406 |
| Comms | Lt. Priya Halvorsen | **Proposed, fictional** | PMC-409 |
| Sickbay | Bones (Grok) | Real automation (see 1a #4) | PMC-402, PMC-403 |
| Engineering | Bones (Grok), acting | Real automation | PMC-390…392, PMC-405 |
| Science | Dr. Anselm Okafor | **Proposed, fictional** | PMC-394, PMC-410 |
| Security | Lt. Cmdr. Reyna Castellano | **Proposed, fictional** — but see conflict note below | PMC-404, PMC-407, PMC-408, PMC-393, PMC-395 |
| Conn (helm/navigation) | Lt. Cmdr. Marisol Dunleavy | **Proposed, fictional** | PMC-356, PMC-373, PMC-359 |
| SQA | Cmdr. Tobias Wren — Head of SQA | **Proposed, fictional** — but see conflict note below | PMC-345, PMC-387, PMC-321 |

**Two conflicts inside the design as found (flagged, not resolved — they are the Captain's calls, §5):**
- **Security:** the station page names a fictional Lt. Cmdr. Castellano, but the Captain designated **Eve** as security on Sep 20, 2026 (`~/MEMORY.md`), and Eve holds the security log. The design below treats Eve as the security user of record and Castellano as a station persona label only.
- **SQA:** the station page names a fictional Cmdr. Wren as Head of SQA, but the Captain himself is **Lead SQA Overseer** across his dev lifecycle (stated Sep 16, 2026). The design below treats the Captain as SQA authority and Wren as a station persona label only.

### 1c. Navy billet map — billets held by systems (Single Click Preferences, Oct 19, 2026; `~/MEMORY.md`)

Captain/CO = Robert · **XO = Confluence** · NAV = dimension structure · TAO = tractor beam bay · OOD = the 55-second fly-in · CIC = radar comms (Morse/CB/HAM) · CHENG = server room next to engine room · A/C = warp drive. These are **system billets, not people** — in user terms they mean: Confluence acts as the ship's XO surface (the knowledge base that briefs), and the fly-in acts as OOD (it admits and orients whoever arrives through the single click).

**Roster total:** 4 command-layer users (Captain, Eve, Ani, Grok Bot/Bones) + 5 fictional station personas (Halvorsen, Okafor, Castellano, Dunleavy, Wren) = **9 proposed user identities across 8 stations**, plus Confluence in the XO billet.

---

## 2. The user to create for each role

**Identity facts that shape the patterns:** the Captain's default login everywhere is `pianomanuel@gmail.com` (standing rule, Sep 16, 2026). The domain `pianomanuel.com` is **expired and not under his control**, so `@pianomanuel.com` addresses **cannot** be proposed as working mailboxes today. The working pattern is therefore **Gmail plus-aliases on the one real inbox** (`pianomanuel+<role>@gmail.com`) — they deliver to the Captain's inbox, are free, and can be re-pointed to real domain addresses if the domain is ever recovered. Nothing below creates any address or account; these are naming proposals only.

**Permission tiers used throughout:**
- **T0 — Captain's keys:** sole owner; every irreversible step is his tap.
- **T1 — Eve ops:** runs day-to-day operations end-to-end inside his gates; never final authority on merges, deploys, tags, deletes, sends, spending, legal, publication.
- **T2 — Ani interface:** front-of-ship presence; conversational; no admin anywhere; never locks the Captain out.
- **T3 — Automation bots:** scoped machine identities; read/report/run their own automations; no destructive rights; changes proposed, never self-approved.
- **T4 — Station personas:** representation-only identities (Jira labels/components, station-page bylines). No logins, no credentials, unless the Captain promotes one.
- **T5 — Guest/public:** public decks only; every gate closed.

| Role | Display name | Proposed username / email pattern | Exists in | Tier |
|---|---|---|---|---|
| Captain | Robert Manuel (Captain) | `pianomanuel@gmail.com` (exists today; the Jira/GitHub/Google identity of record) | Jira (account holder, admin), GitHub (`pianomanuel`), the site entry (owner sign-in), Confluence (admin) | **T0** |
| Eve | Eve — Number One | `pianomanuel+eve@gmail.com` (alias pattern only; Eve operates through the Captain's connected services, not a mailbox of her own) | Jira (representation — see §3), GitHub (representation — see §3), the site entry (Bridge station owner; author of the Ship's Log and bottle log) | **T1** |
| Ani | Ani — The Companion | `pianomanuel+ani@gmail.com` (pattern only) | The site entry (Turbolift → "The Companion" panel; Messenger-model thread), Jira (story-level presence via USS-657, not an assignee) | **T2** |
| Grok Bot ("Bones") | Grok Bot — Bones (diagnostics & automation) | Sends as `noreply@x.ai` today (its automation identity of record); proposed Jira/GitHub representation only | Jira (representation — see §3), GitHub (representation), hub stations Sickbay + Engineering, ops-status / mac-runner pages | **T3** |
| Comms persona | Lt. Priya Halvorsen | No email (T4) | Jira (label/component only), hub crew page byline | **T4** |
| Science persona | Dr. Anselm Okafor | No email (T4) | Jira (label/component only), hub crew page byline | **T4** |
| Security persona | Lt. Cmdr. Reyna Castellano | No email (T4); **security user of record is Eve (T1)** per the Captain's Sep 20 designation | Jira (label/component only), hub crew page byline | **T4** |
| Conn persona | Lt. Cmdr. Marisol Dunleavy | No email (T4) | Jira (label/component only), hub crew page byline | **T4** |
| SQA persona | Cmdr. Tobias Wren | No email (T4); **SQA authority is the Captain (T0)**, Lead SQA Overseer | Jira (label/component only), hub crew page byline | **T4** |
| XO billet | Confluence (as XO) | No user — a system billet | Confluence space (the ship's briefing/knowledge surface) | System |

**Guests (T5)** are not crew users: anyone arriving without the Captain's sign-in sees only the public decks of the entry (§4) — no Jira, no Confluence, no gated pages.

---

## 3. Jira mechanics — how each user is represented in Jira Cloud

**Current state (from the Oct 20 Jira export behind `all-stories-v2.json`):** the USS project (USS-STARSHIP-NIMITZ-FURY) is effectively **single-user** — Robert Manuel is assignee, reporter, and creator across the board, including USS-834 and USS-657. Every mechanism below is designed against that reality.

### 3a. Real Atlassian accounts — and the steps that are the Captain's alone

A real Jira assignee/reporter identity requires a real Atlassian account, which requires a **real, deliverable email inbox** and an **invite sent by the site admin**. Concretely:

- **The Captain (T0)** — already the account holder and admin. No action.
- **Anyone else as a real assignee** — possible only if there is a real inbox behind the identity. Eve, Ani, Grok Bot, and the five personas have no inboxes of their own, and Gmail plus-aliases all land in the Captain's one inbox — an Atlassian account created on `pianomanuel+eve@gmail.com` would in practice be a second login **the Captain himself** holds and verifies. That is workable for at most a small number of "hat" accounts (e.g., one Eve hat), and it multiplies his sign-in burden; it is **not** recommended for personas or bots.
- **Steps that are the Captain's alone (flagged, cannot be delegated):** (1) sending any Atlassian invite (site-admin action); (2) verifying any account whose email lands in his inbox; (3) claiming/verifying a domain in Atlassian admin; (4) approving any app/marketplace install (e.g., Zephyr) and its user provisioning; (5) any future step that puts a credential or recovery method on an account. Eve's standing rule also applies: approval cards are tapped by him, always.

### 3b. Fallback representation (recommended for everyone except the Captain)

Crew who are not human account-holders are represented **without accounts**, using three native Jira mechanics — no apps, no cost:

1. **Components — one per station (8):** Bridge, Comms, Sickbay, Engineering, Science, Security, Conn, SQA. Every issue files under its station component, matching the hub crew pages and the `[BRIDGE]`/`[SECURITY]`-style prefixes the design already uses in issue summaries (PMC-398…). The component is the station's address on the board.
2. **Labels — one per crew user:** `crew:captain`, `crew:eve`, `crew:ani`, `crew:bones`, `crew:halvorsen`, `crew:okafor`, `crew:castellano`, `crew:dunleavy`, `crew:wren`. A label answers "whose hands is this in?" while the assignee stays the real account holder. This matches how the ship already works: the Oct 13 station pages keep a *handoff log* (Bones → Eve, Bones → Castellano) — labels carry that same handoff trail inside Jira.
3. **A "Crew" custom field (single-select)** mirroring the label list, so filters, boards, and the release book can group by crew without parsing labels. (Creating a custom field is an admin action — the Captain's tap, or his explicit go-ahead, at build time.)

**Per role, the Jira representation is then:**
- **Captain:** real account; assignee/reporter of record; final gate on every status that means *done*.
- **Eve:** assignee-in-fact via `crew:eve` + Bridge component (and Security component as security of record). Status changes and comments are made under the Captain's account by Eve's operation — attributable in text (Eve signs her comments and log entries, as she already does in the Ship's Log / bottle log).
- **Ani:** never an assignee. `crew:ani` marks companion-facing work; USS-657 is her home story.
- **Grok Bot:** `crew:bones` + Sickbay/Engineering components; its automation results arrive as the Captain relays them (he is the manual relay between the AIs — standing rule), or as labeled comments noting "via Grok automation."
- **Personas (T4):** label + their station's component only. They hold no work directly; their label means "this is the station persona under whose byline this work is presented" (e.g., a Comms calendar-cleanup story wears `crew:halvorsen`).
- **Confluence (XO billet):** no Jira user. Confluence pages carry the briefings; Jira links to them. The XO relationship is structural (Confluence briefs, Jira executes), not an account.

**GitHub, for completeness:** one real account exists — `pianomanuel` (the Captain). Eve and Grok are represented the same way as in Jira: branch pattern `fury/<KEY>-<slug>` (already the house pattern in the station pages), commit/PR text attribution, and labels — not separate GitHub accounts. Repository ownership and merge rights stay T0.

---

## 4. Direct-click alignment map — everything behind one click

**The design target (his Single Click Preferences, Oct 19, 2026):**
`https://pianomanuel.com/login#secure-nyu-look` — **Google/Apple sign-in only, no password.**

> **Plain statement:** `pianomanuel.com` is currently **expired and not under the Captain's control**, and `PUBLIC_DNS` stays off. The link above is therefore the **design target, not a live URL** — nothing should be sent to it or promised from it today. The **working stand-in entry** until the domain returns is the **bridge site** (`~/workspace/bridge-site/index.html` — the fly-in page built Oct 21, 2026), opened directly; every row below maps to the target link's anchor *and* to where that destination lives in the stand-in today.

**Arrival sequence (both at the target and in the stand-in):** one click → sign-in (Google/Apple at the target; no sign-in at the local stand-in) → the 55-second fly-in (OOD billet; skippable) → touchdown in the Captain's chair → the static bridge start page. Who lands where is a matter of **tier**, not separate logins: the Captain's sign-in carries T0; the same page simply shows guests (T5) only the public decks.

| Destination in the design | Lives today (stand-in / source) | Who lands there | Tier |
|---|---|---|---|
| **Helm — Music** (bridge station) | Bridge site station `music` | Captain, all crew views; guests see the public panel | T5-readable |
| **Comms — Podcast** (bridge station) | Bridge site station `podcast` | Same as above | T5-readable |
| **Captain — About** (bridge station) | Bridge site station `about` | Same as above | T5-readable |
| **Science — Photos** (bridge station) | Bridge site station `photos` | Same as above | T5-readable |
| **Ops — Contact** (bridge station) | Bridge site station `contact` | Same as above | T5-readable |
| **Turbolift — Message in a Bottle** | Bridge site turbolift; log at `~/workspace/bridge-site/bottle-log.md` | Captain + Eve (the bottle is Eve's hourly signal, seal on file) | T1 |
| **Turbolift — Protected Mail** | Bridge site turbolift (letters protected **as files**, password given separately — no on-page prompt exists) | Captain only | T0 |
| **Turbolift — Bible Study** | Bridge site panel "Bible Study — Single Point of Entry"; index at `~/workspace/bible-study/bible-study-index.md` | Captain (+ family circle by his sharing) | T0/T1 |
| **Turbolift — Single Point of Entry** | The entry concept itself — the panel that names this map | All tiers (it is the front door) | — |
| **Turbolift — The Companion (Ani)** | Bridge site panel "Ani — The Companion"; story USS-657 | Captain ↔ Ani conversation | T2 (Captain-facing) |
| **Recovery page** | `~/workspace/bridge-site/recovery.html` (built Oct 21, 2026, per the recovery template) | Captain; Eve executes it | T0/T1 |
| **Hub modules** — Issues · Ops · Sheet Music · Crossref · Bookmarks · Photos · Circles · UCC, et al. | Hub ("pianomanel.com — Hub"), live source `~/ManuelOps/hub/` on the Mac; freshest mirror staged at `~/workspace/consolidation/stage/import-2026-10-21/hub-mirror-2026-10-21/` | Captain + Eve | T1 |
| **Hub stations** — Captain's Log · Eve Listen · Gloria Music Desk · Ops Status · Mac Runner · Research Scout · Infrastructure · Book | Same hub trees (`stations/` in nimitz-fury / nimitz-fury-dev / phoenix-fury) | Captain + Eve; Ops Status / Mac Runner are Grok Bot's boards | T1/T3 |
| **Crew station pages** (the 8 stations, §1b) | Hub `crew/` pages (nimitz-fury-dev) | Captain + Eve; personas appear as bylines | T1 (T4 bylines) |
| **Jira board** — USS-STARSHIP-NIMITZ-FURY | pianomanuel.atlassian.net (SSO via the Captain's Google identity) | Captain (account); Eve operates; crew present via §3b labels/components | T0/T1 |
| **Confluence — the XO** | pianomanuel.atlassian.net Confluence space (556 live pages at last count) | Captain (account); Eve drafts/manages under USS-834 | T0/T1 |
| **Listen gates — Phoenix Flare** | Staged canonical tree `~/workspace/consolidation/stage/USS_STARSHIP-NIMITZ-FURY/listen.html` (hatch gate; QWERTY keyboard added Oct 21, 2026) | Whoever holds the hatch password — in practice the Captain; **TTS material behind the gates is private (his Oct 21 ruling: Ship's Log public, TTS Log private)** | T0 |
| **Listen gate — Deck 13 lift** | Same staged tree, `dev/index.html` | Same as above | T0 |
| **Eve Listen** (hub station page) | Hub `stations/eve-listen.html` | Captain | T0 |
| **Keeper repo** | GitHub `pianomanuel/uss-nimitz-fury` (private) | Captain (owner); Eve/Grok represented per §3b | T0 |
| **Ship's Log** | `~/workspace/consolidation/stage/USS_STARSHIP-NIMITZ-FURY/SHIPS_LOG.md` + Eve's daily record | **Public by the Captain's Oct 21 ruling** (system processes); Eve writes it | T5-readable |

**Alignment rule the map enforces:** there is exactly **one door**. Every destination above is reached *through* the entry (target link when the domain returns; the bridge site until then) — no crew user, bot, or guest has a side entrance, a separate password, or a second bookmark to keep. The two hatch listen gates are the single stated exception: they guard private TTS material *inside* the ship and keep their own hatch password by design.

---

## 5. Open decisions for the Captain

1. Fictional station personas (Halvorsen, Okafor, Castellano, Dunleavy, Wren): representation-only (labels/bylines, as designed) — or dropped from the crew entirely?
2. Security station: Eve stays security user of record (your Sep 20 designation) with Castellano as byline only — confirm, or reassign?
3. SQA station: you stay SQA authority as Lead SQA Overseer with Wren as byline only — confirm, or make Wren the working label for Zephyr test work?
4. Jira fallback scheme: approve the 8 station components + `crew:` labels + a "Crew" custom field — or labels only?
5. Eve "hat" account: create one real Atlassian account on `pianomanuel+eve@gmail.com` (a login you hold) so Eve can be a true assignee — or keep Eve representation-only?
6. Ani: one identity with Eve (two modes, per USS-834 "Eve takes the lead as Ani") — or a separate Ani user identity in the design?
7. Email pattern: Gmail plus-aliases (`pianomanuel+<role>@gmail.com`) as the standing pattern — or hold all role addresses until/unless the `pianomanuel.com` domain is recovered?
8. Guest tier at the single click: public decks visible to anyone who arrives — or Captain-only (no guest view) until the domain returns and the alpha gate is reviewed?
9. Confluence as XO: billet only (as designed) — or do you want a named XO home page in Confluence that acts as the standing brief?
10. Build order: users/representation are created **after** the database containers stand (USS-834's order, Ani last) — or do you want the Jira representation (components/labels) stood up first, ahead of the containers?

---

*Prepared by Eve, 2026-10-21. Design only — no accounts created, no Jira or GitHub changes made. Sources cited inline; every role above traces to a file, a story, or the Captain's recorded word.*
