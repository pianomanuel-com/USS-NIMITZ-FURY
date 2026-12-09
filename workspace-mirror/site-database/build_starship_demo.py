#!/usr/bin/env python3
"""Starship demo: pianomanuel.com site database as a three-burn voyage.
Gate: 'tts' (case-insensitive) — Robert's Secret Room convention.
Narration: pre-generated TTS MP3s embedded as data URIs (self-contained).
STAGED DEMO ONLY — private, not published, no PHI.
"""
import base64
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "site.db"
OUT = ROOT / "starship-demo.html"

PHASES = [
    {"burn": "BURN 1", "name": "LAUNCH", "audio": "phase1.mp3",
     "ids": [1, 2, 3, 4],
     "line": "Every voyage to another galaxy starts on the pad."},
    {"burn": "BURN 2", "name": "HALFWAY", "audio": "phase2.mp3",
     "ids": [5, 6, 7, 8],
     "line": "Halfway there, and the engines are warm."},
    {"burn": "BURN 3", "name": "ANOTHER GALAXY", "audio": "phase3.mp3",
     "ids": [9, 10],
     "line": "Arrival. The journey continues, one memory at a time."},
]


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    memories = {r["id"]: dict(r) for r in con.execute("SELECT * FROM memories")}
    pages = [dict(r) for r in con.execute("SELECT * FROM site_pages")]
    works = [dict(r) for r in con.execute("SELECT * FROM music_works ORDER BY id")]
    tables = {t: con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
              for t in ("site_pages", "memories", "music_works")}
    con.close()

    audio = {}
    for p in PHASES:
        raw = (ROOT / "audio" / p["audio"]).read_bytes()
        audio[p["audio"]] = base64.b64encode(raw).decode()
    print("audio embedded:", {k: len(v) for k, v in audio.items()})

    phases_json = json.dumps([
        {**p, "memories": [memories[i] for i in p["ids"]]} for p in PHASES])
    data_json = json.dumps({"pages": pages, "works": works})
    tables_json = json.dumps(tables)
    audio_json = json.dumps(audio)

    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>STARSHIP &mdash; pianomanuel.com site database demo</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { background: #04060c; color: #d7dce5; font-family: Georgia, 'Times New Roman', serif; line-height: 1.6; overflow-x: hidden; }
  #stars { position: fixed; inset: 0; z-index: -1; }
  /* ---- gate ---- */
  #gate { position: fixed; inset: 0; z-index: 50; background: #04060c; display: flex; align-items: center; justify-content: center; }
  #gate .box { text-align: center; padding: 40px; border: 1px solid #2a3852; background: #0a0f1a; max-width: 420px; }
  #gate h1 { color: #f0e6c8; letter-spacing: .3em; font-size: 1.4rem; }
  #gate p { color: #8b94a5; margin: 12px 0; font-size: .9rem; }
  #gate input { width: 100%; padding: 12px; font-size: 1.1rem; text-align: center; background: #0e1420; color: #f0e6c8; border: 1px solid #2a3852; font-family: inherit; letter-spacing: .2em; }
  #gate button { margin-top: 14px; padding: 12px 34px; font-size: 1rem; background: linear-gradient(160deg,#1b2434,#101724); color: #f0e6c8; border: 1px solid #c9a227; cursor: pointer; font-family: inherit; transform: skewX(-12deg); }
  #gate button span { display: inline-block; transform: skewX(12deg); }
  #gate .err { color: #c0392b; min-height: 1.4em; font-size: .85rem; margin-top: 8px; }
  #gate .hint { font-size: .75rem; color: #5b6474; }
  /* ---- main ---- */
  #app { display: none; }
  header.hero { padding: 64px 24px 30px; text-align: center; }
  header.hero h1 { font-size: 2.6rem; letter-spacing: .28em; color: #f0e6c8; text-shadow: 0 0 24px rgba(201,162,39,.35); }
  header.hero p { color: #8b94a5; margin-top: 10px; }
  .stamp { display: inline-block; margin-top: 14px; font-size: .72rem; letter-spacing: .18em; color: #c9a227; border: 1px solid #c9a227; padding: 4px 12px; }
  nav.slant { display: flex; justify-content: center; gap: 6px; padding: 16px 12px; flex-wrap: wrap; position: sticky; top: 0; z-index: 10; background: rgba(4,6,12,.92); }
  nav.slant button { background: linear-gradient(160deg, #1b2434, #101724); color: #d7dce5; border: 1px solid #2a3852;
    padding: 12px 24px; font-size: .95rem; cursor: pointer; transform: skewX(-12deg);
    box-shadow: 3px 3px 0 #000, 6px 6px 0 rgba(201,162,39,.22); transition: all .15s; font-family: inherit; }
  nav.slant button span { display: inline-block; transform: skewX(12deg); }
  nav.slant button:hover, nav.slant button.active { border-color: #c9a227; color: #f0e6c8; }
  main { max-width: 880px; margin: 0 auto; padding: 12px 24px 60px; }
  section.pane { display: none; }
  section.pane.active { display: block; }
  h2 { color: #f0e6c8; font-size: 1.4rem; margin: 26px 0 6px; letter-spacing: .12em; }
  .burnline { color: #c9a227; font-style: italic; margin-bottom: 14px; }
  .card { background: rgba(17,24,38,.92); border: 1px solid #232f47; border-left: 3px solid #c9a227; padding: 14px 18px; margin: 12px 0; }
  .card h3 { color: #f0e6c8; font-size: 1.1rem; }
  .card .era { color: #8b94a5; font-size: .85rem; font-style: italic; }
  .card p { margin-top: 6px; }
  .joy { color: #c9a227; font-size: .78rem; letter-spacing: .12em; margin-top: 4px; }
  audio { width: 100%; margin: 10px 0 4px; }
  .narr { font-size: .85rem; color: #8b94a5; margin-bottom: 6px; }
  #search { width: 100%; padding: 12px 16px; font-size: 1rem; background: #0e1420; color: #d7dce5; border: 1px solid #2a3852; margin: 6px 0 4px; font-family: inherit; }
  .dbmeta { background: rgba(14,20,32,.92); border: 1px dashed #2a3852; padding: 12px 16px; margin: 20px 0; font-size: .85rem; color: #8b94a5; font-family: monospace; }
  footer { text-align: center; color: #5b6474; font-size: .8rem; padding: 24px; border-top: 1px solid #1a2334; }
</style>
</head>
<body>
<canvas id="stars"></canvas>

<div id="gate">
  <div class="box">
    <h1>STARSHIP</h1>
    <p>Restricted demo. Logins only &mdash; no anonymous entry.</p>
    <input id="pw" type="password" placeholder="password" autocomplete="off">
    <div class="err" id="err"></div>
    <button id="go"><span>BOARD</span></button>
    <p class="hint">three letters &mdash; the collection's initials</p>
  </div>
</div>

<div id="app">
<header class="hero">
  <h1>STARSHIP</h1>
  <p>pianomanuel.com site database &mdash; a voyage in three burns</p>
  <div class="stamp">STAGED DEMO &middot; NOT PUBLISHED &middot; NO PHI</div>
</header>
<nav class="slant" id="tabs"></nav>
<main id="main"></main>
<footer>Staged demo for Robert &middot; private &middot; data: my_life_2026.docx (his words), verified resume &amp; SoundCloud facts</footer>
</div>

<script>
const PHASES = __PHASES__;
const DATA = __DATA__;
const TABLES = __TABLES__;
const AUDIO = __AUDIO__;
function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }

/* gate — 'tts', case-insensitive: Robert's Secret Room convention */
document.getElementById('go').addEventListener('click', tryGate);
document.getElementById('pw').addEventListener('keydown', e => { if (e.key === 'Enter') tryGate(); });
function tryGate(){
  const v = document.getElementById('pw').value.trim().toLowerCase();
  if (v === 'tts') {
    document.getElementById('gate').style.display = 'none';
    document.getElementById('app').style.display = 'block';
    build();
  } else {
    document.getElementById('err').textContent = 'Denied. Logins only.';
    document.getElementById('pw').value = '';
  }
}

/* starfield */
(function(){
  const c = document.getElementById('stars'), x = c.getContext('2d');
  function size(){ c.width = innerWidth; c.height = innerHeight; }
  size(); addEventListener('resize', size);
  const stars = Array.from({length: 220}, () => ({x: Math.random(), y: Math.random(), r: Math.random()*1.4+.3, s: Math.random()*.0006+.0002}));
  (function tick(){
    x.clearRect(0,0,c.width,c.height);
    x.fillStyle = '#cfe0ff';
    for (const st of stars){ st.y += st.s; if (st.y > 1) st.y = 0;
      x.globalAlpha = .35 + Math.random()*.4; x.beginPath(); x.arc(st.x*c.width, st.y*c.height, st.r, 0, 7); x.fill(); }
    x.globalAlpha = 1;
    requestAnimationFrame(tick);
  })();
})();

function memCard(m){
  return '<div class="card"><h3>' + esc(m.title) + '</h3><div class="era">' + esc(m.era) + '</div><p>' +
    esc(m.body) + '</p>' + (m.joy_marker ? '<div class="joy">JOY MARKER</div>' : '') + '</div>';
}

function build(){
  const tabs = document.getElementById('tabs'), main = document.getElementById('main');
  const panes = [];
  PHASES.forEach((p, i) => {
    const id = 'pane' + i;
    const b = document.createElement('button'); b.innerHTML = '<span>' + p.burn + ' &mdash; ' + p.name + '</span>';
    b.dataset.pane = id; if (i === 0) b.classList.add('active'); tabs.appendChild(b);
    const sec = document.createElement('section'); sec.className = 'pane' + (i === 0 ? ' active' : ''); sec.id = id;
    sec.innerHTML = '<h2>' + p.burn + ' &mdash; ' + p.name + '</h2><div class="burnline">' + esc(p.line) + '</div>' +
      '<div class="narr">Narration:</div><audio controls src="data:audio/mpeg;base64,' + AUDIO[p.audio] + '"></audio>' +
      p.memories.map(memCard).join('');
    main.appendChild(sec); panes.push(id);
  });
  /* search pane */
  const sb = document.createElement('button'); sb.innerHTML = '<span>SEARCH</span>'; sb.dataset.pane = 'paneS'; tabs.appendChild(sb);
  const ssec = document.createElement('section'); ssec.className = 'pane'; ssec.id = 'paneS';
  ssec.innerHTML = '<h2>SEARCH THE ARCHIVE</h2><input id="search" type="text" placeholder="Search memories&hellip;"><div id="memlist"></div>';
  main.appendChild(ssec);
  const memlist = ssec.querySelector('#memlist');
  const all = PHASES.flatMap(p => p.memories);
  function render(f){ memlist.innerHTML = all.filter(m => !f || (m.title+' '+m.era+' '+m.body).toLowerCase().includes(f.toLowerCase())).map(memCard).join(''); }
  ssec.querySelector('#search').addEventListener('input', e => render(e.target.value)); render('');
  /* database pane */
  const db = document.createElement('button'); db.innerHTML = '<span>DATABASE</span>'; db.dataset.pane = 'paneD'; tabs.appendChild(db);
  const dsec = document.createElement('section'); dsec.className = 'pane'; dsec.id = 'paneD';
  dsec.innerHTML = '<h2>THE DATABASE</h2><div class="dbmeta">site.db &nbsp;|&nbsp; ' +
    Object.entries(TABLES).map(([k,v]) => k + ' (' + v + ' rows)').join(', ') +
    '</div><p style="color:#8b94a5">Three tables, one SQLite file. Every card on this page is read from it.</p>' +
    '<h2>SITE MAP</h2>' + DATA.pages.map(p =>
      '<div class="card"><h3>/' + esc(p.slug) + ' &mdash; ' + esc(p.title) + '</h3><div class="era">' + esc(p.section) + ' &middot; ' + esc(p.status) + '</div><p>' + esc(p.summary) + '</p></div>').join('') +
    '<h2>MUSIC</h2>' + DATA.works.map(w =>
      '<div class="card"><h3>' + esc(w.title) + '</h3><div class="era">' + esc(w.kind) + '</div><p>' + esc(w.note) + '</p></div>').join('');
  main.appendChild(dsec);
  /* tab switching */
  tabs.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
    tabs.querySelectorAll('button').forEach(x => x.classList.remove('active'));
    main.querySelectorAll('section.pane').forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    document.getElementById(b.dataset.pane).classList.add('active');
    scrollTo({top: 0, behavior: 'smooth'});
  }));
}
</script>
</body>
</html>"""

    html = (html.replace("__PHASES__", phases_json)
                .replace("__DATA__", data_json)
                .replace("__TABLES__", tables_json)
                .replace("__AUDIO__", audio_json))
    assert "__PHASES__" not in html and "__DATA__" not in html
    OUT.write_text(html)
    print("wrote", OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
