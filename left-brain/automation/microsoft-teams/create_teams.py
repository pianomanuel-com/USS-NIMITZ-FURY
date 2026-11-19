#!/usr/bin/env python3
"""STAGED — create the ManuelOps team + channels in Microsoft Teams.

What it creates (see teams-plan.md for the full plan):
  Team "ManuelOps" (private, standard template) with channels:
    trunk-status          - db-sync run results, mirror health
    pianoamble-memories   - Amble / "Pianoamble" captured memories flow
    sqa                   - SQA trails, V&V sign-offs
    general               - everything else

Graph calls (v1.0, delegated):
  POST /teams  {template@odata.bind: .../teamsTemplates('standard'), ...}
  GET  <operation Location>  (poll until the async create succeeds)
  POST /teams/{team-id}/channels  (one per channel)

Auth: MS_GRAPH_TOKEN (manual runs) or MS_GRAPH_REFRESH_TOKEN
(+ MS_GRAPH_CLIENT_ID, MS_GRAPH_TENANT default 'common') — injected at run
time from the environment / Secure Vault. Tokens are NEVER stored in files
and are never invented.

Modes:
  --dry-run   Print exactly what would be created. No token needed,
              no network, nothing touched. Run this first, always.
  --confirm   Required to perform the real creation. Without it, the
              script prints the plan and stops. Without a usable token,
              the script refuses to run and names the blocker.

(c) 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

GRAPH_BASE = "https://graph.microsoft.com/v1.0"
TOKEN_URL = "https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token"
TEAM_TEMPLATE = "standard"
REFRESH_SCOPE = ("https://graph.microsoft.com/Team.Create "
                 "https://graph.microsoft.com/Channel.Create "
                 "https://graph.microsoft.com/Team.ReadBasic.All "
                 "offline_access")

TEAM = {
    "displayName": "ManuelOps",
    "description": ("Robert's dev-lifecycle ops hub: Microsoft-trunk status, "
                    "Amble capture flow, and SQA. Private. Nothing outward "
                    "without Robert's approval."),
    "template": TEAM_TEMPLATE,
}

CHANNELS = [
    {"displayName": "trunk-status",
     "description": "Health of the Microsoft trunk: nightly db-sync results, "
                    "mirror health, Graph auth status. Read-only status "
                    "posts for Robert."},
    {"displayName": "pianoamble-memories",
     "description": "Capture flow for Amble (provisional alias "
                    "\"Pianoamble\"): memories/notes flowing in from devices, "
                    "capture counts and failures. Private."},
    {"displayName": "sqa",
     "description": "The SQA trail: V&V sign-offs, validation results, test "
                    "evidence, release checklists. Nothing is signed off "
                    "until Robert says so."},
    {"displayName": "general",
     "description": "Everything else: weekly summaries, plan changes, "
                    "general ops notes."},
]


def get_access_token():
    """Token from env / Secure Vault injection only. Returns None if absent."""
    token = os.environ.get("MS_GRAPH_TOKEN")
    if token:
        return token
    refresh = os.environ.get("MS_GRAPH_REFRESH_TOKEN")
    client_id = os.environ.get("MS_GRAPH_CLIENT_ID")
    if not (refresh and client_id):
        return None
    tenant = os.environ.get("MS_GRAPH_TENANT", "common")
    data = urllib.parse.urlencode({
        "client_id": client_id,
        "grant_type": "refresh_token",
        "refresh_token": refresh,
        "scope": REFRESH_SCOPE,
    }).encode()
    req = urllib.request.Request(
        TOKEN_URL.format(tenant=tenant), data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = json.load(resp)
    except Exception as e:
        print(f"BLOCKED: token refresh failed ({e}). "
              f"Check the stored refresh token for Robert's personal "
              f"Microsoft sign-in.", file=sys.stderr)
        return None
    return body.get("access_token")


def print_plan():
    print("=== DRY RUN: nothing will be created ===\n")
    print(f"Team: {TEAM['displayName']}")
    print(f"  Description: {TEAM['description']}")
    print(f"  Template:    teamsTemplates('{TEAM['template']}')")
    print(f"  Visibility:  private (delegated create => owned by the "
          f"signed-in user)")
    print("\nChannels to create (in order):")
    for i, ch in enumerate(CHANNELS, 1):
        print(f"  {i}. #{ch['displayName']}")
        print(f"     {ch['description']}")
    print("\nGraph calls this would make:")
    print("  POST /teams  (template bind: "
          f"teamsTemplates('{TEAM['template']}'))")
    print("  GET  <Location of teamsAsyncOperation>  (poll until succeeded)")
    for ch in CHANNELS:
        print(f"  POST /teams/{{team-id}}/channels  "
              f"(displayName={ch['displayName']!r})")
    print("\n=== end of plan ===")


def graph(method, url, token, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(
        url, data=data, method=method,
        headers={"Authorization": f"Bearer {token}",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = resp.read().decode() if resp.length else ""
        return resp.status, dict(resp.headers), (json.loads(body) if body else {})


def find_existing_team(token):
    """Idempotency: return team id if a 'ManuelOps' team already exists."""
    try:
        status, _h, body = graph("GET",
                                 f"{GRAPH_BASE}/me/joinedTeams", token)
    except Exception:
        return None
    if status != 200:
        return None
    for t in body.get("value", []):
        if t.get("displayName") == TEAM["displayName"]:
            return t.get("id")
    return None


def create_team(token):
    payload = {
        "template@odata.bind": (
            f"{GRAPH_BASE}/teamsTemplates('{TEAM_TEMPLATE}')"),
        "displayName": TEAM["displayName"],
        "description": TEAM["description"],
    }
    status, headers, _body = graph("POST", f"{GRAPH_BASE}/teams",
                                   token, payload)
    if status != 202:
        raise RuntimeError(f"POST /teams returned {status} "
                           f"(expected 202 Accepted)")
    location = headers.get("Location") or headers.get("location")
    if not location:
        raise RuntimeError("POST /teams returned 202 but no Location header")
    print(f"team creation accepted; operation: {location}")
    # Poll the async operation until it completes.
    team_id = None
    for attempt in range(1, 31):
        status, _h, body = graph("GET", location, token)
        op_status = body.get("status")
        print(f"  operation poll {attempt}: status={op_status}")
        if op_status == "succeeded":
            team_id = body.get("targetResourceId")
            break
        if op_status == "failed":
            raise RuntimeError(
                f"team creation failed: {body.get('error')}")
        time.sleep(10)
    if not team_id:
        raise RuntimeError("team creation did not complete in time "
                           "(30 polls x 10s); re-run later to pick it up")
    return team_id


def create_channels(token, team_id):
    created, skipped = [], []
    for ch in CHANNELS:
        payload = {"displayName": ch["displayName"],
                   "description": ch["description"],
                   "membershipType": "standard"}
        try:
            status, _h, body = graph(
                "POST", f"{GRAPH_BASE}/teams/{team_id}/channels",
                token, payload)
        except urllib.error.HTTPError as e:
            skipped.append((ch["displayName"], f"HTTP {e.code}"))
            continue
        if status == 201:
            created.append((ch["displayName"], body.get("id")))
        else:
            skipped.append((ch["displayName"], f"status {status}"))
    return created, skipped


def main():
    ap = argparse.ArgumentParser(
        description="STAGED: create the ManuelOps Teams team + channels.")
    ap.add_argument("--dry-run", action="store_true",
                    help="Print exactly what would be created; no token, "
                         "no network, nothing touched.")
    ap.add_argument("--confirm", action="store_true",
                    help="Required for the real run. Without it, the script "
                         "only shows the plan.")
    args = ap.parse_args()

    if args.dry_run:
        print_plan()
        return 0

    if not args.confirm:
        print("STAGED: not created. Pass --confirm to perform the real run "
              "(after reviewing --dry-run).")
        print_plan()
        return 3

    # --- real run: token required, never invented ---
    token = get_access_token()
    if not token:
        print(
            "REFUSED: no Microsoft Graph token available.\n"
            "BLOCKER: Robert's personal (non-Omnicell) Microsoft sign-in "
            "has no saved login yet, so no access token or refresh token "
            "exists for it.\n"
            "Next step: Robert completes the secure personal Microsoft "
            "sign-in; the token is stored in the Secure Vault and injected "
            "as MS_GRAPH_TOKEN (or MS_GRAPH_REFRESH_TOKEN + "
            "MS_GRAPH_CLIENT_ID). Then re-run this script with --confirm.",
            file=sys.stderr)
        return 2

    try:
        team_id = find_existing_team(token)
        if team_id:
            print(f"team '{TEAM['displayName']}' already exists "
                  f"(id={team_id}); creating any missing channels.")
        else:
            print(f"creating team '{TEAM['displayName']}' ...")
            team_id = create_team(token)
            print(f"team created: {team_id}")

        created, skipped = create_channels(token, team_id)
        print("\nchannels created:")
        for name, cid in created:
            print(f"  #{name} -> {cid}")
        if skipped:
            print("channels skipped (already exist or failed):")
            for name, why in skipped:
                print(f"  #{name}: {why}")
    except urllib.error.HTTPError as e:
        print(f"Graph API error: HTTP {e.code} {e.reason}\n{e.read().decode()[:500]}",
              file=sys.stderr)
        return 1
    except Exception as e:
        print(f"FAILED: {e}", file=sys.stderr)
        return 1

    print("\nDone. Verify in the Teams client (Mac / iPhone / iPad / browser): "
          f"team '{TEAM['displayName']}' with the four channels above.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
