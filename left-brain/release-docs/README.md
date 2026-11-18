# Release-documentation book system

Robert's daily release-documentation "book": one cumulative Word document that
grows a new dated chapter every day — full release documentation plus the
outstanding backlog.

## How it works

- `build_release_doc.py` — the builder. Run: `python3 build_release_doc.py`
  - Appends one dated chapter to `book/ManuelOps-Release-Documentation.docx`
    (history is never rewritten; saves are atomic).
  - Saves a dated snapshot copy under `editions/`.
  - Emails the edition to `pianomanuel@gmail.com` with the edition attached
    (via `hatch_gws_cli gmail +send`; fixed subject/body templates Robert
    approved). `--no-email` skips the send for dry runs.
  - Tracks state in `state.json` (edition list, last git SHAs, file-scan
    snapshots, DB row counts, Jira staging mtime).
- Each chapter: release status per project (9 tracks), changes since the
  previous chapter (git logs, file scans, DB row-count deltas), SQA/test
  results, outstanding backlog, verification notes.
- Data sources: local git history, live `PRAGMA integrity_check` + row counts
  on the three SQLite DBs, file-modification scans, the session record.
  Anything unverifiable is marked as such in the chapter.

## Jira open issues

The script never touches the Jira API (no API writes, ever). A read-only
browser-UI pass (main agent, Robert's SSO session) may write open PMC issues
to `jira_open_issues.json`:

```json
[
  {"key": "PMC-123", "summary": "...", "status": "To Do"}
]
```

The next chapter picks them up automatically and notes when the staging file
was refreshed. Until the first pass, the chapter uses the transcript-known
backlog items and says the Jira read is pending.

## Schedule

Cron `daily-release-book` (goal: dev-lifecycle-administration), daily ~8:00 AM
America/New_York: refresh the Jira staging file via browser read, run the
builder, stay silent on success (the email is the deliverable), surface only
failures.
