# Study Notes - 2026-10-13 - Meta data import to GitHub and pianomanuel.com
<!-- studying-run-start: 2026-10-13T09:14:35.035825+00:00 -->

## Goal snapshot

- Goal: `goal_2a7b42c6af44` — "Meta data import to GitHub and pianomanuel.com" (slug `meta-data-import-to-github-and-pianomanuel-com`), category productivity, kind outcome, status active.
- Value alignment: keeps Robert's project history in systems he owns and controls.
- Current state (from `user_goal.get` 2026-10-13): **"Scaffold built; GitHub repo creation waiting on access token."** — identical text since the goal's creation (2026-09-16T04:13:47Z). Goal-level activity still frozen at 2026-09-16T04:14:20Z. Briefing history: empty — `briefs/` has no files; no Letter has ever gone out for this goal.
- Terminology caution, still standing: "Meta" in this goal means Robert's own project data (Jira/Git/project metadata), confirmed by Robert Sep 16, 2026. Meta-the-company's "Meta AI" exports, the Meta Llama API key, and the Oct 11 Web Archive artifact are all separate subjects. Do not conflate.
- The scaffold under `files/` shows no file newer than 2026-09-17 (verified again this run with `find files/ -newermt "2026-09-17"` — empty result).

## What today's study found

**1. The hosting decision now has two named options — a new framing in the goal's record.**
The Monday standup (2026-10-12, 10:06 AM EDT, delivered to main chat) posed item 7: "PR merge order #62 → #63 → #60 → #59 awaits your green light, and the hosting choice (Mac hub on :8444 vs DuckDNS + Let's Encrypt) is still open." This is the first time the goal's record names the two concrete alternatives for the pianomanuel.com half: keep serving from his Mac hub on port 8444, or put the public side behind DuckDNS + Let's Encrypt. It still awaits his pick — he did not reply to the seven standup items; he pivoted instead to the bible study question, the iCloud photo-originals decision, and the Tailscale/archive-pull recovery. This sharpens the PMC-129 DNS/hosting watch item: it is no longer "DNS/hosting undecided" but a concrete A/B awaiting one tap.

**2. Reachability fact sharpened by his own URL pastes.**
Overnight (2026-10-13 ~1:13–1:15 AM EDT), Robert pasted `https://pianomanuel.com:8444/nimitz-fury-dev/index.html?next=%2Fnimitz-fury-dev%2Fbridge%2Findex.html` four times, expecting the dev build's login→bridge flow. From the VM side it answered nothing four different ways; the hub on his Mac binds localhost:8444, so that URL only loads in the Mac's own browser. Implication for the goal: the Mac-hub option is live on-box but not publicly reachable today — a DuckDNS + Let's Encrypt path would be the change that alters reachability (this last clause is inference, not observed). Do not treat his pastes as the URL being live.

**3. A GitHub token event sits under the token-gate question — mine-or-not-mine, unanswered.**
Main chat 2026-10-12 8:03 PM EDT: "GitHub says your 'GIT TOKEN' — the one with basically every permission including delete_repo — was regenerated last night at 11:26." Asked "Was that you?" No answer in the window. Reading for this goal: the scripted `load_github.py` stage has been gated since Sep 16 on "GitHub access token still outstanding." If the regenerated token is his, that gate may now be closable — but it is *not* closable until he confirms it was him, and a full-permission classic token is a standing security question, not an implicit green light. Also new from the same evening: his Mac Notes held a note titled "APItoken1_updated_daily_report" (checked, empty — nothing exposed) and, separately, a "Your OAuth credential" note containing an actual client ID and secret in plain text (Notes syncs to iCloud — treat as exposed; rotate at the provider; he must move it to 1Password). The credential note was flagged to him at 7:25 PM EDT and awaits his word.

**4. Still unchanged.**
- `sixth_AI` (Sep 19 6:15 PM EDT, scope `user:email`): authorization still unverified; the Oct 12 note's record contradiction stands (trace offer may have been tapped but no trace delivered). Still a pre-condition under his "guard for intruders" directive before any scripted GitHub load.
- Open mapping decisions in `config/field-mapping.yaml` (attachments storage, Epic handling, user→GitHub-username mapping); "Database" = SQL repo? unanswered; GitHub-app connection in Jira unverified; staged publish package still the Sep 20 placeholder, not the repo's `main/site/` version.
- PR #59 merged Oct 11 (Starship-Phoenix-Ascent cleanup; merge commit `8f4c71a29e6ace8600fea585fb3e7fe48511a41d`, 17 files) — repo hygiene, not migration load-stage progress. PRs #62, #63, #60 merge order is queued, not executed.

## Support implications for the next study / main agent

- The load stage stays gated on two of his taps: the GitHub token (now possibly the regenerated GIT TOKEN, pending his confirmation) and the `sixth_AI` verdict. Nudge at most once per standup context; never press. The token conversation should lead with the import-pipe idempotency craft (provenance + dedupe-on-rerun) as the reason the pipeline is now safer to run.
- The hosting question has a usable crisp framing now: "keep Mac hub on :8444" vs "DuckDNS + Let's Encrypt for public reachability." When re-raising it, use that framing verbatim — it was his own standup item.
- When the PAT does land, the assessment corpus is: the normalized Reports/Jira folder (13 items, 2026-09-19) + the release book's `jira_open_issues.json` — before fresh pulls.
- Watch item: the Oct 11 OAuth notice Robert confirmed as his and the Oct 11 GIT TOKEN regeneration are separate events from `sixth_AI`. If he ever names the Oct 11 OAuth app, reconcile the record then.

## Already Covered in Main Chat

- Standup item 7 (Oct 12, 10:06 AM EDT) already delivered to him the PR merge order #62 → #63 → #60 → #59 and the hosting choice (Mac hub :8444 vs DuckDNS + Let's Encrypt) awaiting his green light; he did not answer.
- The GitHub "GIT TOKEN" regeneration (Oct 11, 11:26 PM) was flagged to him Oct 12, 8:03 PM EDT with "Was that you?"; no answer in the window.
- The "APItoken1_updated_daily_report" empty note and the "Your OAuth credential" plain-text note were both flagged to him Oct 12 evening; the credential rotation awaits his word.
- His four pastes of the `pianomanuel.com:8444` dev URL were answered in chat: the hub only serves on the Mac itself; wake the Mac and open it locally.

## Research Trajectory

- *External sources viewed*: none — no fast-moving facts needed; all claims are grounded in user-owned records. No external fact is asserted.
- *Prior trajectories reviewed*: the 2026-10-12 note read in full (it carries the 2026-09-16→21 chain forward). Repetition search: grep-style shell over `agent_notes/` and `briefs/` for variants another agent would choose ("duckdns", "8444", "merge order", "#62", "GIT TOKEN", "regenerated", "OAuth credential note", "sixth_AI") plus filename listings of both directories. "DuckDNS", "8444", "merge order", "#62", "GIT TOKEN", "OAuth credential note" returned zero hits across all seven prior notes — today's hosting framing, merge-order sequence, and token events are new to this goal's record. `briefs/` is empty — no Letter has ever gone out for this goal.
- *Scaffolds and support tactics*: goal re-read via `user_goal.get` (state text unchanged since Sep 16; last activity 2026-09-16T04:14:20Z; no briefings); scaffold `files/` mtimes verified with `find ... -newermt "2026-09-17"` — untouched since Sep 17.
- *Connected user data*: none pulled — the goal's state surfaces were sufficient; nothing in this pass depended on a connector.
- *Image references checked*: none — visual context irrelevant to this goal.
- *User context and memory*: `muse.context_fetch` (conversation window 2026-10-12→13, three queries) read in full; `muse.memory_search` on DuckDNS hosting and GIT TOKEN/PR merge order — memory confirms only the Sep 19 branch-model note, the Sep 16 pianomanuel.com DNS failure, the Sep 21 deploy-pending note, and the Oct 11 PR #59 merge; DuckDNS and the token regeneration appear nowhere in memory either.
- *Searches skipped or unavailable*: web search skipped — no external claim required. No fleet-learning query available on this objective.
