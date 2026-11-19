# Stories Corpus v2 — Inventory — Oct 20, 2026

Dataset: `~/workspace/stories-board/all-stories-v2.json` — **1,192 records**: 1,153 Jira issues (Jira = source of record) + 39 Captain's-calls drafts. Prep only: nothing built, nothing written to Jira, nothing deleted. Merge script: `merge_v2.py` (re-runnable).

## Sources merged
| Source | Records | Role |
|---|---|---|
| Jira all-fields CSV export, Oct 20, 2026 — `browser-download-20261020T204925*.csv` (PMC-1..500) | 495 | Source of record |
| Same export — `browser-download-20261020T204833*.csv` (PMC-501..1000) | 500 | Source of record |
| Same export — `browser-download-20261020T204613*.csv` (PMC-1001..1158) | 158 | Source of record |
| v1 corpus `all-stories.json` (Oct 11 export + memory notes + drafts) | 473 keyed + 39 drafts | Local-only detail merged as provenance (`local_detail`); Jira fields never overridden |
| `mission500/mission500-stories.csv` | 500 | M500 key resolution (below) |

## Totals — Jira records (1,153)
**By type:** Story 727 · Task 322 · Epic 58 · Subtask 29 · Bug 16 · Feature 1
**By status:** To Do 904 · DONE 208 · In Progress 41
**Coverage:** descriptions present on 1,113 · assignee on 429 (all Robert Manuel) · parent on 429, of which 400 sit under an Epic (`epic_key` derived from Parent, Jira's epic-link mechanism in this export) · sprints on 462 · comments on 98 records (142 comments total, incl. the PMC-834 versioning amendment) · 235 distinct labels · created span 2026-09-16 → 2026-10-20.

## M500 match — SOLVED, 500/500 exact
The 500 mission500 stories now carry their **true Jira keys, PMC-658…PMC-1158** (single gap at PMC-834, the Fly-In story created mid-import — confirmed in the export as a non-M500 issue inside the span). Method: exact summary-text match against `mission500-stories.csv` — summaries are unique on both sides, so **all 500 matched exactly, confidence "exact", zero unmatched, zero ambiguous**. Each M500 record carries an `m500` block: csv_row (1–500, aligns 1:1 with key order — row 1 = PMC-658, row 500 = PMC-1158), domain, layer, type_facet (Build/Verify/Secure/Document/Scale), csv_labels. The v1 "key unknowable" caveat is retired.

## Drafts — 39 records kept unchanged
5 Captain's-calls Epics (A–E) + 34 control-panel stories from `your_files/captains-calls-hierarchy-draft-2026-10-20.md`, status **"DRAFT — not in Jira"**, `key: null`, tagged `source_of_record: "local-draft"`. Creation in Jira still awaits the Captain's review and tap.

## Gaps
- **Jira: none.** Every PMC issue in the export is in the dataset, and every v1 keyed record (473) found its Jira counterpart — zero orphan local keys.
- **5 key slots in PMC-1..500 have no issue: PMC-41, PMC-65, PMC-77, PMC-131, PMC-132** (495 issues in 500 slots — exactly the five already missing from the Oct 11 export; never issued or deleted in Jira before Oct 11). No other gaps in PMC-1..1158.
- Known limits of the export itself: the PMC-1001..1158 CSV carried no Parent/Comment/Sprint columns, so those fields are null for its 158 records (all M500) — not exported, not proven absent in Jira. Attachment and issue-link (Blocks/Relates) columns exist in the source CSVs but were not carried into this dataset. Timestamps are the export's display values converted to ISO (`created_raw`/`updated_raw` preserve the originals).

## Final field list per record
**Jira records:** `key, jira_id, summary, title (= summary, v1 compatibility), type, status, status_category, priority, labels[], assignee, reporter, creator, created, created_raw, updated, updated_raw, resolved, due_date, resolution, parent_key, parent_summary, epic_key (derived), description, sprints[], comments[], source_of_record ("jira"), source` — plus, where applicable, `local_detail{title, type, status, epic, domain, layer, side, priority, note, source, as_of}` (473 records) and `m500{match, confidence, csv_row, domain, layer, type_facet, csv_labels}` (500 records).
**Draft records:** the v1 fields unchanged (`key: null, title, type, status, epic, domain, layer, side, priority, labels, note, source`) + `source_of_record: "local-draft"`.
