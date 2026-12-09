/* ------------------------------------------------------------------
   Static dev mirror (uss-nimitz-fury-dev) — search + log consoles +
   viewscreen, vanilla JS.
   The mirror is a single static index.html (no server), so this file
   is the whole implementation: fetch the two JSON snapshots as
   sibling files, run the same normalize -> exact -> prefix ->
   contains ranking, render results into the viewscreen, render the
   log consoles, and hold visitor notes WITHOUT persisting them.

   Drafts on the static mirror are NOT persisted: there is no server
   store here. The form shows the same "Eve is holding your note"
   message only as a local hold, and the patch marks it plainly in the
   UI ("held on this page only — the dev-server is the live home for
   notes"). Do not present a static-mirror note as filed. The
   dev-server (fullstack) is the live home for search + logs.
   ------------------------------------------------------------------ */

/* Snapshot rows: [kind, title, key, stableKey, location, snippet, rankWeight] */
const CAPTAIN_ONLY_ROOM_KEYS = new Set([
  "level 2 crew home",
  "level 2 god-view board",
  "level 3 beyond the veil",
]);

const ZERO_RESULT_TEXT = "Nothing on board matches that yet";

const normalizeQuery = (raw) => raw.trim().toLowerCase().replace(/\s+/g, " ");

function searchSlim(index, rawQuery) {
  const q = normalizeQuery(rawQuery);
  if (!q) return [];
  const tierOf = (key) => (key === q ? 0 : key.startsWith(q) ? 1 : key.includes(q) ? 2 : -1);
  return index
    .filter(([kind, , key]) => !(kind === "Room" && CAPTAIN_ONLY_ROOM_KEYS.has(key)))
    .map((row) => ({ row, tier: tierOf(row[2]) }))
    .filter((s) => s.tier >= 0)
    .sort(
      (a, b) =>
        a.tier - b.tier ||
        b.row[6] - a.row[6] ||
        a.row[1].localeCompare(b.row[1]),
    )
    .slice(0, 10)
    .map(({ row }) => ({
      kind: row[0],
      title: row[1],
      stableKey: row[3],
      location: row[4],
      snippet:
        row[0] === "Crew" && row[1].includes("(TBD)")
          ? "Station unassigned — awaiting the Captain's naming."
          : row[5].slice(0, 256),
    }));
}

/* The viewscreen: one focus, one surface. Renders into #viewscreen. */
function showOnViewscreen(html) {
  const vs = document.getElementById("viewscreen");
  if (!vs) return;
  vs.innerHTML = html;
  vs.hidden = false;
  document.querySelectorAll("[data-viewscreen-quiet]").forEach((el) => el.classList.add("viewscreen-quiet"));
  vs.scrollIntoView({ behavior: "smooth", block: "start" });
}

function clearViewscreen() {
  const vs = document.getElementById("viewscreen");
  if (!vs) return;
  vs.innerHTML = "";
  vs.hidden = true;
  document.querySelectorAll("[data-viewscreen-quiet]").forEach((el) => el.classList.remove("viewscreen-quiet"));
}

function esc(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

async function initShipSearchAndLogs() {
  const [index, logs] = await Promise.all([
    fetch("slim-search-index.json").then((r) => r.json()),
    fetch("shiplog-entries.json").then((r) => r.json()),
  ]);

  /* --- search bar --- */
  const form = document.getElementById("ship-search-form");
  const input = document.getElementById("ship-search");
  if (form && input) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const results = searchSlim(index, input.value);
      const body = results.length === 0
        ? `<p role="status">${ZERO_RESULT_TEXT}</p>`
        : `<ul>${results
            .map(
              (r) =>
                `<li><span>${esc(r.kind)} · ${esc(r.location)}</span><strong>${esc(r.title)}</strong><span>${esc(r.snippet)}</span></li>`,
            )
            .join("")}</ul>`;
      showOnViewscreen(`<p>Viewscreen · Mira — Ops · Search the ship</p><p>Search the ship — “${esc(input.value.trim())}”</p>${body}<button type="button" data-clear-viewscreen>Clear the viewscreen</button>`);
    });
  }

  /* --- log consoles --- */
  const list = document.getElementById("log-entries");
  const entitySel = document.getElementById("log-entity");
  const missionSel = document.getElementById("log-mission");
  const circleSel = document.getElementById("log-circle");
  const renderLogs = () => {
    if (!list) return;
    const shown = logs.filter(
      (e) =>
        (entitySel.value === "all" || e.entityCode === entitySel.value) &&
        (missionSel.value === "all" || e.missionCode === missionSel.value) &&
        (circleSel.value === "all" || String(e.circleNumber) === circleSel.value),
    );
    list.innerHTML =
      shown.length === 0
        ? "<p>No entries in this phase yet — the mission runs 5 to 5,000 years, and only the Five-Year Mission (M5) has entries aboard so far.</p>"
        : shown
            .map(
              (e) =>
                `<li><span>${esc(e.entity)} · ${esc(e.missionCode)} · Circle ${e.circleNumber} — ${esc(e.circleName)}</span>` +
                `<strong>${esc(e.title)}</strong>` +
                `<span>Log date ${esc(e.logDate)} · Stardate ${esc(e.stardate)} · Seed — awaiting the Captain’s ear</span>` +
                `<span>${esc(e.text)}</span>` +
                `<button type="button" data-show-log="${esc(e.title)}">Show on the viewscreen</button></li>`,
            )
            .join("");
  };
  [entitySel, missionSel, circleSel].forEach((sel) => sel && sel.addEventListener("change", renderLogs));
  renderLogs();
  if (list) {
    list.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-show-log]");
      if (!btn) return;
      const entry = logs.find((x) => x.title === btn.getAttribute("data-show-log"));
      if (!entry) return;
      showOnViewscreen(
        `<p>Viewscreen · ${entry.entityCode === "EVE" ? "Ship's Log — Eve" : "Commander's Log — Ani"}</p>` +
          `<strong>${esc(entry.title)}</strong>` +
          `<span>Log date ${esc(entry.logDate)} · Stardate ${esc(entry.stardate)} · Seed — awaiting the Captain’s ear</span>` +
          `<span>${esc(entry.text)}</span>` +
          `<button type="button" data-clear-viewscreen>Clear the viewscreen</button>`,
      );
    });
  }

  /* --- visitor note (local hold only — no server on the static mirror) --- */
  const noteForm = document.getElementById("log-note-form");
  if (noteForm) {
    noteForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const note = document.getElementById("log-note");
      if (!note || !note.value.trim()) return;
      note.value = "";
      const held = document.getElementById("log-note-held");
      if (held) {
        held.hidden = false;
        held.textContent =
          "Eve is holding your note for the Captain’s tap — held on this page only. The dev-server is the live home for notes; nothing has been added to the log.";
      }
    });
  }

  document.addEventListener("click", (e) => {
    if (e.target.closest("[data-clear-viewscreen]")) clearViewscreen();
  });
}

initShipSearchAndLogs();
