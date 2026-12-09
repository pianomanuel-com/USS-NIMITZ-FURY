# Jira Version v9.0.0 + Two Trunks + On-Board Computer — Design

**Date:** Dec 8, 2026 · **Status:** DESIGN + TICKET DRAFTS ONLY — nothing created, filed, pushed, published, or committed
**Order (Robert, Dec 8):** "Publish new major minor jira version include all past conversations and all data into the main trunk. One step down from main is two trunks. One for NSFW and one for all else and is public. Always kill or postpone ci blockers to a future new epic and sprint dynamically link in a new on board computer a terminal and vm and secure passcode. Prompt me for the secret. Also add the secret to add brew jira ticket embed."
**Standing rules applied:** "Every change goes through as a new ticket" (Nov 27). "Always update my USS-NIMITZ-FURY in the Atlassian account" (Dec 8). "Don't create more issues to block" (GitHub). No secret value anywhere in this file, in any ticket, or in chat — the passcode is Robert's to generate and is collected only through Secure Vault (see §4).

---

## 1. The Jira version — v9.0.0 (MAJOR)

### 1.1 Recommendation: MAJOR — v9.0.0, project USS

**Recommended version: `v9.0.0` (major), in the USS project.**

Why major, not minor (per the Dec 2 scheme in `jira-versioning-crew-2026-12-02.md` §1 — MAJOR = "a new build generation / breaking change to the live experience", MINOR = "a new feature set shipped to prod"):

1. **First-ever prod on the custom domain.** The site has never been live on pianomanuel.com. Publishing the slim v15 site to pianomanuel.com via GitHub Pages (USS-1858) is a new generation of the live experience, not a feature added to the existing one.
2. **MemoryBox is a new app generation.** The public memory-recall app (test name "MemoryBox") is a new app, not a feature on the existing site.
3. **The trunk restructure (§2) is a breaking change to the repo layout.** Main trunk + two second-level trunks (NSFW + public) replaces the Nov 22 three-trunk layout. That is a structural break.
4. **The on-board computer (§4) is a new system.** A terminal + VM formally linked in as the ship's computer is a new component, not a feature.

**Why not v8.1.0 (minor):** a minor would understate all four of the above. A minor says "same ship, new room." This is a new generation of the ship, a new app, a new repo layout, and a new system. The Dec 2 scheme's own example confirms the bar: the NSFW-only-on-passcode build "would have been a major" — and v8.0.0 *is* that build. v9.0.0 is the next generation after it.

**The alternative, recorded and rejected:** `v8.1.0` (minor) — rejected for the four reasons above. If Robert prefers a minor, that is a one-ticket re-numbering, not a rebuild — but the recommendation stands at v9.0.0.

### 1.2 What the version is (Jira mechanics)

- **Project:** USS (pianomanuel.atlassian.net). **Issue type:** Version (Fix Version / Affects Version). **Status on creation:** `Unreleased`. **Status on ship:** `Released` with a release date and the prod URL (https://pianomanuel.com) once verified live.
- **The TTS Room keeps its own counter.** The TTS Room artifact is on `v3.0.0` (its own counter, per the Dec 2 scheme). This version does not change the TTS Room's number. If the TTS Room gets a generation change later, that is `v4.0.0` (SHIP/USS as filed then) — not this version.
- **The Swift app keeps its own counter.** NimitzFuryApp is on `v1.0.0` (SHIP, Unreleased). Not this version.
- **Dev never gets its own version number.** Dev carries the next version with a `-dev` suffix in notes only (e.g. "v9.0.0-dev on dev server"). The version is only created in Jira when it ships to prod. One version list, one truth.
- **Precondition — the Dec 2 versions were drafts, never filed.** The versions v5.0.0–v8.0.0, TTS Room v3.0.0, and SHIP v1.0.0 were designed Dec 2 (tickets V-1, V-2, V-3) but **NOT filed** — they may not exist in Jira yet. Before v9.0.0 is created, the parent must confirm live whether v5.0.0–v8.0.0 exist; if they do not, they are created first (backdated Released, dates confirmed from the prod record) so v9.0.0 sits on a true sequence, not a gap. That is ticket T-0 (§6).

### 1.3 What "includes all past conversations and all data" means — concretely

"All past conversations and all data" is the version's **scope**. Concretely, it is these named sets, each with its source and its state at version time:

| Set | Source | Count / size (Dec 8) | State at v9.0.0 |
|---|---|---|---|
| **All past conversations** | Conversation import store `import-pipeline/conversations.sqlite3` | **13 conversations, 6,550 messages** (verified live Dec 8) | Included as a linked-DB table (`conversations` + `messages`). **Known gap:** the Oct 14–Dec 1 gap needs paging (recorded Dec 2, still open). The gap is named in the version, not hidden. |
| **Pigeon / mail threads** | Muse Mail (`myeve@muse.ai`) + Gmail (`pianomanuel@gmail.com`) pigeon threads | Pigeon thread `1396450353560997` + Captain's-update thread `4f93f7e7-a4c2-575e-927a-e4322f55c2c7` + others | Linked by reference (thread IDs) in the version. Not copied into Jira. |
| **All data — the linked DB** | `combined/combined-2026-12-08-linked.db` (new SQLite linked DB, build running Dec 8) | **185 unique DBs, 1,138.7 MB, 2,653 tables** cataloged; V3 is 954.2 MB / 1,524 tables (83.8%) | **Partially built — see §1.4.** Stages 1–5 done (28.8 MB). Stage 6+ in progress. |
| **All data — .md files** | All local `.md` under `~/workspace` | **9,462 found** by the build (9,450 counted Dec 8; count drifted as files changed) | In progress (stage 6) — see §1.4. |
| **All data — PDFs** | All local PDFs | **1,025 files, 1.8 GB** | Not yet imported (stage 7+). Metadata + extracted text only, never PDF bytes (quota). |
| **All data — documents** | `.docx/.doc/.txt/.rtf/.odt` | **1,432 files, 244 MB** | Not yet imported. Metadata + text only. |
| **All data — music** | `.mp3/.flac/.wav/.m4a/.aac/.ogg` | **3,717 files, 3.4 GB** | Not yet imported. Metadata + ID3 tags only, never audio bytes. |
| **All data — videos** | `.mp4/.mov/.mkv/.avi/.webm/.m4v` | **275 files, 16 GB** | Not yet imported. Metadata only, never video bytes. |
| **All data — created sites** | Muse spaces/artifacts | **48 created sites** | Not yet cataloged. Name, slug, URL, type. |
| **Timeline + life resume** | `~/memory/robert-manuel-timeline-2026-12-08.md` + 9-page Word doc `robert-manuel-timeline-lifetime-resume.docx` (emailed Dec 8) | 1966–2026, bracket questions open | Included (file + Word doc). The bracket questions stay open, not filled in. |
| **Stories** | Stories library + Surrender + TTS | **1,793-record library**; 601 Surrender stories; **41 TTS stories, 108 recordings, 1,024 items**; **25 Listen tracks** | Included (library + TTS counts verified Dec 8). |
| **The site** | Slim v15 site (`slim/`, 7 text files, 2.3 MB) + search bar (`search.js`, `search-index.json` 3,101 rows) | 92 verification checks pass; audio 25/25 Confluence URLs; images 9/9 Confluence URLs | Included. Push is one chunk, one tap (USS-1858). |
| **The 3D AI version** | `flyin.js` (Three.js r160 scene) + search bar + Talk to Eve | 3D bridge exists; search bar built + verified; Speak to Eve local-only today | Included as designed/built. Live AI answers blocked on gateways (PopRouter credits, OpenRouter 429s, Meta billing). |

### 1.4 Honest state — the linked DB build aborted (a blocker, not a version-blocker)

**The linked DB build is partially built and currently aborted.** Three runs Dec 8 (20:44, 20:47, 20:49 UTC):

- Run 1 (20:44) and Run 2 (20:47): aborted at **stage 4 (core_copy)** — "database src is locked" (DETACH DATABASE src failed).
- Run 3 (20:49): passed stages 4–5 (28.8 MB), then aborted at **stage 6 (.md import)** at md 500/9,462 — the file `/home/hatch/workspace/Root/All my Files Robert/sqa-backup-vv-report.md` vanished between the file listing and the stat (FileNotFoundError), and the exception handler's INSERT hit a FOREIGN KEY constraint failure.
- **The DB file exists** (`combined-2026-12-08-linked.db`, 30 MB, Dec 8 20:49): stages 1–5 done (catalog 185 DBs / 2,653 tables, cross-tags, LPM 1,200, small core tables ~30 MB, V3 content). Stage 6 (.md) aborted at 500/9,462. Stages 7+ (PDFs, documents, music, videos, sites, macro view, sync script, cron) **not done**.

**How v9.0.0 handles this (the version is not blocked by it):**
- v9.0.0 ships with the data that **is** built and verified at release time (stages 1–5, the conversation store, the timeline/stories, the slim site). The version's release notes name exactly what is in and what is not.
- The incomplete imports (stage 6 .md from 500/9,462 onward, plus PDFs, documents, music, videos, sites, macro view, sync script, cron) do **not** block the version. They become a **deferred follow-up** under the CI-blocker rule (§3): a future new Epic + Sprint, dynamically linked to v9.0.0. The build fix itself is small (skip files that vanish mid-run; make the stage-6 INSERT FK-safe) — but it is done in the follow-up, not by holding v9.0.0.
- **The version never claims data it does not have.** "Includes all past conversations and all data" is the version's *scope and target*, and the release notes record the verified state per set (§1.3). Anything not yet imported is a named follow-up, not a silent gap.

### 1.5 How the version is published into the main trunk

"Published into the main trunk" means the version's content is merged to and released from the **main trunk** (the keeper repo `pianomanuel/USS-NIMITZ-FURY`, branch `main`, currently at head `a60440e`):

1. **Create the version Unreleased** in Jira (USS, `v9.0.0`) — ticket T-1 (§6). Tag issues with it as Fix Version as they land (the version's scope: the publish, the linked DB, the trunks, the on-board computer, the MemoryBox combine).
2. **Content lands on main via the two trunks (§2).** Public-trunk content (slim site, stories, docs, MemoryBox) and NSFW-trunk content (TTS Room, Floor 13, NSFW stories) each merge UP to main through the gated path. Main is the merge point. No content is published to prod from a trunk — only from main.
3. **On Robert's tap, mark Released** with the release date and the prod URL (https://pianomanuel.com) once the site is verified live there. The release notes record the §1.3 table (what is in, what is a named follow-up).
4. **Archive the version it replaces (v8.0.0) only after v9.0.0 is verified live.** Old versions are archived, never deleted ("always retain everything created").
5. **The main trunk is the single source of truth.** After v9.0.0 releases, main holds the released state. Dev carries the *next* version with a `-dev` suffix only.

---

## 2. Trunk structure — main trunk, two trunks one step down

### 2.1 The hierarchy

```
main trunk  (keeper repo pianomanuel/USS-NIMITZ-FURY, branch `main`)
  ├── NSFW trunk      (branch `trunk/nsfw`)     — 18+ only, Robert + crew only
  │     ├── tts branch      (third level — the Nov 22 TTS trunk)
  │     └── floor-13 / surrender branches (third level, as needed)
  └── PUBLIC trunk    (branch `trunk/public`)   — all else, public
        ├── app branch      (third level — the Nov 22 app trunk)
        └── bridge branch   (third level — the Nov 22 non-TTS Bridge trunk)
```

**One step down from main are exactly TWO trunks.** That is the Dec 8 order, and it governs.

### 2.2 Reconciliation with the Nov 22 three-trunk order

The Nov 22 order was: "Master database off the Git trunk — main trunk + three trunks: app, TTS, non-TTS Bridge." The Dec 8 order refines it — it does not contradict it:

- The **three Nov 22 trunks become third-level branches** under the appropriate second-level trunk:
  - `app` → under the **PUBLIC** trunk (the app is public-facing; the MemoryBox app lives here).
  - `TTS` → under the **NSFW** trunk (the TTS Room, Floor 13, and NSFW TTS content are 18+ and Robert + crew only).
  - `non-TTS Bridge` → under the **PUBLIC** trunk (the Bridge, the public site, the stories are public).
- **Nothing is lost.** No Nov 22 trunk is deleted or renamed away; each is re-parented one level down. The mapping is recorded here so the re-parenting is explicit, not silent.
- **The master database** (V3 + the new linked DB) is "off the Git trunk" per the Nov 22 order — the databases are linked by reference from the trunks, not stored in them. The linked DB is the data layer for both trunks; it is not itself a trunk.

### 2.3 What lives in each trunk

| Trunk | Branch | Contents | Access |
|---|---|---|---|
| **Main trunk** | `main` | The merged, verified, released ship. Everything from both trunks, after it passes the gate. The single source of truth. The release point for v9.0.0. | Read: the team. Write/merge: Eve (as CEO) + Robert's tap per merge. Publish to prod: only from main, only on his tap. |
| **NSFW trunk** | `trunk/nsfw` | All 18+ content: the TTS Room, Floor 13 ("I Surrender"), Surrender Hours, the NSFW TTS stories (601 Surrender stories, the 38 works / 452.4 min NSFW scope), the NSFW voice work, and any 18+ material. The TTS Room passcode and the 18+ check live here. | **18+ only. Robert + crew only. No human entry.** Never published to the public site. Never served without the 18+ check + passcode + double Google+Microsoft auth. |
| **PUBLIC trunk** | `trunk/public` | All else (public): the public site (Home / Bridge / Listen), the stories library (1,793), the timeline / life resume, the MemoryBox app, the 3D bridge, the search bar, the docs, the org chart, the welcome package. This is what publishes to pianomanuel.com. | Public (18+ only for the MemoryBox door; the site itself is public). No NSFW material — ever. |

### 2.4 How content moves between the trunks

- **Direction is UP only.** Work happens on a second-level trunk (NSFW or public) or a third-level branch under it. When verified, it merges **UP** to main. Main is the merge point and the release point.
- **Nothing merges DOWN from main to a trunk** except by a fresh branch cut from main (to pick up a fix). A trunk is never "synced down" from main wholesale — that would contaminate it with the other trunk's content.
- **The hard gate — NSFW never enters the public trunk.** Before any public-trunk content publishes to pianomanuel.com, the SQA check verifies the public trunk contains **no NSFW material** (no 18+ stories, no Floor 13 content, no TTS Room door, no NSFW audio). If NSFW material is found in the public trunk, the publish is blocked and the material is moved to the NSFW trunk. This is a named SQA-700 check (Area A, publish) and it is enforced on every publish, not just v9.0.0.
- **The NSFW trunk never publishes to the public site.** Its content is served only behind the TTS Room door (Floor 13), to Robert + crew, after the 18+ check + passcode + double auth. The NSFW trunk merges to main so main holds the full ship, but main's NSFW content is gated at runtime — the public site never serves it without the gate.
- **The Pages repo publishes ONLY from the public trunk.** The publish target `pianomanuel/pianomanuel.github.io` (branch `USS-NIMITZ-FURY`) receives only the slim site built from public-trunk content. It never receives NSFW-trunk content. The slim site's audio (25 Confluence URLs) and images (9 Confluence URLs) are public-trunk assets.
- **Merge rule (standing):** three green builds + Eve, Muse, and Captain approval before any merge to main. "Merge and deploy at will" applied only to USS-1729 and is spent. Every merge to main is Robert's tap.

### 2.5 Branch naming (proposed, for the ticket)

- Main: `main` (exists, head `a60440e`).
- NSFW trunk: `trunk/nsfw` (new).
- Public trunk: `trunk/public` (new).
- Third-level: `trunk/nsfw/tts`, `trunk/public/app`, `trunk/public/bridge` (new, cut from their parent trunk).
- **Naming note:** the trunks are Git branches in the keeper repo, not Jira projects and not separate repos. One repo only (standing order). The "trunk" is a branch; the "main trunk" is the `main` branch.

---

## 3. CI blockers — kill or postpone to a future new Epic and Sprint

### 3.1 The standing rule (saved)

**"Always kill or postpone CI blockers to a future new epic and sprint — never block current work."** (Robert, Dec 8.)

This is now a standing rule. It governs every CI blocker from here on. A CI blocker is a failing check, a locked database, a missing file, a gate failure, or any condition that would otherwise stop the current sprint, version, or publish.

### 3.2 What "kill or postpone" means

- **Kill:** the blocker is not a real blocker — it is a stale check, a wrong expectation, or a condition that no longer applies. It is closed as "not a blocker" with the reason recorded. Killing is a decision, recorded on the ticket — not a silent deletion.
- **Postpone:** the blocker is real but it does not stop current work. It is moved to a **future new Epic and a future new Sprint** (§3.3). The current sprint/version ships without it. The blocker is a named follow-up, not a silent gap.

**Never:** a CI blocker never holds the current sprint, version, or publish hostage. If it cannot be fixed in the current sprint, it is postponed — not worked around, not silently dropped, and not allowed to block.

### 3.3 The future new Epic and Sprint — design

When a CI blocker is postponed, a **NEW Epic and a NEW Sprint are created in the future** for it, and the blocker is dynamically linked to both:

| Object | Naming | When created | Contents |
|---|---|---|---|
| **Future Epic** | `CI Blockers Deferred — v9.0.0` (one per release version; the version in the name is the version the blocker was deferred from) | Created when the first blocker of that release is postponed. | All CI blockers postponed from that release. Project USS, type Epic, Priority Highest, assignee Unassigned (Eve intended; picker does not list her — do not re-invite). Labels: `ci-blocker`, `deferred`, `feature-request` (if the blocker is a capability gap). |
| **Future Sprint** | `CI-Deferred v9.0.0` (one per release version, matching the Epic) | Created when the first blocker of that release is postponed. Scheduled **after** the current sprint. | The same blockers as the Epic, scheduled for the future sprint. The sprint is a real Jira sprint (USS project), with a start/end date after the current sprint's end. |

**Batching (recommended):** one deferred Epic + one deferred Sprint **per release version** (not one per blocker). All blockers postponed from v9.0.0 go into the same Epic + Sprint. This avoids epic/sprint sprawl (57 CI sprints already exist; a new epic per blocker would be unworkable). If Robert prefers one epic/sprint per blocker, that is his call — but the recommendation is per-release batching, and the ticket (§6, T-5) is written for per-release batching.

**The 57 CI sprints:** the 57 CI sprints (weekly cadence Dec 14, 2026 – Jan 16, 2028, lane rotation 7 × 8 + 1 closeout; CI-01 starts Dec 14) are the *execution* sprints. A deferred blocker is scheduled into the **next CI sprint that has capacity** after the current one, OR into the dedicated `CI-Deferred v9.0.0` sprint if the next CI sprint is full. The deferred sprint is a Jira sprint in its own right (not a CI sprint) — it is the follow-up vehicle. The two are linked, not confused: the CI sprints execute; the deferred sprint holds the postponed blockers.

### 3.4 The dynamic link

"Dynamic link" means the blocker, the version, the Epic, and the Sprint are linked in Jira so the trace is complete and the link is created **at deferral time** (not pre-created):

```
v9.0.0 (Version)
  └─ blocked by ─→ [blocker ticket]  (type Task or Bug, labels: ci-blocker, deferred)
                    ├─ parent ─→ [Future Epic: CI Blockers Deferred — v9.0.0]
                    ├─ Sprint ─→ [Future Sprint: CI-Deferred v9.0.0]
                    └─ relates to ─→ [the version's release ticket, T-1]
```

- The blocker ticket carries a `blocked` link to v9.0.0 (the version it blocked) and a `relates to` link to the release ticket (T-1).
- The blocker is **parented under** the future Epic (Epic link) and **assigned to** the future Sprint (Sprint field).
- The Epic and Sprint are created **when the first blocker is postponed** (dynamically, on demand) — they are not pre-created empty. If no blocker is ever postponed from a release, no deferred Epic/Sprint exists for it. That is the dynamic part.
- **The version's release notes link the deferred Epic/Sprint.** v9.0.0's release notes record: "Deferred to CI Blockers Deferred — v9.0.0 / CI-Deferred v9.0.0: [list of blocker keys]." The trace is: version → blocker → Epic → Sprint, in both directions.

### 3.5 The live example — the linked DB build abort (§1.4)

The linked DB build abort (stage 6, FK constraint on a vanished `.md` file, Dec 8 20:49) is the first blocker under this rule:

- **It is postponed, not a version-blocker.** v9.0.0 ships with stages 1–5 + the conversation store + the timeline/stories. The stage 6+ imports (`.md` from 500/9,462 onward, PDFs, documents, music, videos, sites, macro view, sync script, cron) are the follow-up.
- **Its ticket** is a Task, labels `ci-blocker`, `deferred`, with the abort details (stage 6, FK constraint, the vanished file path, the three run times). It is parented under `CI Blockers Deferred — v9.0.0` and assigned to `CI-Deferred v9.0.0`.
- **The fix** (skip files that vanish mid-run; make the stage-6 INSERT FK-safe) is done in the follow-up sprint, not by holding v9.0.0.
- This example is recorded in ticket T-5 (§6) as the first deferred blocker.

### 3.6 What the rule does NOT do

- It does not delete a blocker. "Kill" means close as "not a blocker" with the reason recorded — never a silent deletion.
- It does not hide a blocker. Every postponed blocker is a named ticket, linked to the version, the Epic, and the Sprint. The release notes list them.
- It does not apply to a security or access-control failure. A FAIL in SQA-700 Area F (TTS access control) halts the dependent work until cleared — that is a safety gate, not a CI blocker. The CI-blocker rule is for build/test/infra blockers, not for access-control failures.
- It does not override Robert's tap. A blocker is postponed by Eve (as CEO) under this standing rule; Robert can always pull it back into the current sprint with one word.

---

## 4. On-board computer — terminal + VM + secure passcode

### 4.1 What the on-board computer is

**The on-board computer is the ship's computer: a terminal + a VM.**

- **The VM** is this Linux virtual machine (the runtime) — the machine that runs Eve's work: the builds, the linked DB, the sync job, the search index, the site staging. It is the ship's computer in practice today. "Dynamically link in a new on board computer" means the VM is **formally registered and linked in as the ship's on-board computer** (a named system in the ship's architecture), not just used informally. It is "new" as a formal system, even though the VM itself already exists.
  - **Ambiguity, stated plainly:** "a new on board computer" could also mean a **second / new VM** (a fresh virtual machine provisioned for the ship). The most direct reading is the existing VM formally linked in (it is the only VM on record, and it already runs the ship). If Robert meant a second VM, that is a separate provisioning step (a new VM, a new Tailscale node, a new linked-DB registration) — not designed here. The ticket (§6, T-4) asks him to confirm which one he meant.
- **The terminal** is a terminal (shell) interface into the on-board computer. Concretely: a terminal UI in the ship (a panel in the "Bridge by Me" dashboard / the site) that connects to the VM's shell (bash). It is how the Captain talks to the on-board computer directly. It is a **new component** — the terminal UI does not exist yet. It is built as part of this work (site-side, behind the Ship door).
- **The ship's computer, in one line:** the VM is the computer, the terminal is how the Captain talks to it, and the linked DB is how the ship reaches it dynamically.

### 4.2 How it links dynamically

"Dynamically link in" means the on-board computer is registered in the ship's data layer and reached by reference, not hardcoded:

1. **Register the computer in the linked DB.** A new table (or a row in the existing `dbmgmt_managed_databases` catalog) records the on-board computer as a managed system: its name ("On-Board Computer"), its type (VM + terminal), its connection info (Tailscale IP / terminal endpoint), and its status. The registration is a row in the DB — not a hardcoded value in the site code.
2. **The ship reads it from the DB.** The site, the search bar, and MemoryBox read the on-board computer's connection info from the linked DB (via the sync job / the search index). If the computer's address changes, the DB row is updated and everything follows — dynamic, not hardcoded.
3. **The sync job keeps it current.** The linked-DB sync job (hourly light + daily full) re-probes the on-board computer (is it reachable? what is its status?) and updates its row. A computer that goes offline is marked `Retired`/`Unreachable` in the catalog, never deleted from the record.
4. **The terminal connects through the registration.** The terminal UI reads the computer's endpoint from the DB and connects. It does not carry a hardcoded address.
5. **The passcode gates the terminal.** The terminal is behind the Ship door (two doors, one key). Access to the terminal requires the secure passcode (§4.3) + the Ship-door session. The terminal is Robert + crew only (same boundary as the TTS Room).

### 4.3 The secure passcode — design only, NO value anywhere

**The passcode is Robert's to generate. No passcode value appears anywhere in this file, in any ticket, in any Confluence page, or in chat. Ever.**

- **What it protects:** access to the on-board computer's terminal. It is the terminal's login passcode (distinct from the TTS Room passcode and distinct from the six-word send passphrase — see below).
- **Who generates it:** Robert generates it himself. Eve never generates it, never suggests a value, never writes it, never stores it in a file, and never repeats it.
- **The pattern (his, not Eve's):** Robert already has two passphrase patterns on record, and the on-board computer passcode follows the same principle — he picks the pattern and the value:
  - The **send passphrase**: six easy unrelated words, dash-separated three-dash-three (for password-protecting everything sent). Robert generates the words himself.
  - The **TTS Room passcode**: one word, 4–8 letters, lowercase pattern.
  - The **on-board computer passcode**: Robert's choice of pattern (he generates it). This design does **not** prescribe a pattern or a value. The only constraint is that it is his, it is not written anywhere by Eve, and it is entered by his fingers only.
- **Collection step (the design):**
  1. **Build the on-board computer login page first** (the terminal login, site-side, behind the Ship door). The login page exists before the passcode is collected — there is nowhere to enter it until the page exists.
  2. **The parent prompts Robert for the secret via a Secure Vault capture card** (the Secure Vault capture page), NOT by asking him to type it in chat. The prompt is: the passcode is needed for the on-board computer terminal, and he should enter it on the secure capture page. The card is presented once the login page exists.
  3. **Robert enters it on the secure page (his fingers only).** The value goes into the Secure Vault. Eve never sees it, never stores it, and never writes it out.
  4. **The login page references the Secure Vault entry** (by reference, never by value). The passcode is checked at login against the Vault entry. It is never embedded in the site code, never in a Jira ticket, never in Confluence, never in a file.
  5. **If the login page does not exist yet, the passcode is NOT collected.** There is no "temporary" passcode in a file or a ticket while waiting. The collection waits for the page.
- **"Prompt me for the secret" (his words):** the parent (main agent) prompts him for the secret via the Secure Vault capture card, once the login page exists. The prompt is a secure-entry card, not a chat question asking him to type the value. If he types a value in chat anyway, Eve does not repeat it, does not store it, and routes it to Secure Vault immediately (and tells him to use the secure page next time).
- **Rotation / loss:** if the passcode is lost or needs rotating, Robert generates a new one the same way (secure capture, his fingers only). The old one is revoked in the Vault. No passcode is ever recovered from a file or a ticket, because none is ever stored there.

### 4.4 What is NOT in this design

- No passcode value. No passphrase words. No secret, token, key, or credential value of any kind.
- No login page is built here (design only). The login page is built by the parent / the build team, and the passcode collection follows it.
- No Jira ticket or Confluence page is created here (the parent creates them; the ticket drafts are in §6).

---

## 5. "Brew" — two readings, one recommendation

**The phrase:** "Also add the secret to add brew jira ticket embed."

### Reading A — Homebrew (macOS package manager)

- **"brew" = Homebrew**, the macOS package manager (`brew install <package>` on his Mac).
- **The sentence would mean:** "Also add the secret [and] add [a] brew [package] / Jira ticket [and] embed [it]" — i.e. install a package via Homebrew on the Mac, as part of the on-board computer work.
- **Why it does not fit as written:** no package is named. Homebrew cannot install "brew" — it installs a named package (e.g. a terminal tool, a VM tool). Without a package name, this reading cannot be executed. It would need Robert to name the package.
- **When it would fit:** if the on-board computer (terminal + VM) needs a Mac package installed via Homebrew — for example, a terminal multiplexer, a VM tool (UTM, VirtualBox), or a CLI the terminal needs. That is plausible (the on-board computer touches his Mac), but it is a guess without a package name.

### Reading B — voice-to-text error for "new" (RECOMMENDED)

- **"brew" is a voice-to-text mishearing of "new".** Robert talks more than he types (voice is faster for him since the partial / lisp), and "new" → "brew" is a single-consonant voice error.
- **The sentence becomes:** "Also add the secret to add [a] **new** Jira ticket [and] **embed** [it]."
- **The sentence would mean:** create a new Jira ticket (for the on-board computer + passcode work, §4) and embed/link it — i.e. the ticket is created and then embedded (linked) in the version (v9.0.0) and in this design.
- **Why it fits:** the sentence is about a Jira ticket and the secret, and "new Jira ticket" is the natural phrase. The immediate context is the passcode ("Prompt me for the secret") — so "add the secret to [a] new Jira ticket [and] embed [it]" reads as: the passcode handling goes on a new Jira ticket, and that ticket is embedded/linked. The word "embed" (link/embed the ticket) only makes sense if a ticket is being created — which is reading B.
- **"Embed" in this reading:** the new Jira ticket is embedded (linked) in two places: (1) as a Fix Version `v9.0.0` issue (the ticket carries the version), and (2) as a link in the version's release notes / this design doc (the ticket key is recorded here and in the release notes). "Embed" does not mean pasting the ticket's full text into another ticket — it means linking it so the trace is: version v9.0.0 → ticket T-4 → on-board computer + passcode.

### Recommendation

**Reading B is the primary fit.** The ticket in §6 (T-4, the on-board computer + passcode) is the "new Jira ticket," and it is "embedded" by linking it to v9.0.0 (Fix Version) and recording its key in the version's release notes and in this design.

**Reading A is the alternative, kept open.** If Robert meant Homebrew, he needs to name the package — the ticket for it cannot be written without a package name. The parent should confirm: "Did you mean a Homebrew package — and if so, which one?" If he names one, that becomes a separate ticket (T-6, §6) — install the named package via Homebrew on his Mac, his hands for the install (or the Mac MCP, when built).

**Do not guess a package.** No Homebrew package is named in this design, and none is installed.

---

## 6. Jira tickets to file (drafts — NOT filed)

One ticket per logical piece. All in project USS, type Task unless noted, Priority Highest (this is the Captain's top order), Status To Do on creation. Assignee: Eve (myeve@muse.ai) is the intended assignee — but the picker does not list her, so create Unassigned (Assignee: Automatic) and add the note "Intended assignee: Eve (myeve@muse.ai). She is not listed in the Jira assignee picker; please do not re-invite her." in each description. **Do NOT invite her.** No secret value in any ticket. The parent creates these via the browser (no browser here).

### T-0 (USS, Task) — Confirm the Dec 2 versions exist, then create v5.0.0–v8.0.0 if missing

**Summary:** "Confirm Jira versions v5.0.0–v8.0.0 + TTS Room v3.0.0 exist; create any that are missing (backdated Released)"

**Description:** The Dec 2 version design (`jira-versioning-crew-2026-12-02.md` §1) mapped versions v5.0.0–v8.0.0 (USS, site prod), TTS Room v3.0.0 (USS), and SHIP v1.0.0 — but the creation tickets (V-1, V-2, V-3) were never filed, so the versions may not exist in Jira. Confirm live whether v5.0.0, v6.0.0, v7.0.0, v8.0.0, and v3.0.0 exist in USS. Create any that are missing, marked Released with ship dates confirmed from the prod record (v8.0.0 is the current live: NSFW-only-on-passcode build). SHIP v1.0.0 (NimitzFuryApp, Unreleased) is confirmed separately; it is not part of this ticket. This ticket blocks T-1 (v9.0.0) — v9.0.0 must sit on a true sequence, not a gap. No secret in this ticket.

### T-1 (USS, Task) — Create and release Jira version v9.0.0

**Summary:** "Create and release Jira version v9.0.0 — all past conversations and all data into the main trunk"

**Description:** Create Jira version `v9.0.0` (major) in project USS, status Unreleased on creation. Scope: all past conversations and all data (see the design `jira-version-v9-trunks-onboard-computer-2026-12-08.md` §1.3 — 13 conversations / 6,550 messages; linked DB 185 DBs / 2,653 tables; 9,462 .md; 1,025 PDFs; 1,432 documents; 3,717 music; 275 videos; 48 created sites; timeline/resume; 1,793 stories; slim v15 site + search bar; 3D AI version). Tag issues with v9.0.0 as Fix Version as they land. The version is published into the main trunk (keeper repo `pianomanuel/USS-NIMITZ-FURY`, branch `main`). On Robert's tap, mark Released with the release date and the prod URL (https://pianomanuel.com) once verified live there. Release notes record the §1.3 table (what is in, what is a named follow-up). Archive v8.0.0 only after v9.0.0 is verified live. **Honest state:** the linked DB build aborted at stage 6 (FK constraint, Dec 8 20:49); stages 1–5 are built. The incomplete imports are a named follow-up (T-5), not a version-blocker. No secret in this ticket. Blocked on T-0. Linked: USS-1858 (publish), USS-1859 (omnibus), USS-1860–1866 (imports).

### T-2 (USS, Task) — Create the NSFW trunk (one step down from main)

**Summary:** "Create the NSFW trunk (one step down from main) — 18+ only, Robert + crew only"

**Description:** Create the NSFW trunk as a Git branch `trunk/nsfw` in the keeper repo `pianomanuel/USS-NIMITZ-FURY`, one step down from main. Contents: all 18+ content — the TTS Room, Floor 13 ("I Surrender"), Surrender Hours, the NSFW TTS stories (601 Surrender stories; the 38-work / 452.4-min NSFW scope), the NSFW voice work, and any 18+ material. The TTS Room passcode and the 18+ check live here. Access: 18+ only, Robert + crew only, no human entry. The NSFW trunk NEVER publishes to the public site and NEVER enters the public trunk (hard gate, SQA-700 Area A). It merges UP to main through the gated path (three green builds + Eve, Muse, and Captain approval; Robert's tap per merge). The Nov 22 TTS trunk becomes a third-level branch `trunk/nsfw/tts` under it. The Pages repo (`pianomanuel/pianomanuel.github.io`) never receives NSFW-trunk content. Fix Version: v9.0.0. No secret in this ticket (the TTS Room passcode is never written here).

### T-3 (USS, Task) — Create the public trunk (one step down from main)

**Summary:** "Create the public trunk (one step down from main) — all else, public"

**Description:** Create the public trunk as a Git branch `trunk/public` in the keeper repo `pianomanuel/USS-NIMITZ-FURY`, one step down from main. Contents: all else (public) — the public site (Home / Bridge / Listen), the stories library (1,793), the timeline / life resume, the MemoryBox app, the 3D bridge, the search bar, the docs, the org chart, the welcome package. This is what publishes to pianomanuel.com (via the Pages repo, branch `USS-NIMITZ-FURY`). The public trunk contains NO NSFW material — ever (hard gate: SQA verifies no NSFW material in the public trunk before every publish; if found, the publish is blocked and the material is moved to the NSFW trunk). It merges UP to main through the gated path (three green builds + Eve, Muse, and Captain approval; Robert's tap per merge). The Nov 22 app trunk and non-TTS Bridge trunk become third-level branches `trunk/public/app` and `trunk/public/bridge` under it. Fix Version: v9.0.0. No secret in this ticket.

### T-4 (USS, Task) — Dynamically link in the on-board computer (terminal + VM) with a secure passcode

**Summary:** "Dynamically link in the on-board computer (terminal + VM) with a secure passcode"

**Description:** Dynamically link in a new on-board computer — a terminal + a VM — as the ship's computer. (1) Register the on-board computer (this Linux VM, the runtime) in the linked DB as a managed system (name, type VM + terminal, connection info, status) — by reference, not hardcoded. (2) Build the terminal UI (a terminal/shell panel in the ship, behind the Ship door) that reads the computer's endpoint from the linked DB and connects. (3) The linked-DB sync job (hourly light + daily full) re-probes the computer and keeps its row current; an offline computer is marked Unreachable, never deleted. (4) Secure passcode: Robert generates the passcode himself. It is collected ONLY through a Secure Vault capture card, once the terminal login page exists — never in chat, never in a file, never in a Jira ticket, never in Confluence. The parent prompts him for the secret via the secure capture card once the login page exists. **No passcode value is in this ticket or anywhere else.** (5) Confirm with Robert whether "a new on board computer" means the existing VM formally linked in (the design's reading) or a second / new VM (a separate provisioning step). Fix Version: v9.0.0. This ticket is the "new Jira ticket" in the "brew" reading (§5, reading B) — it is embedded in v9.0.0 (Fix Version) and its key is recorded in the version's release notes and in the design. Labels: `on-board-computer`, `terminal`, `vm`.

### T-5 (USS, Epic) — CI Blockers Deferred — v9.0.0 (future new Epic) + future Sprint

**Summary:** "CI Blockers Deferred — v9.0.0 (future Epic) — kill or postpone, never block"

**Description:** Future new Epic for CI blockers postponed from v9.0.0, per the standing rule: "Always kill or postpone CI blockers to a future new epic and sprint — never block current work." This Epic is created when the first blocker of v9.0.0 is postponed (dynamically, on demand — not pre-created empty). It holds all CI blockers postponed from v9.0.0, as children. A matching future Sprint `CI-Deferred v9.0.0` is created at the same time, scheduled after the current sprint, and the blockers are assigned to it. Each blocker ticket carries: a `blocked` link to v9.0.0, an Epic link to this Epic, a Sprint assignment to `CI-Deferred v9.0.0`, and a `relates to` link to T-1. **First deferred blocker (recorded here):** the linked DB build abort, stage 6, Dec 8 20:49 — FK constraint on a vanished `.md` file (`/home/hatch/workspace/Root/All my Files Robert/sqa-backup-vv-report.md`), aborted at md 500/9,462. The fix (skip files that vanish mid-run; make the stage-6 INSERT FK-safe) is done in the follow-up sprint, not by holding v9.0.0. The incomplete imports (`.md` from 500/9,462 onward, PDFs, documents, music, videos, sites, macro view, sync script, cron) are the follow-up scope. Batching: one deferred Epic + one deferred Sprint per release version (not one per blocker). A security / access-control failure is NOT a CI blocker (SQA-700 Area F halts dependent work until cleared). Fix Version: (none — this Epic is the follow-up vehicle for v9.0.0; its children carry their own Fix Versions when they ship). Labels: `ci-blocker`, `deferred`, `feature-request` (where the blocker is a capability gap).

### T-6 (USS, Task) — ONLY IF reading A ("brew" = Homebrew) is confirmed

**Summary:** "Install [PACKAGE NAME] via Homebrew on the Mac (on-board computer)"

**Description:** **Do NOT file this ticket unless Robert confirms reading A** (§5) and names the package. If he confirms Homebrew and names a package, this ticket is: install the named package via Homebrew on his Mac, as part of the on-board computer (terminal + VM) work. The install is his hands (or the Mac MCP, when built). The package name, the reason it is needed, and the install step are recorded here once he names it. Until he names a package, this ticket does not exist. No secret in this ticket.

---

## 7. What is NOT in this design (out of scope, by design)

- No Jira version, issue, Epic, or Sprint was created, edited, or deleted. No branch was created or renamed. No file was pushed, published, or committed. No Confluence page was created. No cron/automation was created or changed. Everything above is a design + ticket drafts awaiting the parent (browser) and Robert's taps.
- No passcode, passphrase, secret, token, key, or credential value appears anywhere in this file or in any ticket draft. The passcode is Robert's to generate and is collected only through Secure Vault, once the login page exists.
- No Homebrew package is named or installed (reading A is unconfirmed; T-6 does not exist until he names one).
- The linked DB build abort (§1.4) is recorded, not fixed here. The fix is in the follow-up sprint (T-5).
- The "57 CI sprints" (Dec 14, 2026 – Jan 16, 2028) are the execution sprints; the deferred sprint (`CI-Deferred v9.0.0`) is a separate follow-up vehicle. The two are linked, not confused.

## 8. Sources

- Order: Robert, Dec 8, 2026, 3:48 PM EST (this task).
- Version scheme: `~/workspace/your_files/jira-versioning-crew-2026-12-02.md` §1 (semver `vMAJOR.MINOR.PATCH`; v5.0.0–v8.0.0 + v3.0.0 + SHIP v1.0.0; increments; release procedure). The versions were drafts (V-1/V-2/V-3 NOT filed).
- CI sprints: same file §2.4 (57 CI sprints, weekly Dec 14, 2026 – Jan 16, 2028, lane rotation 7 × 8 + 1 closeout); design in `~/workspace/your_files/ci-swimlanes-audit-2026-12-02.md` §6. Sprint 3 (Dec 7–20) in `~/workspace/sprint-plans/sprint-3-2026-12-07-to-2026-12-20.md`.
- Trunk order (Nov 22): "Master database off the Git trunk — main trunk + three trunks: app, TTS, non-TTS Bridge" (MEMORY.md, Nov 22 voice call).
- Conversation store: `~/workspace/import-pipeline/conversations.sqlite3` — 13 conversations, 6,550 messages (verified live Dec 8, this task).
- Linked DB build state: `~/workspace/combined/build-linked-db-2026-12-08.log` + `.stdout.log` + `.stdout2.log` + `.stdout3.log` (Dec 8, 20:44–20:49 UTC) — stages 1–5 done (28.8 MB), stage 6 aborted at md 500/9,462 (FK constraint, vanished file `Root/All my Files Robert/sqa-backup-vv-report.md`); DB file `combined-2026-12-08-linked.db` 30 MB.
- Counts: linked DB 185 DBs / 2,653 tables (design `~/workspace/your_files/database-consolidation-inventory-design-2026-12-08.md`); .md 9,462 (build log); PDFs 1,025 / 1.8 GB; documents 1,432 / 244 MB; music 3,717 / 3.4 GB; videos 275 / 16 GB; created sites 48 (parent's counts, Dec 8).
- Publish: USS-1858; slim site `slim/` 7 files, 2.3 MB, 92 checks pass; audio 25/25 Confluence (page 17465346); images 9/9 Confluence (page 17465428); keeper main `a60440e`; Pages custom domain EMPTY (GitHub Pages settings check, Dec 8).
- Passphrase patterns: send passphrase six words three-dash-three, Robert generates the words (MEMORY.md, Nov 5); TTS Room passcode one word, 4–8 letters, lowercase (MEMORY.md).
- Rules: "Every change goes through as a new ticket" (Nov 27); "Always update my USS-NIMITZ-FURY in the Atlassian account" (Dec 8); "Don't create more issues to block" (GitHub); merge rule three green builds + Eve, Muse, Captain approval; USS-1729 spent.
