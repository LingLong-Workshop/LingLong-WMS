const root=self.registration.scope;
const prefix='LingLong-WMS:'+root+':';
const cacheName=prefix+'c8ee8713e2233df2';
const paths=['index.html','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
const urls=paths.map(p=>new URL(p,root).href);
self.addEventListener('install',event=>event.waitUntil((async()=>{
 const cache=await caches.open(cacheName);
 await cache.addAll(urls.map(url=>new Request(url,{cache:'reload'})));
})()));
self.addEventListener('activate',event=>event.waitUntil((async()=>{
 for(const key of await caches.keys()) if(key.startsWith(prefix)&&key!==cacheName) await caches.delete(key);
 await self.clients.claim();
})()));
self.addEventListener('fetch',event=>{
 const req=event.request;
 if(req.method!=='GET')return;
 const url=new URL(req.url);
 url.search='';url.hash='';
 const key=url.href===root?urls[0]:url.href;
 if(!urls.includes(key))return;
 event.respondWith((async()=>{
 const cache=await caches.open(cacheName);
 return await cache.match(key)||fetch(req);
 })());
});
