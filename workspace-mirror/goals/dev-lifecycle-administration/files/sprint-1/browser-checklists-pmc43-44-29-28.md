# Sprint 1 Browser Checklists — PMC-43 / PMC-44 / PMC-29 / PMC-28

**Prepared by:** Carol Benson (PM) + Marcus Hale (EM), 2026-09-19.
**Mode:** READ-ONLY. This whole pass is a live-browser execution script for the parent agent — **zero Jira/GitHub writes**. Do not reassign, reconfigure, retry failures, or submit any form.
**Login rule (standing):** check-only — verify existing signed-in sessions; never submit login forms. If one check fails (e.g., a session expired), stop that section and move on; note it for Robert.

---

## PMC-43 — Verify SQA issues #13 and #16–#23 assigned to pianomanuel (GitHub)

**Why:** Feeds PMC-42. The lane decision should be ratified with confirmed assignee facts. Per the proposal's technical approach: open each issue, record assignee, record state, list mismatches — never reassign.

### URLs (9 issues — private repo pianomanuel/ManuelOps)
- https://github.com/pianomanuel/ManuelOps/issues/13
- https://github.com/pianomanuel/ManuelOps/issues/16
- https://github.com/pianomanuel/ManuelOps/issues/17
- https://github.com/pianomanuel/ManuelOps/issues/18
- https://github.com/pianomanuel/ManuelOps/issues/19
- https://github.com/pianomanuel/ManuelOps/issues/20
- https://github.com/pianomanuel/ManuelOps/issues/21
- https://github.com/pianomanuel/ManuelOps/issues/22
- https://github.com/pianomanuel/ManuelOps/issues/23

### Procedure per issue
1. Open the issue URL in the signed-in browser session (repo is private; the GitHub saved login must be active).
2. Record these fields:
   - **Title** (verbatim)
   - **Assignee** — expected value: `pianomanuel`
   - **State** — open or closed
   - Confirm title/body/labels are unchanged vs the Sep-16 pass (eyeball check; do not edit anything)
3. Move to the next issue. If a URL 404s or the session isn't signed in: stop this section, record which URL failed, move to PMC-44 — do not retry.

### What counts as a mismatch (do NOT reassign — assignment is a write; Robert's call)
- Assignee is anything other than `pianomanuel` (blank counts as a mismatch)
- State is closed when it was open at the Sep-16 baseline, or open when expected closed
- Title/body changed in a way you can't explain from the Sep-16 pass

### Output
A 9-row verification table: issue # | title | assignee | state | mismatch? (yes/no, with detail). Mismatches get listed explicitly with exact issue numbers — no silent "looks fine."
Traceability: Robert's MWF 10 AM standup covers GitHub state; this is its raw material. Feeds PMC-42 per proposal dependency PMC-43 → PMC-42.

---

## PMC-44 — Re-check GitHub ManuelOps open/closed counts

**Why:** Integration-health signal for the standup; output feeds the daily release book.

### URL and list filter
- Go to: https://github.com/pianomanuel/ManuelOps/issues
- Use the built-in list filters (top of the issues list):
  - Click **"Open"** → record the open count shown
  - Click **"Closed"** → record the closed count shown
- Record the exact filter text used (e.g. `is:issue is:open` if the search box shows a query string). Do not create or modify any issue, label, or milestone.

### Baseline to diff against
- **36 open / 0 closed** — recorded 2026-09-18 (source: sprint proposal §1 technical approach + proposal table "Re-check GitHub ManuelOps open/closed counts (36 open / 0 closed)").

### Procedure
1. Record open count and closed count with the filter used.
2. If the open count differs from 36 or the closed count differs from 0: open the issues list and **list each newly opened or newly closed issue by number and title** (do not edit or comment on them).
3. Cross-check narrative (read-only): the GitHub open count and the Jira PMC open count should tell a consistent story for the standup briefing — note any large divergence, don't try to reconcile it by writing anywhere.

### Output — one-paragraph health note (template for the release book)
> GitHub ManuelOps issue counts re-checked [DATE]: **N open / M closed** (filter: `___`), vs the 2026-09-18 baseline of 36 open / 0 closed. [No new issues opened and none closed since baseline. | Since baseline: opened: #N (title), …; closed: #N (title), …. ] Counts are [consistent / inconsistent] with the current Jira PMC open count. Verdict: [healthy / needs Robert's attention because ___].

### What counts as a mismatch
- Any issue opened or closed since 2026-09-18 without a known cause (newly-opened bugs Robert didn't order; issues closed without a recorded resolution)
- The issues list page failing to load or counts not rendering

---

## PMC-29 — ManuelOps on the Jira Development page (GitHub↔Jira link health)

**Why:** Confirms the GitHub for Atlassian integration is live — commits/PRs/branches from ManuelOps surface in Jira.

### Navigation
1. Open the PMC project on the Atlassian site: **pianomanuel.atlassian.net** → Jira → project **PMC**.
2. Go to **Project settings → Development** (the GitHub for Atlassian app panel). If a deep link works, `https://pianomanuel.atlassian.net/jira/software/projects/PMC/settings/development` — otherwise navigate via Project settings; do not click into any "Configure" or settings-edit control.
3. **Capture the connection status line verbatim** (e.g. "Connected — pianomanuel/ManuelOps", or whatever text appears, including any error text).

### Development-panel check on a real issue
4. Open any live PMC issue (e.g. https://pianomanuel.atlassian.net/browse/PMC-42) and expand its **Development** panel.
5. Record whether **ManuelOps commits, pull requests, and branches render** — yes/no per type, with one example each if present (commit hash prefix + date, PR number, branch name).
6. Record the **six-month backfill status** as shown (ties to PMC-28 — see next section): capture values like **queued / processing / complete** verbatim.

### What counts as a mismatch — and the hard boundary
- Status line shows disconnected, error, or the app missing from the Development page
- Development panel shows no ManuelOps data (empty or missing)
- **Do not reconfigure anything.** No "Reconnect," no OAuth re-auth, no settings changes — those are writes and need Robert.

### Output
One note: connection status line (verbatim) + per-type render yes/no + backfill state + "no configuration changed." If disconnected: the exact error text, flagged for Robert.

---

## PMC-28 — Six-month GitHub backfill status

**Why:** Verifies the historical GitHub data (commits/PRs/branches, six months) actually landed in Jira — the read side of the integration PMC-29 checks.

### Where the backfill status appears
- Same place as PMC-29's check: **PMC Project settings → Development** (GitHub for Atlassian app panel). The backfill/sync status is shown in that panel (may be labeled as sync status, backfill progress, or repository sync state).
- Also visible per-repository in the panel's connected-repository list, if the app shows one.

### Exact status text to capture
Copy the status text **verbatim**, including progress indicators. Expected value vocabulary (per proposal): **queued / processing / complete**. Also capture:
- The date/timestamp attached to the status if one is shown
- Any error or "last synced" line, verbatim
- Which repository the status refers to (expected: `pianomanuel/ManuelOps`)

### What "complete" looks like vs stalled
- **Complete:** status reads "complete" (or equivalent) with a timestamp after the integration was set up; the PMC-29 Development-panel check shows ManuelOps commits/PRs/branches rendering on real issues.
- **Stalled:** status reads "queued" or "processing" with an old timestamp (hours/days without progress), or an error state, or the Development panel shows no ManuelOps data despite "complete." Capture the exact text and the age — **do not trigger a re-sync or re-backfill** (writes need Robert).

### Output
One note: backfill status (verbatim) + timestamp + complete-vs-stalled verdict + which repository it covers. Ties to PMC-29: the two checklists run in the same session and their statuses must agree (a "complete" backfill with empty Development panels is a mismatch — report it, don't fix it).

---

*All four checklists executed read-only. No issues created, moved, edited, assigned, or transitioned. No configuration changed. Mismatches are listed explicitly and handed to Robert.*
