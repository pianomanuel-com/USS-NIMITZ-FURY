# PMC-45 + PMC-46 — Coverage check + standing-rules audit (Sprint 1, 2026-09-19)

**Runner:** Dana Whitfield, Squad A tech lead (read-only; zero Jira writes, zero code changes)
**Scope:** `~/workspace/goals/dev-lifecycle-administration/files/epic-snapshots/` (7 files, snapshot set captured 2026-09-16 ~01:40 EDT; see PMC-47 manifest for inventory)

## (a) Workstream snapshot coverage

### Covered (have dedicated snapshot files)
1. **Epic/Jira overview** — `00-epic-overview.md` (captured by Eve, owner Robert Manuel, purpose: point-in-time snapshots under one Jira PMC Epic)
2. **GitHub** — `snapshot-github.md` (pianomanuel/ManuelOps: 36 open issues, SQA issues #13/#16–#23, site/ contents, no public push)
3. **Beta testing** — `snapshot-beta.md` (7 PASS / 0 FAIL / 4 PENDING-BROWSER; release gate: no push without Robert's sign-off)
4. **Backups/encryption/mirrors** — `snapshot-backups.md` (AES-256-CBC PBKDF2, Robert holds keys; Google Drive + OneDrive verified; iCloud key pending)
5. **Contacts dedupe** — `snapshot-contacts.md` (1,035 approved deletions, 134 pending at capture, 6 protected near-duplicate groups)
6. **Azure lab** — `snapshot-azure-lab.md` (4-VM plan; **BLOCKED — no Azure subscription exists**)

### NOT covered (no snapshot file; all work since or outside the Sep 16 capture)
- Monopoly cosmology project (Levels 2–5, Mansion Principle, copyrighted © 2026 Joseph Robert Manuel, IV)
- Amble 1.0 life-timeline app
- Health-data package: PHI DB, doctor portal, HIPAA compliance DB, focus-group plan
- Emergency break-glass system + emergency-responders trunk DB
- Care product DBs: medicare-home-health, financial-check, care-circle
- Organ donation & end-of-life DB
- Check-ins + home-safety DBs
- Fund database (Senior Bonus Fund proposal)
- Submissions database
- Employee DB / 17-seat working dev-team (Ruth Calloway, Marcus, Carol, Eddie Marsh, Squads A/B)
- Full SDLC package: sdlc-master.md, trunk/non-trunk queues, bug-kill queue, audit DB, Maggie email draft
- VM environments rev-1.03 + auto-config suite rev-1.04
- Restore tool registry itself (`~/workspace/backups/restore/`)
- Full workspace encrypted backup 2026-09-19 02:22 UTC (783 MB, 38,130 entries)
- 49 Jira change-request tasks PMC-78..PMC-126 (created 2026-09-19 ~02:38 UTC)
- `social-two-way` private repo + social master DB (SoundCloud/TikTok)
- Resume/autobiography drafts, Rodgon worksheet, praise video
- Login automation runbook, device security audit, VM UI test request
- Jira sprint-push verification result (Sep 18 ~9:13 PM EDT)

**Coverage statement for the PMC-47 manifest:** the September snapshot set covers the 2026-09-16 ManuelOps state (6 workstreams); roughly **20+ workstreams/product lines active as of 2026-09-19 have no snapshot file**. A fresh capture cycle is recommended before archival is finalized (or the archive should be explicitly labeled as the Sep-16 baseline).

## (b) Standing rules reflected in the snapshot files

| Standing rule | Reflected? | Evidence / gap |
|---|---|---|
| Zero Jira writes without Robert | **YES (in spirit)** | snapshot-jira.md: "No issue titles, bodies, labels, states, or repo contents were changed during verification"; snapshot-github.md: same; subtask creation deferred to post-inspect. (Predates the PMC-78..126 create run, which was Robert-directed.) |
| No autonomous dev until PMC-76 defined | **PARTIAL** | Not stated verbatim (predates PMC-76); closest analog: "Do not push the last beta until Robert explicitly signs off" (snapshot-beta.md, 00-epic-overview.md). |
| Robert taps approval cards | **NO** | Absent from all snapshot files. |
| Encryption end-to-end; Robert holds keys | **YES** | 00-epic-overview.md ("Key copies exist only on Google Drive, OneDrive, iCloud"); snapshot-backups.md; snapshot-beta.md (key 505 bytes, mode 600). |
| iCloud Family Calendar untouched | **NO** | Absent. |
| Monopoly never for sale | **NO** | Absent — snapshots predate the Monopoly levels project entirely. |
| No invented data | **IMPLIED** | Counts reported as machine-verified (566 contacts / 596 emails / 711 phones; integrity_check ok; byte-matched mirrors); never stated as an explicit rule. |

## Dependencies / notes for coordinator
- Snapshot set is **stale relative to the current program** (3 days of active workstreams missing). Any archival should carry a "Sep-16 baseline" label, not imply current coverage.
- `snapshot-backups.md` mtime (Sep 18 21:15) is newer than its header capture date (Sep 16); file content unchanged from capture per header. The old PMC-38 restore approach (`~/workspace/your_files/contacts-post-dedupe.sql.enc`) no longer exists — the registry now points at `contacts-build/contacts-post-dedupe.sqlite3.enc`.
- PMC-45/46 verdict: **5 of 6 workstreams from the Sep-16 program have snapshots (Jira/Epic, GitHub, beta, backups, contacts, Azure) — one snapshot per workstream; 3 of 7 standing rules fully reflected, 1 partial, 3 absent.** Recommend refreshed snapshots + explicit rule statements before archive closure (Robert's call; move itself needs his approval).
