#!/usr/bin/env python3
"""
generate.py — Dynamic sprint plan generator for the USS project.

Reads the live USS Jira backlog, builds four 2-week sprints starting next
Monday, writes local Markdown plans, and (optionally) creates matching
Confluence pages in the USSNIMITZF space.

Usage:
    ATL_TOKEN='<atlassian-api-token>' python3 generate.py [--no-confluence]

The token is taken ONLY from the ATL_TOKEN environment variable — never
from a file. Auth user is pianomanuel@gmail.com.

Sprint cadence: 2 weeks, starting the next Monday after the run date.
Priority order: Highest > High > Medium > Low. Unestimated issues get a
heuristic estimate from summary keywords (see estimate()).
"""
import os
import sys
import json
import urllib.request
import urllib.parse
from datetime import date, timedelta

BASE = "https://pianomanuel.atlassian.net"
AUTH_USER = "pianomanuel@gmail.com"
PROJECT = "USS"
SPACE_KEY = "USSNIMITZF"
SPRINT_WEEKS = 2
SPRINT_COUNT = 4
POINTS_PER_SPRINT = 20  # planning capacity heuristic

PRIORITY_RANK = {"Highest": 0, "High": 1, "Medium": 2, "Low": 3, "Lowest": 4}


def api(path, method="GET", payload=None):
    token = os.environ.get("ATL_TOKEN")
    if not token:
        sys.exit("ERROR: ATL_TOKEN env var is not set. The token lives "
                 "in-session only — it is never stored in a file.")
    import base64
    creds = base64.b64encode(f"{AUTH_USER}:{token}".encode()).decode()
    url = BASE + path
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Basic {creds}")
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "application/json")
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode())


def fetch_backlog():
    """All unresolved USS issues, paginated via nextPageToken."""
    issues = []
    jql = ("project = USS AND statusCategory != Done "
           "ORDER BY priority DESC, created ASC")
    body = {"jql": jql, "maxResults": 100,
            "fields": ["key", "summary", "status", "priority", "created"]}
    while True:
        res = api("/rest/api/3/search/jql", method="POST", payload=body)
        issues.extend(res.get("issues", []))
        token = res.get("nextPageToken")
        if res.get("isLast", True) or not token:
            break
        body["nextPageToken"] = token
    return issues


def estimate(issue):
    """Heuristic story-point estimate when Jira has none."""
    summary = issue["fields"].get("summary", "").lower()
    if any(w in summary for w in ("spike", "research", "investigat")):
        return 3
    if any(w in summary for w in ("epic", "migration", "mirror", "import all")):
        return 8
    if any(w in summary for w in ("test", "verify", "check")):
        return 2
    return 3


def next_monday(today):
    return today + timedelta(days=(7 - today.weekday()) % 7 or 7)


def build_sprints(issues):
    ranked = sorted(
        issues,
        key=lambda i: (
            PRIORITY_RANK.get((i["fields"].get("priority") or {}).get("name", "Medium"), 2),
            i["fields"].get("created", ""),
        ),
    )
    sprints = []
    start = next_monday(date.today())
    idx = 0
    for n in range(1, SPRINT_COUNT + 1):
        end = start + timedelta(weeks=SPRINT_WEEKS) - timedelta(days=1)
        picked, load = [], 0
        while idx < len(ranked) and load < POINTS_PER_SPRINT:
            issue = ranked[idx]
            pts = estimate(issue)
            if load + pts > POINTS_PER_SPRINT and picked:
                break
            picked.append((issue, pts))
            load += pts
            idx += 1
        sprints.append({
            "n": n, "start": start, "end": end,
            "issues": picked, "load": load,
            "goal": sprint_goal(n, picked),
        })
        start = end + timedelta(days=1)
    leftover = ranked[idx:]
    return sprints, leftover


def sprint_goal(n, picked):
    prios = {(i["fields"].get("priority") or {}).get("name", "?")
             for i, _ in picked}
    if "Highest" in prios:
        return (f"Sprint {n}: burn down Highest-priority backlog — "
                "security, TTS delivery, and release blockers first.")
    return (f"Sprint {n}: steady backlog burn-down — "
            f"{len(picked)} issues, highest remaining priority first.")


def render_markdown(sprint):
    lines = [
        f"# USS Sprint {sprint['n']} — "
        f"{sprint['start']} → {sprint['end']}",
        "",
        f"**Goal:** {sprint['goal']}",
        f"**Planned load:** {sprint['load']} pts "
        f"(capacity heuristic {POINTS_PER_SPRINT})",
        "",
        "| Key | Priority | Pts | Summary |",
        "|-----|----------|-----|---------|",
    ]
    for issue, pts in sprint["issues"]:
        f = issue["fields"]
        prio = (f.get("priority") or {}).get("name", "?")
        summ = f.get("summary", "").replace("|", "\\|")
        lines.append(f"| {issue['key']} | {prio} | {pts} | {summ} |")
    lines += ["",
              f"_Generated {date.today()} from live USS backlog. "
              "Regenerate with generate.py — plans are dynamic, not frozen._"]
    return "\n".join(lines)


def create_confluence_page(title, markdown_body):
    # Minimal storage-format conversion: headings, bold, tables stay raw.
    storage = "<p>" + markdown_body.replace("\n\n", "</p><p>").replace("\n", "<br/>") + "</p>"
    payload = {
        "type": "page",
        "title": title,
        "space": {"key": SPACE_KEY},
        "body": {"storage": {"value": storage,
                             "representation": "storage"}},
    }
    res = api("/wiki/rest/api/content", method="POST", payload=payload)
    return res.get("id"), res.get("_links", {}).get("base", "") + \
        res.get("_links", {}).get("webui", "")


def main():
    do_confluence = "--no-confluence" not in sys.argv
    print("Fetching USS backlog…")
    issues = fetch_backlog()
    print(f"  {len(issues)} unresolved issues")
    sprints, leftover = build_sprints(issues)
    outdir = os.path.dirname(os.path.abspath(__file__))
    for sprint in sprints:
        md = render_markdown(sprint)
        fname = (f"sprint-{sprint['n']}-{sprint['start']}-to-"
                 f"{sprint['end']}.md")
        with open(os.path.join(outdir, fname), "w") as fh:
            fh.write(md)
        print(f"  wrote {fname} "
              f"({len(sprint['issues'])} issues, {sprint['load']} pts)")
        if do_confluence:
            title = (f"USS Sprint {sprint['n']} — {sprint['start']} to "
                     f"{sprint['end']}")
            pid, url = create_confluence_page(title, md)
            print(f"  confluence page {pid}: {url}")
    print(f"Leftover unplanned: {len(leftover)} issues "
          "(beyond 4-sprint horizon)")


if __name__ == "__main__":
    main()
