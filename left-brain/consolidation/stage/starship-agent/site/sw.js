/* Pianomanuel service worker. Cache the app shell only. Do not cache Mental Canvas.
 * Gate safety: never cache a redirected response. If this site is served behind
 * the NIMITZ gate, a pre-cache fetch of a protected page is redirected to the
 * login page; caching that response under the page's URL would serve the login
 * UI in place of the page forever. Navigations are network-first for the same
 * reason. */
const VER = "pmano-2026-10-20";
const SHELL = [
  "./app.html",
  "./ios.html",
  "./index.html",
  "./bridge.js",
  "./bookmark-manager.html",
  "./shop.html",
  "./town.html",
  "./board.html",
  "./bookmarks.html",
  "./styles.css",
  "./fonts/Inter-Variable-latin.woff2",
  "./register-sw.js",
  "./manifest.json"
];
function cacheable(resp) { return resp && resp.ok && !resp.redirected; }
self.addEventListener("install", e => {
  e.waitUntil(caches.open(VER).then(c => Promise.all(SHELL.map(u =>
    fetch(u).then(resp => { if (cacheable(resp)) return c.put(u, resp); }).catch(() => {})
  ))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VER).map(k => caches.delete(k)))));
});
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (u.hostname.includes("mentalcanvas")) return;
  if (e.request.method !== "GET") return;
  if (e.request.mode === "navigate") {
    e.respondWith(fetch(e.request).then(resp => {
      if (cacheable(resp)) { const copy = resp.clone(); caches.open(VER).then(c => c.put(e.request, copy)); }
      return resp;
    }).catch(() => caches.match(e.request)));
    return;
  }
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request)));
});
