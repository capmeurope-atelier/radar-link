#!/usr/bin/env python3
"""src.html -> index.html (app installable) ; --demo CHEMIN : page de démonstration, radar simulé seulement."""
import hashlib, json, sys, pathlib
D = pathlib.Path(__file__).parent; s = (D / 'src.html').read_text('utf-8')
if '--demo' in sys.argv:
    pathlib.Path(sys.argv[sys.argv.index('--demo') + 1]).write_text(s.replace('const SIM_ONLY = false;', 'const SIM_ONLY = true; ').replace('/*APP*/\n', ''), 'utf-8'); sys.exit()
HEAD = '''<meta name="theme-color" content="#ffffff"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Radar Link"><meta name="robots" content="noindex"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">
'''
APP = '''// mise à jour : version en ligne relue à l'ouverture et au retour sur l'app ; jamais de rechargement pendant une liaison
{ const cur = '__V__', chk = () => fetch('version.json?' + Date.now(), { cache: 'no-store' }).then(r => r.json()).then(j => { if (j.v === cur || ok && mode === 'ble' || busy) return; const k = 'rlUpd' + j.v, n = +(sessionStorage.getItem(k) || 0); if (n < 3) { sessionStorage.setItem(k, n + 1); location.reload(); } }).catch(() => {});
  chk(); document.addEventListener('visibilitychange', () => { if (!document.hidden) chk(); });
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).catch(() => {}); }
'''
s = s.replace('<title>', HEAD + '<title>', 1).replace('/*APP*/\n', APP, 1)
v = hashlib.sha1(s.encode()).hexdigest()[:10]
(D / 'index.html').write_text(s.replace('__V__', v), 'utf-8'); (D / 'version.json').write_text(json.dumps({'v': v}))
F = ['./', 'index.html', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png']
(D / 'sw.js').write_text(f'''const C = 'rl-{v}', F = {json.dumps(F)};
addEventListener('install', e => e.waitUntil(caches.open(C).then(c => c.addAll(F.map(u => new Request(u, {{ cache: 'reload' }})))).then(() => skipWaiting())));
addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith('rl-') && x !== C).map(x => caches.delete(x)))).then(() => clients.claim())));
// page : réseau d'abord, cache si hors réseau ; le reste : cache d'abord ; version.json : toujours le réseau
addEventListener('fetch', e => {{
  if (e.request.method !== 'GET' || e.request.url.includes('version.json')) return;
  if (e.request.mode === 'navigate') {{ e.respondWith(fetch(e.request.url, {{ cache: 'no-store' }}).then(r => {{ const k = r.clone(); if (r.ok) caches.open(C).then(c => c.put('./', k)); return r; }}).catch(() => caches.match('./'))); return; }}
  e.respondWith(caches.match(e.request, {{ ignoreSearch: true }}).then(r => r || fetch(e.request)));
}});
''')
print(v)
