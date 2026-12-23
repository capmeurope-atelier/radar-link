const C = 'rl-4a65627066', F = ["./", "index.html", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png"];
addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(F.map(u => new Request(u, { cache: 'reload' })))).then(() => skipWaiting())));
addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith('rl-') && x !== C).map(x => caches.delete(x)))).then(() => clients.claim())));
// page : réseau d'abord, cache si hors réseau ; le reste : cache d'abord ; version.json : toujours le réseau
addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || e.request.url.includes('version.json')) return;
  if (e.request.mode === 'navigate') { e.respondWith(fetch(e.request.url, { cache: 'no-store' }).then(r => { const k = r.clone(); if (r.ok) caches.open(C).then(c => c.put('./', k)); return r; }).catch(() => caches.match('./'))); return; }
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(r => r || fetch(e.request)));
});
