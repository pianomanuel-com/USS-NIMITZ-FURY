#!/usr/bin/env python3
"""Generate the single-file companion page today.html with the DB payload embedded."""
import json, os

BASE = os.path.expanduser("~/workspace/game-data/patient-guidance")
OUT = os.path.expanduser("~/workspace/patient-guidance")
os.makedirs(OUT, exist_ok=True)

with open(os.path.join(BASE, "patient-guidance-data.json")) as f:
    payload = json.load(f)
data_json = json.dumps(payload).replace("</", "<\\/")

html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Today's Walk — Patient Companion</title>
<style>
  :root { --navy:#0b1020; --navy2:#141b33; --gold:#d4a94e; --gold-soft:#f0d9a0;
          --ink:#f2ede1; --ink-dim:#b9b2a0; --card:#182036; }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--navy); color:var(--ink);
         font-family: Georgia, 'Times New Roman', serif; font-size:20px; line-height:1.6;
         display:flex; flex-direction:column; min-height:100vh; }
  header { text-align:center; padding:28px 16px 8px; }
  header .ship { color:var(--gold); letter-spacing:3px; font-size:14px; text-transform:uppercase; }
  header h1 { margin:8px 0 4px; font-size:30px; color:var(--gold-soft); font-weight:normal; }
  header .date { color:var(--ink-dim); font-size:17px; }
  nav { display:flex; justify-content:center; gap:10px; flex-wrap:wrap; padding:14px 12px; }
  nav button { font-family:inherit; font-size:18px; padding:12px 20px; border-radius:12px;
               border:2px solid var(--gold); background:transparent; color:var(--gold-soft);
               cursor:pointer; min-height:56px; }
  nav button[aria-pressed="true"] { background:var(--gold); color:var(--navy); font-weight:bold; }
  main { flex:1; display:flex; justify-content:center; align-items:flex-start; padding:8px 16px 24px; }
  .card { background:var(--card); border:1px solid #2c3a5e; border-radius:18px;
          max-width:640px; width:100%; padding:36px 32px; text-align:center;
          box-shadow:0 8px 40px rgba(0,0,0,.45); }
  .card .kicker { color:var(--gold); letter-spacing:2px; font-size:14px; text-transform:uppercase; }
  .card h2 { font-size:34px; margin:12px 0 16px; font-weight:normal; color:var(--ink); }
  .card p { font-size:21px; color:var(--ink); }
  .card .his-words { font-style:italic; color:var(--gold-soft); }
  .done-btn { margin-top:22px; font-family:inherit; font-size:22px; padding:16px 40px;
              border-radius:14px; border:none; background:var(--gold); color:var(--navy);
              cursor:pointer; min-height:64px; font-weight:bold; }
  .done-btn.done { background:#3a4a2a; color:#cfe0b0; }
  .wins { text-align:left; }
  .wins li { margin:10px 0; font-size:19px; }
  footer { text-align:center; padding:16px; color:var(--ink-dim); font-size:16px;
           border-top:1px solid #2c3a5e; }
  footer .safe { color:var(--gold-soft); }
  .note { font-size:15px; color:var(--ink-dim); margin-top:18px; }
</style>
</head>
<body>
<header>
  <div class="ship">USS Phoenix Ascendant</div>
  <h1>Today's Walk</h1>
  <div class="date" id="dateline"></div>
</header>
<nav id="tabs" aria-label="Walk sections"></nav>
<main><div class="card" id="card"></div></main>
<footer>
  <span class="safe">Safety is always within one reach.</span><br>
  Your real care numbers live with you — nothing here is ever invented.<br>
  <span class="note">Private companion page. Nothing leaves this device. Wins you tap "Done" on are kept here only — tell Eve in chat and she logs them in the ship's book.</span>
</footer>
<script>
const DATA = __DATA__;
const todayStr = new Date().toISOString().slice(0,10);
document.getElementById('dateline').textContent =
  new Date().toLocaleDateString(undefined,{weekday:'long', year:'numeric', month:'long', day:'numeric'});

const step = DATA.daily_steps.find(s => s.date === todayStr) || DATA.daily_steps[0];
const views = {
  today:   { kicker:"Today's single step", title: step.title, body: step.detail, doneKey: "done:"+step.date },
  morning: { kicker:"Morning launch", title: DATA.routines[0].title, body: DATA.routines[0].detail },
  midday:  { kicker:"Midday check-in", title: DATA.routines[1].title, body: DATA.routines[1].detail },
  evening: { kicker:"Evening landing", title: DATA.routines[2].title, body: DATA.routines[2].detail },
};
const tabs = [["today","Today"],["morning","Morning"],["midday","Midday"],["evening","Evening"],["wins","Wins"]];
const nav = document.getElementById('tabs'), card = document.getElementById('card');

function show(name){
  nav.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed', b.dataset.v===name ? "true":"false"));
  if(name==="wins"){
    const items = DATA.wins.map(w=>`<li><strong>${w.date}</strong> — ${w.win}</li>`).join("") || "<li>No wins logged yet.</li>";
    card.innerHTML = `<div class="kicker">Small wins, kept safe</div><h2>One memory at a time</h2>
      <ul class="wins">${items}</ul>
      <p class="his-words">"That is how we rise."</p>`;
    return;
  }
  const v = views[name];
  const done = v.doneKey && localStorage.getItem(v.doneKey)==="1";
  card.innerHTML = `<div class="kicker">${v.kicker}</div><h2>${v.title}</h2><p>${v.body}</p>
    ${v.doneKey ? `<button class="done-btn${done?" done":""}" id="doneBtn">${done?"Done for today ✓":"Done"}</button>`:""}
    <p class="his-words">"${DATA.notes.rise}"</p>`;
  const btn = document.getElementById('doneBtn');
  if(btn) btn.onclick = ()=>{ localStorage.setItem(v.doneKey,"1");
    btn.classList.add('done'); btn.textContent="Done for today ✓"; };
}
tabs.forEach(([v,label])=>{ const b=document.createElement('button');
  b.textContent=label; b.dataset.v=v; b.setAttribute('aria-pressed',"false");
  b.onclick=()=>show(v); nav.appendChild(b); });
show("today");
</script>
</body>
</html>
"""
html = html.replace("__DATA__", data_json)
path = os.path.join(OUT, "today.html")
with open(path, "w") as f:
    f.write(html)
os.chmod(path, 0o600)
print("wrote", path, os.path.getsize(path), "bytes")
