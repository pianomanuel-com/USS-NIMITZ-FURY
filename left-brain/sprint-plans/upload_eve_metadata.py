#!/usr/bin/env python3
"""Upload the Eve DB metadata page to Confluence (USSNIMITZF space).

Usage: ATL_TOKEN='<token>' python3 upload_eve_metadata.py
Token from env only — never in a file.
"""
import os, sys, json, base64, urllib.request

BASE = "https://pianomanuel.atlassian.net"
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "eve-db-metadata-page.html")) as fh:
    storage = fh.read()

token = os.environ.get("ATL_TOKEN")
if not token:
    sys.exit("ERROR: ATL_TOKEN env var not set.")
creds = base64.b64encode(f"pianomanuel@gmail.com:{token}".encode()).decode()
payload = json.dumps({
    "type": "page",
    "title": "Eve Database — File Index (Metadata Only)",
    "space": {"key": "USSNIMITZF"},
    "body": {"storage": {"value": storage, "representation": "storage"}},
}).encode()
req = urllib.request.Request(BASE + "/rest/api/content", data=payload,
                             method="POST")
req.add_header("Authorization", f"Basic {creds}")
req.add_header("Content-Type", "application/json")
with urllib.request.urlopen(req, timeout=60) as resp:
    res = json.loads(resp.read().decode())
print("page id:", res.get("id"))
print("url:", res.get("_links", {}).get("base", "") +
      res.get("_links", {}).get("webui", ""))
