/* Network first, so updates arrive; the saved copy answers when there is no signal or it is slow. */
const C='primavera-router-6',FILES=['./','index.html','app.js','data.js','manifest.json','icon-192.png','fonts/anybody.woff2','fonts/anybody-ext.woff2','fonts/familjen.woff2'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('primavera-router-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
e.respondWith((async()=>{const c=await caches.open(C),old=await c.match(e.request,{ignoreSearch:true}),net=fetch(e.request).then(r=>{if(r.ok)c.put(e.request,r.clone());return r});if(!old)return net;
return Promise.race([net.catch(()=>old),new Promise(r=>setTimeout(()=>r(old),3500))])})())});
