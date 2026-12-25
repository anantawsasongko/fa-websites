/* Data contoh (dummy): kafe 24 jam, 1 sampai 21 Des 2026, tiga kanal. node contoh.js > contoh.json */
let s=20261225;function r(){s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}
const A=46357,Z=46377,we=d=>{const w=(d-1)%7;return w===0||w===6};let T=[],C=[],no=4100;
const K=[['QRIS',30,1380,1,0,.007,'bi',[12,16,18,22,25,28,32,35,38,45,52,60,75,85,95,110,125,150,185,240]],['EDC DEBIT',12,1440,1,1,.0015,0,[45,58,67,82,96,120,145,178,210,265,320,410]],['EDC KREDIT',6,1320,2,1,.018,0,[95,130,175,220,285,340,460,615,820]]];
for(const [k,n,c,L,W,mdr,b,H] of K){let t=[];for(let d=A-7;d<=Z;d++){const j=n+Math.floor(r()*n*.5);for(let i=0;i<j;i++){const m=Math.floor(r()*1440);t.push({d,m,a:H[Math.floor(r()*H.length)]*1000+(r()<.35?500:0),k})}}
 t.sort((x,y)=>x.d-y.d||x.m-y.m);t.forEach(x=>x.ref=(k==='QRIS'?'QR':k==='EDC DEBIT'?'DB':'KR')+(++no));
 t.forEach(x=>{x.D=x.d+(x.m>=c?1:0)});
 if(k==='QRIS'){t.filter(x=>x.d===A+8&&x.m>=1330&&x.m<1380).forEach(x=>x.D++);const h=t.filter(x=>x.d===A+12&&x.a>=125000);h[1].D=null}
 if(k==='EDC DEBIT'){const h=t.filter(x=>x.d===A+9&&x.a>300000);h[0].D=null}
 const B={};t.forEach(x=>{if(x.D==null)return;let u=x.D,l=L;if(W){u+=0;let y=x.D,z=L;while(z>0){y++;if(!we(y))z--}u=y}else u=x.D+l;const f=b==='bi'&&x.a<=100000?0:Math.round(x.a*mdr);B[u]=(B[u]||0)+x.a-f});
 if(k==='EDC KREDIT')B[A+15]-=150000; /* biaya sewa EDC dipotong dari pencairan */
 Object.keys(B).map(Number).sort((a,b)=>a-b).forEach(u=>{if(u>=A&&u<=Z)C.push([u,k,B[u],'SETTLEMENT '+k])});T=T.concat(t.filter(x=>x.d>=A))}
T.sort((x,y)=>x.d-y.d||x.m-y.m);C.sort((x,y)=>x[0]-y[0]||(x[1]<y[1]?-1:1));
console.log(JSON.stringify({trx:T.map(x=>[x.d,x.m/1440,x.k,x.a,x.ref]),cair:C}));
