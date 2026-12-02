/* Sapu layout 3 situs (2 Des 2026): sampel per keluarga halaman, 1440 dan 375.
   Aturan: (1) teks nempel tepi kiri, (2) scroll horizontal, (3) blok teks MELEBAR keluar kolom (>1300px di 1440; halaman apps memang 1166 sampai 1250),
   (4) error JS. Pakai: server lokal 8801 FA, 8802 CA, 8803 US, lalu
   NODE_PATH=<node_modules> node tools/layout_sweep.js [per_keluarga=3] [daftar_url.txt]. Harus keluar "SAPU OK". */
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const N=+process.argv[2]||3, LIST=process.argv[3];
const SITES=[['faindonesia',8801],['cariakuntan',8802],['updatesak',8803]];
function pages(site){const out=[];(function walk(d){for(const f of fs.readdirSync(d)){const p=path.join(d,f);const s=fs.statSync(p);if(s.isDirectory())walk(p);else if(f==='index.html')out.push('/'+path.relative(`out/${site}`,d).split(path.sep).join('/')+(d===`out/${site}`?'':'/'))}})(`out/${site}`);
 const g={};for(const u of out){const s=u.split('/').filter(Boolean);let k=s.length<=1?'_top':s[0]+'#'+s.length+(s[0]==='kota'&&s.length>=3?'#'+s[s.length-1].replace(/^(?!kap$|kja$|kjpp$|kecamatan$).*$/,'x'):'');(g[k]=g[k]||[]).push(u)}
 let r=[];for(const k in g){const a=g[k];r=r.concat(k==='_top'?a:a.sort(()=>Math.random()-.5).slice(0,N))}return r.map(u=>u.replace('//','/'))}
(async()=>{const b=await chromium.launch();const bad=[];let n=0;
const jobs=[];if(LIST){for(const l of fs.readFileSync(LIST,'utf8').split('\n').filter(Boolean)){const [site,u]=l.split(' ');jobs.push([site,SITES.find(s=>s[0]===site)[1],u])}}
else for(const [site,port] of SITES){if(fs.existsSync(`out/${site}`))for(const u of pages(site))jobs.push([site,port,u])}
for(const w of [1440,375]){const ctx=await b.newContext({viewport:{width:w,height:900}});
 await ctx.route(/googletagmanager|google-analytics|wa\.me|fonts\.g|cdnjs|unsplash|youtube|facebook|doubleclick/,r=>r.abort());
 const Q=jobs.slice();async function worker(){while(Q.length){const [site,port,u]=Q.shift();const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  try{await p.goto(`http://localhost:${port}${u}`,{waitUntil:'domcontentloaded',timeout:20000});n++;
  const r=await p.evaluate(w=>{const o=[],wide=[];document.querySelectorAll('main p,main h1,main h2,main h3,main ul,main ol,main table,main form,main details,main a.btn').forEach(e=>{if(getComputedStyle(e).display==='none'||e.closest('header,footer,nav'))return;const r=e.getBoundingClientRect();if(r.width<40||r.height<5||!(e.innerText||'').trim())return;if(r.left<(w>600?12:6))o.push(e.tagName+': '+e.innerText.trim().slice(0,50));if(w>600&&r.width>1300)wide.push(e.tagName+' '+Math.round(r.width)+'px: '+e.innerText.trim().slice(0,50))});return [document.documentElement.scrollWidth,o,wide]},w);
  if(r[1].length)bad.push(`${site}${u} @${w} nempel kiri: ${r[1][0]}`);if(r[2].length)bad.push(`${site}${u} @${w} melebar: ${r[2][0]}`);if(r[0]>w+2)bad.push(`${site}${u} @${w} scroll horizontal ${r[0]}px`);if(errs.length)bad.push(`${site}${u} @${w} JS: ${errs[0].slice(0,80)}`)}catch(e){bad.push(`${site}${u} @${w} GAGAL BUKA`)}await p.close()}}
 await Promise.all([worker(),worker(),worker(),worker(),worker(),worker()]);await ctx.close()}
console.log('cek',n,'muatan halaman');console.log(bad.length?bad.slice(0,80).join('\n')+`\nSAPU GAGAL: ${bad.length}`:'SAPU OK');await b.close();process.exit(bad.length?1:0)})();
