# Trunk Queue

Work slated to ride the **daily trunk build** (minor build, daily push to
trunk). Jira keys for the 50 change requests are TBD until they are created
in PMC (payload:
`~/workspace/goals/dev-lifecycle-administration/files/change-requests-50-jira-payload.md`).

**Robert's directive (2026-09-18): PRIORITIZE THE BURN DOWN CHART.** The Burn
Down epic PMC-66 and its tasks PMC-67 through PMC-76 sit at the very top of
this queue, ahead of everything else.

**Trunk decision (2026-09-18): GitHub.** The ManuelOps repo
(pianomanuel/ManuelOps, `main` branch) is the trunk for the daily minor
build. Everything stays Microsoft-compatible (TRUNK.md notes, Azure VM plans,
and Microsoft-side integration stay in play; nothing Microsoft gets broken).
Design doc: `~/workspace/queues/daily-trunk-build-design.md`.

Status values: `queued` | `in-progress` | `done` | `blocked`

## Burn Down — top priority (Robert's directive)

| # | Jira key | Work item | Priority | Status |
|---|----------|------------|----------|--------|
| 1 | PMC-66 | Epic: Burn Down | Highest | in-progress |
| 2 | PMC-67 | Dynamic website updates — release build M–F at 9:30 AM ET | High | in-progress |
| 3 | PMC-68 | Translation/i18n | Medium | in-progress |
| 4 | PMC-69 | Install-time location/camera/microphone permissions | Medium | in-progress |
| 5 | PMC-70 | Keep defaults and suggest alternatives | Medium | in-progress |
| 6 | PMC-71 | One-minute timeout | Medium | in-progress |
| 7 | PMC-72 | Fingerprint/Apple-standard reauthentication | Medium | in-progress |
| 8 | PMC-73 | Excel major-blocker report | High | in-progress |
| 9 | PMC-74 | Quarterly major releases | Medium | in-progress |
| 10 | PMC-75 | Biweekly minor releases | Medium | in-progress |
| 11 | PMC-76 | Work assignment / autonomous-development tracking | High | in-progress |

Notes:
- CR-14 ("Decide Monday–Friday 9:30 AM release automation") overlaps PMC-67:
  **linked to PMC-67, not duplicated** — no standalone CR-14 issue will be
  created.
- PMC-75 (biweekly minor releases) and PMC-67 (M–F 9:30 AM release build)
  both touch the release cadence the daily build serves; the daily build
  design references them.
- PMC-76 gates all autonomous development (hard rule): no autonomous dev
  until scope, authority, safeguards, and rollback are defined.

## Change requests (buildable, after Burn Down)

| # | Jira key | Change request | Priority | Status |
|---|----------|----------------|----------|--------|
| 12 | TBD (CR-47) | Security-directive audit across all artifacts | High | in-progress |
| 13 | TBD (CR-41) | Family Connect private full-stack/native auth layer | High | in-progress |
| 14 | TBD (CR-24) | Visual critique of doctor-portal rendered page | High | in-progress |
| 15 | TBD (CR-04) | Contacts auto read / sort / reclaim-space maintenance | Medium | in-progress |
| 16 | TBD (CR-13) | Verify daily release-book cron delivery | Medium | in-progress |
| 17 | TBD (CR-39) | Wire yellow-button live chat database (future build) | Medium | in-progress |
| 18 | TBD (CR-45) | Complete Amble private full-stack app | Medium | in-progress |
| 19 | TBD (CR-46) | Draft pianomanuel.com/Pianoamble scalability plan | Medium | in-progress |
| 20 | TBD (CR-33) | Expand masked research dataset for testing | Low | in-progress |
| 21 | TBD (CR-44) | Evaluate automatic speech-to-text for Voice Recorder | Low | in-progress |

## Rules
- Burn Down rows always stay on top, in PMC-66..PMC-76 order.
- The queue consumer (`~/workspace/queues/consume_trunk_queue.py`) processes
  entries top-down; each entry moves queued → in-progress → done (or blocked
  with a reason). Rows keyed to existing Jira issues (PMC-*) are worked in
  Jira; the build packages their outcomes.
- The daily build bumps the minor version in `~/workspace/queues/VERSION`,
  builds every `in-progress` item, verifies, then pushes to the GitHub trunk
  (`TRUNK_TARGET=github-manuelops-main`).
