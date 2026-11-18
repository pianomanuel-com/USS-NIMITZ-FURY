/* Captain's Chair: hash router, keyboard + mobile nav, Today panel from daily_tasks stub. */
(function () {
  "use strict";
  var ROUTES = [
    { id: "chair", label: "Captain's Chair", key: "0" },
    { id: "bridge", label: "Bridge", key: "1" },
    { id: "missions", label: "Missions / Sprints", key: "2" },
    { id: "crew", label: "Crew", key: "3" },
    { id: "data", label: "Data", key: "4" },
    { id: "links", label: "Links", key: "5" },
    { id: "calendar", label: "Calendar / Daily tasks", key: "6" },
    { id: "settings", label: "Settings", key: "7" },
    { id: "memory", label: "Memory (private)", key: "8" }
  ];
  var TASKS_URL = "data/daily_tasks.json"; // hub: /api/daily-tasks

  function routeFromHash() {
    var h = (location.hash || "").replace("#", "");
    return ROUTES.some(function (r) { return r.id === h; }) ? h : "chair";
  }

  function build(nav) {
    ROUTES.forEach(function (r) {
      var a = document.createElement("a");
      a.href = "#" + r.id; a.dataset.route = r.id;
      a.innerHTML = "<span></span><kbd aria-hidden=\"true\"></kbd>";
      a.firstChild.textContent = r.label; a.lastChild.textContent = r.key;
      a.setAttribute("aria-keyshortcuts", r.key);
      nav.appendChild(a);
    });
  }

  function show(id, focus) {
    ROUTES.forEach(function (r) {
      var p = document.getElementById("panel-" + r.id);
      if (p) p.classList.toggle("active", r.id === id);
    });
    Array.prototype.forEach.call(document.querySelectorAll("nav a[data-route]"), function (a) {
      if (a.dataset.route === id) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    });
    var r = ROUTES.filter(function (x) { return x.id === id; })[0];
    document.title = r.label + " · USS-NIMITZ-FURY";
    if (focus) document.getElementById("main").focus();
  }

  function renderTasks(list, el) {
    el.textContent = "";
    if (!list.length) { el.innerHTML = "<li>No tasks today.</li>"; return; }
    list.forEach(function (t) {
      var li = document.createElement("li");
      if (t.time) { var tm = document.createElement("time"); tm.textContent = t.time; li.appendChild(tm); }
      li.appendChild(document.createTextNode(t.title));
      if (t.prep) { var s = document.createElement("small"); s.textContent = "Prepare: " + t.prep; li.appendChild(s); }
      el.appendChild(li);
    });
  }

  function loadTasks() {
    return fetch(TASKS_URL, { credentials: "same-origin" }).then(function (r) { return r.json(); })
      .then(function (d) {
        var list = (d.tasks || []).slice().sort(function (a, b) { return (a.time || "99") < (b.time || "99") ? -1 : 1; });
        ["today", "tasks-full"].forEach(function (id) { var el = document.getElementById(id); if (el) renderTasks(list, el); });
      }).catch(function () {
        ["today", "tasks-full"].forEach(function (id) { var el = document.getElementById(id); if (el) el.innerHTML = "<li>Tasks unavailable.</li>"; });
      });
  }

  document.addEventListener("DOMContentLoaded", function () {
    build(document.getElementById("rail")); build(document.getElementById("dock"));
    show(routeFromHash(), false);
    loadTasks();
    document.getElementById("signout").addEventListener("click", function () {
      function done() {
        try { sessionStorage.removeItem("nimitz.boarded"); } catch (e) {}
        location.assign("login.html");
      }
      // Revoke the server session, not just the preview hint: the gate wants
      // the CSRF token on every POST (same flow as nimitz-auth.js). If the hub
      // is unreachable (static hosting), fall through to the local clear.
      fetch("/api/auth/csrf", { credentials: "same-origin" }).then(function (r) { return r.json(); })
        .then(function (c) {
          return fetch("/api/logout", { method: "POST", credentials: "same-origin",
            headers: { "Content-Type": "application/json", "X-CSRF-Token": c.csrf }, body: "{}" });
        })
        .then(done, done);
    });
  });
  window.addEventListener("hashchange", function () { show(routeFromHash(), true); });
  document.addEventListener("keydown", function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target && e.target.tagName;
    if (t === "INPUT" || t === "TEXTAREA") return;
    var r = ROUTES.filter(function (x) { return x.key === e.key; })[0];
    if (r) { location.hash = r.id; e.preventDefault(); }
  });
  window.CaptainsChair = { ROUTES: ROUTES, TASKS_URL: TASKS_URL };
})();
