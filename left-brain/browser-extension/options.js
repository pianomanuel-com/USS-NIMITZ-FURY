/* Amble Trunk Companion — options page logic.
 *
 * Three sections:
 *   1. Trunk status: paste or upload a db-sync run log (plain text), OR fetch
 *      it live from the localhost trunk HTTP server
 *      (http://127.0.0.1:8463/status). Fetched JSON is stored under
 *      "amble.status" with source "trunk-http". Manual paste remains as a
 *      fallback for when the server is not running.
 *   2. Quick links: an editable name/URL list stored under "amble.links".
 *   3. Local data: export everything as JSON, or erase it.
 *
 * The extension never reads the filesystem. Its only network calls are the
 * explicit "Fetch status" click on this page, which goes to 127.0.0.1 only;
 * Robert is otherwise the courier between the trunk folder and this page.
 */

document.addEventListener("DOMContentLoaded", init);

async function init() {
  document.getElementById("status-file").addEventListener("change", onStatusFile);
  document.getElementById("status-save").addEventListener("click", onStatusSave);
  document.getElementById("status-fetch").addEventListener("click", onStatusFetch);
  document.getElementById("status-clear").addEventListener("click", onStatusClear);
  document.getElementById("link-add").addEventListener("click", () => addLinkRow("", ""));
  document.getElementById("link-save").addEventListener("click", onLinkSave);
  document.getElementById("data-export").addEventListener("click", onDataExport);
  document.getElementById("data-erase").addEventListener("click", onDataErase);

  await renderStatusPreview();
  await renderLinkRows();
}

/* ---------- 1. Trunk status ---------- */

// Parse the db-sync run log format, e.g.:
//   # microsoft-db-sync run 20260919-000753
//   2026-09-19T00:07:53 DBS_FOUND 9 sqlite files
//   2026-09-19T00:07:53 DB /path/to/db.sqlite3
//   2026-09-19T00:07:53 INTEGRITY /path/to/db.sqlite3 -> ok
//   2026-09-19T00:07:53 MODE dry-run: integrity checks only
//   2026-09-19T00:07:53 SUMMARY {"dbs": 9, "integrity_ok": 9, ...}
function parseRunLog(text) {
  const status = {
    runId: null,
    runAt: null,
    mode: null,
    enabled: null,
    dbs: [],
    integrity: [],
    summary: null,
    errors: []
  };

  for (const rawLine of text.split(/\r?\n/)) {
    const line = rawLine.trim();
    if (!line) continue;
    let m;

    if ((m = line.match(/^#\s*microsoft-db-sync run (\S+)/))) {
      status.runId = m[1];
    } else if ((m = line.match(/^(\S+)\s+DB\s+(.+)$/))) {
      if (!status.runAt) status.runAt = m[1];
      status.dbs.push(m[2].trim());
    } else if ((m = line.match(/^(\S+)\s+INTEGRITY\s+(.+?)\s*->\s*(\S+)\s*$/))) {
      status.integrity.push({ db: m[2].trim(), result: m[3].toLowerCase() });
    } else if ((m = line.match(/^(\S+)\s+MODE\s+(.+)$/))) {
      status.mode = m[2].trim();
    } else if ((m = line.match(/^(\S+)\s+ENABLED_FLAG\s+(\S+)/))) {
      status.enabled = m[2].trim();
    } else if ((m = line.match(/^(\S+)\s+SUMMARY\s+(\{.*\})\s*$/))) {
      try {
        status.summary = JSON.parse(m[2]);
      } catch (e) {
        status.errors.push("SUMMARY line was not valid JSON: " + m[2]);
      }
    } else if (/error|traceback|exception/i.test(line)) {
      status.errors.push(line);
    }
  }
  return status;
}

function onStatusFile(event) {
  const file = event.target.files && event.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    document.getElementById("status-text").value = String(reader.result || "");
    document.getElementById("status-hint").textContent =
      "Loaded \"" + file.name + "\" into the text box. Review it, then choose Parse and save status.";
  };
  reader.onerror = () => {
    document.getElementById("status-hint").textContent = "Could not read that file.";
  };
  reader.readAsText(file);
}

async function onStatusSave() {
  const hint = document.getElementById("status-hint");
  const text = document.getElementById("status-text").value.trim();
  if (!text) {
    hint.textContent = "Paste a run log or choose a file first.";
    return;
  }

  let record;
  const trimmed = text.trim();
  if (trimmed.startsWith("{")) {
    // A raw JSON status object was pasted; store it as-is.
    try {
      record = { source: "json", data: JSON.parse(trimmed), savedAt: new Date().toISOString() };
    } catch (e) {
      hint.textContent = "That is not valid JSON and did not parse as a run log either.";
      return;
    }
  } else {
    const parsed = parseRunLog(text);
    if (!parsed.runId && !parsed.dbs.length && !parsed.integrity.length && !parsed.summary) {
      hint.textContent = "Nothing recognizable in that text. Paste a full db-sync run log.";
      return;
    }
    record = {
      source: "run-log",
      parsed,
      savedAt: new Date().toISOString()
    };
  }

  await storageSet({ "amble.status": record });
  document.getElementById("status-text").value = "";
  document.getElementById("status-file").value = "";
  hint.textContent = "Status saved. The popup now shows the latest trunk state.";
  await renderStatusPreview();
}

async function onStatusClear() {
  await storageSet({ "amble.status": null });
  document.getElementById("status-hint").textContent = "Saved status removed.";
  await renderStatusPreview();
}

/* Fetch the trunk status live from the localhost trunk HTTP server.
 * Localhost only (127.0.0.1:8463 by default); explicit click only. If the
 * server is not running, the manual paste/upload below remains the fallback.
 */
async function onStatusFetch() {
  const hint = document.getElementById("status-hint");
  const urlInput = document.getElementById("status-url");
  const url = (urlInput && urlInput.value.trim()) || "http://127.0.0.1:8463/status";

  let parsed;
  try {
    parsed = new URL(url);
  } catch (e) {
    hint.textContent = "That is not a valid URL.";
    return;
  }
  if (parsed.protocol !== "http:" && parsed.protocol !== "https:") {
    hint.textContent = "Only http(s) URLs are allowed.";
    return;
  }
  if (parsed.hostname !== "127.0.0.1" && parsed.hostname !== "localhost") {
    hint.textContent = "For safety, only 127.0.0.1 or localhost are allowed.";
    return;
  }

  hint.textContent = "Fetching " + url + " ...";
  try {
    const res = await fetch(url, { cache: "no-store" });
    if (!res.ok) {
      throw new Error("HTTP " + res.status);
    }
    const data = await res.json();
    await storageSet({
      "amble.status": {
        source: "trunk-http",
        url: url,
        data: data,
        savedAt: new Date().toISOString()
      }
    });
    hint.textContent = "Status fetched and saved. The popup now shows the latest trunk state.";
    await renderStatusPreview();
  } catch (e) {
    hint.textContent =
      "Could not fetch the trunk status (" + e.message + "). " +
      "Is trunk-http/server.py running? Manual paste still works below.";
  }
}

async function renderStatusPreview() {
  const data = await storageGet({ "amble.status": null });
  const holder = document.getElementById("status-preview");
  const status = data["amble.status"];
  if (!status) {
    holder.innerHTML = "";
    return;
  }
  const shown = status.source === "run-log" ? status.parsed : status.data;
  holder.innerHTML =
    "<p class=\"hint\">Currently saved (updated " + esc(formatDateTime(status.savedAt)) + "):</p>" +
    "<pre>" + esc(JSON.stringify(shown, null, 2)) + "</pre>";
}

/* ---------- 2. Quick links ---------- */

function isValidLink(name, url) {
  if (!name || !url) return false;
  try {
    const parsed = new URL(url);
    return parsed.protocol === "http:" || parsed.protocol === "https:";
  } catch (e) {
    return false;
  }
}

function addLinkRow(name, url) {
  const rows = document.getElementById("link-rows");
  const row = document.createElement("div");
  row.className = "link-row";

  const nameInput = document.createElement("input");
  nameInput.type = "text";
  nameInput.placeholder = "Link name";
  nameInput.maxLength = 120;
  nameInput.value = name;
  nameInput.setAttribute("aria-label", "Link name");

  const urlInput = document.createElement("input");
  urlInput.type = "url";
  urlInput.placeholder = "https://...";
  urlInput.maxLength = 2000;
  urlInput.value = url;
  urlInput.setAttribute("aria-label", "Link URL");

  const remove = document.createElement("button");
  remove.type = "button";
  remove.textContent = "Remove";
  remove.addEventListener("click", () => row.remove());

  row.append(nameInput, urlInput, remove);
  rows.appendChild(row);
}

async function renderLinkRows() {
  const data = await storageGet({ "amble.links": [] });
  const holder = document.getElementById("link-rows");
  holder.innerHTML = "";
  const links = data["amble.links"];
  if (!links.length) {
    // Ship with one empty placeholder row so Robert can just fill it in.
    addLinkRow("", "");
  } else {
    for (const link of links) addLinkRow(link.name || "", link.url || "");
  }
}

async function onLinkSave() {
  const hint = document.getElementById("link-hint");
  const links = [];
  const problems = [];

  document.querySelectorAll("#link-rows .link-row").forEach((row, index) => {
    const name = row.querySelector('input[type="text"]').value.trim();
    const url = row.querySelector('input[type="url"]').value.trim();
    if (!name && !url) return; // empty placeholder row, skip
    if (!isValidLink(name, url)) {
      problems.push("row " + (index + 1));
      return;
    }
    links.push({ name, url });
  });

  if (problems.length) {
    hint.textContent =
      "Could not save: check " + problems.join(", ") +
      ". Each link needs a name and a full http(s) URL.";
    return;
  }

  await storageSet({ "amble.links": links });
  hint.textContent = "Saved " + links.length + " link(s). They appear in the popup.";
}

/* ---------- 3. Local data ---------- */

async function onDataExport() {
  const data = await storageGet(null); // everything in local storage
  const payload = {
    exportedAt: new Date().toISOString(),
    app: "amble-trunk-companion",
    queue: data["amble.queue"] || [],
    status: data["amble.status"] || null,
    links: data["amble.links"] || []
  };
  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = "amble-extension-data-" + fileStamp(new Date()) + ".json";
  document.body.appendChild(anchor);
  anchor.click();
  anchor.remove();
  setTimeout(() => URL.revokeObjectURL(url), 5000);
  document.getElementById("data-hint").textContent = "Extension data downloaded as JSON.";
}

async function onDataErase() {
  if (!window.confirm("Erase the capture queue, the saved trunk status, and all quick links? This cannot be undone.")) {
    return;
  }
  await storageSet({ "amble.queue": [], "amble.status": null, "amble.links": [] });
  await renderStatusPreview();
  await renderLinkRows();
  document.getElementById("data-hint").textContent = "All extension data erased.";
}
