# Jira built-in reporting research — morning briefing source
Researched overnight 2026-10-03 → 04. Read-only; nothing changed in Jira.
Question from Robert: is there a baked-in Jira tool for reporting — more charts, burndown ("turndown") — to help prove through Jira documentation that the builds are real and working?
Short answer: yes. Everything below is built into Jira Cloud on the Free plan. No spend needed.

## 1. Built-in reporting inventory (all baked in, no marketplace app)

### Scrum board reports (company-managed project)
Found via Atlassian docs (`support.atlassian.com/jira-software-cloud/docs/generate-a-report/`). Open from the board: **Reports → Switch report**.

| Report | What it shows |
|---|---|
| Burndown Chart | Remaining work in the sprint vs. time; projects likelihood of hitting the sprint goal |
| Burnup Chart | Sprint scope changes + completed work over time (scope creep visible) |
| Sprint Report | Work completed vs. pushed back to backlog per sprint |
| Velocity Chart | Completed work per sprint across sprints (planning input) |
| Cumulative Flow Diagram | Issue statuses over time; bottleneck finder |
| Control Chart | Cycle time per issue; process predictability |
| Epic Report / Epic Burndown | Progress toward epic completion; projected sprints to finish |
| Release Burndown | Projected release date for a version, sprint-optimized |
| Version Report | Progress toward version completion + **predicted release date** from average velocity (scrum boards only; needs versions + an estimation statistic) |

### Team-managed projects (smaller set)
Per Atlassian KB: Burnup report, Sprint burndown chart, Velocity report, Cumulative flow diagram, Cycle Time Report, Deployment Frequency Report. No Sprint Report / Version Report / Epic reports, but **releases and versions can be enabled as a feature** (Project settings → Features), and the Releases page then shows per-version progress natively.

### Kanban boards
Control Chart + Cumulative Flow Diagram only.

### Issue-analysis reports ("All reports" in the Switch report menu)
Average Age, Created vs Resolved, Pie Chart, Recently Created, Resolution Time, Single Level Group By, Time Since, Time Tracking, User Workload, Version Workload, Workload Pie.

### DevOps reports (need the GitHub integration sending commit + deployment events)
Cycle Time Report, Deployment Frequency Report.

### Pre-installed dashboard gadgets (Dashboards → Create dashboard → Add gadget)
Full official list (`support.atlassian.com/jira-cloud-administration/docs/use-dashboard-gadgets/`). The ones that matter for proof: **Sprint Burndown Gadget, Sprint Health Gadget, Road Map Gadget** (versions due soon + progress toward them), Created vs Resolved, Pie Chart, Issue Statistics, Filter Results, Two Dimensional Filter Statistics, Recently Created Issues, Resolution Time, Activity Stream, Introduction (for labeling the dashboard, e.g. "Build Proof — PMC").

## 2. Free-plan limits (official Atlassian position)

Atlassian's own docs: **"Jira dashboards and basic reporting are available in all Jira plans, including Jira Free, Standard, and Premium. Advanced reporting and analytics features may require a Premium or Enterprise plan."**
What that means for PMC (Jira Free):
- Everything in section 1 works on Free. Zero cost, no trial, no quota to watch.
- Gated behind paid tiers and NOT needed for this goal: Advanced Roadmaps (Premium), Atlassian Analytics / Data Lake (Enterprise), audit logs, advanced permissions.
- Ignore third-party articles claiming Free "excludes most reporting" — that contradicts Atlassian's current official docs.
- Confluence Premium trial (ends Nov 1) is irrelevant here — Jira reporting doesn't depend on it. (Optional: Confluence's Jira Issues macro can embed live Jira charts in Confluence pages; that's standard, not Premium-gated.)

## 3. Evidence value — what each one proves (and can't prove)

Honest framing: no Jira report proves software executes. What the stack below proves is **real work, really completed, really linked to real code and real CI builds** — which is exactly what "not vaporware" means to an auditor.

| Report / gadget | Legitimacy evidence | Cannot prove |
|---|---|---|
| Version Report + Releases page | Scoped work completed under a named version (beta-1.03, private-web-app-1.0); predicted vs. actual release date | That the shipped artifact runs |
| Release Burndown | Delivery cadence is real and forecastable, not a one-off story | Code quality |
| Sprint Report / Burndown / Velocity (Alpa 1.4+) | Sustained sprint-over-sprint completion — the project has a heartbeat | That completed issues = working software |
| Development panel per issue (commits, PRs, builds, deployments) | **Strongest single evidence:** each issue ties to real code + green CI builds with links | That CI tested the right things |
| Deployment Frequency + Cycle Time | Code is actually shipping, repeatedly | Production health |
| Road Map gadget (dashboard) | Versions with due dates and visible progress — shippable roadmap | Anything about the artifact |
| Created vs Resolved / Resolution Time | Long-term project health trend | Build correctness |
| Zephyr test cycles (already installed, $0) | Formal pass/fail executions per version — the QA-native proof; fills Jira's native gap (Jira has no test-case object) | Test quality (garbage tests pass too) |
| Build Verification issue (the proposed stack) | The human-readable receipt: commit hash, artifact SHA-256, Lira PASS logs, "how to verify" steps, known gaps stated plainly | Nothing by itself — it's the index, not the proof |

The convincing combination: **Releases page per version** (scope + dev info + related-work links to the verification issue and release notes) + **Build Proof dashboard** (burndown, sprint health, roadmap, created-vs-resolved) + **Zephyr cycle per version**. An auditor can click from version → issue → commit → green build → artifact hash.

## 4. Concrete setup steps for PMC (in order, morning implementation)

0. **Check project type first:** Project settings → Details → team-managed vs company-managed. Report menu differs (see section 1). Either works; don't rebuild the project.
1. **Enable features:** Project settings → Features → turn on Sprints (already in use: Alpa 1.4–1.6), **Releases/Versions**, Backlog.
2. **Create versions:** Releases → Create version: `beta-1.03`, `private-web-app-1.0`, `amble-1.0`. Set start date + release date (release date can be the actual ship date for already-built ones).
3. **Tag the done issues:** bulk-edit the real completed issues → set Fix Version/s. Without this the version reports are empty. Start with the issues that actually built each artifact.
4. **Estimation statistic:** Reports → any agile report → settings: use Story Points (ideal) or fall back to Issue Count. Without estimates, burndown/version predictions are count-based — coarser but still real.
5. **Migrate the GitHub integration (important):** what's installed is "GitHub for Atlassian (Legacy)" (DVCS connector). The current free official app **"GitHub for Jira"** is webhook-based (5–10s sync vs 5–20 min), sends builds + deployments to the issue Development panel, and powers the Deployment Frequency / Cycle Time reports. Migrate via Jira Settings → Applications → DVCS accounts → upgrade prompt (or install from Marketplace; needs Jira admin + GitHub org owner). Free.
6. **Issue-key discipline:** put the PMC key in branch names, commit messages, PR titles (e.g. `PMC-123`). This is what wires code → issue → version. GitHub Actions workflow runs then appear as builds on the issue automatically.
7. **Build the "Build Proof — PMC" dashboard:** Dashboards → Create → Add gadgets: Sprint Burndown, Sprint Health, Road Map, Created vs Resolved, Pie Chart (grouped by Status), Filter Results (filter: `project = PMC AND labels = build-verification`), Two Dimensional Filter Statistics. Share it (dashboard → Share) so it's viewable without digging.
8. **Per release, use the Releases page as the evidence hub:** Releases → select version → Related work → Add: link the Build Verification issue, the release notes, the artifact location. The page auto-shows dev info (PRs/commits/builds/deployments) once step 5 is done, plus out-of-sync warnings (done issues with open PRs — keep these at zero).
9. **Zephyr:** create one test cycle per version; record pass/fail. This is the formal "it works" record.
10. **Optional:** embed the dashboard charts in Confluence via the Jira Issues macro for the release-documentation book.

## 5. Gaps — what baked-in Jira reporting genuinely cannot cover

- **Execution proof.** Nothing in Jira runs the software. The artifact + CI logs + Lira/Zephyr results are the proof; Jira is the evidence locker and index.
- **Test management.** Jira natively has no test-case object, no execution history, no traceability matrix (confirmed in Atlassian docs and QA literature). Zephyr ($0, installed) is the fill — don't try to bend Jira issues into test cases beyond a simple checklist.
- **Artifact storage.** Jira doesn't store builds. The verification issue must link out (path/URL + SHA-256) rather than attach binaries; Free plan has 2 GB storage anyway.
- **Burndown quality without estimates.** If the team never story-points, burndown/version predictions degrade to issue counts. Fine for legitimacy, weak for forecasting.
- **History needs time.** Velocity, release predictions, and trend charts are meaningless until 2–3 real sprints complete. Alpa 1.4 (Oct 3–16) is the first honest data source; don't backfill fake history.
- **Legacy GitHub app.** Until step 5 (migration) is done, builds/deployments won't flow and the DevOps reports stay empty. The legacy connector shows commits/PRs only.
- **Dashboard ≠ shareable proof link.** Dashboards require Jira login. For external proof (someone without site access), export the story as the release-doc Word edition or Confluence page with embedded charts.
- **No test-pass-rate gadgets natively.** "X% tests passing" on a dashboard needs Zephyr's own gadgets/reports, not Jira's.
