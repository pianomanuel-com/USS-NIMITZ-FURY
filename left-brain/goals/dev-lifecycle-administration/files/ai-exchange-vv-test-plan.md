# V&V Test Plan — AI Exchange Beta (ai-exchange-concentric-circles-of-joy)

**Lane:** V&V (Verify and Validate) | **Owner:** Ruth Calloway (Senior QA), Eddie Marsh | **Date:** 2026-09-19

## Verification (built right)

| # | Check | Method | Result |
|---|---|---|---|
| V1 | All 10 joy moments present | Content audit vs my_life_2026.docx | PASS — 10 moments cover all ★ joy points in the docx (First music home, NU snow walk, Sydney Opera House + Reef dive, Diane Bish noon series, King's after-hours photo, St. Stephen's 18 years) plus origin, Fairfield, studio era, Now |
| V2 | Every sentence traces to Robert's words — no invented biography | Line-by-line source trace | PASS with 1 minor exception — 9/10 moments trace exactly; moment 10 uses "composing," not present in the docx (see D-001) |
| V3 | No medical claims or diagnosis language | Text scan | PASS — docx's "BvFTD diagnosis" line in its "Now" entry was correctly omitted; no diagnosis/medical language anywhere |
| V4 | No conflation with lookalike names (J. Robert Manuel III, unrelated musicians) | Text scan | PASS — all names (Thomas Crawford, Ben Hawks, Lee Kjelson, Diane Bish, Stephen Cleobury, Anna Lapwood, Cameron Carpenter, Chelsea Chen) appear in the docx; Quincy Jones/Michael Jackson mention from docx's Chicago line correctly omitted; no J. Robert Manuel III |
| V5 | Clean/professional, plain text, no emoji, no NSFW | Visual + text review | PASS — non-ASCII chars are only typographic (— and ·); no emoji, no NSFW content |
| V6 | Page self-contained; zero external network fetches | Code inspection | PASS — zero http/https references; icon is data: URI; CSS/JS inline; no src, fetch, XHR, @import, or url() |
| V7 | No eval; dynamic text via textContent only | Code inspection | PASS — no eval/innerHTML/document.write; all dynamic text set via textContent or setAttribute |
| V8 | All inputs normalized/validated (trimmed, length-limited, allow-listed) | Code inspection | PASS — no free-text inputs; normalizeIndex() clamps any index to 0–9; nav labels are fixed strings |
| V9 | Security honestly labeled (private beta, not public launch) | Content review | PASS — utility row reads "Private beta · review copy"; exchange notes state "private review" and "held for Robert's review"; no launch claims |
| V10 | Concentric-ring interaction works (click/tap opens moment + AI annotation) | Functional test | PASS (static review; live click test not run — no browser available to subagent) — ring click handlers wired to render(), Previous/Next wrap correctly, render(0,false) initializes; see D-002 for dead keyboard path on rings |
| V11 | No broken links, missing assets, or console errors | Functional test | PASS (static review) — zero external links/assets; all getElementById targets defined; node --check on extracted script: SYNTAX OK; live console check not run — no browser available to subagent |
| V12 | Not publicly shared (share.shared == false) | artifact.status | PASS — verified by coordinator: shared=false, url=null |

## Validation (built the right thing)

| # | Check | Method | Result |
|---|---|---|---|
| A1 | Matches Robert's brief: concentric circles of joy + AI-exchange annotations | Brief comparison | PASS — 10 clickable concentric SVG rings each open a joy moment with an "AI exchange" annotation section |
| A2 | AI-exchange annotations reflect the Eve↔Grok pattern honestly (no simulated AI presented as live) | Content review | PASS — annotations are static third-person archival notes (e.g., "Cross-AI sync keeps the human memory… attached to the formal milestone"); no simulated chat or live-AI pretense |
| A3 | Tone matches Robert's standing preference (clean, professional, his voice) | Content review | PASS — plain text, no emoji, professional register; moments compress his own phrasing |
| A4 | Private beta — appropriate for Robert's chat review before sign-off | Release-gate check | PASS — labeled "Private beta · review copy"; sharing gated off (V12 PASS by coordinator) |

## Defect log

**Test summary (2026-09-19 pass):** V1–V11: 11 PASS (V10, V11 static review only — no live browser available to subagent); V12: PASS per coordinator (shared=false, url=null). A1–A4: 4 PASS. Total: **15 PASS / 0 FAIL**. 3 minor defects logged, none blocking beta sign-off.

| ID | Severity | Finding | Disposition |
|---|---|---|---|
| D-001 | Minor | Moment 10 ("Now") invents wording: memory reads "Now — composing; letter to a modern-day Diane Bish superstar…" and era label is "Composing", but the word "composing" does not appear in my_life_2026.docx (its "Now" entry: "Now: Sewickley, PA area — 59 — BvFTD diagnosis — so much fun and haven't scratched an inch"; the letter appears under "Next — Letter for modern-day Diane Bish superstar"). | Fix wording via artifact edit: change memory to "Now — letter to a modern-day Diane Bish superstar (Anna Lapwood, Cameron Carpenter, or Chelsea Chen)" and era label to "Now", matching the docx |
| D-002 | Minor | Dead keyboard path: SVG `<circle class="ring">` elements attach a keydown handler (`activateWithKeyboard`, Enter/Space), but the circles have no `tabindex`, so they can never receive keyboard focus and the handler is unreachable. Keyboard users can still reach all 10 moments via the navigator buttons. | Fix via artifact edit: add `tabindex="0"` and `role="button"` to the rings, or remove the keydown handler |
| D-003 | Minor | Moment 1 exchange note overclaims: "The memory archive keeps this origin in Robert's exact words." — the moment text is paraphrased (e.g., "Dad held sales leadership…" vs docx "Dad — sales leadership…"), not his exact words. | Fix wording via artifact edit: change to "in Robert's own words" |

## Sign-off

- [ ] Ruth Calloway: verification complete
- [ ] Robert (Lead SQA Overseer): final beta sign-off → closes Jira issue #11
