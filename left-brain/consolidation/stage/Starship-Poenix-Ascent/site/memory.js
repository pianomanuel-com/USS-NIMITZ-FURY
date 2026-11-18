/* Memory recall page. PRIVATE: data/memory.json is served only behind login. */
(function () {
  "use strict";
  var meta = document.querySelector('meta[name="nimitz-auth-enabled"]');
  var authOn = window.NIMITZ_AUTH_ENABLED !== undefined ? !!window.NIMITZ_AUTH_ENABLED : !(meta && meta.content === "false");
  var boarded = false;
  try { boarded = sessionStorage.getItem("nimitz.boarded") !== null; } catch (e) {}
  if (authOn && !boarded && location.protocol !== "file:") { location.replace("login.html"); return; }

  var $ = function (id) { return document.getElementById(id); };
  var data = null;
  function fill(sel, vals) { vals.forEach(function (v) { var o = document.createElement("option"); o.value = o.textContent = v; sel.appendChild(o); }); }
  function uniq(key) {
    var s = {}; data.entries.forEach(function (e) { (e[key] || []).forEach(function (v) { s[v] = 1; }); });
    return Object.keys(s).sort();
  }
  function card(e) {
    var d = document.createElement("div"); d.className = "e";
    if (e.year) { var t = document.createElement("time"); t.textContent = e.year; d.appendChild(t); }
    d.appendChild(document.createTextNode(e.text));
    if (e.uncertain) { var u = document.createElement("span"); u.className = "u"; u.textContent = " (unconfirmed)"; d.appendChild(u); }
    var tags = (e.people || []).concat(e.places || []);
    if (tags.length) { var s = document.createElement("small"); s.textContent = tags.join(" · "); d.appendChild(s); }
    return d;
  }
  function render() {
    var q = $("q").value.trim().toLowerCase(), era = $("era").value, p = $("person").value, pl = $("place").value;
    var hits = data.entries.filter(function (e) {
      if (era && e.era !== era) return false;
      if (p && (e.people || []).indexOf(p) < 0) return false;
      if (pl && (e.places || []).indexOf(pl) < 0) return false;
      if (q) { var hay = [e.text, e.era, e.year].concat(e.people || [], e.places || []).join(" ").toLowerCase(); if (hay.indexOf(q) < 0) return false; }
      return true;
    });
    var out = $("out"); out.textContent = "";
    ["music", "engineering"].forEach(function (c) { var h = document.createElement("h2"); h.textContent = data.columns[c]; out.appendChild(h); });
    data.eras.forEach(function (era) {
      var rows = hits.filter(function (e) { return e.era === era; });
      if (!rows.length) return;
      var h = document.createElement("h3"); h.className = "era"; h.textContent = era; out.appendChild(h);
      ["music", "engineering"].forEach(function (c) {
        var col = document.createElement("div");
        col.setAttribute("aria-label", era + " — " + data.columns[c]);
        rows.filter(function (e) { return e.column === c; }).forEach(function (e) { col.appendChild(card(e)); });
        out.appendChild(col);
      });
    });
    $("count").textContent = hits.length + " of " + data.entries.length + " memories";
  }
  fetch("data/memory.json", { credentials: "same-origin", cache: "no-store" })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(function (d) {
      data = d; fill($("era"), d.eras); fill($("person"), uniq("people")); fill($("place"), uniq("places"));
      ["q", "era", "person", "place"].forEach(function (id) { $(id).addEventListener("input", render); $(id).addEventListener("change", render); });
      render();
    })
    .catch(function () { $("count").textContent = "Memory unavailable (sign in through the hub)."; });
})();
