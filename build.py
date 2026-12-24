#!/usr/bin/env python3
"""src.html -> index.html (app installable)."""
import datetime, hashlib, json, pathlib, zoneinfo
D = pathlib.Path(__file__).parent; s = (D / 'src.html').read_text('utf-8')
HEAD = '''<meta name="theme-color" content="#ffffff"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Radar Link"><meta name="robots" content="noindex"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">
'''
APP = '''// l'app s'ouvre depuis le téléphone ; une nouvelle version se télécharge en arrière-plan et s'affiche dès que l'app est au repos
const VER = '__V__';
{ const sw = navigator.serviceWorker; if (sw && !window.RLN) {      // dans l'app Android, c'est l'app qui s'en charge
  let had = !!sw.controller, fresh = false;
  const chk = () => sw.register('sw.js', { updateViaCache: 'none' }).then(r => r.update()).catch(() => {}), go = () => { if (fresh && !ok && !busy && !document.querySelector('.veil.on')) location.reload(); };
  sw.addEventListener('controllerchange', () => { if (had) { fresh = true; go(); } had = true; });
  chk(); document.addEventListener('visibilitychange', () => { if (!document.hidden) { chk(); go(); } }); } }
'''
# numéro de version : date et heure de fabrication, AAAAMMJJHHMM, heure de Paris
assert s.count('@VERSION@') == 1; s = s.replace('@VERSION@', datetime.datetime.now(zoneinfo.ZoneInfo('Europe/Paris')).strftime('%Y%m%d%H%M'))
s = s.replace('<title>', HEAD + '<title>', 1).replace('/*APP*/\n', APP, 1)
v = hashlib.sha1(s.encode()).hexdigest()[:10]
h = s.replace('__V__', v).encode(); (D / 'index.html').write_bytes(h)
# sha : contrôle du téléchargement ; native : version d'app Android que cette page demande
(D / 'version.json').write_text(json.dumps({'v': v, 'sha': hashlib.sha256(h).hexdigest(), 'native': 1}))
F = ['./', 'index.html', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png']
(D / 'sw.js').write_text(f'''const C = 'rl-{v}', F = {json.dumps(F)};
addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(F.map(u => new Request(u, {{ cache: 'reload' }})))).then(() => skipWaiting())));
addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith('rl-') && x !== C).map(x => caches.delete(x)))).then(() => clients.claim())));
// tout s'ouvre depuis le téléphone, sans attendre le réseau ; réseau seulement si le fichier n'y est pas ; version.json : toujours le réseau
addEventListener('fetch', e => {{
  if (e.request.method !== 'GET' || /version\\.json|\\/installer\\//.test(e.request.url)) return;
  const page = e.request.mode === 'navigate';
  e.respondWith(caches.open(C).then(c => c.match(page ? './' : e.request, {{ ignoreSearch: true }})).then(r => r || fetch(e.request)));
}});
''')
print(v)
