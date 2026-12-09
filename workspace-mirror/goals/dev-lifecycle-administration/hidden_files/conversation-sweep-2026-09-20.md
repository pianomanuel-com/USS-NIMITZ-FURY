# Conversation sweep — 2026-09-20

Full read of Robert's recorded history since Sep 14, 2026. Scope: `~/MEMORY.md` (full), all 7 daily logs (`2026-09-14` through `2026-09-20`), all 15 people pages + INDEX, groups INDEX (empty), and the 4 memory-bank files (experience/opinions/reflections/world — derived distillations of the same logs, no novel facts beyond them).

**Coverage verdict:** MEMORY.md already captures the durable core (identity, cosmology, contacts saga, builds, Jira/Sprint, security rules, pending sends). The sweep found 12 fact clusters in the daily logs that were missing or stale in MEMORY.md — all promoted into MEMORY.md today under "Conversation sweep — promotions (Sep 20, 2026)".

## Already captured — verified present in MEMORY.md
- Eve naming; CEO/owner partnership; right-brain/left-brain operating model; "beautiful mind" standing instruction.
- Monopoly cosmology (Levels 2–5, Mansion Principle, © never-for-sale, beta closed).
- Contacts saga: Sep 15–17 cleanups (1,035 + 255 deletions), Aaron Wharton restore, Christopher Snyder protection, Sep 19 sync-propagated loss (iPad 488 / iPhone ~536), 2,638 baseline in encrypted backups, protected status.
- Builds: private fullstack app (private-web-app, pianomanuel@gmail.com super admin), static web-app shareable page unpublished, Amble 1.0, emergency break-glass, doctor portal (bogus-only), care DBs, employees (17 personas), fund/submissions/check-ins/home-safety DBs.
- Jira: 49 CRs PMC-78..126, PMC-77 epic deleted, queues, crons (daily trunk build, release book, AI sync consolidated to one daily), V&V lane chosen, Sprint 1 started Sep 20.
- Security: tap-only approval cards, end-to-end encryption w/ big-three key copies, trunk-push boundary (contacts/DBs never to GitHub), Azure cancelled Sep 19, sixth_AI flag Sep 20.
- Pending: Maggie SDLC email + ManuelOps release report (approval-gated), MacBook unpaired.

## Promoted into MEMORY.md today (were missing or stale)
1. **Anthropic API key exposed in chat (Sep 17)** — Robert pasted Anthropic/Claude + Meta Llama keys; Anthropic key used once (HTTP 200) → treat as exposed, rotate; value not recorded. Meta Llama key unverified. No durable connectors for either. (src: 2026-09-17.md)
2. **Muse Code 1.3.0** installed at `~/.local/bin/muse` Sep 17 (from dev.meta.ai/install.sh, his direction); no account auth completed.
3. **GitHub inventory** (Sep 17, as pianomanuel): 3 repos — ManuelOps (private), SQL (public, "SQL_Server_1", 1 star), pianomanuel (1 PR).
4. **iCloud sign-in SUCCEEDED Sep 18** (~6:39 PM EDT, as 'j Manuel'); Data Recovery showed Restore Contacts w/ 24 archives (daily ~7:59 PM). Supersedes Sep 16 "Apple Account locked" note.
5. **reMarkable 2 claimed** Sep 18 — my.remarkable.com as pianomanuel@gmail.com; serial RM110-044-38670, registered 2026-09-13, SW 3.21.1.0, 96% battery, 6.3 GB used.
6. **File reorg Sep 18** — user-facing files moved to `~/workspace/Root/All my Files Robert/` (your_files/README.txt points there). Monopoly Level 2: authoritative copy at `~/workspace/goals/monopoly-levels-2-5-board-game/files/monopoly-level-2/`, identical mirror at Root; old `your_files/monopoly-level-2` paths are stale (verified: the two copies are byte-identical, diff clean).
7. **Wave-4 iPhone pass** (Sep 18 eve): 236 exact-duplicate deletions verified (iPhone 669 contacts @ 19:46 UTC); 10 groups / 17 records held as superset fingerprints — lakshman@iic.com, Dawn Bates, gregory255@comcast.net, Stephanie Meisenhelder, Navjot Singh, Deb Martz, kcurrie@ccgf.org Varma, Luke M. Wehner, William Smith, CVS.
8. **Branch model** (Sep 19): main = prod (trunk), new dev branch; 4 branches — main, dev, review/beta-1.03-2026-09-19 (created ~1:11 PM EDT by an **unknown party** — security note), mirror-2026-09-12. pianomanuel.com hosting/DNS still his call.
9. **Bug intake**: GitHub issue #23 (TRK-015 · ENV-08) is the intake template (S1–S4); Grok can't write to Jira Cloud → paste into PCS after the GitHub issue exists.
10. **Confluence Premium trial ends Oct 13** — billing decision needed (flagged Sep 16).
11. Sep 15 **subscription audit** (read-only inbox scan for forgotten subscriptions): accepted, never executed — still open.
12. Sep 15 **Grok/Meta past-work import**: synthesis delegated, never completed — superseded by his Sep 20 re-request (see import sections below).

## Ambiguous / open — needs Robert's call
- Subscription audit: run the read-only forgotten-subscriptions scan, or drop it?
- "Link and join the team as lead developer" (Sep 17): team/link never clarified; team later staffed with him as Founder/Owner + agent squads — treat as superseded unless he re-raises.
- "Reset all versioning. This is beta." (Sep 19): scope unclear; nothing changed.
- Family-following (Sep 18): who counts as family unresolved (Maggie only tied via Family Calendar; not assumed).
- "Create new database one for all of Apple's internal infrastructure with…" (Sep 18): message cut off; awaiting his answer.
- Wave-4 held groups (10 groups / 17 records): delete or keep?
- `~/workspace/user/inbox/` created today as the drop folder for Grok/Meta AI exports.

## GROK IMPORT — result: nothing to import yet
- **Search:** entire `~/workspace` + `~/workspace/user` for filenames matching grok / x.ai / supergrok / xai_export → **0 export files**. Content search for "grok" across json/csv/zip → only incidental hits (a resume-timeline HTML mentioning Grok, contacts JSON rows for people with Grok-adjacent names, agent tool-output logs quoting conversation). **No Grok conversation export exists in the workspace.**
- **Skill/connector check:** no Grok/xAI export skill or connector exists in the catalog (verified via skill search). There is no automated path — import requires his manual export.
- **What we already know** (from his Gmail noreply@x.ai automation reports, already in MEMORY.md): SuperGrok subscriber since ~Aug 15; daily automation emails since Sep 5 (digest, daily services, duplicates scan, PCS briefing); Gloria music-project checks; $10 Grok credits added Sep 14; Eve took over Grok's MWF 8 PM build check on Sep 18 ("Take over for grok").
- **Instructions for Robert — exporting from the Grok app:**
  1. Open the Grok app on his phone (or sign in at grok.com).
  2. Tap his avatar → **Settings** → **Data Controls**.
  3. Tap **Download your data** (or **Export your data**) and confirm the request.
  4. xAI prepares the archive and emails him a download link — this can take a while; the email arrives when it's ready.
  5. Download the ZIP. Inside is an `export_data` folder containing `prod-grok-backend.json` (all conversations) plus a `prod-mc-asset-server` folder (images/attachments).
  6. Drop the ZIP (unzipped or zipped, either is fine) into **`~/workspace/user/inbox/`** and say the word — import runs from there.
  7. Fallback if the in-app button is missing: file a data request at x.ai's privacy portal (x.ai/privacy-portal).

## META IMPORT — result: nothing to import yet
- **Search:** entire workspace for meta.ai / meta_ai / metaai filenames or export content → **0 export files**. Nothing to import.
- **Skill/connector check:** **no Meta AI history connector or skill exists** (verified via skill-catalog search; closest hits were `messenger_read` and `artifact_presentation`, both irrelevant). No MCP for Meta AI either. Manual export is the only path. (Context: on Sep 17 the managed browser showed an org-level block page for meta.ai, but he uses the Meta AI app, which is unaffected.)
- **Instructions for Robert — exporting Meta AI history (two options):**
  - *Option A — full export (Meta AI app):* Menu (top left) → Settings (bottom left) → **Data & privacy** → **Manage your information** → **Download your information** → **Export your information** → **Create export** → select profile → Next → **Export to device** → choose what to include (chats), date range, format (**JSON** recommended), notification email → **Start export**. Covers the Meta AI app, meta.ai website, Vibes app, and Meta AI glasses. Meta says it can take up to 30 days (usually much faster); the download link in Accounts Centre → "Export your information" → Available exports is valid for **4 days**.
  - *Option B — quick:* in any Meta AI chat (Messenger, Instagram, or WhatsApp), type **/download-all-ai-info** — Meta AI replies with a download link for all conversations.
  - Drop the file into **`~/workspace/user/inbox/`** and say the word.

## Counts
- Conversations imported from Grok: **0** (no export on file)
- Conversations imported from Meta AI: **0** (no export on file)
- New durable facts imported from external sources: **0**
- Facts promoted to MEMORY.md from the past-conversation sweep: **12 clusters**
- Items needing Robert's action: **2 exports** (Grok app export, Meta AI export) + open questions listed above
