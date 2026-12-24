const C = 'rl-4a2f4f84ae', F = ["./", "index.html", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png"];
addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(F.map(u => new Request(u, { cache: 'reload' })))).then(() => skipWaiting())));
addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith('rl-') && x !== C).map(x => caches.delete(x)))).then(() => clients.claim())));
// tout s'ouvre depuis le téléphone, sans attendre le réseau ; réseau seulement si le fichier n'y est pas ; version.json : toujours le réseau
addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || /version\.json|\/installer\//.test(e.request.url)) return;
  const page = e.request.mode === 'navigate';
  e.respondWith(caches.open(C).then(c => c.match(page ? './' : e.request, { ignoreSearch: true })).then(r => r || fetch(e.request)));
});
