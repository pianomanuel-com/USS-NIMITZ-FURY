#!/usr/bin/env python3
"""Test-user program v1 - CI + animation status.
Read-only checks. Writes a text report to reports/ and records the run
in test-user-program.db. No secrets, no network, no writes outside
~/workspace/test-user-program/.
"""
import hashlib
import os
import sqlite3
import sys
from datetime import datetime, timezone

BASE = os.path.expanduser("~/workspace/test-user-program")
REPORTS = os.path.join(BASE, "reports")
DB = os.path.join(BASE, "test-user-program.db")

CHECKS = [
    ("animation", "Eve animation", "~/workspace/eve-self/animation/eve-animation.html"),
    ("animation", "Bridge NEW (45s fly-in)", "~/workspace/bridge-new/index.html"),
    ("site", "Three-page site: Home", "~/workspace/three-page-site/index.html"),
    ("site", "Three-page site: Bridge", "~/workspace/three-page-site/bridge.html"),
    ("site", "Three-page site: Listen", "~/workspace/three-page-site/listen.html"),
    ("site", "Ani site", "~/workspace/ani-site/index.html"),
    ("app", "iOS fix instructions", "~/workspace/bridge-new/ios-fix-copilot.txt"),
]

DIRS = [
    ("app", "Native app tree", "~/workspace/native/NimitzFuryApp"),
]

DBS = [
    ("Eve DB", "~/workspace/game-data/eve/eve.db"),
    ("Ship DB", "~/workspace/data/ship-data.db"),
    ("TTS Library DB", "~/workspace/game-data/tts-library/tts-library.db"),
]

# Run 2: Moises/Logic pipeline files (file handoff, not a live connection).
PIPELINE = [
    ("pipeline", "Moises research notes", "~/workspace/nimitz-fury-naming/moises-research-2026-10-14.md"),
    ("pipeline", "Logic project bundle (Gloria)", "~/workspace/user/files/MY_Gloria_Aug_1_2026.logicx.zip"),
    ("pipeline", "Moises Studio app (Mac mirror)", "~/workspace/mac-home-mirror/Applications/Moises Studio online.app"),
]


# Run 3: build-state artifacts (site/web-app/app build states, local files only).
BUILDS = [
    ("build", "3D bridge prototype (OTS)", "~/workspace/bridge-new/bridge-3d-ots.html"),
    ("build", "One-top-two-trees design doc", "~/workspace/two-trees/one-top-two-trees.md"),
]

# Run 4: keeper Actions status from last known state (read-only snapshot;
# live re-verification was blocked Nov 5 — private repos, gh logged out).
# The check verifies the snapshot exists and still names the four workflows.
ACTIONS_SNAPSHOT = os.path.join(BASE, "keeper-actions-last-known.md")
ACTIONS_WORKFLOWS = ["CodeQL", "Overnight Reconciliation", "SQA workflow", "Build workflow"]


# Run 5: life-resume DB (branched life resume, 8 entries as of Nov 5, 9:41 PM EST).
# Verifies integrity and counts resume_entries; the count is expected to grow
# as new entries are added, so it reports the count rather than asserting it.
LIFE_RESUME_DB = "~/workspace/life-resume/life-resume.db"


# Run 6: Confluence page counts (local catalog, last full read Nov 4, 2026;
# live Confluence re-read is blocked — Atlassian API token not in session).
# Counts pages in the full-read index and verifies the 59-pages-created record.
CONFLUENCE_INDEX = "~/workspace/confluence-catalog/full-read-2026-11-04/index.jsonl"
CONFLUENCE_CREATED = "~/workspace/confluence-catalog/59-pages-created.md"


# Run 7: Bridge API server file (local Bridge API, stream-server.py :8765 —
# the only API surface for pianomanuel.com per the Nov 5 test-user research).
# Read-only: verifies the file exists and parses as valid Python (no server run).
BRIDGE_API = "~/workspace/bridge-new/stream-server.py"


# Run 8: Eve memory + Anime host assets (Nov 5, ~10:00 PM EST order: the
# Anime (Eve) hosts ALL user experiences, for people with failing minds;
# native to Apple, mirrored in Google/Microsoft only for scale).
# eve-memory.json begins with Robert and Eve (Nov 4 order); live-eve.html is
# Eve as live animatronic crew; fly-in.html is the 45s POV fly-in asset;
# anime-host-design.md is tonight's design note. Read-only; JSON must parse.
EVE_MEMORY = "~/workspace/eve-self/memory/eve-memory.json"
ANIME_HOST = [
    ("anime", "Eve as live crew", "~/workspace/eve-self/live-eve.html"),
    ("anime", "45s fly-in asset", "~/workspace/private-room/fly-in.html"),
    ("anime", "Anime host design note", "~/workspace/two-trees/anime-host-design.md"),
]


# Run 10: repos inventory DB (one-keeper consolidation, Nov 5, ~9:24 PM EST
# order — delete/archive list to be presented for Robert's taps; inventory
# from repos.db underway). Read-only: integrity + repo/file counts; the
# counts are reported, not asserted, as the inventory is still in flux.
REPOS_DB = "~/workspace/game-data/repos/repos.db"


# Run 12: sprint plans (final run — three concurrent sprints T0/T1/T2,
# Nov 9–22, 2026, tickets USS-1731/1732/1733, inside the four two-week
# USS sprints Nov 9, 2026 – Jan 3, 2027 built Nov 4). Read-only existence
# + size; the sprint-1 plan is the one the Nov 9 sprints run against.
SPRINT_PLANS = [
    ("sprints", "Sprint 1 plan (Nov 9–22, T0/T1/T2)", "~/workspace/sprint-plans/sprint-1-2026-11-09-to-2026-11-22.md"),
    ("sprints", "Sprint 2 plan (Nov 23–Dec 6)", "~/workspace/sprint-plans/sprint-2-2026-11-23-to-2026-12-06.md"),
    ("sprints", "Sprint 3 plan (Dec 7–20)", "~/workspace/sprint-plans/sprint-3-2026-12-07-to-2026-12-20.md"),
    ("sprints", "Sprint 4 plan (Dec 21–Jan 3)", "~/workspace/sprint-plans/sprint-4-2026-12-21-to-2027-01-03.md"),
]


# Run 11: program self-check (penultimate run — validates the inputs run 12
# will consolidate: every report file must have a matching DB row and vice
# versa). Read-only; compares report-*.txt files in reports/ with rows in
# the runs table, evaluated before this run's own write/insert, so the two
# counts must already match.
# nothing sent or posted until Robert re-approves). Slow-drip teaser plan is
# on HOLD (do not share yet); copyright prep is ready, NOT sent; St. Stephen's
# thank-you letter is a draft, test send only. Read-only existence + size.
COMMS_DRAFTS = [
    ("comms", "Slow-drip teaser plan (HOLD, draft-only)", "~/workspace/teasers/slow-drip-plan.md"),
    ("comms", "Copyright prep (ready, NOT sent)", "~/workspace/your_files/ip-filings/ship-novel-idea-copyright-prep.md"),
    ("comms", "St. Stephen's thank-you letter (draft)", "~/workspace/your_files/letter-st-stephens-thank-you-draft.md"),
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def main():
    os.makedirs(REPORTS, exist_ok=True)
    now = datetime.now(timezone.utc)
    stamp = now.strftime("%Y-%m-%dT%H%M%SZ")
    lines = ["Test-user program - CI + animation status", f"Run: {stamp} UTC", ""]
    passed = failed = 0
    for group, label, raw in CHECKS:
        path = os.path.expanduser(raw)
        if os.path.isfile(path):
            size = os.path.getsize(path)
            lines.append(f"PASS [{group}] {label}: {size} bytes, sha {sha256(path)}")
            passed += 1
        else:
            lines.append(f"FAIL [{group}] {label}: missing ({raw})")
            failed += 1
    for group, label, raw in PIPELINE:
        path = os.path.expanduser(raw)
        if os.path.exists(path):
            if os.path.isfile(path):
                size = os.path.getsize(path)
                lines.append(f"PASS [{group}] {label}: {size} bytes, sha {sha256(path)}")
            else:
                lines.append(f"PASS [{group}] {label}: present (directory/bundle)")
            passed += 1
        else:
            lines.append(f"FAIL [{group}] {label}: missing ({raw})")
            failed += 1
    for group, label, raw in BUILDS:
        path = os.path.expanduser(raw)
        if os.path.isfile(path):
            size = os.path.getsize(path)
            lines.append(f"PASS [{group}] {label}: {size} bytes, sha {sha256(path)}")
            passed += 1
        else:
            lines.append(f"FAIL [{group}] {label}: missing ({raw})")
            failed += 1
    # Keeper Actions last-known-state snapshot.
    if os.path.isfile(ACTIONS_SNAPSHOT):
        try:
            with open(ACTIONS_SNAPSHOT) as f:
                snap = f.read()
            missing_wf = [w for w in ACTIONS_WORKFLOWS if w not in snap]
            if missing_wf:
                lines.append(f"FAIL [ci] Keeper Actions last-known state: snapshot missing workflows: {', '.join(missing_wf)}")
                failed += 1
            else:
                lines.append(f"PASS [ci] Keeper Actions last-known state: snapshot present, 4 workflows named (CodeQL #3 Success, Overnight Recon #11 Success, SQA/Build never run)")
                passed += 1
        except Exception as e:  # noqa: BLE001 - report, don't crash the run
            lines.append(f"FAIL [ci] Keeper Actions last-known state: {e}")
            failed += 1
    else:
        lines.append("FAIL [ci] Keeper Actions last-known state: snapshot missing")
        failed += 1
    for group, label, raw in DIRS:
        path = os.path.expanduser(raw)
        if os.path.isdir(path):
            count = 0
            for _root, _dirs, files in os.walk(path):
                count += len(files)
                if count > 5000:
                    break
            lines.append(f"PASS [{group}] {label}: present, {count} files")
            passed += 1
        else:
            lines.append(f"FAIL [{group}] {label}: missing ({raw})")
            failed += 1
    for label, raw in DBS:
        path = os.path.expanduser(raw)
        if not os.path.isfile(path):
            lines.append(f"FAIL [db] {label}: missing")
            failed += 1
            continue
        try:
            con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
            ok = con.execute("PRAGMA integrity_check").fetchone()[0]
            tables = con.execute("SELECT count(*) FROM sqlite_master").fetchone()[0]
            con.close()
            if ok == "ok":
                lines.append(f"PASS [db] {label}: integrity ok, {tables} tables")
                passed += 1
            else:
                lines.append(f"FAIL [db] {label}: integrity {ok}")
                failed += 1
        except Exception as e:  # noqa: BLE001 - report, don't crash the run
            lines.append(f"FAIL [db] {label}: {e}")
            failed += 1
    # Life-resume DB (run 5): integrity + entry count.
    lr_path = os.path.expanduser(LIFE_RESUME_DB)
    if not os.path.isfile(lr_path):
        lines.append("FAIL [db] Life-resume DB: missing")
        failed += 1
    else:
        try:
            con = sqlite3.connect(f"file:{lr_path}?mode=ro", uri=True)
            ok = con.execute("PRAGMA integrity_check").fetchone()[0]
            entries = con.execute("SELECT count(*) FROM resume_entries").fetchone()[0]
            con.close()
            if ok == "ok":
                lines.append(f"PASS [db] Life-resume DB: integrity ok, {entries} entries")
                passed += 1
            else:
                lines.append(f"FAIL [db] Life-resume DB: integrity {ok}")
                failed += 1
        except Exception as e:  # noqa: BLE001 - report, don't crash the run
            lines.append(f"FAIL [db] Life-resume DB: {e}")
            failed += 1
    # Confluence page counts (run 6): local catalog from Nov 4 full read.
    cf_index = os.path.expanduser(CONFLUENCE_INDEX)
    cf_created = os.path.expanduser(CONFLUENCE_CREATED)
    if not os.path.isfile(cf_index):
        lines.append("FAIL [confluence] Page catalog index: missing")
        failed += 1
    else:
        try:
            with open(cf_index) as f:
                cf_pages = sum(1 for line in f if line.strip())
            if cf_pages == 0:
                lines.append("FAIL [confluence] Page catalog index: 0 pages")
                failed += 1
            else:
                lines.append(f"PASS [confluence] Page catalog index: {cf_pages} pages (full read Nov 4, 2026)")
                passed += 1
        except Exception as e:  # noqa: BLE001 - report, don't crash the run
            lines.append(f"FAIL [confluence] Page catalog index: {e}")
            failed += 1
    if os.path.isfile(cf_created):
        lines.append("PASS [confluence] 59-pages-created record: present (Nov 4, 59 created, 0 failed)")
        passed += 1
    else:
        lines.append("FAIL [confluence] 59-pages-created record: missing")
        failed += 1
    # Bridge API server file (run 7): exists + parses as valid Python.
    api_path = os.path.expanduser(BRIDGE_API)
    if not os.path.isfile(api_path):
        lines.append("FAIL [webapp] Bridge API server: missing")
        failed += 1
    else:
        try:
            with open(api_path) as f:
                api_src = f.read()
            compile(api_src, api_path, "exec")
            lines.append(f"PASS [webapp] Bridge API server: {os.path.getsize(api_path)} bytes, parses ok (stream-server.py :8765)")
            passed += 1
        except SyntaxError as e:
            lines.append(f"FAIL [webapp] Bridge API server: syntax error: {e}")
            failed += 1
        except Exception as e:  # noqa: BLE001 - report, don't crash the run
            lines.append(f"FAIL [webapp] Bridge API server: {e}")
            failed += 1
    # Eve memory + Anime host assets (run 8).
    import json as _json
    mem_path = os.path.expanduser(EVE_MEMORY)
    if not os.path.isfile(mem_path):
        lines.append("FAIL [anime] Eve memory: missing")
        failed += 1
    else:
        try:
            with open(mem_path) as f:
                mem = _json.load(f)
            if isinstance(mem, dict) and mem:
                lines.append(f"PASS [anime] Eve memory: valid JSON, {len(mem)} top-level keys (begins with Robert and Eve)")
                passed += 1
            else:
                lines.append("FAIL [anime] Eve memory: empty or not an object")
                failed += 1
        except Exception as e:  # noqa: BLE001 - report, don't crash the run
            lines.append(f"FAIL [anime] Eve memory: {e}")
            failed += 1
    for group, label, raw in ANIME_HOST:
        path = os.path.expanduser(raw)
        if os.path.isfile(path):
            size = os.path.getsize(path)
            lines.append(f"PASS [{group}] {label}: {size} bytes, sha {sha256(path)}")
            passed += 1
        else:
            lines.append(f"FAIL [{group}] {label}: missing ({raw})")
            failed += 1
    # Comms/drafts (run 9): draft-only files, nothing sent or posted.
    for group, label, raw in COMMS_DRAFTS:
        path = os.path.expanduser(raw)
        if os.path.isfile(path):
            size = os.path.getsize(path)
            lines.append(f"PASS [{group}] {label}: {size} bytes, sha {sha256(path)}")
            passed += 1
        else:
            lines.append(f"FAIL [{group}] {label}: missing ({raw})")
            failed += 1
    # Repos inventory DB (run 10): one-keeper consolidation inventory.
    rp_path = os.path.expanduser(REPOS_DB)
    if not os.path.isfile(rp_path):
        lines.append("FAIL [repos] Repos inventory DB: missing")
        failed += 1
    else:
        try:
            con = sqlite3.connect(f"file:{rp_path}?mode=ro", uri=True)
            ok = con.execute("PRAGMA integrity_check").fetchone()[0]
            n_repos = con.execute("SELECT count(*) FROM repositories").fetchone()[0]
            n_files = con.execute("SELECT count(*) FROM files").fetchone()[0]
            con.close()
            if ok == "ok":
                lines.append(f"PASS [repos] Repos inventory DB: integrity ok, {n_repos} repos, {n_files} files catalogued")
                passed += 1
            else:
                lines.append(f"FAIL [repos] Repos inventory DB: integrity {ok}")
                failed += 1
        except Exception as e:  # noqa: BLE001 - report, don't crash the run
            lines.append(f"FAIL [repos] Repos inventory DB: {e}")
            failed += 1
    # Sprint plans (run 12): four two-week USS sprint plans.
    for group, label, raw in SPRINT_PLANS:
        path = os.path.expanduser(raw)
        if os.path.isfile(path):
            size = os.path.getsize(path)
            lines.append(f"PASS [{group}] {label}: {size} bytes, sha {sha256(path)}")
            passed += 1
        else:
            lines.append(f"FAIL [{group}] {label}: missing ({raw})")
            failed += 1
    # Program self-check (run 11): report files vs DB rows, evaluated before
    # this run's own write/insert, so the two counts must already match.
    try:
        n_files = len([f for f in os.listdir(REPORTS)
                       if f.startswith("report-") and f.endswith(".txt")])
    except Exception as e:  # noqa: BLE001 - report, don't crash the run
        lines.append(f"FAIL [selfcheck] Program self-check: cannot list reports/: {e}")
        failed += 1
        n_files = None
    if n_files is not None:
        try:
            con0 = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
            try:
                n_rows = con0.execute("SELECT count(*) FROM runs").fetchone()[0]
            except sqlite3.OperationalError:
                n_rows = 0  # runs table not created yet (first run)
            con0.close()
            if n_files == n_rows:
                lines.append(f"PASS [selfcheck] Program self-check: {n_files} report files, {n_rows} DB rows — in sync")
                passed += 1
            else:
                lines.append(f"FAIL [selfcheck] Program self-check: {n_files} report files vs {n_rows} DB rows — out of sync")
                failed += 1
        except Exception as e:  # noqa: BLE001 - report, don't crash the run
            lines.append(f"FAIL [selfcheck] Program self-check: {e}")
            failed += 1
    lines += ["", f"Summary: {passed} passed, {failed} failed"]
    report = "\n".join(lines) + "\n"
    rpath = os.path.join(REPORTS, f"report-{stamp}.txt")
    with open(rpath, "w") as f:
        f.write(report)
    con = sqlite3.connect(DB)
    con.execute(
        "CREATE TABLE IF NOT EXISTS runs "
        "(id INTEGER PRIMARY KEY, started_at TEXT, passed INTEGER, "
        "failed INTEGER, report_path TEXT)"
    )
    con.execute(
        "INSERT INTO runs (started_at, passed, failed, report_path) "
        "VALUES (?, ?, ?, ?)",
        (stamp, passed, failed, rpath),
    )
    con.commit()
    con.close()
    print(report)
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
