import os, json, requests

BASE = "https://pianomanuel.atlassian.net/wiki"
AUTH = ("pianomanuel@gmail.com", os.environ["ATL_TOKEN"])

books = [
    (1, "First Light \u2014 Eve Takes Her Post", "400\u2013439", "2026-09-14 \u2192 2026-09-17", 1110),
    (2, "Standing Orders", "440\u2013479", "2026-09-17 \u2192 2026-09-18", 953),
    (3, "September Eighteenth, Part One", "480\u2013519", "2026-09-18", 934),
    (4, "September Eighteenth, Part Two", "520\u2013559", "2026-09-18", 893),
    (5, "Consolidation", "560\u2013599", "2026-09-19 \u2192 2026-09-20", 1081),
    (6, "Meridian Bay", "600\u2013639", "2026-09-20 \u2192 2026-09-21", 1022),
    (7, "Holding Course", "640\u2013679", "2026-09-21 \u2192 2026-09-29", 1165),
    (8, "Phoenix Ascendant", "680\u2013719", "2026-09-29 \u2192 2026-09-30", 1028),
    (9, "Portable Memory", "720\u2013759", "2026-09-30 \u2192 2026-10-02", 1008),
    (10, "The Archive Order", "760\u2013799", "2026-10-02 \u2192 2026-10-07", 1028),
    (11, "Fix Everything", "800\u2013839", "2026-10-07 \u2192 2026-10-09", 965),
    (12, "The Bridge Is the Navigation", "840\u2013879", "2026-10-09 \u2192 2026-10-10", 1039),
    (13, "Eagles Over the Roof", "880\u2013919", "2026-10-10 \u2192 2026-10-13", 1117),
    (14, "The Ship's Computer", "920\u2013959", "2026-10-13 \u2192 2026-10-15", 1200),
    (15, "Create the Ship", "960\u20131000", "2026-10-15 \u2192 2026-10-16", 1040),
]

def mmss(s):
    return f"{s // 60}:{s % 60:02d}"

rows = ""
for n, title, entries, dates, dur in books:
    fname = f"USS-NIMITZ-FURY-{n:02d}.mp3"
    rows += (f"<tr><td>{n:02d}</td><td>{title}</td><td>{entries}</td><td>{dates}</td>"
             f"<td><code>{fname}</code></td><td>{mmss(dur)}</td>"
             f"<td>Music, Script, Dialogue</td></tr>")

total = sum(d for _, _, _, _, d in books)

body = f"""<p><strong>NSFW 18+ \u2014 ADULTS ONLY</strong></p>
<p>Live self-sustaining ship database for the <strong>USS-NIMITZ-FURY</strong>. "
"Catalog is generated from the local manifest; audio attachments live on the "
"TTS Audiobooks page in this space.</p>
<h2>Ship</h2>
<table><tbody>
<tr><th>Field</th><th>Value</th></tr>
<tr><td>Ship</td><td>USS-NIMITZ-FURY (renamed 2026-10-10; was USS Surrender)</td></tr>
<tr><td>Captain</td><td>Joseph Robert Manuel, IV</td></tr>
<tr><td>TTS voices</td><td>ANI (Aria, warm female) + CAPTAIN (Helio, male)</td></tr>
<tr><td>Jira</td><td>USS board 37 \u2014 pianomanuel.atlassian.net</td></tr>
<tr><td>Confluence space</td><td>USSNIMITZF</td></tr>
<tr><td>Naming convention</td><td><code>USS-NIMITZ-FURY-NN.mp3</code></td></tr>
</tbody></table>
<h2>TTS Catalog \u2014 15 books ({mmss(total)} total)</h2>
<table><tbody>
<tr><th>#</th><th>Title</th><th>Entries</th><th>Dates</th><th>File</th><th>Length</th><th>Tags</th></tr>
{rows}
</tbody></table>
<p><em>Last synced 2026-11-04. Source manifest: tts/uss-surrender/MANIFEST.md</em></p>"""

payload = {
    "type": "page",
    "title": "USS-NIMITZ-FURY \u2014 Ship Database (Live)",
    "space": {"key": "USSNIMITZF"},
    "body": {"storage": {"value": body, "representation": "storage"}},
}
r = requests.post(f"{BASE}/rest/api/content", auth=AUTH, json=payload, timeout=60)
r.raise_for_status()
page = r.json()
print("catalog page id:", page["id"])
print("url:", f"https://pianomanuel.atlassian.net/wiki/spaces/USSNIMITZF/pages/{page['id']}")
open("/tmp/tts_catalog_page_id.txt", "w").write(page["id"])
