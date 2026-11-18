/* Amble Trunk Companion — popup logic.
 *
 * Three features, all local:
 *   1. Quick capture  -> appends to "amble.queue" in chrome.storage.local.
 *   2. Export         -> downloads the queue as JSON; the queue is cleared
 *      only after the download starts. The extension has no filesystem
 *      access, so the JSON file is the honest handoff into the trunk folder.
 *   3. Trunk status   -> renders the status object saved via the options page.
 *   4. Quick links    -> renders the user-configured links.
 */

document.addEventListener("DOMContentLoaded", init);

async function init() {
  document.getElementById("capture-form").addEventListener("submit", onCapture);
  document.getElementById("export-btn").addEventListener("click", onExport);
  document.getElementById("copy-btn").addEventListener("click", onCopy);
  document.getElementById("clear-btn").addEventListener("click", onClearQueue);
  document.getElementById("options-btn").addEventListener("click", openOptionsPage);
  document.getElementById("queue-list").addEventListener("click", onQueueListClick);

  await renderQueue();
  await renderStatus();
  await renderLinks();
}

/* ---------- 1. Quick capture ---------- */

async function onCapture(event) {
  event.preventDefault();
  const kind = document.getElementById("capture-kind").value;
  const title = document.getElementById("capture-title").value.trim();
  const note = document.getElementById("capture-note").value.trim();
  const hint = document.getElementById("capture-hint");

  if (!note) {
    hint.textContent = "Write the note first, then save.";
    return;
  }

  const item = {
    id: Date.now().toString(36) + Math.random().toString(36).slice(2, 8),
    createdAt: new Date().toISOString(),
    kind,
    title,
    note,
    app: "amble"
  };

  const data = await storageGet({ "amble.queue": [] });
  const queue = data["amble.queue"];
  queue.push(item);
  await storageSet({ "amble.queue": queue });

  document.getElementById("capture-title").value = "";
  document.getElementById("capture-note").value = "";
  hint.textContent = "Saved. It is in the queue below, on this device only.";
  await renderQueue();
}

/* ---------- Queue list, export, copy, clear ---------- */

async function getQueue() {
  const data = await storageGet({ "amble.queue": [] });
  return data["amble.queue"];
}

async function renderQueue() {
  const queue = await getQueue();
  const list = document.getElementById("queue-list");
  document.getElementById("queue-count").textContent = String(queue.length);

  const hasItems = queue.length > 0;
  document.getElementById("export-btn").disabled = !hasItems;
  document.getElementById("copy-btn").disabled = !hasItems;
  document.getElementById("clear-btn").disabled = !hasItems;

  if (!hasItems) {
    list.innerHTML = '<li class="empty">Queue is empty. Captured memories will appear here.</li>';
    return;
  }

  list.innerHTML = queue.map((item) => (
    "<li data-id=\"" + esc(item.id) + "\">" +
      "<div class=\"queue-item-head\">" +
        "<span class=\"queue-item-kind\">" + esc(item.kind || "Note") + "</span>" +
        "<span class=\"queue-item-time\">" + esc(formatDateTime(item.createdAt)) + "</span>" +
      "</div>" +
      (item.title ? "<div class=\"queue-item-title\">" + esc(item.title) + "</div>" : "") +
      "<p class=\"queue-item-note\">" + esc(item.note) + "</p>" +
      "<button class=\"queue-item-delete\" data-action=\"delete\">Remove</button>" +
    "</li>"
  )).join("");
}

async function onQueueListClick(event) {
  const button = event.target.closest("[data-action=\"delete\"]");
  if (!button) return;
  const li = button.closest("li[data-id]");
  const id = li.getAttribute("data-id");
  const queue = (await getQueue()).filter((item) => item.id !== id);
  await storageSet({ "amble.queue": queue });
  await renderQueue();
}

function buildExportPayload(queue) {
  return {
    app: "amble",
    exportedAt: new Date().toISOString(),
    itemCount: queue.length,
    items: queue
  };
}

function downloadJson(filename, payload) {
  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = filename;
  document.body.appendChild(anchor);
  anchor.click();
  anchor.remove();
  setTimeout(() => URL.revokeObjectURL(url), 5000);
}

async function onExport() {
  const queue = await getQueue();
  const hint = document.getElementById("queue-hint");
  if (!queue.length) return;

  const payload = buildExportPayload(queue);
  downloadJson("amble-queue-" + fileStamp(new Date()) + ".json", payload);

  // The download has been handed to the browser; the local copy is no longer
  // needed. Clear the queue so nothing is exported twice.
  await storageSet({ "amble.queue": [] });
  await renderQueue();
  hint.textContent =
    "Exported " + queue.length + " item(s) as JSON and cleared the queue. " +
    "Move the downloaded file into your trunk folder to complete the sync.";
}

async function onCopy() {
  const queue = await getQueue();
  const hint = document.getElementById("queue-hint");
  if (!queue.length) return;

  const text = JSON.stringify(buildExportPayload(queue), null, 2);
  try {
    await navigator.clipboard.writeText(text);
    hint.textContent = "Queue JSON copied to the clipboard. (The queue is kept; export to clear it.)";
  } catch (err) {
    // Fallback for hosts where the async clipboard API is unavailable.
    const ta = document.createElement("textarea");
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
      hint.textContent = "Queue JSON copied to the clipboard. (The queue is kept; export to clear it.)";
    } catch (e2) {
      hint.textContent = "Copy failed in this browser. Use Export queue instead.";
    }
    ta.remove();
  }
}

async function onClearQueue() {
  const queue = await getQueue();
  if (!queue.length) return;
  if (!window.confirm("Discard all " + queue.length + " queued item(s) without exporting?")) return;
  await storageSet({ "amble.queue": [] });
  await renderQueue();
  document.getElementById("queue-hint").textContent = "Queue cleared without export.";
}

/* ---------- 2. Trunk status ---------- */

async function renderStatus() {
  const data = await storageGet({ "amble.status": null });
  const holder = document.getElementById("trunk-status");
  const status = data["amble.status"];

  if (!status) {
    holder.innerHTML =
      '<p class="empty">No status loaded yet. Open Options and paste the latest ' +
      "db-sync run log to see the trunk state here.</p>";
    return;
  }

  if (status.source === "run-log") {
    holder.innerHTML = renderRunLogStatus(status.parsed, status.savedAt);
  } else if (status.source === "json") {
    holder.innerHTML = renderJsonStatus(status.data, status.savedAt);
  } else {
    holder.innerHTML = '<p class="empty">Saved status is in an unknown format. Re-save it from Options.</p>';
  }
}

function renderRunLogStatus(p, savedAt) {
  const okCount = p.integrity.filter((i) => i.result === "ok").length;
  const total = p.integrity.length;
  const integrityClass = total === 0 ? "status-warn" : (okCount === total ? "status-ok" : "status-bad");
  const summary = p.summary || {};

  let html = "<dl class=\"status-grid\">";
  html += "<dt>Run</dt><dd>" + esc(p.runId || "Unknown") + "</dd>";
  html += "<dt>Ran at</dt><dd>" + esc(formatDateTime(p.runAt)) + "</dd>";
  html += "<dt>Mode</dt><dd>" + esc(p.mode || "Unknown") + "</dd>";
  html += "<dt>Databases</dt><dd>" + esc(String(p.dbs.length)) + " checked</dd>";
  html += "<dt>Integrity</dt><dd><span class=\"" + integrityClass + "\">" +
    esc(String(okCount)) + " / " + esc(String(total)) + " ok</span></dd>";
  if (summary.encrypted != null || summary.uploaded != null) {
    html += "<dt>Mirrors</dt><dd>" + esc(String(summary.encrypted || 0)) +
      " encrypted, " + esc(String(summary.uploaded || 0)) + " uploaded</dd>";
  }
  if (summary.blocked) {
    html += "<dt>Blocked</dt><dd class=\"status-bad\">" + esc(String(summary.blocked)) + "</dd>";
  }
  if (p.errors && p.errors.length) {
    html += "<dt>Errors</dt><dd class=\"status-bad\">" + esc(String(p.errors.length)) + " line(s)</dd>";
  }
  html += "<dt>Loaded</dt><dd>" + esc(formatDateTime(savedAt)) + "</dd>";
  html += "</dl>";

  if (p.integrity.length) {
    html += "<details><summary>Per-database integrity (" + esc(String(total)) + ")</summary><ul>";
    for (const entry of p.integrity) {
      const cls = entry.result === "ok" ? "status-ok" : "status-bad";
      html += "<li><span class=\"" + cls + "\">" + esc(entry.result) + "</span> " + esc(entry.db) + "</li>";
    }
    html += "</ul></details>";
  }
  return html;
}

function renderJsonStatus(obj, savedAt) {
  return (
    "<dl class=\"status-grid\">" +
    "<dt>Saved</dt><dd>" + esc(formatDateTime(savedAt)) + "</dd>" +
    "</dl>" +
    "<details open><summary>Status JSON</summary>" +
    "<pre>" + esc(JSON.stringify(obj, null, 2)) + "</pre></details>"
  );
}

/* ---------- 3. Quick links ---------- */

async function renderLinks() {
  const data = await storageGet({ "amble.links": [] });
  const links = data["amble.links"];
  const holder = document.getElementById("links-list");

  if (!links.length) {
    holder.innerHTML =
      '<p class="empty">No links configured yet. Add them in Options ' +
      "(they are yours to define; none are shipped with the extension).</p>";
    return;
  }

  holder.innerHTML = links.map((link) =>
    "<a href=\"" + esc(link.url) + "\" target=\"_blank\" rel=\"noopener\">" +
    esc(link.name) + "</a>"
  ).join("");
}
