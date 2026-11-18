#!/usr/bin/env python3
"""Inspect a saved device.describe JSON: list commands, filter by keyword.

Usage: device_inspect.py <describe.json> [keyword]
Recreated from the 2026-09-21 session (used to find photo/media commands).
"""
import json
import sys

path = sys.argv[1]
keyword = sys.argv[2].lower() if len(sys.argv) > 2 else None

d = json.load(open(path))
cmds = d["commands"]
names = sorted(cmds.keys())
if keyword:
    names = [c for c in names if keyword in c.lower()]
for c in names:
    desc = cmds[c].get("description", "")[:100].replace("\n", " ")
    print(f"{c}\n    {desc}")
print(f"\n{len(names)} commands shown ({len(cmds)} total)")
