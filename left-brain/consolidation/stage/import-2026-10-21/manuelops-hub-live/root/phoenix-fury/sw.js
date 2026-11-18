/* USS Phoenix Fury service worker: offline shell cache. config.js is never cached. */
const CACHE = 'pf-v1-2026-10-08';
const ASSETS = ['assets/style.css', 'assets/guard.js', 'assets/signon.js', 'assets/app.js',
  'assets/icon-192.png', 'assets/icon-512.png', 'manifest.json', 'pages.json'];
self.addEventListener('install', e => e.waitUntil((async () => {
  const c = await caches.open(CACHE);
  let pages = [];
  try { pages = await (await fetch('pages.json', { cache: 'no-store' })).json(); } catch (_) {}
  await c.addAll(ASSETS.concat(pages));
  self.skipWaiting();
})()));
self.addEventListener('activate', e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k !== CACHE) await caches.delete(k);
  self.clients.claim();
})()));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin || u.pathname.endsWith('/config.js')) return;
  e.respondWith((async () => {
    try {
      const r = await fetch(e.request);
      if (r.ok) (await caches.open(CACHE)).put(e.request, r.clone());
      return r;
    } catch (_) {
      return (await caches.match(e.request, { ignoreSearch: true })) || Response.error();
    }
  })());
});
