# Three Mirrors + Google Full Backup + Triple-Mirror Redundancy — Assessment & Design

**Date:** Dec 8, 2026 (assessment only — read-only; no backup written, no mirror run, no deletions, no moves, no cron/automation created)
**Order:** Robert Manuel, Dec 8 omnibus — "update three mirrors, Google full backup for single click recovery and triple full mirror so that I can have redundancy at a database level, check these and all connections triple redundancy one on your Ext Hd both the SSD and the SSD Fast, and the two partitions sandbox and clean current and past old and not logical as the upload of all test artifacts."
**Sources read:** `~/workspace/your_files/p1-trifecta-2026-12-02/mirror-plan-2026-12-02.md`, `~/workspace/mirror-three/advisory-2026-12-01.md`, `~/workspace/mirror-three/atlassian-drafts-2026-12-01.md`, `~/workspace/mirror-three/mirror-three.sh`, `~/workspace/backup-mirror/README.md`, `~/workspace/backup-chain/chain-design-2026-11-22.md`, `~/workspace/backups/mirror.log`, `~/workspace/backups/build_full_mirrors.sh`, `~/workspace/mac-home-mirror/DOWNLOAD_LOG.md`, Dec 2 P1 ticket + Confluence drafts, GitHub snapshot-sync records, Google Drive API (live, read-only), Google Sites mirror page (live text fetch Dec 8, 20:30 UTC).

---

## 1. Per-mirror status table

### A. The three mirrors (Dec 2 plan: GitHub → Atlassian → Google Sites → OneDrive)

| Mirror leg | State as of Dec 8, 2026 | Evidence | Stale / missing |
|---|---|---|---|
| **GitHub keeper** — `pianomanuel/USS-NIMITZ-FURY` (private, free) | CURRENT — most up-to-date leg | Dec 8 snapshot pushes today (`populate-2026-12-08-staging`, commits `31ebfc39`, `4cf4258d`: trifecta, db-index, sqa-400, live-eve). Dec 2 POV Bridge files pushed. Dec 1 stories import branch (`5cbcb853`). | The Dec 2 P1 mirror content (full-minute fly-in, Listen separation, redesign images) is mirrored only once the fly-in prod push and Listen separation apply have landed (per plan sequencing); landing status belongs to the site workstream, not verified here. |
| **Atlassian** — Confluence USSNIMITZF + Jira USS/SHIP (all Free) | STALE — drafts only, nothing filed | Dec 2 P1 ticket draft NOT filed; four Confluence page drafts NOT created (all in `~/workspace/your_files/p1-trifecta-2026-12-02/`). Dec 1 Mirror Three Jira drafts + 2 Confluence drafts also unfiled (browser creation needed). | All Dec 2 content + Dec 1 run/recovery report. No live Atlassian check was run from the VM in this assessment. |
| **Google Sites** — "USS-NIMITZ-FURY — Site Mirror (Dec 2, 2026)" | LOADS, current to its Dec 2 snapshot | Live text fetch Dec 8, 20:30 UTC: page renders, links live site + Confluence ownership page, records 3 public pages, crew, gated TTS Room link only, "Three Ships" not yet on site. | Does not include Dec 2 evening work (minute fly-in, Listen separation, redesign images, POV Bridge); its own status section says those are pending his taps. |
| **OneDrive** — Mirror Three Leg 1, big primary (2+ TB) | STAGED ONLY — never uploaded | Dec 1 staged package `mirror-three-2026-12-02T023656Z/leg1-onedrive/` (7 files, 1.61 MiB) sits on the VM. No OneDrive connector exists on the VM. | Remote OneDrive contents unverifiable from the VM. Upload route is the Mac OneDrive folder or a signed-in browser session — his hands/tap. |

### B. Mirror Three system legs (OneDrive + Google Docs + Gmail — `~/workspace/mirror-three/mirror-three.sh`)

| Leg | State | Evidence |
|---|---|---|
| Leg 1 OneDrive | STAGED ONLY, recovery-tested locally | Dec 1 run: 7/7 hash + byte-identical PASS in local scratch. Nothing uploaded. |
| Leg 2 Google Docs/Drive | CONNECTED, STALE, staged only | Drive API live Dec 8, 15:30 EST: `pianomanuel@gmail.com`, quota 16 GiB, 537 MB used / 249 MB in Drive. Newest mirror file is Nov 22 (`tts-database-2026-11-22-mirror.db`, `eve-import-2026-11-22-mirror.md`). Dec 1 import staged (`IMPORT-LIST.txt`), not imported. |
| Leg 3 Gmail | CONNECTED, staged only | Dec 1 advisory: INBOX 2,615 messages (626 unread), route to `pianomanuel@gmail.com` live. Dec 1 draft staged (`DRAFT-EMAIL.txt`), NOT sent. |

### C. The full workspace mirror (the base every mirror derives from)

| Item | State |
|---|---|
| Last good full mirror | **Nov 18, 2026** — `full-mirror-2026-11-18T203552Z.tar.gz.enc`, 29,572,570,560 bytes, 126,197 files, sha256 `a3834449…` (full value in `mirror.log`), structurally verified intact (decrypt + `tar -tzf`, 148,402 entries). |
| Second good full | Oct 22, 2026 — `trusted-full-mirror-2026-10-22T061408Z.tar.gz.enc`, 24,374,832,320 bytes. NEVER prune. |
| Dec 8 run | **FAILED** Dec 8, 17:05 UTC (~11:53 AM EST) at 5,419,421,696 bytes — tar/openssl stream killed, writes failing "Disk quota exceeded". Manifest kept: 145,330 files (workspace grew +19,133 files since Nov 18). Partial archive removed. |
| Nov 27 runs | Three attempts failed (VM reboot; process reaped; tar write "Disk quota exceeded" at 9.14 GB). Headroom then < 1 GB. |
| Incrementals | Nov 22 (98 MB) and Nov 23 (3.8 GB) exist and are good; they do not replace a full. |
| Light mirror | Oct 20, 1.22 GB irreplaceable subset (your_files, media_library, game-data, goals, pipes, memory, plans). One-time passphrase. |
| One-click recovery base | `~/workspace/backup-mirror/` — latest good mirror Nov 6 (`LATEST` = `2026-11-06T040717Z`); `mirror.sh` / `recover.sh` + README present. Stale by a month. |

**Bottom line:** no mirror leg holds the Dec 2 evening work yet, and no new full mirror can be written until the quota blocker (USS-1808) is cleared. The Dec 1 Mirror Three run is proven recoverable locally but has never left the VM.

---

## 2. What an update of the three mirrors needs (steps, in order)

Per the Dec 2 plan sequencing (unchanged — still valid):

1. **Unblock quota first (USS-1808)** — no full-mirror write is possible until then (see §5). Slim mirror-three runs (~2 MB) still fit; a full mirror does not.
2. **Confirm the fly-in prod push and Listen separation apply have landed** (site workstream). Mirror updates run only after both land.
3. **File the Dec 2 P1 Jira ticket** (draft ready; one ticket only — "Don't create more issues to block"), then **create the four new Confluence pages** in USSNIMITZF (fly-in, Listen separation, redesign images, POV Bridge), each linked to the ticket key. Browser work; never overwrite an existing page.
4. **File the Dec 1 Mirror Three tickets** (run + recovery report; deliver-the-legs) and **create the two Dec 1 Confluence pages** (drafts ready in `atlassian-drafts-2026-12-01.md`).
5. **Build a new Mirror Three run** (`mirror-three.sh`) over the Dec 2 content set (the 5 P1 pieces + current manifests), verify hashes, recovery-test all three legs locally as Dec 1 did.
6. **Deliver the legs on his tap, one at a time:** Leg 1 OneDrive upload (his hands — Mac OneDrive folder or signed-in browser); Leg 2 Google Docs/Drive import per `IMPORT-LIST.txt`; Leg 3 Gmail send of the draft to `pianomanuel@gmail.com`.
7. **Update the Google Sites mirror** page to the new snapshot (new dated snapshot; the Dec 2 page stays as-is until replaced — never overwrite, new page per snapshot).
8. **Push the mirror content to the GitHub keeper** in ≤4 MiB chunks (text only; binaries via browser upload), record each commit SHA in the adjacent `.muse-github-snapshot-sync.json`.
9. **Verify each mirror loads with the new content** (Sites page fetch, Drive search, Gmail sent-mail check, keeper commit check).
10. **Re-run the full workspace mirror** once quota is fixed, then place its three copies per §4.

Do NOT re-enable the nightly mirror cron (disabled since Nov 22) without his word. The mirror keep rule is NOT armed — needs his folder + keep-count confirmation before anything is pruned.

---

## 3. Google full backup for single-click recovery — design

### The hard constraint (verified live Dec 8)
Google Drive on `pianomanuel@gmail.com` is the **free tier: 16 GiB total, 537 MB used, 249 MB in Drive**. The full encrypted mirror is **29.5 GB and growing** — it physically cannot live on Google Drive. Gmail caps attachments at 25 MB. So "Google full backup" cannot mean "the full archive on Google". It means two tiers:

### Tier 1 — One-click recovery package (lives on Google Drive; this is the single click)
A Drive folder **`USS-NIMITZ-FURY — One-Click Recovery`** containing:
- The latest `backup-mirror` snapshot (the slim core: `game-data/` all 57 SQLite DBs, `bridge-new/`, `eve-self/`, `tts-player/` + 500 test cases, `MEMORY.md`, `configs/`) — currently ~687 MB for `backup-mirror/`; the Nov 6 snapshot is the latest and is a month stale, so rebuild it first.
- `recover.sh` + `README.md` (the one-click script from `~/workspace/backup-mirror/`) and `MANIFEST.txt` + `CHECKSUMS.sha256`.
- `FULL-MIRROR-LOCATOR.txt`: the full archive's filename, byte size, sha256, and where its three copies live (OneDrive path + Mac 1TB Fast path + VM path), so the full restore is findable from Drive alone.
- One canonical **key-file copy** (the big-three key distribution already puts one copy on Google Drive; keep it, never the archive passphrase).

**One-click restore path:** download the folder (or open it in Drive) → run `./recover.sh` → type `YES` → script takes a safety snapshot of current state first, restores the core, verifies checksums + `PRAGMA integrity_check` on every DB, and reports. That restores the working core: all databases, bridge, Eve, TTS player, memory. Full workspace files beyond the core then come from Tier 2.

### Tier 2 — The full archive (NOT on Google; Google holds the map to it)
- The encrypted full archive (`.tar.gz.enc` + `.manifest.txt` + sha256) lives on **OneDrive (2+ TB)** and the **Mac 1TB Fast** ext drive (see §4). Google holds only the locator + manifest, which is how a one-click Drive restore still reaches the full data.
- **Google Takeout** is the Google-native full backup of Google's own data (Drive files, Docs, Gmail, Sites): a periodic Takeout export (manual, multi-GB download to the Mac/1TB Fast) covers the Google side itself. It is a backup, not a one-click restore — state that plainly; do not present Takeout as single-click recovery.

### What is backed up (Google side)
Everything in Tier 1, plus the standing Mirror Three Leg 2 set (documents/small files as Google Docs + Drive files), plus the Sites mirror page, plus the locator/manifest for the full archive. Explicitly NOT backed up to Google: the 29.5 GB encrypted full archive, 18+ / Floor 13 content, secrets/keys/passphrases, photos (Photos-Encrypted lives on 1TB Fast; the full iCloud library goes to OneDrive per his Nov 22 pick).

### What "single-click" means here, honestly
One click (one command + `YES`) restores the **working core** from Drive. A **full** workspace restore is two steps: Tier 1 one-click, then decrypt + extract the full archive from OneDrive or 1TB Fast using the locator. Do not claim a one-click full restore — the 16 GiB cap makes that impossible on the free tier, and no paid upgrade is in scope.

---

## 4. Triple full mirror for database-level redundancy — design

### What "database level" means here
Not database replication. It means **three independent, individually verifiable copies of the full mirror archive** — and the full archive contains every database (all 57 SQLite DBs in `game-data/`, plus contacts, TTS, and memory DBs). Each copy is verified on its own (sha256 of the `.enc` file + structural `tar -tzf` on decrypt + `PRAGMA integrity_check` per DB after a test restore), so the loss of any one copy — or any two — still leaves a restorable database set. Redundancy is at the archive-copy level; integrity is verified at the database level.

### The three copies (where each lives)

| Copy | Location | Capacity / route | Status |
|---|---|---|---|
| Copy 1 — local | VM `~/workspace/backups/` | 150 GB disk, quota-gated (see §5) | Last good Nov 18; Dec 8 run failed. Re-run after quota fix. |
| Copy 2 — cloud big primary | OneDrive (2+ TB) | Upload via Mac OneDrive folder or signed-in browser (no VM connector) | Not yet placed — no full archive has ever been copied off the VM. |
| Copy 3 — physical ext drive | Mac **1TB Fast** ext drive, `Backups/` folder | Via Mac file server (down) or his hands in Finder | Not yet placed. `Backups/`, `Keys/`, `Photos-Encrypted/`, `Manuel-Archive/` already live there. |

Optional fourth copy (if he wants it): the **second SSD ("SSD Fast")** — see §6 open question on which volume that is. Dropbox (connected, authenticated) is also available as a fourth-copy option per the Dec 1 advisory, but is NOT a Mirror Three leg today. iCloud is NOT a copy location (nearly full, ~1 GB free — leave alone).

### How recovery works
1. Pick any surviving copy (locator file on Google Drive + the manifest say where each copy is and its sha256).
2. Verify the copy: `sha256sum` against the manifest → decrypt → structural `tar -tzf` check.
3. Decrypt base full → extract → decrypt latest incremental → extract over it → apply `DELETED-SINCE-BASE.txt` deletions (the Nov 22 incremental already ships this file format).
4. Run `PRAGMA integrity_check` on every restored SQLite DB; restore counts as good only when all DBs return `ok` and checksums match.
5. If the newest full is bad, fall back to the previous generation (Oct 22 trusted full) + incrementals.

### Rules (standing, from chain-design + mirror scripts)
- Encrypted before transit (AES-256-CBC, PBKDF2 600k, `.mirror-key` / his passphrase — passphrase from his fingers only, never stored, never in chat).
- Never overwrite a backup first; new dated names; manifest + sha256 alongside every archive.
- Keep newest 3 generations per copy (KEEP=3 in `build_full_mirrors.sh`); **never delete the only good copy**; never prune the Oct 22 trusted full.
- Contacts and databases never go to GitHub; backups never go to GitHub.
- Verify after every copy lands (hash on the destination, not just on the source).
- **Gating:** no new full exists to copy until the quota blocker is fixed AND his passphrase is supplied. Copy 2 and Copy 3 cannot be placed before Copy 1 is re-run.

---

## 5. Gating blocker — USS-1808 (Red Alert)

**The btrfs subvolume quota on `/home/hatch` is full. This gates every full-mirror write.**

- Dec 8, 2026: full mirror failed at 5,419,421,696 bytes (~11:53 AM EST) — "Disk quota exceeded". Nov 27: three attempts failed the same way (headroom < 1 GB then). Nov 19–22: five runs failed at the same ceiling (~105 GB effective usage).
- `df` lies on this VM: it shows ~45–50 GB device-free. Never trust `df`; only a real test write (or `fallocate`) proves writability. (No new probe write was made in this read-only assessment; the Dec 8 failure 3 hours before this assessment is the fresh evidence.)
- `~/workspace/backups/` is 56 GB (two fulls: 24.4 + 29.6 GB). Biggest workspace consumers: `backups/` 56 GB, `space-versions/` 22 GB, `ts-spaces/` 6.0 GB, `combined/` 4.7 GB, `photos/` 4.5 GB.
- **What frees it (his pick, in his own earlier terms):** empty the Nov 27 trash (~4.97 GB, expires Dec 28 — frees nothing until emptied, and ~5 GB alone is NOT enough; a full mirror needs ~30 GB headroom); free ~30 GB from `backups/` / `.jarvis` (~19 GB per Dec 1 advisory) / `space-versions/`; raise the quota; or move the backup target off the VM (OneDrive/Mac) first, verify it there, and only then prune the local copy.
- Do NOT delete the Nov 18 full or the Oct 22 trusted full to make room — that destroys the only good copies to save the next copy.

---

## 6. Ext HD (SSD + SSD Fast) and the two partitions (sandbox + clean) — reachability

### Reachability table

| Item | What it is (per records) | Reachable from this VM? | What it needs |
|---|---|---|---|
| **1TB Fast** (ext SSD on his Mac) | Holds `Backups/`, `Keys/`, `Photos-Encrypted-2026-10-13.sparsebundle`, `Manuel-Archive/` (verified Nov 22 via device files list). The ext drive in use since Nov 22 ("EVE is no longer a drive" — his words). | **NO.** Mac file server port 8445 DOWN (Nov 22); http server 8444 died Oct 9 mid-pull; `/Volumes/EVE` not mounted Dec 8; Mac/EVE leg input 1145h old. VM raw sockets are blocked here (ping / TCP probe fail "Operation not permitted"), so the Mac cannot even be probed from the VM. Known Tailscale: VM 100.103.249.41, MacBook 100.125.1.28. | His hands: restart the Mac file server (`python3 -m http.server 8444` + port 8445 service) or copy via Finder / OneDrive folder. |
| **SSD** (second ext SSD) | "Both the SSD and the SSD Fast" = two external SSDs on his Mac. Volumes seen Nov 22: `1TB Fast`, `LaCie 2TB`, `SANDBOX`, `SANDBOX 1`, `TRANSFER`, `TRANSFER 1`, `Recovery`, Time Machine localsnapshots. Which volume is "the SSD" vs "SSD Fast" is **not pinned in the records** — likely 1TB Fast is one of them; the other may be the LaCie 2TB. | **NO** — same as above, Mac-local. | His confirmation of which volume is which (see open questions). |
| **SSD Fast** | Presumably the 1TB Fast volume (see above). | **NO** — Mac-local. | His confirmation. |
| **SANDBOX partition/volume** | Mac volume. Sep 21: holds `_WORK`, `To-Delete-Quarantine`, `To-Review`. Oct 3: holds `_WORK`, `sequence`, `To-Delete-Quarantine`, `To-Review`. | **NO** — Mac-local, not mounted on the VM. | His hands on the Mac. |
| **SANDBOX 1 partition/volume** | Mac volume. Sep 21: holds `_INBOX`, `_WORK`, `_OUT`, `_QUARANTINE`, `To-Delete-Quarantine`, `Duplicates-Suspected`, `To-Review`, `TempSwap`. | **NO** — Mac-local. | His hands on the Mac. |
| **"Clean" partition** | **No volume literally named "clean" appears in any record checked.** Most likely meaning: the clean/working copy (vs sandbox), or a partition he calls clean. | **NO** — cannot even identify it from the VM. | His confirmation of which volume/partition is "clean". |
| **LaCie 2TB** | Mac volume; top level listed empty (0 entries) Nov 22. | **NO** — Mac-local. | His hands if it is to be a copy target. |
| **TRANSFER / TRANSFER 1** | Mac volumes; TRANSFER holds `_BACKUP`, `_REPORTS`, `_SWAP`, `Archive` (Oct 3). | **NO** — Mac-local. | His hands. |
| **mac-home-mirror (VM copy of his Mac home)** | `~/workspace/mac-home-mirror/`, 561 MB, Oct 9/10 partial pull (75 files; Desktop/Documents/Downloads partial; server died mid-download). Desktop pull still pending. | YES — local on VM, but stale and partial. | Mac file server restart (his hands) to resume with `wget -c`. Excluded from the full mirror by design. |

### Test artifacts — logical to mirror vs keep local/partition-only

"Not logical as the upload of all test artifacts" — assessed:

| Class | Examples (size) | Verdict |
|---|---|---|
| **MIRROR — source of truth** | `your_files/`, `goals/`, `MEMORY.md` + `~/memory/`, `game-data/` (57 DBs), `bridge-new/`, `eve-self/`, `tts-player/` + stories/audio, site sources, keeper repo content, manifests, key-file copies (encrypted) | Mirror on all legs (slim legs carry docs/small files; full archive carries all). |
| **MIRROR — slim core only** | `backup-mirror` core (DBs, bridge, Eve, TTS, memory, configs) | The Google one-click package (§3 Tier 1). |
| **KEEP LOCAL / PARTITION-ONLY — regenerable test/build snapshots** | `space-versions/` (22 GB: `uss-nimitz-fury-site` 7.1 GB, `uss-nimitz-fury-dev-server` 5.0 GB, `uss-nimitz-fury-dev` 2.6 GB — v1/v2/v3 + live Lovable space versions), `ts-spaces/` (6.0 GB, 91,559 files — test-space snapshots) | NOT logical to upload to the slim mirrors (Docs/Gmail/Sites) and questionable inside the full archive: they are 28 GB of the ~30 GB full mirror and are regenerable build outputs. They ride inside today's full archive only because `build_full_mirrors.sh` excludes just `backups/` and `mac-home-mirror/`. **Design recommendation (his pick, not an action):** split the full mirror into full-core + test-artifacts archives, or exclude `space-versions/` + `ts-spaces/` from the full and mirror them separately to 1TB Fast only. This single change would cut the full mirror from ~30 GB to ~2–5 GB and largely dissolve the quota blocker. |
| **KEEP LOCAL — quarantine / duplicates / temp** | SANDBOX `_QUARANTINE`, `To-Delete-Quarantine`, `Duplicates-Suspected`, `To-Review`, `TempSwap`; `combined/` (4.7 GB); `.jarvis/` staging; `self_improvement/staging/`; `node_modules/`, `.git/`, caches | NOT logical to mirror. Quarantine and suspected-duplicates are by definition not mirror-worthy; temp/swap is transient. `To-Review` items graduate to the mirror only after he reviews them. |
| **KEEP LOCAL — regenerable media** | Per-book MP4s, build outputs in `builds/` / `build-drives/` | NOT logical to mirror (already excluded from `backup-mirror` by design). |
| **KEEP LOCAL — photos working set** | `~/workspace/photos/` (4.5 GB, 11,654 items) | In the full archive; the full iCloud library (~208,000 items) goes to OneDrive per his Nov 22 pick, not Google. Photos-Encrypted stays on 1TB Fast. |

Note: the Dec 8 manifest shows the workspace at 145,330 files, of which `ts-spaces/` alone is 91,559 files — test artifacts dominate the mirror by file count as well as size.

---

## 7. Exact blockers and taps needed

| # | Blocker / tap | Who | Notes |
|---|---|---|---|
| 1 | **USS-1808 quota — GATING.** Free ~30 GB, raise the quota, or move the backup target off the VM. | Robert's pick | Trash (~4.97 GB) alone is not enough. Do not delete the Nov 18 or Oct 22 fulls. |
| 2 | **His passphrase** for the encrypted full archive (his fingers only, never stored/in chat) | Robert | Needed to create/verify any new full mirror. |
| 3 | **Dec 1 Mirror Three delivery (SHIP-24):** Leg 1 OneDrive upload; Leg 2 Google Docs import; Leg 3 Gmail send | Robert's tap/hands | Staged, verified, recovery-tested; nothing has left the VM. Leg 1 needs his Mac OneDrive folder or a signed-in browser session. |
| 4 | **Dec 2 P1:** file the one Jira ticket + create 4 Confluence pages (browser work; drafts ready) | Robert's tap (browser) | Then mirror updates per §2. |
| 5 | **Mac file server restart** (ports 8444/8445) | Robert's hands on the Mac | Gates every VM↔Mac leg: 1TB Fast Copy 3, Desktop pull resume, OneDrive-via-Mac route. |
| 6 | **Confirm volumes:** which is "SSD" vs "SSD Fast"; which partition is "clean" | Robert | No volume named "clean" in records; "SSD" identity unpinned. |
| 7 | **Confirm the test-artifact split** (§6): exclude `space-versions/` + `ts-spaces/` from the full mirror (or split core vs test-artifacts archives) | Robert's pick | Would cut the full mirror from ~30 GB to ~2–5 GB. Changes what "full" means — his call. |
| 8 | **Mirror keep rule** (folder + keep-count) | Robert | NOT armed; nothing pruned until he confirms. |
| 9 | **Nightly mirror cron re-enable** | Robert's word only | DISABLED since Nov 22. Do NOT re-enable without it. |

### What was NOT done (per task scope)
No backup written, no mirror run, no file deleted or moved, no cron/automation created. No new probe writes to the VM disk. No live Atlassian check, no OneDrive remote check (no route from VM), no Mac/EVE access (not reachable). Google Drive and Google Sites checks were read-only and live.
