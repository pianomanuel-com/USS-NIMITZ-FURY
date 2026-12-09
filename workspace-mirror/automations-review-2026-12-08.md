# Automations Review — Dec 8, 2026

**Scope:** PROPOSAL ONLY. Nothing was created, enabled, disabled, paused, or deleted. All kills / pauses / re-enables need Robert's per-item tap. "Allow all always all at once" is PENDING (not granted).

**Verified live:** `cron.list` (include_disabled=true) + `cron.status` per job + recent `cron.runs`, Tue Dec 8, 2026, ~15:30 EST.

## 1. Current automations (live state)

### User jobs — enabled (22)

| Job | Schedule | Purpose | Live health (Dec 8) |
|---|---|---|---|
| audiobook-material-watch-daily | Daily 09:14 | Watch for new audiobook/TTS material | HEALTHY — ran today, found 12 new items |
| bookmarks-daily-maintenance | Daily 03:14 | Ingest/maintain canonical bookmarks | HEALTHY — ran today, +489 URLs, canonical now 3,377 |
| contact-count-watch | Daily 07:14 | Read-only contacts drift check | HEALTHY — ran today after 41-day gap; big moves (iPhone 4,357 → 633) |
| cross-talkback-hourly | Every 1h | Combined AI hourly / Message in a Bottle watchdog | WORKING — 1 fail today 11:55 (disk quota, bookkeeping only), recovered; loop silent since Oct 14 |
| daily-release-book | Daily 08:00 | Build release-book DOCX + email it | WORKING — Edition 63 today (first since Oct 28); Jira staging file 47 days stale (Oct 22) |
| daily-storage-check | Daily 08:14 | Storage check | HEALTHY — succeeded today |
| dashboard-daily-refresh | Daily 06:14 | Dashboard rebuild + source refresh | HEALTHY — succeeded today |
| dr-mirror-daily-check | Daily 06:14 | DR mirror check (3 mirrors) | UNVERIFIED — has NEVER run (no runs on record) |
| evening-tap-roundup | Daily 20:14 | Evening tap roundup | HEALTHY — succeeded today |
| jira-retro-briefing | Fri 10:00 | Friday Jira retro briefing | HEALTHY — ran today (manual), full retro produced |
| lira-daily-build | Daily 06:05 | Lira daily build (timestamped, verified) | HEALTHY — v1.51 PASS, 98/98 integrity |
| manuelops-build-check | Mon/Wed/Fri 20:00 | ManuelOps build check | WORKING — the check runs; the SITE is down (pianomanuel.com cert/DNS) |
| morning-drafts | Daily 09:14 | Morning email triage → drafts | HEALTHY — ran today, no drafts needed |
| nightly-workspace-mirror | Daily 02:14 | Nightly full workspace mirror backup | FAILING — **6 consecutive failures**, last success Nov 18; Dec 8 fail = disk quota, truncated 5.4 GB archive, unverifiable |
| overnight-build-compounding | Daily 02:14 | Overnight compounding build (--no-email) | 1 consecutive failure (last run failed; prior run succeeded same morning) |
| parallel-one-daily-sync | Daily 07:14 | Parallel One daily up/down sync | HEALTHY — succeeded today |
| piano-nudge | Daily 16:14 | Piano practice nudge | HEALTHY — succeeded today |
| remarkable-device-sentinel | Daily 02:14 | reMarkable device daily check | FAILING — **2 consecutive failures**, last success Sep 22 (77 days ago) |
| rodgon-art-reminder | Daily 19:14 | Rodgon art practice reminder | HEALTHY — succeeded today |
| security-machine-check | Every 6h | Security Officer watchdog (VM + EVE CI) | HEALTHY — today flagged Mac/EVE leg stale 1,145h (gap streak 2) |
| weekly-bug-kill-triage | Fri 16:00 | Weekly bug-kill triage (Jira PMC bugs) | FAILING — blocked on Atlassian sign-in; last success Oct 23 (46 days); 1 consecutive failure |
| weekly-holistic-performance-pass | Mon 06:14 | Weekly holistic performance pass | FAILING — blocked on login.live.com (OneDrive) + Atlassian sign-in; last success Oct 19 (50 days); **2 consecutive failures** |
| weekly-social-post | Sat 11:14 | Weekly social post draft (never auto-publish) | HEALTHY — succeeded today |
| work-security-check | Daily 17:14 | Work + security check 5:15 PM | HEALTHY — succeeded today |

### User jobs — disabled (2, verified live)

| Job | Schedule | State | Notes |
|---|---|---|---|
| hourly-status-email | Every 1h | **DISABLED — verified via cron.status (enabled: false, next run: null)** | Robert said "stop" Dec 8. Do NOT re-enable. (Note: its 11:37 AM run today noted the cron still showed enabled at that moment; the disable landed after — current live state is disabled.) |
| github-push-watch-overnight | Every 30m | **DISABLED (self-disabled by its own run)** | Past Oct 2 deadline; repo returns 404 (not selected in GitHub App installation); blocked on github connector. |

### Deleted by Robert Dec 8 — confirmed ABSENT from live list, do NOT recreate
conversation-import-watch, daily-bot-usage-report, daily-standup-10am, nia-webinar-registration-nudge, daily-ai-sync-update, heinz-chapel-ticket-watch, morning-news-briefing. (conversation-import-watch and daily-standup-10am still appear in this morning's run history — they ran before he deleted them.)

### System jobs — out of scope, do not touch
24 × feed-pulse-00…23 (hourly, runtime-managed) + profile-image (weekly). These are Muse system jobs, not Robert's automations.

## 2. Five NEW Automations (proposed — none created)

### N1. publish-mirror-health-watch
- **Purpose:** Daily proof that publish/mirror is actually live — fly-in v15 still serving, Bridge/TTS pages not 404, DNS resolving, prod + dev parity, and whether a deploy target exists (STAR-49).
- **Schedule:** Daily 07:00 EST.
- **Watches/does:** Probes the live site URLs, checks DNS + TLS, compares prod vs dev build versions, reports deploy-target status.
- **Success measure:** One green/red verdict each morning with the named blocker when red; zero false "live" claims (a claim only counts if the probe actually loaded the page).

### N2. database-link-sync-verifier
- **Purpose:** Verify the linked databases actually agree — Jira ↔ GitHub ↔ Confluence links, slim search-index row counts, Lira integrity, and the FK violations found Dec 8 (298 in links/repos.sqlite3 and repos/repos.db).
- **Schedule:** Daily 06:30 EST.
- **Watches/does:** Runs integrity_check on all trunk DBs, re-counts the slim index, samples Jira/GitHub/Confluence cross-links, reports FK/integrity failures.
- **Success measure:** integrity_check PASS on every trunk DB and link-health ≥ 95%; any FK/integrity failure named the same day it appears.

### N3. tts-access-audit
- **Purpose:** Audit the TTS Room door — 18+ check present, double Google+Microsoft auth intact, offline-hours top-up working, and which door (Ship vs TTS Room) each entry used.
- **Schedule:** Weekly, Wed 09:00 EST.
- **Watches/does:** Reviews access/auth logs for the TTS Room and both doors, flags failed or anomalous entries, confirms the 18+ gate and double-auth are still enforced.
- **Success measure:** Audit log matches expected doors with zero unexplained entries; any unauthorized or failed entry flagged within one week.

### N4. backlog-sprint-burndown
- **Purpose:** Twice-weekly Jira backlog / sprint burn-down — open vs closed counts, burn-down trend, stale tickets (KAN-109 impediment, 25 tickets with no Confluence page).
- **Schedule:** Mon + Fri 09:00 EST.
- **Watches/does:** Pulls KAN/SHIP counts, computes burn-down vs prior week, lists tickets stale > 30 days and tickets missing Confluence pages.
- **Success measure:** Burn-down numbers published twice weekly without fail; stale-ticket count trending down week over week (or explicitly named if it rises).

### N5. security-zephyr-watch
- **Purpose:** Daily security + Zephyr/test watch — re-check the Dec 7 evening security cluster until Robert gives a verdict, plus Zephyr test-execution status and model-gateway health (PopRouter credits, OpenRouter 429s, Meta billing).
- **Schedule:** Daily 18:00 EST.
- **Watches/does:** Scans Gmail/Outlook for new security alerts and login codes, checks Zephyr/test runs, reports gateway status from live probes, never assumes.
- **Success measure:** Any new security event surfaced within 24 hours; gateway status reported from a live check each run; the Dec 7 cluster stays listed as unanswered until he rules on it.

## 3. Older automations — review + kill candidates (for his tap only; NOTHING killed)

### KEEP — doing their intended purpose
audiobook-material-watch-daily, bookmarks-daily-maintenance, contact-count-watch, daily-storage-check, dashboard-daily-refresh, evening-tap-roundup, jira-retro-briefing, lira-daily-build, manuelops-build-check, morning-drafts, parallel-one-daily-sync, piano-nudge, rodgon-art-reminder, security-machine-check, weekly-social-post, work-security-check, daily-release-book (see conflict below), cross-talkback-hourly (see note).

### KILL / PAUSE CANDIDATES — named for his per-item tap
1. **nightly-workspace-mirror — PAUSE now (then fix or kill).** 6 consecutive failures, last success Nov 18. Fails on disk quota and leaves truncated, unverifiable 5.4 GB archives. Under the three-fails rule below it already qualifies for pause. Needs quota fixed + a verified full mirror before any re-enable.
2. **remarkable-device-sentinel — KILL unless the reMarkable is still in use.** Last success Sep 22 (77 days), 2 consecutive failures. It has not successfully checked the device in over two months.
3. **weekly-bug-kill-triage — PAUSE until Atlassian sign-in is restored.** Last success Oct 23; blocked on pianomanuel.atlassian.net sign-in (his tap). It cannot do its purpose at all right now. Reconsider killing if N4 (backlog-sprint-burndown) takes over triage.
4. **weekly-holistic-performance-pass — PAUSE until sign-ins are restored.** Last success Oct 19; 2 consecutive failures; blocked on login.live.com (OneDrive) + Atlassian sign-in (both need his action).
5. **github-push-watch-overnight — KILL (delete).** Already disabled by its own run; purpose is dead (repo never selected in GitHub App; Oct 2 deadline passed). Deleting only cleans up a dead definition.
6. **dr-mirror-daily-check — WATCH, don't kill yet.** Never run; first verify it fires Dec 9 06:14. If it never fires or fails, it becomes a kill candidate.

### REVIEW, not kill
- **cross-talkback-hourly:** Functioning as a watchdog, but the loop it watches has been silent since Oct 14 and its checks keep hitting the same stale schema gaps (missing ack/sender columns). Keep for now; consider dropping to daily if silence continues another month.
- **hourly-status-email:** Already disabled per his Dec 8 "stop". Leave disabled; not a kill candidate (keep the definition in case he wants it back).

## 4. Three-fails-pause policy (proposed rule)

1. **What counts as a fail:** a scheduled run whose status is `failed` — runtime failure, worker-reported incomplete work, or blocked on an account action only the user can take. NOT a fail: a run that `succeeded` with findings to report, or a run skipped because the account was out of tokens.
2. **What counts as consecutive:** back-to-back scheduled runs with no success between them. Manual runs count the same as scheduled runs. The counter resets on any success.
3. **At three consecutive failures:** Eve pauses the job (sets enabled=false) on the next check and sends Robert one notice naming the job, the three failures, and the last error text. No further runs until he taps.
4. **Re-enable requires verification, in this order:** (a) the root cause is named and fixed (quota cleared, sign-in restored, connector reconnected); (b) one manual run succeeds end-to-end; (c) the run's output is checked against its intended purpose — not just "succeeded", but the actual deliverable exists (e.g. the mirror decrypts and verifies, the bug scan actually read Jira, the sentinel actually reached the device).
5. **Who decides:** Eve pauses; only Robert re-enables or kills, one tap per job. No blanket re-enable — "Allow all always all at once" is NOT granted.
6. **Already at threshold today:** nightly-workspace-mirror (6 fails) — pause now, pending his tap. One fail away: remarkable-device-sentinel (2), weekly-holistic-performance-pass (2).

## 5. OPEN DECISION — daily-release-book vs overnight-build-compounding

Both jobs build/release documentation overnight and overlap:
- **daily-release-book** (Daily 08:00) — builds the DOCX book AND emails it to pianomanuel@gmail.com. Succeeded today (Edition 63). Its Jira staging input is 47 days stale.
- **overnight-build-compounding** (Daily 02:14, --no-email) — builds/compounds without emailing. 1 consecutive failure (last run failed; the run before it succeeded the same morning).

His call, three options:
- (a) Keep **daily-release-book only** (it emails, which is what he reads) and kill compounding.
- (b) Keep **overnight-build-compounding only** and drop the email leg.
- (c) Keep both with split purpose — compounding builds nightly, release-book emails weekly instead of daily.

Nothing changes until he picks.
