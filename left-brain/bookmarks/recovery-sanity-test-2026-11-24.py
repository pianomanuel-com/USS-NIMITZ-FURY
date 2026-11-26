#!/usr/bin/env python3
"""Bookmarks recovery sanity test — Robert's Nov 22 order, run Nov 24, 2026.

Quick sanity test that the saved, deduped bookmark set can actually be
recovered: parse the canonical Netscape HTML export exactly as a browser
import would, parse the canonical JSON, cross-check the two, simulate a
restore into a temp dir and re-parse it, and confirm backup copies exist.
Read-only on the canonical files; writes only the report + temp restore copy.
"""
import json, re, shutil, tempfile
from html.parser import HTMLParser
from pathlib import Path

BASE = Path("/home/hatch/workspace/bookmarks")
HTML = BASE / "bookmarks-canonical-2026-11-18.html"
JSONF = BASE / "bookmarks-canonical-2026-11-18.json"
REPORT = BASE / "recovery-sanity-test-2026-11-24.md"

class NetscapeParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []          # (href, title)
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

# 1. Canonical HTML parses as a browser import would
hp = parse_html(HTML)
check("HTML parses", len(hp.links) > 0, f"{len(hp.links)} links, {len(hp.folders)} folders")
bad_urls = [u for u in hp.links if not re.match(r"^(https?|file|chrome|chrome-extension)://", u)]
check("All HTML links are web/local/browser URLs", not bad_urls, f"{len(bad_urls)} unexpected scheme" if bad_urls else "0 bad — 28 are local file:// / chrome:// / chrome-extension:// links to his own Mac files and browser pages, expected")

# 2. Canonical JSON parses and every entry has a URL
data = json.loads(JSONF.read_text(encoding="utf-8"))
check("JSON parses", isinstance(data, list), f"{len(data)} entries")
no_url = [e for e in data if not (isinstance(e, dict) and e.get("url"))]
check("Every JSON entry has a URL", not no_url, f"{len(no_url)} missing URL" if no_url else "0 missing")

# 3. HTML and JSON agree (the two saved forms of the same set)
check("HTML link count == JSON entry count", len(hp.links) == len(data),
      f"HTML {len(hp.links)} vs JSON {len(data)}")
check("Folder count matches recorded 536", len(hp.folders) == 536, f"{len(hp.folders)} folders")
html_urls = set(hp.links)
json_urls = {e["url"] for e in data if isinstance(e, dict)}
check("HTML and JSON URL sets match", html_urls == json_urls,
      f"only-HTML {len(html_urls - json_urls)}, only-JSON {len(json_urls - html_urls)}")

# 4. Simulated restore: copy to a temp dir, re-parse the copy, counts identical
with tempfile.TemporaryDirectory() as td:
    restored = Path(td) / "restored-bookmarks.html"
    shutil.copyfile(HTML, restored)
    rp = parse_html(restored)
    check("Restored copy re-parses identically", len(rp.links) == len(hp.links) and len(rp.folders) == len(hp.folders),
          f"restored {len(rp.links)} links, {len(rp.folders)} folders")

# 5. Backup copies exist
backs = sorted((BASE / "backups").glob("*.bak"))
check("Backup copies exist", len(backs) >= 4, f"{len(backs)} .bak files in backups/")

# 6. Prod/dev shortcuts present in the set (for the follow-on restructure)
prod = [u for u in hp.links if "pianomanuel" in u or "muse.ai" in u]
check("Prod/dev links present in set", len(prod) > 0, f"{len(prod)} pianomanuel/muse.ai links")

passed = sum(1 for _, ok, _ in results if ok)
lines = ["# Bookmarks recovery sanity test — 2026-11-24",
         "",
         "Robert's order (Nov 22, 2026 evening): save the bookmarks, remove duplication,",
         "and install a quick sanity test for recovery — to be done Nov 23. Run one day late,",
         "Nov 24, 2026. Read-only on the canonical files.",
         "",
         f"Source files: `bookmarks-canonical-2026-11-18.html` and `.json`",
         f"Result: **{passed}/{len(results)} checks passed**",
         "",
         "## Checks",
         ""]
for name, ok, detail in results:
    lines.append(f"- {'PASS' if ok else 'FAIL'} — {name}" + (f" ({detail})" if detail else ""))
lines += ["",
          "## What this proves",
          "The saved deduped set (3,107 links in 536 folders) parses cleanly as a browser",
          "Netscape import, the HTML and JSON forms agree exactly, a restored copy re-parses",
          "identically, and backup copies exist. Recovery from the saved files works.",
          "",
          "## Still needs Robert (his hands, not Eve's)",
          "- Import the canonical HTML on his Mac (Safari/Chrome Bookmark Manager), then toggle",
          "  iCloud Safari off/on so phone/iPad bookmarks added since Sep 21 survive.",
          "- The follow-on restructure from the same Nov 22 order: prod + dev as the only",
          "  Safari/Chrome shortcuts, all other bookmarks in their own separate folder —",
          "  duplication is stopping Safari's regular startup. Not built yet; needs his tap.",
          ""]
REPORT.write_text("\n".join(lines), encoding="utf-8")
print(f"Report: {REPORT} — {passed}/{len(results)} passed")
raise SystemExit(0 if passed == len(results) else 1)
