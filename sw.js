const CACHE='hourglass-v69';
const VIDS='hourglass-demos-v1'; // kept across app updates so videos only download once
const SHELL=['./','index.html','husband.html','manifest.webmanifest','apple-touch-icon.png','icon-192.png','icon-512.png'];
const DEMOS=['abduction','bug','butterfly','catcow','child','cobra','curl','fold','frog','glute','halfsplit','lunge','plank','push','raise','rdl','row','sidekick','split','thrust','triceps','twist'].map(n=>'demos/'+n+'.mp4');
const vidKey=u=>new URL(u,self.registration.scope).pathname;

self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(SHELL.map(u=>new Request(u,{cache:'reload'})))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==CACHE&&x!==VIDS).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));cacheDemos()});

// download every demo video once, in the background, so they all play offline
let demoRun=null;
function cacheDemos(){
  if(demoRun)return demoRun;
  demoRun=caches.open(VIDS).then(async c=>{
    for(const d of DEMOS){
      const key=vidKey(d);
      if(await c.match(key))continue;
      try{const res=await fetch(d,{cache:'no-store'});if(res.ok&&res.status===200)await c.put(key,res)}catch(err){}
    }
  }).finally(()=>{demoRun=null});
  return demoRun;
}
self.addEventListener('message',e=>{if(e.data==='cacheDemos')e.waitUntil(cacheDemos())});

// serve a saved video, including the partial "range" requests iPhones use for video
async function videoResponse(req){
  const c=await caches.open(VIDS),key=vidKey(req.url);
  let hit=await c.match(key);
  if(!hit){
    try{const res=await fetch(req.url,{cache:'no-store'});if(res.ok&&res.status===200){await c.put(key,res.clone());hit=res}else return res}
    catch(err){return new Response('',{status:504})}
  }
  const buf=await hit.arrayBuffer(),size=buf.byteLength,range=req.headers.get('range');
  const type=hit.headers.get('content-type')||'video/mp4';
  if(!range)return new Response(buf,{status:200,headers:{'Content-Type':type,'Content-Length':String(size),'Accept-Ranges':'bytes'}});
  const m=/bytes=(\d*)-(\d*)/.exec(range)||[];
  let start=m[1]?parseInt(m[1],10):0,end=m[2]?parseInt(m[2],10):size-1;
  if(!m[1]&&m[2]){start=Math.max(0,size-parseInt(m[2],10));end=size-1}
  end=Math.min(end,size-1);
  if(start>=size||start>end)return new Response('',{status:416,headers:{'Content-Range':'bytes */'+size}});
  return new Response(buf.slice(start,end+1),{status:206,headers:{'Content-Type':type,'Content-Length':String(end-start+1),'Content-Range':`bytes ${start}-${end}/${size}`,'Accept-Ranges':'bytes'}});
}

self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);
  if(u.pathname.endsWith('version.txt'))return; // always straight from the network
  if(u.origin===location.origin&&u.pathname.endsWith('.mp4')){e.respondWith(videoResponse(r));return}
  // the app page: always ask GitHub for the newest copy (skip the phone's 10-minute cache); use the saved copy only when offline
  if(r.mode==='navigate'||u.pathname.endsWith('index.html')||u.pathname.endsWith('husband.html')||u.pathname.endsWith('/')){
    const key=u.pathname.endsWith('husband.html')?'husband.html':'index.html';
    const fresh=new URL(r.url.split('#')[0]);fresh.searchParams.set('_',Date.now());
    e.respondWith(fetch(fresh.href,{cache:'no-store'}).then(res=>{const c=res.clone();caches.open(CACHE).then(x=>x.put(key,c));return res}).catch(()=>caches.match(key)));return}
  if(u.origin===location.origin||/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)){
    e.respondWith(caches.match(r).then(hit=>hit||fetch(r).then(res=>{const c=res.clone();caches.open(CACHE).then(x=>x.put(r,c));return res})))}
});
