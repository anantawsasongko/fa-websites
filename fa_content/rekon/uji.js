/* node fa_content/rekon/uji.js : simulasi dengan kunci jawaban */
const M=require('./mesin.js');let gagal=0;const ok=(c,m)=>{if(!c){gagal++;console.log('GAGAL',m)}};
console.assert(M.ser(2026,10,1)===M.OKT26);ok(M.ser(2026,10,1)===M.OKT26,'OKT26 '+M.ser(2026,10,1));
ok((M.ser(2026,12,27)-1)%7===0,'Minggu');
[['1.250.000',1250000],['Rp 1.250.000,50',1250000.5],['1,250,000.50',1250000.5],['25000',25000],['(5.000)',-5000],['12,5',12.5],['',null]].forEach(([a,b])=>ok(M.num(a)===b,'num '+a+' '+M.num(a)));
[['25/12/2026',46381,null],['2026-12-25 23:15:00',46381,1395],['2026-12-25T07:05:00+07:00',46381,425],['25 Desember 2026 23.15',46381,1395],['25-Dec-26',46381,null],[20261225,46381,null],[46381.5,46381,720]].forEach(([a,d,m])=>{const r=M.tgl(a);ok(r&&r.d===d&&r.m===m,'tgl '+a+' '+JSON.stringify(r))});
[['23:15',1395],['23.15',1395],[23.15,1395],[0.5,720],['11:15 PM',1395],[2315,1395],['24:00',1440],['7',420]].forEach(([a,b])=>ok(M.jam(a)===b,'jam '+a+' '+M.jam(a)));
function acak(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function sim(o){const r=acak(o.seed),T=[],C=[],d0=o.d0||46357,H=o.H||28,lib=o.lib||{};let id=0;
 for(let d=d0-6;d<d0+H;d++){const n=o.n+Math.floor(r()*o.n*.4);for(let i=0;i<n;i++)T.push({d,m:Math.floor(r()*1440),a:(1+Math.floor(r()*(o.max||60)))*(o.kel||5000),ref:'R'+(++id),k:'QRIS',f:null,b:id})}
 T.sort((a,b)=>a.d-b.d||a.m-b.m);const libu=d=>{const w=(d-1)%7;return w===0||w===6||lib[d]};const due=D=>{let x=D+o.L;if(o.W)while(libu(x))x++;return x};
 const B={},hil=[];T.forEach((x,i)=>{let D=x.d+(x.m>=o.c?1:0);if(o.geser&&o.geser[D-d0]!=null&&x.d*1440+x.m>=D*1440+o.c-o.geser[D-d0]&&x.d*1440+x.m<D*1440+o.c)D++;x._D=D});
 if(o.hilang){const L=T.filter(x=>x.d>=d0+3&&x.d<d0+H-6);for(let i=0;i<o.hilang;i++){const x=L[Math.floor(r()*L.length)];if(x._h)continue;x._h=1;hil.push(x);x._D=o.susul?x._D+o.susul:null}}
 T.forEach(x=>{if(x._D==null)return;const u=due(x._D);const fr=x.a<=(o.b==='bi'?(x.d>=46296?1e5:0):o.b||0)?0:o.r*x.a;B[u]=(B[u]||0)+x.a-(o.bulat?Math.round(fr):fr)});
 Object.keys(B).map(Number).sort((a,b)=>a-b).forEach((u,i)=>{if(u>=d0&&u<d0+H)C.push({d:u,k:'QRIS',a:Math.round(B[u]),b:i+2})});
 return{d:{trx:T.filter(x=>x.d>=d0).map(x=>({...x})),cair:C,atur:o.atur?{QRIS:o.atur}:{},libur:o.lib2?lib:{}},hil:hil.filter(x=>x.d>=d0)}}
const S=[['24 jam cut 23.00 H+1 tiap hari',{seed:1,n:60,c:1380,L:1,W:0,r:.007,b:'bi',bulat:1}],['cut 03.00 H+0 (multi settlement)',{seed:2,n:80,c:180,L:0,W:0,r:.003,b:5e5,max:200,bulat:1}],['EDC tengah malam H+1 hari kerja',{seed:3,n:40,c:1440,L:1,W:1,r:.0018,b:0,bulat:1}],
 ['kecil 8 trx/hari',{seed:4,n:8,c:1320,L:1,W:1,r:.007,b:'bi'}],['batas geser + hilang',{seed:5,n:50,c:1380,L:1,W:0,r:.007,b:'bi',bulat:1,hilang:4,geser:{8:35,15:60}}],['batas geser saja',{seed:15,n:50,c:1380,L:1,W:0,r:.007,b:'bi',bulat:1,geser:{8:35,15:60,20:90}}],['susulan 2 hari',{seed:6,n:50,c:1380,L:1,W:0,r:.007,b:'bi',bulat:1,hilang:3,susul:2}],
 ['libur tidak diisi',{seed:7,n:45,c:1410,L:1,W:1,r:.01,b:0,lib:{46371:1,46372:1},bulat:1}],['ramai 900 trx/hari',{seed:8,n:900,c:1380,L:1,W:1,r:.007,b:'bi',bulat:1,hilang:2}],['MDR 1,75%',{seed:9,n:30,c:1200,L:2,W:1,r:.0175,b:0,bulat:1}],['kredit H+2, 14 hari',{seed:10,n:25,c:1440,L:2,W:0,r:.02,b:0,H:14,bulat:1}]];
for(const [n,o] of S){const {d,hil}=sim(o),t0=Date.now(),K=M.rekon(d).kanal[0],q=K.pola,ms=Date.now()-t0;
 const pas=q&&!K.tebak&&o.c>=q.lo-5&&o.c<=q.hi+5&&Math.abs(q.r-o.r)<1e-6;console.log((pas?'OK  ':'BEDA')+' '+n+' | cut '+M.fJ(q.lo)+'-'+M.fJ(q.hi)+' L'+q.L+' W'+q.W+' r'+q.r+' b'+q.b+' | cocok '+K.ok+'/'+K.uji+' selisih '+K.sel.length+' telat '+K.telat.length+'/'+(o.susul?0:hil.length)+' kontrol '+K.kontrol.toFixed(2)+' '+ms+'ms');
 K.baris.filter(x=>x.st!=='cocok'&&x.st!=='awal').forEach(x=>console.log('      ',M.fT(x.d),x.st,Math.round(x.diff),x.ket));
 ok(pas,n);ok(Math.abs(K.kontrol)<1,'kontrol '+n);ok(K.sel.length<=(o.geser&&o.hilang?2:0),'ada selisih '+n);if(!o.susul&&!o.geser){const a=K.telat.map(x=>x.x.a).sort().join(),b=hil.map(x=>x.a).sort().join();ok(a===b,'telat '+n+' '+a+' vs '+b)}
 const H=M.harian(K);ok(Math.abs(H[H.length-1].akhir-K.akhir)<1,'harian '+n);const J=M.jurnal(K);ok(J.reduce((s,x)=>s+x[2]-x[3],0)===0,'jurnal '+n)}
console.log(gagal?'GAGAL '+gagal:'SEMUA LULUS');process.exit(gagal?1:0);
