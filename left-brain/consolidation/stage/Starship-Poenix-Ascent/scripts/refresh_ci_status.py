#!/usr/bin/env python3
"""Build site/data/ci_status.json (open PRs + latest check result) via `gh api`."""
import json, os, subprocess, sys
from datetime import datetime, timezone

REPO = os.environ.get("CI_REPO", "pianomanuel/Starship-Poenix-Ascent")
OUT = os.path.join(os.path.dirname(__file__), "..", "site", "data", "ci_status.json")


def gh_api(path, runner=subprocess.run):
    r = runner(["gh", "api", path], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def summarize_checks(check_runs):
    runs = check_runs.get("check_runs", [])
    if not runs:
        return {"conclusion": None, "completed_at": None, "count": 0}
    if any(r.get("status") != "completed" for r in runs):
        concl = "pending"
    elif any(r.get("conclusion") not in ("success", "skipped", "neutral") for r in runs):
        concl = "failure"
    else:
        concl = "success"
    done = [r["completed_at"] for r in runs if r.get("completed_at")]
    return {"conclusion": concl, "completed_at": max(done) if done else None, "count": len(runs)}


def build(api=gh_api, now=None):
    prs = api(f"repos/{REPO}/pulls?state=open&per_page=50")
    out = []
    for p in prs:
        sha = p["head"]["sha"]
        out.append({"number": p["number"], "title": p["title"], "head": p["head"]["ref"],
                    "base": p["base"]["ref"], "url": p["html_url"],
                    "checks": summarize_checks(api(f"repos/{REPO}/commits/{sha}/check-runs"))})
    runs = api(f"repos/{REPO}/actions/runs?branch=main&per_page=1").get("workflow_runs", [])
    latest = None
    if runs:
        r = runs[0]
        latest = {k: r.get(k) for k in ("name", "status", "conclusion", "updated_at", "html_url")}
    now = now or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {"generated_at": now, "repo": REPO, "open_prs": out, "latest_run": latest}


def main():
    data = build()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=2)
    print(f"wrote {OUT}: {len(data['open_prs'])} open PRs")


if __name__ == "__main__":
    sys.exit(main())
