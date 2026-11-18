/* Amble Trunk Companion — shared helpers.
 *
 * Cross-browser shim: prefer the standard `browser.*` namespace (Firefox, and
 * Safari after conversion with Apple's safari-web-extension-converter), and
 * fall back to Chrome's `chrome.*` namespace. Storage calls are wrapped so
 * they always return a Promise, whether the host browser offers promise-based
 * or callback-based storage APIs.
 *
 * Storage keys used by this extension (all under chrome.storage.local):
 *   "amble.queue"   — array of captured items waiting for export
 *   "amble.status"  — parsed trunk sync status, saved from the options page
 *   "amble.links"   — array of { name, url } quick links, configured by Robert
 */

const extApi = (typeof browser !== "undefined" && browser.storage)
  ? browser
  : chrome;

function storageGet(keys) {
  const result = extApi.storage.local.get(keys);
  if (result && typeof result.then === "function") {
    return result; // promise-based host (Chrome MV3, Firefox, Safari polyfill)
  }
  // callback-based host
  return new Promise((resolve) => extApi.storage.local.get(keys, resolve));
}

function storageSet(items) {
  const result = extApi.storage.local.set(items);
  if (result && typeof result.then === "function") {
    return result;
  }
  return new Promise((resolve) => extApi.storage.local.set(items, resolve));
}

function openOptionsPage() {
  if (extApi.runtime && extApi.runtime.openOptionsPage) {
    const result = extApi.runtime.openOptionsPage();
    if (result && typeof result.catch === "function") {
      result.catch(() => {});
    }
  }
}

// Escape user text before inserting into the DOM.
function esc(value) {
  return String(value == null ? "" : value).replace(/[&<>"']/g, (c) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;"
  }[c]));
}

function formatDateTime(iso) {
  if (!iso) return "Unknown";
  const d = new Date(iso);
  if (isNaN(d.getTime())) return String(iso);
  return d.toLocaleString();
}

// "20260918-201530" style stamp for export filenames.
function fileStamp(date) {
  const p = (n) => String(n).padStart(2, "0");
  return (
    date.getFullYear() +
    p(date.getMonth() + 1) +
    p(date.getDate()) +
    "-" +
    p(date.getHours()) +
    p(date.getMinutes()) +
    p(date.getSeconds())
  );
}
