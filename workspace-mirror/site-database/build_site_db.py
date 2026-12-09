#!/usr/bin/env python3
"""Build the pianomanuel.com site database demo.
Database: site.db (SQLite). Viewer: demo.html (self-contained, dark theme).
All content is Robert's own words (my_life_2026.docx) or verified facts.
STAGED DEMO ONLY - not published.
"""
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "site.db"
HTML = ROOT / "demo.html"

MEMORIES = [
    ("First music home", "Baltimore, MD",
     "St. Paul's Episcopal Church \u2014 Thomas Crawford, Choirmaster. First formal piano and theory and eventually pipe organ. First sang Britten's Rejoice in the Lamb with him.", 1),
    ("Fairfield and the sea", "Fairfield, CT",
     "Oyster Road. Lifeguard 4+ years at Jennings Beach and Penfield Beach \u2014 learned to sail. Sea Scout Ship 84, Southport, CT \u2014 Ben Hawks, skipper extraordinaire.", 0),
    ("Northwestern", "Evanston, IL",
     "B.M. Music Performance, Pipe Organ and Piano, 1988. Dr. Enright \u2014 primary organ teacher. Walking in snow as a freshman thanking God.", 1),
    ("The crossroads", "Evanston, IL",
     "Recruited by Steve Zegree at Western Michigan University \u2014 jazz vocal, Gold Company, free ride. Chose the Northwestern organ and choral path.", 0),
    ("Miami and the Australia tour", "Miami, FL",
     "Resident Choir Director. University Singers with Lee Kjelson \u2014 stood up for you like you were his son. Inside the Sydney Opera House; scuba dive the Great Barrier Reef off Cairns.", 1),
    ("Diane Bish noon series", "North Miami, FL",
     "Tuesday afternoon televised organ series. Diane showed you her new pedalboard tailored to her feet and the angle of her hips \u2014 ruby-red slippers.", 1),
    ("King's College, 1990", "Cambridge, England",
     "Stephen Cleobury photographed you on the organ after the tourists left \u2014 right after an hour of Evensong with the men and boys choir.", 1),
    ("Chicago studio era", "Chicago, IL",
     "Korg M1 sequencing, Quincy Jones / Michael Jackson era. Half choral and half show choir, five days a week.", 0),
    ("St. Stephen's", "Sewickley, PA",
     "Eighteen years full-time music director \u2014 a great career.", 1),
    ("Now", "Sewickley, PA",
     "Next: a letter for a modern-day Diane Bish superstar \u2014 Anna Lapwood, Cameron Carpenter, Chelsea Chen.", 0),
]

PAGES = [
    ("home", "Home", "Landing", "Piano Manuel \u2014 single point of entry.", "staged"),
    ("memories", "Memories", "Archive", "Concentric Circles \u2014 Timeline of Joy.", "staged"),
    ("music", "Music", "Works", "Works and recordings.", "staged"),
    ("about", "About", "Bio", "Organist, pianist, choir director, composer, teacher.", "draft"),
]

WORKS = [
    ("Gloria 2201", "score", "Score in Dorico / Newzik."),
    ("SoundCloud catalog", "recordings", "24 tracks at soundcloud.com/pianomanuel."),
]


def build_db():
    if DB.exists():
        DB.unlink()
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("""CREATE TABLE site_pages(
        slug TEXT PRIMARY KEY, title TEXT, section TEXT,
        summary TEXT, status TEXT)""")
    cur.execute("""CREATE TABLE memories(
        id INTEGER PRIMARY KEY, title TEXT, era TEXT,
        body TEXT, joy_marker INTEGER, source TEXT)""")
    cur.execute("""CREATE TABLE music_works(
        id INTEGER PRIMARY KEY, title TEXT, kind TEXT, note TEXT)""")
    cur.executemany("INSERT INTO site_pages VALUES (?,?,?,?,?)", PAGES)
    cur.executemany(
        "INSERT INTO memories (title, era, body, joy_marker, source) VALUES (?,?,?,?,?)",
        [(t, e, b, j, "my_life_2026.docx (Robert's words)") for (t, e, b, j) in MEMORIES])
    cur.executemany(
        "INSERT INTO music_works (title, kind, note) VALUES (?,?,?)", WORKS)
    con.commit()
    tables = {}
    for t in ("site_pages", "memories", "music_works"):
        tables[t] = cur.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
    con.close()
    return tables


def build_html(tables):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    pages = [dict(r) for r in con.execute("SELECT * FROM site_pages")]
    memories = [dict(r) for r in con.execute("SELECT * FROM memories ORDER BY id")]
    works = [dict(r) for r in con.execute("SELECT * FROM music_works ORDER BY id")]
    con.close()
    data = json.dumps({"pages": pages, "memories": memories, "works": works})

    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>pianomanuel.com &mdash; Site Database Demo</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { background: #0b0e14; color: #d7dce5; font-family: Georgia, 'Times New Roman', serif; line-height: 1.6; }
  header.hero { padding: 56px 24px 40px; text-align: center; background: radial-gradient(ellipse at 50% 0%, #16202f 0%, #0b0e14 70%); }
  header.hero h1 { font-size: 2.2rem; letter-spacing: .04em; color: #f0e6c8; }
  header.hero p { color: #8b94a5; margin-top: 8px; }
  .stamp { display: inline-block; margin-top: 14px; font-size: .75rem; letter-spacing: .18em; color: #c9a227; border: 1px solid #c9a227; padding: 4px 12px; }
  nav.slant { display: flex; justify-content: center; gap: 6px; padding: 18px 12px; flex-wrap: wrap; }
  nav.slant button { background: linear-gradient(160deg, #1b2434, #101724); color: #d7dce5; border: 1px solid #2a3852;
    padding: 12px 26px; font-size: 1rem; cursor: pointer; transform: skewX(-12deg);
    box-shadow: 3px 3px 0 #05070b, 6px 6px 0 rgba(201,162,39,.25); transition: all .15s; font-family: inherit; }
  nav.slant button span { display: inline-block; transform: skewX(12deg); }
  nav.slant button:hover, nav.slant button.active { background: linear-gradient(160deg, #2a3a58, #16202f); color: #f0e6c8; border-color: #c9a227; }
  main { max-width: 860px; margin: 0 auto; padding: 12px 24px 60px; }
  section.pane { display: none; }
  section.pane.active { display: block; }
  h2 { color: #f0e6c8; font-size: 1.5rem; margin: 18px 0 12px; border-bottom: 1px solid #2a3852; padding-bottom: 8px; }
  .card { background: #111826; border: 1px solid #232f47; border-left: 3px solid #c9a227; padding: 14px 18px; margin: 12px 0; }
  .card h3 { color: #f0e6c8; font-size: 1.1rem; }
  .card .era { color: #8b94a5; font-size: .85rem; font-style: italic; }
  .card p { margin-top: 6px; }
  .joy { color: #c9a227; font-size: .8rem; letter-spacing: .12em; }
  #search { width: 100%; padding: 12px 16px; font-size: 1rem; background: #0e1420; color: #d7dce5; border: 1px solid #2a3852; margin: 6px 0 4px; font-family: inherit; }
  .dbmeta { background: #0e1420; border: 1px dashed #2a3852; padding: 12px 16px; margin: 20px 0; font-size: .85rem; color: #8b94a5; font-family: monospace; }
  footer { text-align: center; color: #5b6474; font-size: .8rem; padding: 24px; border-top: 1px solid #1a2334; }
</style>
</head>
<body>
<header class="hero">
  <h1>pianomanuel.com</h1>
  <p>Site database &mdash; working demo</p>
  <div class="stamp">STAGED DEMO &middot; NOT PUBLISHED</div>
</header>
<nav class="slant">
  <button data-pane="database" class="active"><span>Database</span></button>
  <button data-pane="memories"><span>Memories</span></button>
  <button data-pane="music"><span>Music</span></button>
  <button data-pane="sitemap"><span>Site Map</span></button>
</nav>
<main>
  <section class="pane active" id="pane-database">
    <h2>The database</h2>
    <div class="dbmeta" id="dbmeta"></div>
    <p style="color:#8b94a5">Three tables, one SQLite file (<code>site.db</code>). Everything below on this page is read from it. Content is Robert&rsquo;s own words and verified facts only.</p>
  </section>
  <section class="pane" id="pane-memories">
    <h2>Timeline of Joy</h2>
    <input id="search" type="text" placeholder="Search memories&hellip;">
    <div id="memlist"></div>
  </section>
  <section class="pane" id="pane-music">
    <h2>Music</h2>
    <div id="worklist"></div>
  </section>
  <section class="pane" id="pane-sitemap">
    <h2>Site map</h2>
    <div id="pagelist"></div>
  </section>
</main>
<footer>Staged demo for Robert &middot; private &middot; data: my_life_2026.docx (his words), resume &amp; SoundCloud (verified)</footer>
<script>
const DATA = __DATA__;
const TABLES = __TABLES__;
document.getElementById('dbmeta').textContent =
  'site.db  |  tables: ' + Object.entries(TABLES).map(([k,v]) => k + ' (' + v + ' rows)').join(', ');
const memlist = document.getElementById('memlist');
function renderMemories(filter) {
  memlist.innerHTML = '';
  DATA.memories.filter(m => !filter || (m.title + ' ' + m.era + ' ' + m.body).toLowerCase().includes(filter.toLowerCase()))
    .forEach(m => {
      const d = document.createElement('div'); d.className = 'card';
      d.innerHTML = '<h3>' + esc(m.title) + '</h3><div class="era">' + esc(m.era) + '</div><p>' + esc(m.body) + '</p>' +
        (m.joy_marker ? '<div class="joy">JOY MARKER</div>' : '');
      memlist.appendChild(d);
    });
}
function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
document.getElementById('search').addEventListener('input', e => renderMemories(e.target.value));
renderMemories('');
document.getElementById('worklist').innerHTML = DATA.works.map(w =>
  '<div class="card"><h3>' + esc(w.title) + '</h3><div class="era">' + esc(w.kind) + '</div><p>' + esc(w.note) + '</p></div>').join('');
document.getElementById('pagelist').innerHTML = DATA.pages.map(p =>
  '<div class="card"><h3>/' + esc(p.slug) + ' &mdash; ' + esc(p.title) + '</h3><div class="era">' + esc(p.section) + ' &middot; ' + esc(p.status) + '</div><p>' + esc(p.summary) + '</p></div>').join('');
document.querySelectorAll('nav.slant button').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('nav.slant button').forEach(x => x.classList.remove('active'));
  document.querySelectorAll('section.pane').forEach(x => x.classList.remove('active'));
  b.classList.add('active');
  document.getElementById('pane-' + b.dataset.pane).classList.add('active');
}));
</script>
</body>
</html>"""
    # fix a typo'd CSS line introduced above
    html = html.replace("border: 1px solid #2a3text; border: 1px solid #2a3852;",
                        "border: 1px solid #2a3852;")
    html = html.replace("__DATA__", data).replace("__TABLES__", json.dumps(tables))
    HTML.write_text(html)
    return HTML


if __name__ == "__main__":
    tables = build_db()
    print("site.db tables:", tables)
    out = build_html(tables)
    print("wrote", out, out.stat().st_size, "bytes")
