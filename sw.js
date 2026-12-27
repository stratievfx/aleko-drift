// newest version when online, last saved one when there is no signal up on the mountain
const V='aleko-6313ebaa',F=['./', 'three.min.js', 'manifest.webmanifest', 'icon-192.png', 'fonts/rubik-cyrillic.woff2', 'fonts/rubik-latin.woff2', 'fonts/russo-one-cyrillic.woff2', 'fonts/russo-one-latin.woff2'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>c.addAll(F)))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('aleko-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 e.respondWith(fetch(e.request).then(r=>{if(r.ok){const q=r.clone();e.waitUntil(caches.open(V).then(c=>c.put(e.request,q)))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||caches.match('./'))))});
