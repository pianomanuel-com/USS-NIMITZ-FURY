# PMC-21 — Test intents for the 5 remaining test-suite gaps

**Squad B (tech lead: Victor Salazar) · Sprint 1 ("Verify, decide, prepare.") · Prep only — NO test code**
**Date:** 2026-09-19 · Suite: `~/workspace/social-two-way/test_two_way.py` (read-only run, results written to `/tmp/pmc21-suite-run/results-2026-09-18.md`)

## 1. Gap count confirmation (verified read-only)

The suite was run **read-only** (no writes to `~/workspace/social-two-way/`, results redirected to `/tmp`):

> **15 PASS, 0 FAIL, 5 GAP** — Run: 2026-09-19 16:32 UTC

The gap list is **exactly the same 5** documented on 2026-09-18. Nothing opened, nothing closed:

| # | Suite line (status) | Verdict |
|---|---|---|
| 1 | `[GAP ] threads write publish-post available to user` | Unchanged — skill gates publish-post to Meta employees |
| 2 | `[GAP ] instagram write follow/unfollow command` | Unchanged — `unknown instagram-cli command 'follow'` |
| 3 | `[GAP ] facebook write friend-request command` | Unchanged — `unrecognized subcommand 'friend-request'` |
| 4 | `[GAP ] threads write follow command` | Unchanged — `no follow subcommand in threads-cli` |
| 5 | `[GAP ] iphone write siri/shortcuts/app-launch command on device` | Unchanged — 36 commands exposed, zero Siri/Shortcuts matches, connection=online |

Evidence: `/tmp/pmc21-suite-run/results-2026-09-18.md` (fresh suite output; totals line `15 PASS, 0 FAIL, 5 GAP`).

## 2. Test intents (one per gap)

Each intent pins a **known-missing capability** so that, if the capability ever appears (new CLI subcommand, skill gate lifted, new device command), the GAP can be promoted to a real assertion. None of these are test code — they are the intent each future test must express.

### GAP-1 — Threads publish-post availability
- **What it pins:** whether the current user (Robert) can publish a Threads post from the automation host. Today the answer is *no* — `threads-cli publish-post --help` renders, but the skill gates it to Meta employees.
- **Platform path:** `threads-cli publish-post` (Threads CLI).
- **Future assertion:** a missing-arg/dry-run probe of `publish-post` must return the *usage* form, not an employee-gating error. The suite must still **never execute a real publish** — capability presence only.
- **Network-dependent:** YES (CLI auth + skill policy check).

### GAP-2 — Instagram follow/unfollow command
- **What it pins:** whether `instagram-cli` exposes a `follow` (and `unfollow`) subcommand. Today it does not: probe returns `Error: unknown instagram-cli command 'follow'`.
- **Platform path:** `instagram-cli follow [--account-id <id>]` (Instagram CLI).
- **Future assertion:** the command name resolves (probe returns missing-arg error, not unknown-command). If it ever resolves, the intent covers follow **and** unfollow symmetry plus idempotency (follow of an already-followed handle must not error out the suite run).
- **Network-dependent:** YES.

### GAP-3 — Facebook friend-request command
- **What it pins:** whether `facebook-cli` exposes a `friend-request` subcommand. Today: `error: unrecognized subcommand 'friend-request'`.
- **Platform path:** `facebook-cli me friend-request` (Facebook CLI).
- **Future assertion:** the subcommand resolves; missing-arg probe returns usage instead of "unrecognized subcommand".
- **Network-dependent:** YES.

### GAP-4 — Threads follow command
- **What it pins:** whether `threads-cli` exposes a `follow` subcommand. Today: `no follow subcommand in threads-cli` (only `followers`/`following` reads exist).
- **Platform path:** `threads-cli follow [--account-id <id> --user-id <id>]` (Threads CLI).
- **Future assertion:** the subcommand resolves; missing-arg probe returns usage instead of "unrecognized subcommand".
- **Network-dependent:** YES.

### GAP-5 — iPhone Siri/Shortcuts/app-launch command
- **What it pins:** whether the paired iPhone's device surface exposes any command for Siri, Shortcuts, or app/URL launching (the alternative automation path when platform CLIs lack write commands). Today: 36 commands exposed, none matching `shortcut|siri|open|launch|intent|url`.
- **Platform path:** device-describe surface on the paired iPhone (currently read via the cached `device.describe` record; today: connection=online).
- **Future assertion:** the command inventory must contain at least one Siri/Shortcuts/app-launch entry; the intent must then verify the command accepts a dry-run/preview argument (launching nothing real) before any automation claims it.
- **Network-dependent:** NO — the inventory check is a local device/describe read. (Whether the phone is reachable is a precondition, not a platform-network dependency.)

### Coverage note (TikTok / SoundCloud)
TikTok and SoundCloud are `public-read-only` platforms in the master DB — **no CLI exists for either** (no `tiktok-cli`, no `soundcloud-cli` on the host; verified by their absence from the suite's PATH coverage). There is therefore no CLI path to map a test intent to for these two platforms; no gap is recorded for them because the suite never claimed to cover them. If CLIs appear, that is a *new* capability entry, not one of these 5 gaps.

## 3. Proposed run order (offline-first)

1. **GAP-5 (iPhone Siri/Shortcuts inventory)** — offline-runnable; no platform network calls.
2. **GAP-1 (Threads publish-post)** — network, content write.
3. **GAP-2 (Instagram follow/unfollow)** — network, social-graph write.
4. **GAP-4 (Threads follow)** — network, social-graph write.
5. **GAP-3 (Facebook friend-request)** — network, social-graph write.

Rationale: the offline intent always runs and costs nothing; the three social-graph intents group together because they share the same promotion trigger ("a CLI gained a social-graph write command"); the content-write intent (GAP-1) precedes them as it is the most likely to flip (a skill gate change, not a new command).

## 4. Constraints restated (standing)
- The suite's write tests are **capability-presence probes only** — no write is ever executed against any platform. Any future promotion of a GAP to a test must keep that property.
- No changes were made to the suite or the workspace in this task: evidence lives only in `/tmp`.
