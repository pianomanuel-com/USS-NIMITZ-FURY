#!/usr/bin/env python3
"""QA link crawler — Captain's order 2026-09-29.
Crawls local HTML builds, checks every local href/src/anchor, reports PASS/FAIL.
Writes: ~/workspace/qa/link-test-results.md
Exit 0 = run completed (even with FAILs); exit 2 = crawler error.
"""
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

WS = Path.home() / "workspace"
QA = WS / "qa"
QA.mkdir(exist_ok=True)

# Pages under test. ship-build/* may not exist yet -> reported SKIP/BLOCKED.
PAGES = [
    (WS / "crew-console" / "help.html", "TC-PAGE-01"),
    (WS / "patient-guidance" / "today.html", "TC-PAGE-02"),
    (WS / "private-room" / "room.html", "TC-PAGE-03"),
    (WS / "private-room" / "fly-in.html", "TC-PAGE-04"),
    (WS / "ship-build" / "db-viewer.html", "TC-PAGE-05"),
    (WS / "ship-build" / "demo-approvals.html", "TC-PAGE-06"),
    (WS / "ship-build" / "index.html", "TC-PAGE-07"),
]

ATTR_RE = re.compile(r'''(?:href|src)\s*=\s*["']([^"']+)["']''', re.IGNORECASE)
ID_RE = re.compile(r'''\bid\s*=\s*["']([^"']+)["']''', re.IGNORECASE)


class LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src") and v:
                self.links.append(v.strip())
            if k == "id" and v:
                self.ids.add(v)


def classify(link):
    low = link.lower()
    if low.startswith(("http://", "https://", "//")):
        return "external"
    if low.startswith(("mailto:", "tel:", "data:", "javascript:")):
        return "nonweb"
    return "local"


def check_page(path: Path):
    """Return (status, rows, notes). rows = list of (link, kind, result, detail)."""
    rows = []
    if not path.exists():
        return "SKIP", rows, f"file not present: {path}"
    try:
        html = path.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return "FAIL", rows, f"unreadable: {e}"
    if not html.strip():
        return "FAIL", rows, "file is empty"
    col = LinkCollector()
    try:
        col.feed(html)
    except Exception as e:  # noqa: BLE001 - never let one bad page kill the run
        return "FAIL", rows, f"parse error: {e}"

    page_ok = True
    for link in col.links:
        kind = classify(link)
        if kind in ("external", "nonweb"):
            rows.append((link, kind, "SKIP", "not a local resource"))
            continue
        # split path#fragment
        if "#" in link:
            fpath, frag = link.split("#", 1)
        else:
            fpath, frag = link, None
        target = (path.parent / fpath).resolve() if fpath else path
        if fpath and not target.exists():
            rows.append((link, kind, "FAIL", f"target missing: {target}"))
            page_ok = False
            continue
        if frag:
            check_doc = path if not fpath else target
            try:
                doc_html = check_doc.read_text(encoding="utf-8", errors="replace")
            except OSError:
                rows.append((link, kind, "FAIL", "cannot read target for anchor check"))
                page_ok = False
                continue
            ids = set(ID_RE.findall(doc_html))
            # also accept legacy <a name="...">
            ids |= set(re.findall(r'''<a[^>]+name\s*=\s*["']([^"']+)["']''', doc_html, re.IGNORECASE))
            if frag in ids:
                rows.append((link, kind, "PASS", f"anchor #{frag} found"))
            else:
                rows.append((link, kind, "FAIL", f"anchor #{frag} not found in {check_doc.name}"))
                page_ok = False
        else:
            rows.append((link, kind, "PASS", f"resolves: {target}"))
    # hermetic note
    externals = [l for l, k, _, _ in rows if k == "external"]
    note = f"{len(rows)} links checked"
    if externals:
        note += f"; {len(externals)} external ref(s) — not hermetic"
    return ("PASS" if page_ok else "FAIL"), rows, note


def fixture_selftest():
    """TC-INV-01 + TC-DEAD-02: prove the checker catches bad links."""
    fx = Path("/tmp/qa-fixture.html")
    fx.write_text(
        '<html><body id="top">'
        '<a href="real-target.html">good</a>'
        '<a href="does-not-exist-12345.html">bad file</a>'
        '<a href="#no-such-anchor-xyz">bad anchor</a>'
        '<a href="#top">good anchor</a>'
        "</body></html>"
    )
    (Path("/tmp") / "real-target.html").write_text("<html></html>")
    status, rows, _ = check_page(fx)
    caught_bad_file = any(r == "FAIL" and "does-not-exist-12345" in l for l, _, r, _ in rows)
    caught_bad_anchor = any(r == "FAIL" and "no-such-anchor-xyz" in l for l, _, r, _ in rows)
    passed_good = any(r == "PASS" and l == "real-target.html" for l, _, r, _ in rows)
    ok = caught_bad_file and caught_bad_anchor and passed_good and status == "FAIL"
    return ok, rows


def main():
    out = []
    out.append("# Link Test Results — 2026-09-29")
    out.append("")
    passes = fails = skips = 0

    # Self-test first (TC-INV-01, TC-DEAD-02)
    ok, fx_rows = fixture_selftest()
    out.append("## Self-test (TC-INV-01, TC-DEAD-02)")
    out.append(f"Checker correctly flags bad file + bad anchor, passes good links: **{'PASS' if ok else 'FAIL'}**")
    out.append("")
    if ok:
        passes += 1
    else:
        fails += 1
        for l, k, r, d in fx_rows:
            out.append(f"- `{l}` -> {r} ({d})")
        out.append("")

    for page, case in PAGES:
        status, rows, note = check_page(page)
        rel = str(page).replace(str(WS) + "/", "~/workspace/")
        out.append(f"## {case} — `{rel}`")
        out.append(f"**{status}** — {note}")
        out.append("")
        if status == "PASS":
            passes += 1
        elif status == "FAIL":
            fails += 1
        else:
            skips += 1
        for link, kind, result, detail in rows:
            if result != "PASS":
                out.append(f"- [{result}] `{link}` ({kind}) — {detail}")
        if rows and all(r == "PASS" or k != "local" for _, k, r, _ in rows):
            n_local = sum(1 for _, k, r, _ in rows if k == "local" and r == "PASS")
            out.append(f"- all {n_local} local links resolve")
        out.append("")

    out.append("---")
    out.append(f"**Totals: {passes} PASS · {fails} FAIL · {skips} SKIP/BLOCKED**")
    out.append("")
    out.append("Re-run after battle-stations completes to verify refreshed links (TC-REF-01).")

    report = QA / "link-test-results.md"
    report.write_text("\n".join(out) + "\n")
    print(f"wrote {report}: {passes} pass, {fails} fail, {skips} skip")
    return 0


if __name__ == "__main__":
    sys.exit(main())
