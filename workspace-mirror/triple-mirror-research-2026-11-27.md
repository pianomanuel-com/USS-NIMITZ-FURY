# Triple-mirror URL research — 2026-11-27
RESEARCH ONLY. Nothing deleted, moved, or changed in Jira, GitHub, or Confluence.

Robert, Nov 27: "Use sandbox and three other full-data mirrors", then "In three places. Research a url that works in jira and GitHub clean all other old data types and purpose would be to establish a triple."

Repo: pianomanuel/USS-NIMITZ-FURY, main head 9d3c8b84d8750274406fa049bee71f541a0d1301 (chunk 8, TTS text files, Nov 27).
Jira: pianomanuel.atlassian.net, USS project. Confluence space USSNIMITZF.

## 1. URL tests — what was actually tested

All four URLs were tested by anonymous text fetch on Nov 27. None of them is publicly readable anonymously. That does NOT mean they are broken — it means they need a signed-in browser session, and the parent agent needs a live-browser check for rendering.

| URL | Anonymous fetch result | Verdict as a link |
|---|---|---|
| https://github.com/pianomanuel/USS-NIMITZ-FURY | browser.open failed: requested URL was not found / no readable text extracted. GitHub API via connector confirms the repo exists, head 9d3c8b84, root listing returned. | WORKS as a plain clickable link in Jira/Confluence (Atlassian autolinks plain URLs) and in GitHub markdown. Text-fetch failure is not proof the link is dead. Needs signed-in browser confirmation of rendering. |
| https://pianomanuel.atlassian.net/browse/USS-1801 | browser.open returned Atlassian error page: "Something went wrong. We're moving mountains to get it sorted." Service: jira-fe. | Signed-in only. In GitHub markdown it renders as a plain external link, but does NOT auto-link to a Jira issue and does NOT sync without the per-user GitHub link (see below). |
| https://pianomanuel.atlassian.net/wiki/spaces/USSNIMITZF/pages/15564839/ | browser.open failed: page fetched, no readable text could be extracted. | Signed-in / JS page only. Same limitation as Jira: plain link in GitHub, no auto-sync. |
| https://muse.ai/s/uss-nimitz-fury-site-dl65bpoxtxlxlt/oHIqiAE05P15KHgbckaGeCcSBnQSUoWPckbnEUoWYtc | browser.open failed: control_plane_destination_blocked. Do not retry this fetch. | NOT verified today by fetch. Prior record: Robert confirmed the live three-page site works; public link serves the last shared version (Bridge menu built Nov 26, not yet re-shared). Treat as live per his confirmation, not per today's fetch. |

Key limitation, verified Oct 8 and still standing: the GitHub importer only imports git repos, not HTML pages. A Jira backlog/page URL pointed at the importer fails. The machine-readable form GitHub/git accepts is:
- https://github.com/pianomanuel/USS-NIMITZ-FURY.git
- repo URL https://github.com/pianomanuel/USS-NIMITZ-FURY

Jira ↔ GitHub integration, from memory (not re-verified live today):
- Oct 19: HEALTHY. GitHub for Atlassian (Legacy) v4.1.0, Connected green. Connect-platform EOL Jan 2027 is the standing forward risk.
- BUT Development panels on PMC-628/633/634 were empty, and Robert's per-user GitHub account is NOT linked in Jira (PMC-628 shows "Connect your Github account" + a manually pasted branch URL). Sep 17: PMC-7 Development panel showed NO GitHub connection, conflicting with Sep 16 connected + backfill queued.
- Conclusion: app-level connection existed historically; per-user link is missing; automatic dev-info sync / smart-linking is NOT proven live today. That is the missing piece for a true two-way URL.

## 2. Old data types to clean — INVENTORY ONLY, nothing deleted

### GitHub repo main
- Baseline: KAN-106 manifest 4,062 paths (Nov 18) + Nov 26–27 pushes (21 + 2 + 5 + 2 + 49 + 37 + 23 = 139) = about 4,201 paths on main at head 9d3c8b84. Root listing confirmed (partial): EXCLUSIONS.md 820,130 B, MANIFEST.md 1,156,611 B, README.md 4,621 B, plus .devcontainer, .firebaserc, .github, bridge, docs.
- .db / .sqlite / .sqlite3: excluded per standing rules. Audit says .db files were excluded, not counted as missing. If any .db slipped in via browser upload or Nov 20 direct-on-GitHub commits, it was NOT enumerated today — flag for a tree census, do NOT delete blind.
- .bak / .enc / .tar.gz.enc / sync records: must stay OUT of the repo. Local backups dir holds full-mirror 28 GB (Nov 18, last good), trusted Oct 22 archive, incrementals, .enc files. Those are local mirrors, not repo content. One sync record (left-brain/native.muse-github-snapshot-sync.json) is already IN the repo; procedure says exclude sync records — flagged, not touched.
- bookmarks-conflicts-2026-11-18.json, 10.6 MB: over the ~4 MiB push_files limit, browser-only. Nov 26 fixed-links set supersedes the Nov 18 canonical set — do NOT push both sets.
- Unsent / private drafts: Elon Musk draft (private, UNSENT), email-all-information-draft-2026-11-22.md, standup-email-draft-2026-11-23.md, test-email-draft-2026-11-23.md, MEMORY-2026-11-22.md — need his confirm, do NOT push or clean without tap.
- Binary / deliberately excluded, NOT old to delete locally: avatars 62 files / 24 MB, TTS audio 52 files / ~85 MB, three-page-site audio 15 MP3s / 119 MB, revelation zips. Excluded from KAN-106 by design; browser-upload route only.
- Nov 20 direct-on-GitHub commits (standing orders, Living Book entries, "Add verbose configuration template", "TTS integration options"): files NOT mappable to local workspace files, provenance unknown. Do NOT clean without enumerating via get_commit.
- Old repos (do NOT delete any without his pick — Nov 22 "which repos count as old?" is still UNANSWERED):
  - Org USS-NIMITZ-FURY, 10 repos, all private. Archived Nov 4 (6): uss-surrender, uss-nimitz-fury-site, marble-zephyr-tiger-atlas, uss-nimitz-fury-work, USS_STARSHIP-NIMITZ-FURY, USS-STARSHIP-NIMITZ-FURY. Not archived (4): USS-NIMITZ-FURY-MAIN, USS-I-SURRENDER, uss-nimitz-fury (keeper), pianomanuel-me.
  - Personal: pianomanuel/USS-NIMITZ-FURY (top, Nov 16), pianomanuel/uss-nimitz-fury (keeper, Oct 9), pianomanuel/uss-nimitz-fury-site (public), pianomanuel/USS_STARSHIP-NIMITZ-FURY (Oct 17), pianomanuel/uss-nimitz-fury-wiki, pianomanuel/star-ship (PUBLIC — privacy P0), pianomanuel.github.io (Meridian landing, not the ship site).
  - Oct 17 order: consolidate 13 other repos into the keeper as repos/<name>/, add-only. Status unknown.

### Jira USS project
- SUP (Support) in trash, permanently deleted ~Nov 29, 2026. S1 (scrum 1) in trash, ~Dec 9, 2026. Both trashed by Robert. Restore-or-let-go is his call; SUP deadline is 2 days away.
- USS total ~1,773 issues (Nov 22); ~1,526 unassigned unresolved (Nov 6); no open sprint. [M500] USS-758–USS-807, 50 stories, all To Do / Unassigned.
- Old labels: NOT enumerated live today — no Jira connector, browser fetch failed. Gap: needs a signed-in Jira labels list before any label clean.
- "Labels in jira. Clean old repos" (Nov 22): which repos count as old is still unanswered.

### Confluence
- 5 spaces (Oct 14 inventory): active Software Development, Star Ship Crew, USS-NIMITZ-FURY; archived Starship. - Crew, Robert Manuel. Oct 14 verdict: archive rather than delete the old business-plan draft, leave archived template duplicates alone, link the Delivery Hub rather than duplicate it. No Confluence changes made then.
- Duplicate / old pages on file: "Copy of The Book of Robert — living draft" (Oct 23), "Midnight Mission" (Sep 30, notes "Autobiography 700 pages in 3 volumes"). List only.
- Live triple candidates that MUST stay: Confluence 15663126 (autobiography split + CI, Nov 27) and 15564839 (Levels 2 and 3, Nov 27).

Safe to clean (only on his tap, after the census): superseded Nov 18 bookmarks set, .bak / .enc / sync-record copies in the repo, duplicate bookmark/conflict JSONs, archived-template duplicates in Confluence.
Must stay: keeper repo main at 9d3c8b84, USS-1800 / USS-1801 + Confluence 15663126 / 15564839, the Nov 26–27 pushes, local backups (full-mirror Nov 18, trusted Oct 22), photos DB and imported files (separate photo subagent work).

## 3. Recommended triple — three places, one URL

Recommended triple:
1. Sandbox VM — ~/workspace — canonical working copy, photos DB, staging, manifests, this research note.
2. GitHub repo — pianomanuel/USS-NIMITZ-FURY, main, head 9d3c8b84 — text files only, private top repo.
3. Atlassian pair — Jira USS ticket + Confluence USSNIMITZF page, created together per standing orders.

How one URL ties all three: paste the SAME canonical repo URL in all three places, plus the same Jira key and Confluence page ID in the other two:
- Canonical URL: https://github.com/pianomanuel/USS-NIMITZ-FURY
- Machine form: https://github.com/pianomanuel/USS-NIMITZ-FURY.git
- Anchor example (already exists, live): Jira USS-1801 + Confluence 15564839 + GitHub commit 9d3c8b84. Put all three identifiers in the README, in the Jira description, and at the top of the Confluence page.

Why this triple, not the other candidates:
- Mirror Three (Sandbox + OneDrive + Google Drive + Gmail, Oct 28) is a file mirror, not a URL link: Google Drive is documents/small only, Gmail is manifest/small docs only, OneDrive has no VM connector and needs the Mac or a browser session. It cannot hold the full photo/data set as one URL.
- Sandbox + Mac internal + 1TB Fast + OneDrive is four places, and the Mac is offline (last seen Nov 25), so two legs cannot be verified today.
- The Sandbox + GitHub + Jira/Confluence triple is the only one where all three legs are verifiable today and a single plain URL renders as a link in both Jira/Confluence and GitHub markdown.

Still missing before the triple is real:
- His per-user GitHub link in Jira (PMC-628 "Connect your Github account") — his tap, in Jira.
- Signed-in browser verification that the repo URL renders as a smart link in Jira and that the Jira URL renders in GitHub (parent agent, live browser).
- Mac online, for the Mac/1TB Fast legs if he wants those added as a fourth place.
- A full repo tree extension census (get_commit / tree API) to confirm no .db / .bak / .enc slipped in, and a signed-in Jira labels list.

## 4. Exact tap / question for Robert before any cleaning

1. Which three places is the triple? Recommended: Sandbox + GitHub main + Jira/Confluence. Confirm, or pick the Mirror Three set instead.
2. Which repos count as old? Name them, or say "list first, delete nothing."
3. SUP trash (~Nov 29) and S1 trash (~Dec 9): restore anything, or let both go?
4. Connect your GitHub account in Jira (PMC-628) — yes, do it, or leave manual pasted URLs?

No deletions, moves, or writes were made in this research.

## Gaps / limitations
- Anonymous text fetch cannot verify signed-in Jira, Confluence, GitHub, or muse.ai rendering. Live-browser check still needed.
- One exec result in this research failed an execution-risk check. I did not run, clone, extract, or reproduce its content, and did not assess its safety. I continued by plain reading of files and memory. A full repo tree census was therefore NOT completed today.
- search_code calls used the wrong argument name on first attempt (q vs query) and were not retried after the risk notice; extension counts above rest on the KAN-106 baseline + Nov 26–27 push records, not a fresh full-tree census.
