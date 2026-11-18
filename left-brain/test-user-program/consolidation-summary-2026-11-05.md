# Test-user program v1 — consolidation summary (12 runs, Nov 5, 2026)

Program: `~/workspace/test-user-program/ci-animation-status.py`
Window: ~9:25 PM – 10:25 PM EST Nov 5, 2026 (runs at 21:23–22:21 EST;
timestamps in reports are UTC, Nov 6 02:23–03:21Z).
Reports: `~/workspace/test-user-program/reports/report-*.txt` (12 files)
Run log: `~/workspace/test-user-program/test-user-program.db`, table `runs` (12 rows)

## Result: 12/12 runs green, 0 failures

Total checks executed across all runs: 241 (11+14+16+17+17+20+21+25+28+29+29+34).
Every check passed in every run. No file changed during the hour: every
file hash is identical across all 12 reports (e.g. Eve animation
b90115c3affb8747, Bridge fly-in 189da5762d3ccbb5, all three site pages,
Gloria Logic bundle 3d50630172ddc2eb). All databases stayed integrity-ok.

| Run | UTC stamp | Passed | Failed | Check added (exercised next run unless noted) |
|-----|-----------|--------|--------|-----------------------------------------------|
| 1 | 02:23:52 | 11 | 0 | Baseline: animation, site, app, 3 DBs |
| 2 | 02:30:26 | 14 | 0 | Moises/Logic pipeline files (3) |
| 3 | 02:35:29 | 16 | 0 | Build states: 3D bridge prototype, one-top-two-trees doc |
| 4 | 02:40:31 | 17 | 0 | Keeper Actions last-known-state snapshot |
| 5 | 02:45:01 | 17 | 0 | Life-resume DB (added after run 5; first exercised run 6) |
| 6 | 02:50:44 | 20 | 0 | Confluence page catalog (100 pages) + 59-created record |
| 7 | 02:55:39 | 21 | 0 | Bridge API server file (parses ok, :8765) |
| 8 | 03:00:36 | 25 | 0 | Eve memory JSON + Anime host assets (3) |
| 9 | 03:05:30 | 28 | 0 | Comms drafts: teasers (HOLD), copyright prep, St. Stephen's letter |
| 10 | 03:10:53 | 29 | 0 | Repos inventory DB (19 repos, 4541 files) |
| 11 | 03:15:40 | 29 | 0 | Program self-check (added after run 11; first exercised run 12) |
| 12 | 03:21:22 | 34 | 0 | Sprint plans 1–4 (added BEFORE run 12, exercised in run 12) + self-check |

Note on ordering: runs 1–11 followed run-then-improve, so each new check was
first exercised by the following run. Run 12 reversed that (improve-then-run)
because there is no run 13 — the sprint-plan check had to be exercised in
run 12 itself. Run 12's self-check line reads "11 report files, 11 DB rows —
in sync" because it is evaluated before run 12's own write/insert.

## Final state verified by run 12 (34/34)

- Animation: Eve animation, Bridge NEW 45s fly-in — present, unchanged.
- Site: Home / Bridge / Listen + Ani site — present, unchanged.
- App: iOS fix instructions present; native app tree present, 27 files.
- Pipeline: Moises research notes, Gloria Logic bundle, Moises Studio app
  (Mac mirror) — present. Moises + Logic remains a file handoff, not a live
  connection (tracked by USS-416/415).
- Builds: 3D bridge prototype (OTS), one-top-two-trees design doc — present.
- CI: keeper Actions last-known snapshot names all 4 workflows — CodeQL #3
  Success Nov 5 3:11 AM, Overnight Reconciliation #11 Success Nov 5 7:21 AM,
  SQA/Build NEVER RUN (the "new CI" gap).
- DBs: Eve (6 tables), Ship (22), TTS Library (2), Life-resume (8 entries),
  Repos inventory (19 repos, 4541 files) — all integrity ok.
- Confluence: catalog index 100 pages (full read Nov 4); 59-pages-created
  record present (59 created, 0 failed).
- Web app: Bridge API server parses ok (stream-server.py :8765) — the only
  API surface; pianomanuel.com has NO public API (domain expired, Pages
  root 404).
- Anime: Eve memory valid JSON, 7 top-level keys; live-eve, 45s fly-in,
  anime-host design note — present.
- Comms: teaser plan (HOLD, draft-only), copyright prep (ready, NOT sent),
  St. Stephen's thank-you letter (draft) — present, nothing sent or posted.
- Sprints: all four sprint plans present (Sprint 1 Nov 9–22 covers T0/T1/T2,
  tickets USS-1731/1732/1733).
- Self-check: 11 report files vs 11 DB rows in sync before run 12's write;
  12 files / 12 rows after.

## Findings filed as Jira tickets (USS project, Story type)

Filed from this consolidation via the live browser session (run 12 only),
10:23–10:28 PM EST Nov 5, 2026. Duplicate-checked first (opened USS-1736,
USS-1728, USS-1731/1732/1733; keyword searches "SQA workflow nested path",
"Overnight Reconciliation", "nested", "re-verification", "SQA", "workflow",
"GitHub Actions" — no existing ticket covered candidates 1–2).

1. **USS-1738** — "SQA workflow nested path — move to repo root so GitHub
   Actions registers it" — https://pianomanuel.atlassian.net/browse/USS-1738
   (Story, To Do, unassigned, Medium). The nested-path fix; needs the
   Captain's tap (Copilot route).
2. **USS-1739** — "Keeper Actions live re-verification blocked — restore a
   live route and confirm Overnight Reconciliation #11 provenance" —
   https://pianomanuel.atlassian.net/browse/USS-1739 (Story, To Do,
   unassigned, Medium).
3. Candidate 3 (verify live prod Pages URL) **SKIPPED — already covered by
   USS-1736** ("All aboard - final alpha public prod - engage"), whose
   description already says "Publish tap required from Robert; verify the
   live prod Pages URL from keeper main" for the three-page site.

1. SQA workflow nested-path fix — workflow file sits at
   uss-nimitz-fury/.github/workflows/sqa-full-stack.yml; GitHub Actions only
   discovers repo-root .github/workflows/, so the workflow is unregistered
   and cannot run. Fix = move to repo root + adjust deck paths. Needs the
   Captain's tap (Copilot route). Root cause browser-verified Nov 5, 10:01 PM.
2. Keeper Actions live re-verification blocked — gh logged out, MCP 404s;
   live state cannot be re-verified; includes confirming whether Overnight
   Reconciliation #11 ran on the keeper or on MAIN (keeper has no such
   workflow registered — provenance uncertain).
3. Live prod Pages URL unverified — local three-page site files verified
   unchanged in all 12 runs, but the live prod URL was never verified;
   public link awaits Robert's publish-approval tap. (File only if not
   already covered by USS-1736 All aboard — final alpha public prod.)

Not filed (already tracked): Moises/Logic live connection (USS-416/415);
animation tickets (USS-352, USS-1623, USS-418, USS-657, USS-616/617/618,
USS-530, USS-527, USS-834); one-keeper import/archive plan (USS-1728);
sprints T0/T1/T2 (USS-1731/1732/1733); AI cross-comms (USS-1735);
All aboard (USS-1736). Confluence live re-read blocked (Atlassian API token
not in session) — awaiting Robert's token re-paste, not a new ticket.

## Gates honoured

- No major build ran in any of the 12 runs (read-only checks only). Major
  builds stay gated: hourly only after general consensus of the read crew,
  else wait for Robert at the 10:00 AM daily standup Nov 6.
- No GitHub issues created. Nothing deleted, archived, or published.
  Contacts untouched. No secrets in any report.
- Program complete after run 12. The 5-minute loop schedule stops here;
  the main agent removes the schedule.
