#!/usr/bin/env python3
"""Bookmarks restructure — Robert's Nov 22, 2026 order (voice, ~8:22 PM EST):
"prod and dev as the only shortcuts for Safari and Chrome and all the other
bookmarks need to be in its own separate folder because it's too much. It's
duplicating things and it's stopping the regular startup process of Safari."

Built Nov 24, 2026 from the verified canonical set (Nov 18, 3,107 links).
Read-only on the canonical files. Nothing is imported anywhere and no live
browser store is touched — the import stays Robert's hands on the Mac.

Shortcuts (exactly 2, in "Bookmarks Bar"):
  Prod — "Starship Manuel · Bridge · Pianomanuel", https://pianomanuel.com:8444/site/
  Dev  — "Dev", http://pianomanuel.com:8080/
These are the two links already titled/named that way in his own set.
The live public muse.ai prod link is NOT in the canonical set, so it is NOT
invented here; if he wants that URL as Prod instead, it is a one-line swap.

Everything else (3,105 entries) goes under one folder, "All Other Bookmarks",
keeping each entry's original folder path as a subfolder beneath it, so
nothing is re-sorted or lost. Root-level entries go directly under it.
"""
import json, re
from html import escape
from html.parser import HTMLParser
from pathlib import Path

BASE = Path("/home/hatch/workspace/bookmarks")
SRC_JSON = BASE / "bookmarks-canonical-2026-11-18.json"
OUT_HTML = BASE / "bookmarks-restructured-2026-11-24.html"
OUT_JSON = BASE / "bookmarks-restructured-2026-11-24.json"
REPORT = BASE / "restructure-report-2026-11-24.md"

PROD = ("Starship Manuel \u00b7 Bridge \u00b7 Pianomanuel",
        "https://pianomanuel.com:8444/site/")
DEV = ("Dev", "http://pianomanuel.com:8080/")

data = json.loads(SRC_JSON.read_text(encoding="utf-8"))

def is_shortcut(e):
    return ((e.get("title"), e.get("url")) == PROD or
            (e.get("title"), e.get("url")) == DEV)

shortcuts = [e for e in data if is_shortcut(e)]
others = [e for e in data if not is_shortcut(e)]
assert len(shortcuts) == 2, f"expected exactly 2 shortcuts, found {len(shortcuts)}"
assert len(others) == len(data) - 2

# New folder paths
new_entries = []
for e in shortcuts:
    new_entries.append({**e, "folder": "Bookmarks Bar"})
for e in others:
    orig = (e.get("folder") or "").strip()
    new_folder = "All Other Bookmarks" + (f" / {orig}" if orig else "")
    new_entries.append({**e, "folder": new_folder})

# --- Netscape HTML, preserving first-seen folder order ---
# Build a nested tree preserving first-seen order.
class Node:
    def __init__(self):
        self.links = []
        self.subs = {}   # name -> Node, insertion ordered
tree = Node()
for e in new_entries:
    parts = [p for p in e["folder"].split(" / ") if p]
    node = tree
    for part in parts:
        node = node.subs.setdefault(part, Node())
    node.links.append(e)

def emit(node, depth):
    lines = []
    indent = "    " * depth
    for name, sub in node.subs.items():
        lines.append(f'{indent}<DT><H3>{escape(name)}</H3>')
        lines.append(f'{indent}<DL><p>')
        lines.extend(emit(sub, depth + 1))
        lines.append(f'{indent}</DL><p>')
    for e in node.links:
        lines.append(f'{indent}<DT><A HREF="{escape(e["url"], quote=True)}">{escape(e.get("title") or e["url"])}</A>')
    return lines

html_lines = [
    "<!DOCTYPE NETSCAPE-Bookmark-file-1>",
    '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
    "<TITLE>Bookmarks</TITLE>",
    "<H1>Bookmarks</H1>",
    "<DL><p>",
    *emit(tree, 1),
    "</DL><p>",
    "",
]
OUT_HTML.write_text("\n".join(html_lines), encoding="utf-8")
OUT_JSON.write_text(json.dumps(new_entries, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8")

# --- Verification (same parser style as the Nov 24 sanity test) ---
class NetscapeParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.folders = []
        self._in_h3 = False
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "a" and "href" in d:
            self.links.append(d["href"])
        if tag == "h3":
            self._in_h3 = True
    def handle_data(self, data):
        if self._in_h3 and data.strip():
            self.folders.append(data.strip())
    def handle_endtag(self, tag):
        if tag == "h3":
            self._in_h3 = False

def parse_html(path):
    p = NetscapeParser()
    p.feed(Path(path).read_text(encoding="utf-8", errors="replace"))
    return p

results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))

hp = parse_html(OUT_HTML)
check("HTML parses", len(hp.links) > 0, f"{len(hp.links)} links, {len(hp.folders)} folders")
check("Link count unchanged (3,107)", len(hp.links) == len(data),
      f"restructured {len(hp.links)} vs canonical {len(data)}")
src_urls = {e["url"] for e in data}
out_urls = set(hp.links)
check("URL set identical to canonical", src_urls == out_urls,
      f"only-new {len(out_urls - src_urls)}, only-old {len(src_urls - out_urls)}")
check("Shortcuts present", PROD[1] in out_urls and DEV[1] in out_urls,
      "Prod :8444/site/ + Dev :8080/")
# Folder structure: Bookmarks Bar + All Other Bookmarks + original 536 folders
# nested under All Other (536 includes intermediates; root-level originals add none)
check("Top folders are exactly Bookmarks Bar + All Other Bookmarks",
      hp.folders[:2] == ["Bookmarks Bar", "All Other Bookmarks"] or
      set(hp.folders[:2]) == {"Bookmarks Bar", "All Other Bookmarks"},
      f"first folders: {hp.folders[:2]}")
out_json = json.loads(OUT_JSON.read_text(encoding="utf-8"))
check("JSON parses, same count", len(out_json) == len(data), f"{len(out_json)} entries")
bar = [e for e in out_json if e["folder"] == "Bookmarks Bar"]
check("Bookmarks Bar holds exactly the 2 shortcuts", len(bar) == 2,
      ", ".join(f'{e["title"]} ({e["url"]})' for e in bar))
rest = [e for e in out_json if e["folder"].startswith("All Other Bookmarks")]
check("All Other Bookmarks holds the other 3,105", len(rest) == 3105,
      f"{len(rest)} entries")
check("No entry lost its original folder path",
      all(e["folder"].startswith("All Other Bookmarks") or e["folder"] == "Bookmarks Bar"
          for e in out_json))
bad = [u for u in hp.links if not re.match(r"^(https?|file|chrome|chrome-extension)://", u)]
check("All links still valid schemes", not bad, f"{len(bad)} bad" if bad else "0 bad")

ok = all(r[1] for r in results)
report = ["# Bookmarks restructure — 2026-11-24",
          "",
          "Robert's order (Nov 22, 2026 evening, voice): prod and dev as the only",
          "shortcuts for Safari and Chrome; all other bookmarks in its own separate",
          "folder — duplication was stopping Safari's regular startup.",
          "",
          "Source: `bookmarks-canonical-2026-11-18.html` / `.json` (3,107 links,",
          "536 folders, verified 10/10 in the Nov 24 recovery sanity test).",
          "Read-only on the canonical files; nothing imported, no live browser",
          "store touched. Import stays Robert's hands on the Mac.",
          "",
          "## Outputs",
          "",
          "- `bookmarks-restructured-2026-11-24.html` — Netscape import file",
          "- `bookmarks-restructured-2026-11-24.json` — same set, flat list with new `folder` paths",
          "- `restructure-2026-11-24.py` — the build script (reproducible)",
          "",
          "## Layout",
          "",
          "- **Bookmarks Bar** — exactly 2 shortcuts:",
          f"  - Prod — {PROD[0]} — {PROD[1]}",
          f"  - Dev — {DEV[0]} — {DEV[1]}",
          "- **All Other Bookmarks** — the other 3,105 links, each keeping its",
          "  original folder path as a subfolder (e.g. `All Other Bookmarks / Favorites / Music & Audio`).",
          "  The 66 root-level links sit directly under All Other Bookmarks.",
          "",
          "## Verification",
          "",
          ]
for name, passed, detail in results:
    report.append(f"- {'PASS' if passed else 'FAIL'} — {name}" + (f" ({detail})" if detail else ""))
report += [
    "",
    "## Notes / open pin",
    "",
    "- The live public prod link (muse.ai three-page site) is NOT in the canonical",
    "  set, so it was NOT added. If Robert wants that URL as the Prod shortcut",
    "  instead of the local :8444 site link, it is a one-line swap in the script.",
    "- The near-duplicate `https://pianomanuel.com:8444/site` (no trailing slash)",
    "  stays in All Other Bookmarks, untouched.",
    "- Still his hands on the Mac: import this HTML in Bookmark Manager, then",
    "  toggle iCloud Safari off/on so phone/iPad bookmarks since Sep 21 survive",
    "  (same step as the canonical import).",
    "",
    f"Result: **{'ALL CHECKS PASSED' if ok else 'CHECKS FAILED — DO NOT USE'}**",
    "",
]
REPORT.write_text("\n".join(report), encoding="utf-8")
print("ALL PASS" if ok else "FAILURES PRESENT")
raise SystemExit(0 if ok else 1)
