/* DIBUAT OLEH fa_rekon_edc_20261225.py dari fa_content/rekon/mesin.js + ui.js. Jangan diedit manual. */
/* Mesin rekonsiliasi EDC dan QRIS, Jupiter by FA Indonesia (25 Des 2026). Semua hitungan di browser, data tidak dikirim. */
(function(root){'use strict';
var OKT26=46296; /* serial Excel 1 Okt 2026: QRIS sampai Rp100.000 bebas MDR untuk semua merchant */
function ser(y,m,d){return Math.round(Date.UTC(y,m-1,d)/864e5)+25569}
function norm(s){return String(s==null?'':s).toLowerCase().replace(/[^a-z0-9%]+/g,' ').trim()}
function kan(s){return String(s==null?'':s).replace(/\s+/g,' ').trim().toUpperCase()}
/* angka format Indonesia maupun Inggris */
function num(v){if(typeof v==='number')return isFinite(v)?v:null;var s=String(v==null?'':v).trim();if(!s)return null;
 var neg=/^\(.*\)$/.test(s)||/^-|-$/.test(s.replace(/^(rp|idr)\.?\s*/i,''));s=s.replace(/rp\.?|idr/ig,'').replace(/[^0-9.,]/g,'');if(!/\d/.test(s))return null;
 var a=s.lastIndexOf('.'),b=s.lastIndexOf(',');
 if(a>=0&&b>=0)s=a>b?s.replace(/,/g,''):s.replace(/\./g,'').replace(',','.');
 else if(a>=0||b>=0){var c=a>=0?'.':',';if(new RegExp('^\\d{1,3}(\\'+c+'\\d{3})+$').test(s))s=s.split(c).join('');else if(s.split(c).length===2)s=s.replace(c,'.');else s=s.split(c).join('')}
 var n=parseFloat(s);return isNaN(n)?null:(neg?-n:n)}
var BLN={jan:1,feb:2,mar:3,apr:4,mei:5,may:5,jun:6,jul:7,agu:8,ags:8,aug:8,sep:9,okt:10,oct:10,nov:11,des:12,dec:12};
function jamStr(s){var m=/(?:^|[^\d])(\d{1,2})[:.](\d{2})(?:[:.](\d{2}))?(?:\.\d+)?\s*(am|pm)?\s*(?:wib|wita|wit)?\s*$/i.exec(s);if(!m)return null;var h=+m[1],i=+m[2],k=+(m[3]||0);
 if(m[4]){var p=m[4].toLowerCase();if(p==='pm'&&h<12)h+=12;if(p==='am'&&h===12)h=0}return h<24&&i<60&&k<60?h*60+i+k/60:null}
function sah(y,m,d){if(y<100)y+=2000;var t=new Date(Date.UTC(y,m-1,d));return y>1990&&y<2100&&t.getUTCMonth()===m-1&&t.getUTCDate()===d?ser(y,m,d):null}
/* -> {d: serial hari, m: menit atau null}; us=true bila kolom memakai bulan/hari */
function tgl(v,us){if(v==null||v==='')return null;
 if(typeof v==='number'){if(v>19900101&&v<21000101&&v%1===0){var z=sah(Math.floor(v/1e4),Math.floor(v/100)%100,v%100);return z?{d:z,m:null}:null}
  if(v<30000||v>75000)return null;var f=Math.floor(v+1e-9),r=v-f,mm=r>1e-6?Math.round(r*86400)/60:null;if(mm!=null&&mm>=1440){f++;mm=0}return{d:f,m:mm}}
 var s=String(v).trim(),m,d=null,sisa='';
 if(m=/^(\d{4})[-\/.](\d{1,2})[-\/.](\d{1,2})(?!\d)(.*)$/.exec(s)){d=sah(+m[1],+m[2],+m[3]);sisa=m[4]}
 else if(m=/^(\d{4})(\d{2})(\d{2})(?!\d)(.*)$/.exec(s)){d=sah(+m[1],+m[2],+m[3]);sisa=m[4]}
 else if(m=/^(\d{1,2})[-\/.](\d{1,2})[-\/.](\d{4}|\d{2})(?!\d)(.*)$/.exec(s)){d=us?sah(+m[3],+m[1],+m[2]):sah(+m[3],+m[2],+m[1]);sisa=m[4]}
 else if(m=/^(?:[a-z]+,?\s+)?(\d{1,2})[-\s\/]([a-z]{3})[a-z]*[-\s\/,]+(\d{4}|\d{2})(?!\d)(.*)$/i.exec(s)){var b=BLN[m[2].toLowerCase()];d=b?sah(+m[3],b,+m[1]):null;sisa=m[4]}
 if(d==null)return null;return{d:d,m:sisa?jamStr(' '+sisa.replace(/^[T,\s]+/,'').replace(/(Z|[+-]\d{2}:?\d{2})$/,'')):null}}
function jam(v){if(v==null||v==='')return null;if(typeof v==='number'){if(v>=0&&v<1)return Math.round(v*86400)/60%1440;
  if(v>30000)return Math.round((v%1)*86400)/60%1440;if(v===24)return 1440;if(v<24){var h=Math.floor(v),i=Math.round((v-h)*100);return i<60?h*60+i:null}
  if(v<2400&&v%1===0){var a=Math.floor(v/100),b=v%100;return a<24&&b<60?a*60+b:null}return null}
 var s=String(v).trim();if(/^24[:.]00$/.test(s))return 1440;var j=jamStr(' '+s);if(j!=null)return j;var n=/^\d{1,2}$/.test(s)?+s:null;return n!=null&&n<=24?n*60:null}
var KOL={trx:{tgl:['tanggal transaksi','tgl transaksi','transaction date','trx date','tanggal','tgl','date','waktu transaksi','transaction time','datetime','created at','waktu'],jam:['jam transaksi','jam','pukul','transaction time','waktu transaksi','time','waktu'],
  kanal:['kanal','channel','metode pembayaran','metode','payment method','payment type','jenis transaksi','acquirer','bank'],nom:['nominal transaksi','nominal','gross amount','gross','transaction amount','amount','jumlah','nilai transaksi','nilai','total'],
  ref:['no referensi','nomor referensi','no ref','rrn','referensi','reference','ref','trace','approval code','order id','id transaksi','transaction id'],mdr:['mdr rp','biaya mdr','mdr amount','potongan mdr','fee','potongan'],st:['status']},
 cair:{tgl:['tanggal masuk','tgl masuk','tanggal cair','tanggal pencairan','settlement date','posting date','tanggal','tgl','date'],kanal:['kanal','channel','metode','jenis','payment method','bank'],
  nom:['nominal masuk','nominal cair','nominal pencairan','net amount','net','kredit','credit','amount','nominal','jumlah'],ket:['keterangan','uraian','description','remark','berita']},
 atur:{kanal:['kanal','channel'],mdr:['mdr %','mdr','tarif mdr %'],cut:['jam cut off','cut off','cutoff'],hari:['cair h','hari cair','h'],bebas:['bebas mdr sampai rp','bebas mdr sampai','bebas mdr'],libur:['hari libur bank','hari libur','libur']}};
function peta(row,def){var h=row.map(norm),out={},pakai={},n=0;Object.keys(def).forEach(function(k){var L=def[k],i,j;out[k]=-1;
  for(i=0;i<L.length&&out[k]<0;i++)for(j=0;j<h.length;j++)if(!pakai[j]&&h[j]===L[i]){out[k]=j;break}
  if(out[k]<0)for(i=0;i<L.length&&out[k]<0;i++)if(L[i].length>3)for(j=0;j<h.length;j++)if(!pakai[j]&&h[j]&&h[j].indexOf(L[i])===0){out[k]=j;break}
  if(out[k]>=0){pakai[out[k]]=1;n++}});out.n=n;return out}
function kepala(aoa,def,wajib){for(var i=0;i<Math.min(15,aoa.length);i++){var p=peta(aoa[i]||[],def);if(wajib.every(function(k){return p[k]>=0}))return{r:i,p:p}}return null}
function usDate(aoa,h){var c=h.p.tgl,us=0,id=0;for(var i=h.r+1;i<aoa.length;i++){var m=/^(\d{1,2})[-\/.](\d{1,2})[-\/.]\d{2,4}/.exec(String((aoa[i]||[])[c]||'').trim());if(m){if(+m[2]>12)us++;if(+m[1]>12)id++}}return us>0&&id===0}
/* sheets: [{name, aoa}] -> {trx, cair, atur, libur, lewat, info} */
function baca(sheets){var o={trx:[],cair:[],atur:{},libur:{},lewat:[],gagal:0,tanpaJam:0},sT=null,sC=null,sA=null;
 function cari(re){return sheets.filter(function(s){return re.test(norm(s.name))})[0]||null}
 sT=cari(/^(transaksi|trx|transaction|penjualan|pos)/);sC=cari(/^(pencairan|mutasi|settlement|bank|cair)/);sA=cari(/^(pengaturan|setting)/);
 var sisa=sheets.filter(function(s){return s!==sT&&s!==sC&&s!==sA&&!/petunjuk|contoh|readme/.test(norm(s.name))});
 if(!sT)sT=sisa.filter(function(s){return kepala(s.aoa,KOL.trx,['tgl','nom'])})[0]||null;if(!sC)sC=sisa.filter(function(s){return s!==sT&&kepala(s.aoa,KOL.cair,['tgl','nom'])})[0]||null;
 if(!sT)return{error:'Sheet Transaksi tidak ditemukan. Pakai template, atau beri nama sheet "Transaksi".'};if(!sC)return{error:'Sheet Pencairan tidak ditemukan. Pakai template, atau beri nama sheet "Pencairan".'};
 var h=kepala(sT.aoa,KOL.trx,['tgl','nom']);if(!h)return{error:'Judul kolom di sheet Transaksi tidak dikenali. Minimal ada Tanggal dan Nominal.'};
 var hc=kepala(sC.aoa,KOL.cair,['tgl','nom']);if(!hc)return{error:'Judul kolom di sheet Pencairan tidak dikenali. Minimal ada Tanggal Masuk dan Nominal Masuk.'};
 var us=usDate(sT.aoa,h),i,r,t,n,k;
 for(i=h.r+1;i<sT.aoa.length;i++){r=sT.aoa[i]||[];if(r.every(function(x){return x==null||String(x).trim()===''}))continue;
  if(h.p.st>=0&&/gagal|fail|batal|void|cancel|expire|pending|declin|tolak/i.test(String(r[h.p.st]||''))){o.gagal++;continue}
  t=tgl(r[h.p.tgl],us);n=num(r[h.p.nom]);if(!t||n==null){if(o.lewat.length<500)o.lewat.push(['Transaksi',i+1,!t?'Tanggal tidak terbaca':'Nominal tidak terbaca']);continue}if(n===0)continue;
  var j=h.p.jam>=0?jam(r[h.p.jam]):null;if(j==null)j=t.m;if(j==null)o.tanpaJam++;
  o.trx.push({d:t.d,m:j==null?720:Math.min(j,1439.99),nj:j==null,k:h.p.kanal>=0?kan(r[h.p.kanal]):'',a:n,ref:h.p.ref>=0?String(r[h.p.ref]==null?'':r[h.p.ref]).trim():'',f:h.p.mdr>=0?num(r[h.p.mdr]):null,b:i+1})}
 us=usDate(sC.aoa,hc);
 for(i=hc.r+1;i<sC.aoa.length;i++){r=sC.aoa[i]||[];if(r.every(function(x){return x==null||String(x).trim()===''}))continue;t=tgl(r[hc.p.tgl],us);n=num(r[hc.p.nom]);
  if(!t||n==null){if(o.lewat.length<500)o.lewat.push(['Pencairan',i+1,!t?'Tanggal tidak terbaca':'Nominal tidak terbaca']);continue}if(n===0)continue;
  o.cair.push({d:t.d,k:hc.p.kanal>=0?kan(r[hc.p.kanal]):'',a:n,ket:hc.p.ket>=0?String(r[hc.p.ket]||''):'',b:i+1})}
 if(sA){var ha=kepala(sA.aoa,KOL.atur,['kanal']);if(ha)for(i=ha.r+1;i<sA.aoa.length;i++){r=sA.aoa[i]||[];
   if(ha.p.libur>=0&&(t=tgl(r[ha.p.libur])))o.libur[t.d]=1;k=kan(r[ha.p.kanal]);if(!k)continue;var g=function(c){return ha.p[c]>=0&&r[ha.p[c]]!=null&&String(r[ha.p[c]]).trim()!==''?r[ha.p[c]]:null};
   var m=g('mdr'),mv=m==null?null:num(m);if(mv!=null)mv=(typeof m==='number'&&mv<0.02)?mv:mv/100;
   var L=g('hari');L=L==null?null:num(String(L).replace(/h|\+/ig,''));o.atur[k]={r:mv,c:g('cut')==null?null:jam(g('cut')),L:L,b:g('bebas')==null?null:num(g('bebas'))};if(o.atur[k].c===0)o.atur[k].c=1440}}
 if(!o.trx.length)return{error:'Belum ada baris transaksi yang terbaca di sheet Transaksi.',lewat:o.lewat};if(!o.cair.length)return{error:'Belum ada baris pencairan yang terbaca di sheet Pencairan.',lewat:o.lewat};
 var kt={},kc={};o.trx.forEach(function(x){kt[x.k]=1});o.cair.forEach(function(x){kc[x.k]=1});
 var sama=Object.keys(kt).some(function(x){return kc[x]});
 if(!sama){var a=Object.keys(kt),b=Object.keys(kc);if((a.length===1&&b.length===1)||(b.length===1&&b[0]==='')||(a.length===1&&a[0]==='')){var nm=b.length===1&&b[0]?b[0]:a.length===1&&a[0]?a[0]:'EDC DAN QRIS';o.gabung=a.length>1;o.trx.forEach(function(x){x.k=nm});o.cair.forEach(function(x){x.k=nm});var s0=o.atur[a[0]]||o.atur[b[0]];if(s0&&!o.atur[nm])o.atur[nm]=s0}}
 return o}
function lb(t,x){var a=0,b=t.length;while(a<b){var m=(a+b)>>1;if(t[m]<x)a=m+1;else b=m}return a}
function toler(n){return Math.max(5,Math.ceil(n*0.6))}
/* satu kanal */
function kanal(nama,trx,cair,at,libur){at=at||{};
 trx=trx.slice().sort(function(a,b){return a.d-b.d||a.m-b.m||a.b-b.b});var N=trx.length,t=new Float64Array(N),G=new Float64Array(N+1),F=new Float64Array(N+1),i,adaF=N&&trx.filter(function(x){return x.f!=null}).length>=N*0.95;
 for(i=0;i<N;i++){t[i]=trx[i].d*1440+trx[i].m;G[i+1]=G[i]+trx[i].a;F[i+1]=F[i]+(adaF?(trx[i].f||0):0)}
 var tj=N>0&&trx.filter(function(x){return x.nj}).length>N*0.5;
 var PM={};cair.forEach(function(p){var q=PM[p.d]||(PM[p.d]={d:p.d,a:0,n:0,b:[]});q.a+=p.a;q.n++;q.b.push(p.b)});var P=Object.keys(PM).map(function(k){return PM[k]}).sort(function(a,b){return a.d-b.d});
 var R={nama:nama,trx:trx,nTrx:N,nCair:cair.length,bruto:G[N],cair:P.reduce(function(s,p){return s+p.a},0),hari:P.length,tanpaJam:tj,dup:[]};
 var lihat={};trx.forEach(function(x){if(x.ref){var k=x.ref+'|'+x.a;if(lihat[k])R.dup.push(x);lihat[k]=1}});
 if(!N){R.kosong='trx';R.pola=null;R.baris=P.map(function(p){return{d:p.d,p:p.a,st:'selisih',ket:'Tidak ada transaksi untuk kanal ini di sheet Transaksi. Cek penulisan nama kanal.',g:0,mdr:0,diff:p.a,open:0,n:0}});R.pend=[];hitung(R);return R}
 var bebas=at.b!=null?[at.b]:adaF?[0]:[0,'bi',500000],CG={};
 bebas.forEach(function(b){var c=new Float64Array(N+1);for(var i=0;i<N;i++){var x=trx[i],z=b==='bi'?(x.d>=OKT26&&Math.abs(x.a)<=100000):(b>0&&Math.abs(x.a)<=b);c[i+1]=c[i]+(z?0:x.a)}CG[b]=c});
 function libu(d){var w=(d-1)%7;return w===6||w===0||!!libur[d]} /* serial 1 = Minggu 1 Jan 1900 (dikoreksi): (d-1)%7==0 Minggu, 6 Sabtu */
 function due(D,L,W){var x;if(W===0)return D+L;if(W===1){x=D+L;while(libu(x))x++;return x}x=D;var n=L;while(n>0){x++;if(!libu(x))n--}while(libu(x))x++;return x}
 var d0=trx[0].d,d1=trx[N-1].d;
 function cari(){var cs=[],c,b,best=[],top=0,Ls=at.L!=null?[at.L]:[0,1,2,3];if(at.c!=null)cs=[at.c];else if(tj)cs=[1440];else for(c=5;c<=1440;c+=5)cs.push(c);
  var jad=[];Ls.forEach(function(L){[0,1,2].forEach(function(W){if(W===2&&L<2)return;var m={};for(var D=d0;D<=d1+1;D++){var x=due(D,L,W);if(PM[x])(m[x]||(m[x]=[D,D]))[1]=D}
   var a=[];Object.keys(m).forEach(function(x){a.push([PM[x].a,m[x][0],m[x][1]])});var miss=0;for(D=d0+1;D<=d1;D++){x=due(D,L,W);if(x>=P[0].d&&x<=P[P.length-1].d&&!PM[x])miss++}jad.push({L:L,W:W,a:a,miss:miss})})});
  cs.forEach(function(c){var E=new Int32Array(d1-d0+3);for(var D=d0-1;D<=d1+1;D++)E[D-d0+1]=lb(t,D*1440+c-1e-6);
   jad.forEach(function(J){var S=[];J.a.forEach(function(q){if(q[1]===d0&&c<1440)return;var s=E[q[1]-d0],e=E[q[2]-d0+1];if(e>s)S.push([s,e,q[0]])});if(S.length<2)return;
    bebas.forEach(function(b){var cg=CG[b],kd={},i;if(at.r!=null)kd[at.r]=1;else if(adaF)kd[0]=1;else{var step=Math.max(1,Math.floor(S.length/45));for(i=0;i<S.length;i+=step){var u=cg[S[i][1]]-cg[S[i][0]],g=G[S[i][1]]-G[S[i][0]];if(u<=0)continue;var r=(g-S[i][2])/u;if(r>-5e-4&&r<0.06){kd[Math.round(r*1e4)/1e4]=1;kd[Math.round(r*1e5)/1e5]=1}}}
     Object.keys(kd).forEach(function(k){var r=+k,m=0;if(r<0)return;for(i=0;i<S.length;i++){var s=S[i][0],e=S[i][1];if(Math.abs(G[e]-G[s]-r*(cg[e]-cg[s])-(F[e]-F[s])-S[i][2])<=toler(e-s))m++}
      if(m<2)return;var sk=m*100-J.miss;if(sk>top){top=sk;best=[]}if(sk===top)best.push({c:c,L:J.L,W:J.W,r:r,b:b,m:m,dari:S.length})})})})});
  if(!best.length)return null;
  function kc(x){return(x.b===0?0:x.b==='bi'?1:2)*1e4+x.W*1e3+Math.abs(Math.round(x.r*1e4)-x.r*1e4>1e-6?1:0)*100+x.L}
  var f=best.filter(function(x){return x.c===1440}),pool=f.length?f:best;pool.sort(function(a,b){return kc(a)-kc(b)});var p=pool[0],o={c:p.c,L:p.L,W:p.W,r:p.r,b:p.b,m:p.m,dari:p.dari};
  var rs=best.filter(function(x){return x.L===p.L&&x.W===p.W&&x.r===p.r&&x.b===p.b}).map(function(x){return x.c}).sort(function(a,b){return a-b}),grp=[],cur=[];rs.forEach(function(x){if(cur.length&&x-cur[cur.length-1]>5){grp.push(cur);cur=[]}cur.push(x)});grp.push(cur);
  if(!f.length){grp.sort(function(a,b){return b.length-a.length});cur=grp[0]}else cur=grp[grp.length-1];o.lo=cur[0];o.hi=cur[cur.length-1];
  if(!f.length){var pil=cur.filter(function(x){return x%60===0});if(!pil.length)pil=cur.filter(function(x){return x%30===0});if(!pil.length)pil=cur.filter(function(x){return x%15===0});if(!pil.length)pil=cur;o.c=pil[pil.length>>1]}
  return o}
 function jalan(q){var cg=CG[q.b],c=q.c,r=q.r;function net(s,e){return G[e]-G[s]-r*(cg[e]-cg[s])-(F[e]-F[s])}function n1(i){return net(i,i+1)}function E(D){return D<d0-1?0:lb(t,D*1440+c-1e-6)}
  var Dn=trx[N-1].d+(trx[N-1].m>=c?1:0),D0=trx[0].d+(trx[0].m>=c?1:0),cd=D0,s=0,pend=[],B=[],mulai=false;
  function dekat(s,e0,p,tol){/* geser batas batch, maks 4 jam */var lim=240,best=-1,j,T0=q._b;for(j=1;j<4000;j++){var ok=false,a=e0-j,z=e0+j;if(a>s&&T0-t[a]<=lim){ok=true;if(Math.abs(net(s,a)-p)<=tol){best=a;break}}if(z<=N&&t[z-1]-T0<=lim){ok=true;if(Math.abs(net(s,z)-p)<=tol){best=z;break}}if(!ok)break}return best}
  function satu(L,x,tol){var h=[],i;for(i=0;i<L.length;i++)if(Math.abs(n1(L[i])-x)<=tol)h.push(L[i]);return h}
  function dua(L,x){if(L.length>1500)return null;var v=L.map(function(i){return[n1(i),i]}).sort(function(a,b){return a[0]-b[0]}),a=0,b=v.length-1,h=null,n=0;while(a<b){var z=v[a][0]+v[b][0]-x;if(Math.abs(z)<=2){if(!h)h=[v[a][1],v[b][1]];n++;a++}else if(z<0)a++;else b--}return h&&n===1?h:null}
  P.forEach(function(p){var hi=null,D;for(D=cd;D<=Dn;D++)if(due(D,q.L,q.W)<=p.d)hi=D;else break;
   var o={d:p.d,p:p.a,n:0,g:0,mdr:0,open:0,diff:0,st:'',ket:'',a:null,z:null,k:p.n};B.push(o);
   function isi(s,e){o.s=s;o.e=e;o.n=e-s;o.g=G[e]-G[s];o.net=net(s,e);o.a=e>s?t[s]:null;o.z=e>s?t[e-1]:null}
   function cocok(sx,e,ket,st){isi(sx,e);o.mdr=o.g-p.a;o.st=st||'cocok';o.ket=ket||'';for(var i=s;i<sx;i++)pend.push(i);s=e;mulai=true}
   function lanjut(D){cd=D}
   var tl;
   if(hi===null){if(!mulai&&p.d<due(D0,q.L,q.W)){o.st='awal';o.ket='Pencairan atas transaksi sebelum tanggal awal data.';var tot=p.a/(1-r);o.mdr=tot-p.a;o.open=tot;return}
     var h=satu(pend,p.a,5);if(h.length){susul(h.slice(0,1),h.length,0,0);return}
     if(cd<=Dn){var e1=E(cd);if(e1>s&&Math.abs(net(s,e1)-p.a)<=toler(e1-s)){cocok(s,e1,'Cair lebih cepat dari pola biasanya.');lanjut(cd+1);return}}
     o.st='selisih';o.ket='Tidak ada transaksi yang jatuh tempo di tanggal ini.';o.diff=p.a;return}
   function susul(ix,nk,sx,ex){isi(sx,ex);var am=0;ix.forEach(function(i){am+=trx[i].a;pend.splice(pend.indexOf(i),1)});o.g+=am;o.mdr=o.g-p.a;o.st='susulan';o.sus=ix;o.ket='Termasuk '+ix.length+' transaksi susulan yang sebelumnya belum cair'+(nk>1?' (ada '+nk+' transaksi bernominal sama, cek no referensi)':'')+'.'}
   var e0=E(hi),par=!mulai&&c<1440&&cd===D0;q._b=hi*1440+c;tl=toler(e0-s);
   if(e0>s&&Math.abs(net(s,e0)-p.a)<=tl){cocok(s,e0,hi-cd>0&&mulai?'Gabungan '+(hi-cd+1)+' hari transaksi.':'');lanjut(hi+1);return}
   if(par&&hi===cd&&p.a>=net(s,e0)-tl){isi(s,e0);var to=p.a/(1-(o.g>0?Math.min(0.06,Math.max(0,(o.g-o.net)/o.g)):r));o.open=to-o.g;o.mdr=to-p.a;o.st='awal';o.ket='Sebagian transaksinya terjadi sebelum tanggal awal data.';s=e0;mulai=true;lanjut(hi+1);return}
   for(D=hi-1;D>=cd;D--){var ea=E(D);if(ea>s&&Math.abs(net(s,ea)-p.a)<=toler(ea-s)){cocok(s,ea,'Baru mencakup transaksi sampai '+fT(D)+', sisanya menyusul.');lanjut(D+1);return}}
   for(D=hi+1;D<=Math.min(Dn,hi+3);D++){var ez=E(D);if(ez>s&&Math.abs(net(s,ez)-p.a)<=toler(ez-s)){cocok(s,ez,'Mencakup transaksi sampai '+fT(D)+', lebih cepat dari pola biasanya.');lanjut(D+1);return}}
   for(D=cd;D<hi;D++){var sb=E(D);if(sb>s&&e0>sb&&Math.abs(net(sb,e0)-p.a)<=toler(e0-sb)){var ns=sb-s;cocok(sb,e0,ns+' transaksi sebelum batch ini dilewati dan belum cair.','lompat');lanjut(hi+1);return}}
   var g=dekat(s,e0,p.a,tl);if(g>s){var mundur=g>e0,nn=Math.abs(g-e0);cocok(s,g,'Batas batch bergeser: '+nn+' transaksi '+(mundur?'setelah cut-off ikut cair lebih awal':'menjelang cut-off pindah ke pencairan berikutnya')+' (batas nyata antara '+fJ(t[g-1]%1440)+' dan '+(g<N?fJ(t[g]%1440):'akhir data')+').','geser');lanjut(hi+1);return}
   var prev=B[B.length-2];if(prev&&prev.st==='selisih'&&prev.e!=null&&Math.abs(prev.diff+(p.a-net(s,e0)))<=tl){isi(s,e0);o.mdr=o.g-o.net;o.diff=p.a-o.net;o.st='geser';o.ket='Selisihnya menutup selisih pencairan '+fT(prev.d)+' (beda tanggal batch).';prev.st='geser';prev.ket='Ditutup oleh pencairan '+fT(p.d)+' (beda tanggal batch).';s=e0;mulai=true;lanjut(hi+1);return}
   if(prev&&prev.st==='selisih'&&prev.e!=null&&prev.e===s){var xg=net(prev.s,e0)-prev.p-p.a,Lg=[],ig;for(ig=prev.s;ig<e0;ig++)Lg.push(ig);var hg=xg>0?satu(Lg,xg,tl):[];
     if(hg.length===1){isi(s,e0);o.mdr=o.g-o.net;o.diff=p.a-o.net;var wx=trx[hg[0]],kt='satu transaksi '+rp(wx.a)+' '+fT(wx.d)+' '+fJ(wx.m)+(wx.ref?' ref '+wx.ref:'')+' belum cair';
      prev.st='geser';prev.ket='Beda tanggal batch dengan pencairan '+fT(p.d)+', dan '+kt+'.';o.st='kurang';o.kur=[hg[0]];o.ket='Beda tanggal batch dengan pencairan '+fT(prev.d)+', dan '+kt+'.';
      var nf=wx.a-n1(hg[0]);o.g-=wx.a;o.mdr-=nf;o.diff+=n1(hg[0]);pend.push(hg[0]);s=e0;mulai=true;lanjut(hi+1);return}}
   var x=net(s,e0)-p.a,L=[],i;if(x>tl){for(i=s;i<e0;i++)L.push(i);var h1=satu(L,x,tl),h2=h1.length?null:dua(L,x),ix=h1.length?[h1[0]]:h2;
     if(ix){var am=0;ix.forEach(function(i){am+=trx[i].a});isi(s,e0);o.g-=am;o.mdr=o.g-p.a;o.st='kurang';o.kur=ix.slice();o.amb=h1.length;o.ket='Kurang '+ix.length+' transaksi: '+ix.map(function(i){return rp(trx[i].a)+' '+fT(trx[i].d)+' '+fJ(trx[i].m)+(trx[i].ref?' ref '+trx[i].ref:'')}).join(' dan ')+(h1.length>1?' (ada '+h1.length+' transaksi bernominal sama, cek no referensi)':h2?' (kemungkinan, dari kecocokan nominal)':'')+'.';ix.forEach(function(i){pend.push(i)});s=e0;mulai=true;lanjut(hi+1);return}}
   if(x<-tl&&pend.length){var y=satu(pend,-x,tl),y2=y.length?null:dua(pend,-x);if(y.length||y2){susul(y.length?[y[0]]:y2,y.length,s,e0);s=e0;mulai=true;lanjut(hi+1);return}}
   if(pend.length&&pend.length<=300&&e0-s<=3000){var Lk=[],cmb=[];for(i=s;i<e0;i++)Lk.push(i);var seen={};pend.forEach(function(pi){var v=n1(pi);if(seen[v])return;seen[v]=1;var h=satu(Lk,x+v,3);if(h.length)cmb.push([pi,h])});
     if(cmb.length===1){var pi=cmb[0][0],ki=cmb[0][1][0];isi(s,e0);o.g+=trx[pi].a-trx[ki].a;o.mdr=o.g-p.a;o.st='kurang';o.kur=[ki];o.sus=[pi];o.ket='Kemungkinan: transaksi '+rp(trx[pi].a)+' '+fT(trx[pi].d)+(trx[pi].ref?' ref '+trx[pi].ref:'')+' ikut cair susulan, sedangkan '+rp(trx[ki].a)+' '+fT(trx[ki].d)+' '+fJ(trx[ki].m)+(trx[ki].ref?' ref '+trx[ki].ref:'')+' belum cair.';
      pend.splice(pend.indexOf(pi),1);pend.push(ki);s=e0;mulai=true;lanjut(hi+1);return}}
   isi(s,e0);o.mdr=o.g-o.net;o.diff=p.a-o.net;o.st='selisih';o.ket=o.diff<0?'Masuk lebih kecil dari hitungan. Cek refund, biaya sewa EDC, atau transaksi gagal di laporan bank.':'Masuk lebih besar dari hitungan. Cek transaksi yang belum tercatat di kasir.';s=e0;mulai=true;lanjut(hi+1)});
  for(var i=s;i<N;i++)pend.push(i);var last=P[P.length-1].d;R.asOf=Math.max(last,trx[N-1].d);
  R.pend=pend.sort(function(a,b){return a-b}).map(function(i){var x=trx[i],D=x.d+(x.m>=c?1:0),u=due(D,q.L,q.W);return{x:x,due:u,telat:u<=last,umur:R.asOf-x.d}});R.baris=B;R.D0=D0;return B.filter(function(b){return b.st!=='selisih'&&b.st!=='awal'}).length}
 var q=cari(),guess=false;if(!q){guess=true;var rr=at.r!=null?at.r:adaF?0:Math.min(0.03,Math.max(0,(G[N]-R.cair)/G[N])),mx=-1,ql=null;(at.c!=null?[at.c]:tj?[1440]:[180,360,1200,1260,1320,1380,1440]).forEach(function(c){(at.L!=null?[at.L]:[0,1,2]).forEach(function(L){[0,1].forEach(function(W){var z={c:c,L:L,W:W,r:rr,b:at.b!=null?at.b:0,m:0,dari:P.length,lo:c,hi:c},n=jalan(z);if(n>mx){mx=n;ql=z}})})});q=ql}
 jalan(q);R.pola=q;R.tebak=guess;R.adaF=adaF;hitung(R);return R}
function hitung(R){var b=R.baris,s=function(f){return b.reduce(function(a,x){return a+f(x)},0)};R.awal=s(function(x){return x.open||0});R.mdr=s(function(x){return x.mdr});R.akhir=R.awal+(R.bruto||0)-R.cair-R.mdr;
 R.pendTot=R.pend.reduce(function(a,x){return a+x.x.a},0);R.telat=R.pend.filter(function(x){return x.telat});R.telatTot=R.telat.reduce(function(a,x){return a+x.x.a},0);
 R.sel=b.filter(function(x){return x.st==='selisih'});R.selTot=R.sel.reduce(function(a,x){return a+Math.abs(x.diff)},0);R.sisaSel=-s(function(x){return x.diff||0});R.kontrol=R.akhir-R.pendTot-R.sisaSel;
 R.ok=b.filter(function(x){return x.st!=='selisih'&&x.st!=='awal'}).length;R.uji=b.filter(function(x){return x.st!=='awal'}).length;var g=s(function(x){return x.st==='awal'?0:x.g});R.efek=g?s(function(x){return x.st==='awal'?0:x.mdr})/g:0}
function rekon(d){var ks={};d.trx.forEach(function(x){(ks[x.k]||(ks[x.k]={t:[],c:[]})).t.push(x)});d.cair.forEach(function(x){(ks[x.k]||(ks[x.k]={t:[],c:[]})).c.push(x)});
 var K=Object.keys(ks).sort().map(function(k){if(!ks[k].c.length){var R={nama:k||'TANPA NAMA KANAL',trx:ks[k].t,nTrx:ks[k].t.length,nCair:0,bruto:ks[k].t.reduce(function(a,x){return a+x.a},0),cair:0,hari:0,kosong:'cair',baris:[],dup:[],pola:null,pend:ks[k].t.map(function(x){return{x:x,due:null,telat:false,umur:0}})};hitung(R);return R}return kanal(k||'TANPA NAMA KANAL',ks[k].t,ks[k].c,d.atur[k],d.libur)});
 return{kanal:K}}
/* buku pembantu piutang per hari dan jurnal */
function harian(R){var m={};function g(d){return m[d]||(m[d]={d:d,j:0,p:0,f:0,o:0})}R.trx.forEach(function(x){g(x.d).j+=x.a});R.baris.forEach(function(x){var q=g(x.d);q.p+=x.p;q.f+=x.mdr});var s=R.awal;return Object.keys(m).map(Number).sort(function(a,b){return a-b}).map(function(d){var q=m[d],o={d:d,awal:s,j:q.j,p:q.p,f:q.f};s=s+q.j-q.p-q.f;o.akhir=s;return o})}
function jurnal(R){var J=[],n=R.nama;harian(R).forEach(function(h){if(Math.round(h.j)){J.push([h.d,'Piutang '+n,Math.round(h.j),0,'Penjualan '+n+' '+fT(h.d)]);J.push([h.d,'Pendapatan',0,Math.round(h.j),'Penjualan '+n+' '+fT(h.d)])}
  if(Math.round(h.p)){var p=Math.round(h.p),f=Math.round(h.f);J.push([h.d,'Bank',p,0,'Pencairan '+n+' '+fT(h.d)]);if(f>0)J.push([h.d,'Beban MDR',f,0,'MDR '+n+' '+fT(h.d)]);if(f<0)J.push([h.d,'Beban MDR',0,-f,'Koreksi MDR '+n+' '+fT(h.d)]);J.push([h.d,'Piutang '+n,0,p+f,'Pencairan '+n+' '+fT(h.d)])}});return J}
function dt(d){return new Date((d-25569)*864e5)}var BN=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des'];
function fT(d){var x=dt(d);return x.getUTCDate()+' '+BN[x.getUTCMonth()]+' '+x.getUTCFullYear()}
function fJ(m){m=Math.floor(m+1e-6);return('0'+Math.floor(m/60)).slice(-2)+'.'+('0'+m%60).slice(-2)}
function rp(n){n=Math.round(n);return(n<0?'-':'')+'Rp'+String(Math.abs(n)).replace(/\B(?=(\d{3})+(?!\d))/g,'.')}
var A={baca:baca,rekon:rekon,harian:harian,jurnal:jurnal,fT:fT,fJ:fJ,rp:rp,num:num,tgl:tgl,jam:jam,ser:ser,OKT26:OKT26};
if(typeof module!=='undefined'&&module.exports)module.exports=A;else root.FARekon=A;
})(this);
/* Antarmuka Rekon EDC dan QRIS */
(function(){'use strict';
var M=window.FARekon,PROD='rekon-edc',KEY='fa_pay_'+PROD,PATH='/audit-ready/rekonsiliasi-edc-qris/',WA='https://wa.me/6282245260121?text=';
var $=function(i){return document.getElementById(i)},S={h:null,d:null,demo:false,buka:false,files:null,kan:0,tab:'cair'};
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function ev(n,p){if(window.gtag)gtag('event',n,p||{})}
function msg(t,jenis){var e=$('rk-msg');e.textContent=t||'';e.className='rk-msg'+(jenis?' '+jenis:'');e.hidden=!t}
function pct(r){return(Math.round(r*1e5)/1e3).toLocaleString('id-ID',{maximumFractionDigits:3})+'%'}
/* simpan file di browser selama ke halaman pembayaran (IndexedDB) */
function db(mode,fn){return new Promise(function(ok,no){try{var q=indexedDB.open('fa-rekon',1);q.onupgradeneeded=function(){q.result.createObjectStore('f')};q.onerror=function(){no(q.error)};q.onsuccess=function(){var tx=q.result.transaction('f',mode),r=fn(tx.objectStore('f'));tx.oncomplete=function(){q.result.close();ok(r&&r.result)};tx.onerror=function(){no(tx.error)}}}catch(e){no(e)}})}
function buffer(f){return new Promise(function(ok,no){var r=new FileReader();r.onload=function(){ok({name:f.name,buf:r.result})};r.onerror=function(){no(r.error)};r.readAsArrayBuffer(f)})}
function siapX(){return new Promise(function(ok,no){if(window.XLSX)return ok();var s=document.createElement('script');s.src='https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js';s.onload=function(){window.XLSX?ok():no(Error('x'))};s.onerror=function(){no(Error('Pembaca Excel gagal dimuat. Cek koneksi lalu coba lagi.'))};document.head.appendChild(s)})}
function sheets(fs){var o=[];fs.forEach(function(f){var csv=/\.(csv|txt)$/i.test(f.name),wb=XLSX.read(new Uint8Array(f.buf),{type:'array',raw:csv,cellDates:false}),off=wb.Workbook&&wb.Workbook.WBProps&&wb.Workbook.WBProps.date1904;
 wb.SheetNames.forEach(function(n){var a=XLSX.utils.sheet_to_json(wb.Sheets[n],{header:1,raw:true,defval:null,blankrows:true});if(off)a.forEach(function(r){r.forEach(function(v,i){if(typeof v==='number'&&v>40000&&v<50000&&i===0)r[i]=v+1462})});o.push({name:wb.SheetNames.length===1&&fs.length>1?f.name:n,aoa:a})})});return o}
function proses(fs,demo){msg('Membaca data dan mencari pola cut-off...','jalan');$('rk-hasil').hidden=true;
 return siapX().then(function(){return new Promise(function(r){setTimeout(r,40)})}).then(function(){var d=M.baca(sheets(fs));if(d.error)throw Error(d.error);S.d=d;S.h=M.rekon(d);S.h.kanal.sort(function(a,b){return b.nTrx-a.nTrx});S.demo=!!demo;S.files=fs;S.kan=0;S.tab='cair';msg('');gambar();$('rk-hasil').hidden=false;$('rk-hasil').scrollIntoView({behavior:'smooth',block:'start'});ev(demo?'rekon_demo':'rekon_upload',{baris:d.trx.length,kanal:S.h.kanal.length})})
 .catch(function(e){msg(e&&e.message&&!/undefined|null|not a|Unsupported|cannot/i.test(e.message)?e.message:'File tidak bisa dibaca. Simpan ulang sebagai .xlsx lalu upload lagi.','salah')})}
function terbuka(){return S.demo||S.buka}
var ST={cocok:['Cocok','ok'],geser:['Cocok, batas geser','ok'],susulan:['Cocok, ada susulan','ok'],lompat:['Cocok, ada yang dilewati','mid'],kurang:['Kurang transaksi','mid'],selisih:['Selisih','bad'],awal:['Awal periode','net']};
function pola(R){var q=R.pola;if(!q)return'';var c=q.c>=1440?'24.00':M.fJ(q.c),jr=q.hi-q.lo>20&&q.c<1440?' (rentang '+M.fJ(q.lo)+' sampai '+M.fJ(q.hi)+')':'';return{cut:c,jr:jr,cair:q.L===0?'Hari yang sama':'H+'+q.L+(q.W?' hari kerja':''),mdr:R.adaF?'Dari laporan':pct(q.r)+(q.b==='bi'?', bebas sampai Rp100.000':q.b>0?', bebas sampai '+M.rp(q.b):'')}}
function garis(R){/* pita 24 jam: jumlah transaksi per jam dan garis cut-off */var H=new Array(24).fill(0),mx=1,i,kc=window.innerWidth<700,fs=kc?24:12;R.trx.forEach(function(x){if(!x.nj)H[Math.min(23,Math.floor(x.m/60))]++});H.forEach(function(v){mx=Math.max(mx,v)});var c=R.pola?R.pola.c:1440,o='<svg viewBox="0 0 744 '+(kc?144:132)+'" role="img" aria-label="Transaksi per jam dan garis cut-off bank">';
 for(i=0;i<24;i++){var h=Math.round(H[i]/mx*(kc?74:84)),after=i*60>=c;o+='<rect x="'+(12+i*30)+'" y="'+((kc?104:100)-h)+'" width="24" height="'+Math.max(2,h)+'" rx="3" fill="'+(after?'#f2994a':'#5b6472')+'"/>';if(i%(kc?6:3)===0)o+='<text x="'+(12+i*30)+'" y="'+(kc?132:120)+'" fill="#a3a8b2" font-size="'+(kc?24:11)+'">'+('0'+i).slice(-2)+'.00</text>'}
 var x=12+c/1440*720-3;o+='<path d="M'+x+' 2V104" stroke="#fff" stroke-width="2" stroke-dasharray="4 4"/><text x="'+(x>560?x-8:x+8)+'" y="16" fill="#fff" font-size="'+fs+'" font-weight="600" text-anchor="'+(x>560?'end':'start')+'">cut-off '+(c>=1440?'24.00':M.fJ(c))+'</text>';return o+'</svg>'}
function gambar(){var K=S.h.kanal,R=K[S.kan],p=pola(R),T=terbuka(),tot={ok:0,uji:0,tl:0,tln:0,sel:0};K.forEach(function(k){tot.ok+=k.ok;tot.uji+=k.uji;tot.tl+=k.telatTot;tot.tln+=k.telat.length;tot.sel+=k.selTot});
 var h='<div class="rk-top"><div><h2>Hasil Rekonsiliasi'+(S.demo?' <small>data contoh</small>':'')+'</h2><p>'+S.d.trx.length.toLocaleString('id-ID')+' transaksi, '+S.d.cair.length.toLocaleString('id-ID')+' pencairan, '+K.length+' kanal.</p></div></div>';
 h+='<div class="rk-kp"><div><b>'+tot.ok+' dari '+tot.uji+'</b><span>hari pencairan yang sudah ketemu penjelasannya</span></div><div><b>'+M.rp(tot.tl)+'</b><span>lewat jadwal dan belum cair ('+tot.tln+' transaksi)</span></div><div><b>'+M.rp(tot.sel)+'</b><span>selisih yang masih perlu ditanyakan ke bank</span></div></div>';
 if(K.length>1)h+='<div class="rk-tab" role="tablist">'+K.map(function(k,i){return'<button type="button" role="tab" aria-selected="'+(i===S.kan)+'" data-kan="'+i+'" class="'+(i===S.kan?'on':'')+'">'+esc(k.nama)+'</button>'}).join('')+'</div>';
 if(R.kosong)h+='<p class="rk-cat">'+(R.kosong==='cair'?'Kanal <b>'+esc(R.nama)+'</b> tidak punya baris di sheet Pencairan. Samakan penulisan nama kanal di kedua sheet.':'Kanal <b>'+esc(R.nama)+'</b> tidak punya baris di sheet Transaksi. Samakan penulisan nama kanal di kedua sheet.')+'</p>';
 else{if(R.tebak)h+='<p class="rk-cat">Pola pencairan belum meyakinkan. Biasanya karena data kurang dari 7 hari, kanal dengan MDR berbeda tercampur, atau ada pencairan yang belum masuk ke sheet. Angka di bawah memakai perkiraan.</p>';
  if(R.tanpaJam)h+='<p class="rk-cat">Kolom Jam kosong, jadi cut-off dianggap tengah malam. Isi Jam supaya batas sebenarnya bisa dideteksi.</p>';
  h+='<div class="rk-pola"><dl><div><dt>Jam cut-off bank</dt><dd>'+p.cut+(p.jr?'<small>'+p.jr+'</small>':'')+'</dd></div><div><dt>Uang masuk</dt><dd>'+p.cair+'</dd></div><div><dt>MDR</dt><dd>'+p.mdr+'</dd></div><div><dt>MDR efektif</dt><dd>'+pct(R.efek)+'</dd></div></dl>'+(R.tanpaJam?'':'<figure>'+garis(R)+'<figcaption>Transaksi per jam. Warna oranye masuk ke batch bank hari berikutnya.</figcaption></figure>')+'</div>'}
 var nw=[];if(S.d.lewat.length)nw.push(S.d.lewat.length+' baris tidak terbaca (baris '+S.d.lewat.slice(0,5).map(function(x){return x[0]+' '+x[1]}).join(', ')+(S.d.lewat.length>5?', dan lainnya':'')+')');if(S.d.gagal)nw.push(S.d.gagal+' transaksi berstatus gagal tidak dihitung');if(R.dup&&R.dup.length)nw.push(R.dup.length+' transaksi punya no referensi dan nominal yang sama persis, cek input dobel');if(nw.length)h+='<p class="rk-cat">'+esc(nw.join('. '))+'.</p>';
 var Tb=[['cair','Per Pencairan'],['belum','Belum Cair'],['buku','Buku Piutang'],['jurnal','Jurnal']];
 h+='<div class="rk-tab rk-t2" role="tablist">'+Tb.map(function(t){return'<button type="button" role="tab" aria-selected="'+(t[0]===S.tab)+'" data-tab="'+t[0]+'" class="'+(t[0]===S.tab?'on':'')+'">'+t[1]+'</button>'}).join('')+'</div>';
 var q=tabel(R,S.tab),n=T?300:3;h+='<div class="rk-tw'+(T?'':' kunci')+'"><table><thead><tr>'+q.h.map(function(x){return'<th'+(x[1]?' class="r"':'')+'>'+x[0]+'</th>'}).join('')+'</tr></thead><tbody>'+(q.b.length?q.b.slice(0,n).map(function(r){return'<tr class="'+(r.c||'')+'">'+r.map(function(v,i){return'<td'+(q.h[i][1]?' class="r"':'')+'>'+v+'</td>'}).join('')+'</tr>'}).join(''):'<tr><td colspan="'+q.h.length+'">Tidak ada.</td></tr>')+'</tbody></table></div>';
 if(T){if(q.b.length>n)h+='<p class="rk-kc">Ditampilkan '+n+' dari '+q.b.length+' baris. Selengkapnya ada di file Excel.</p>';
  h+='<div class="rk-ak"><button type="button" class="rk-b p" data-act="xlsx">Download Hasil Excel</button><a class="rk-b" target="_blank" rel="noopener" href="'+WA+encodeURIComponent('Halo, saya memakai Rekon EDC dan QRIS di Jupiter. Mau tanya soal hasilnya: ')+'">Tanya via WhatsApp</a>'+(S.demo?'':'<button type="button" class="rk-b" data-act="hapus">Hapus data dari browser</button>')+'</div>'}
 else h+='<div class="rk-lock"><div><h3>Buka Hasil Lengkap</h3><p>Sekali bayar <b>Rp24.900</b> untuk dipakai seterusnya di perangkat ini, berapa pun file yang di-upload.</p><ul><li>Sebab selisih per pencairan, sampai ke jam dan no referensi</li><li>Daftar transaksi yang belum cair untuk ditanyakan ke bank</li><li>Buku piutang EDC/QRIS harian dan jurnal siap input</li><li>Semua dalam satu file Excel</li></ul></div><div class="rk-lk"><button type="button" class="rk-b p" data-act="beli">Bayar dan Buka</button><span>QRIS, virtual account, dan metode lain lewat Midtrans. Data Anda menunggu di browser ini.</span><form id="rk-ord"><label for="rk-oid">Sudah bayar? Masukkan nomor order</label><div><input id="rk-oid" autocomplete="off" placeholder="FA-261225-rekon-edc-..."/><button class="rk-b">Buka</button></div></form></div></div>';
 $('rk-hasil').innerHTML=h}
function tabel(R,k){var f=M.rp,T=M.fT;if(k==='cair')return{h:[['Tanggal masuk'],['Status'],['Uang masuk',1],['Nilai transaksi',1],['MDR',1],['Transaksi',1],['Mencakup'],['Penjelasan']],b:R.baris.map(function(x){var s=ST[x.st],r=[T(x.d),'<i class="rk-s '+s[1]+'">'+s[0]+'</i>'+(x.st==='selisih'?'<br>'+f(x.diff):''),f(x.p),f(x.g),f(x.mdr),x.n||0,x.a==null?'':cakup(x),esc(x.ket)];r.c=s[1];return r})};
 if(k==='belum')return{h:[['Tanggal'],['Jam'],['Nominal',1],['No referensi'],['Seharusnya masuk'],['Status']],b:R.pend.slice().sort(function(a,b){return(b.telat-a.telat)||(a.x.d-b.x.d)||(a.x.m-b.x.m)}).map(function(x){var r=[T(x.x.d),x.x.nj?'':M.fJ(x.x.m),f(x.x.a),esc(x.x.ref),x.due?T(x.due):'','<i class="rk-s '+(x.telat?'bad':'net')+'">'+(x.telat?'Lewat jadwal':'Belum jatuh tempo')+'</i>'];r.c=x.telat?'bad':'net';return r})};
 if(k==='buku')return{h:[['Tanggal'],['Saldo awal',1],['Penjualan',1],['Uang masuk',1],['MDR',1],['Saldo piutang',1]],b:M.harian(R).map(function(x){return[T(x.d),f(x.awal),f(x.j),f(x.p),f(x.f),f(x.akhir)]})};
 return{h:[['Tanggal'],['Akun'],['Debit',1],['Kredit',1],['Keterangan']],b:M.jurnal(R).map(function(x){return[T(x[0]),(x[3]?'&emsp;':'')+esc(x[1]),x[2]?f(x[2]):'',x[3]?f(x[3]):'',esc(x[4])]})}}
function cakup(x){var a=Math.floor(x.a/1440),z=Math.floor(x.z/1440);return M.fT(a).replace(/ \d+$/,'')+' '+M.fJ(x.a%1440)+' s.d. '+M.fT(z).replace(/ \d+$/,'')+' '+M.fJ(x.z%1440)}
function excel(){var X=XLSX,wb=X.utils.book_new(),nf='#,##0;-#,##0;0',df='dd/mm/yyyy';
 function sh(nama,judul,kol,baris,fm,total){var a=[[judul],['Jupiter by FA Indonesia, faindonesia.co.id'],[],kol].concat(baris),n0=5,n1=4+baris.length;if(total&&baris.length)a.push(kol.map(function(k,i){return i===0?'Total':null}));var ws=X.utils.aoa_to_sheet(a);
  for(var r=n0;r<=n1;r++)kol.forEach(function(k,i){var c=ws[X.utils.encode_cell({r:r-1,c:i})];if(c&&typeof c.v==='number'&&fm[i])c.z=fm[i]});
  if(total&&baris.length)total.forEach(function(i){var L=X.utils.encode_col(i),v=baris.reduce(function(s,b){return s+(+b[i]||0)},0);ws[L+(n1+1)]={t:'n',v:v,f:'SUM('+L+n0+':'+L+n1+')',z:nf}});
  ws['!cols']=kol.map(function(k,i){var w=k.length+2;baris.slice(0,200).forEach(function(b){var v=b[i];w=Math.max(w,typeof v==='number'?14:Math.min(70,String(v==null?'':v).length+2))});return{wch:w}});ws['!autofilter']={ref:'A4:'+X.utils.encode_col(kol.length-1)+Math.max(4,n1)};X.utils.book_append_sheet(wb,ws,nama)}
 var K=S.h.kanal,rs=K.map(function(R){var p=R.pola?pola(R):{cut:'',cair:'',mdr:''};return[R.nama,p.cut,p.cair,p.mdr,R.awal,R.bruto||0,-R.cair,-R.mdr,R.akhir,R.pendTot-R.telatTot,R.telatTot,R.sisaSel,Math.round(R.kontrol),R.ok+' dari '+R.uji]});
 function bulat(b){return b.map(function(r){return r.map(function(v){return typeof v==='number'?Math.round(v):v})})}
 sh('Ringkasan','Ringkasan Rekonsiliasi EDC dan QRIS',['Kanal','Jam cut-off','Uang masuk','MDR','Saldo awal piutang','Penjualan','Uang masuk bank','Beban MDR','Saldo akhir piutang','Belum jatuh tempo','Lewat jadwal','Selisih perlu dicek','Kontrol (harus 0)','Pencairan cocok'],bulat(rs),[0,0,0,0,nf,nf,nf,nf,nf,nf,nf,nf,nf],[4,5,6,7,8,9,10,11]);
 var A=[],B=[],C=[],D=[];K.forEach(function(R){R.baris.forEach(function(x){A.push([x.d,R.nama,x.p,x.g,x.mdr,x.diff||0,x.n||0,x.a==null?'':cakup(x),ST[x.st][0],x.ket])});R.pend.forEach(function(x){B.push([x.x.d,x.x.nj?'':M.fJ(x.x.m),R.nama,x.x.a,x.x.ref,x.due||'',x.telat?'Lewat jadwal':'Belum jatuh tempo'])});M.harian(R).forEach(function(x){C.push([x.d,R.nama,x.awal,x.j,-x.p,-x.f,x.akhir])});M.jurnal(R).forEach(function(x){D.push(x)})});
 function rb(b,ix){return b.map(function(r){r=r.slice();ix.forEach(function(i){if(typeof r[i]==='number')r[i]=Math.round(r[i])});return r})}
 sh('Per Pencairan','Pencocokan per Pencairan',['Tanggal masuk','Kanal','Uang masuk','Nilai transaksi','MDR','Selisih','Jumlah transaksi','Mencakup','Status','Penjelasan'],rb(A,[2,3,4,5]),[df,0,nf,nf,nf,nf,nf],[2,3,4,5,6]);
 B.sort(function(a,b){return(a[6]<b[6]?1:a[6]>b[6]?-1:0)||a[0]-b[0]});sh('Belum Cair','Transaksi Belum Cair',['Tanggal','Jam','Kanal','Nominal','No referensi','Seharusnya masuk','Status'],B,[df,0,0,nf,0,df],[3]);
 sh('Buku Piutang','Buku Pembantu Piutang EDC dan QRIS',['Tanggal','Kanal','Saldo awal','Penjualan','Uang masuk','MDR','Saldo akhir'],rb(C,[2,3,4,5,6]),[df,0,nf,nf,nf,nf,nf],[3,4,5]);
 D.sort(function(a,b){return a[0]-b[0]});sh('Jurnal','Jurnal Harian (pisahkan PPN atau pajak restoran dari Pendapatan sesuai POS)',['Tanggal','Akun','Debit','Kredit','Keterangan'],D,[df,0,nf,nf],[2,3]);
 if(S.d.lewat.length)sh('Baris Tidak Terbaca','Baris yang Tidak Terbaca',['Sheet','Baris','Sebab'],S.d.lewat,[]);
 X.writeFile(wb,'Hasil Rekon EDC dan QRIS'+(S.demo?' - Contoh':'')+'.xlsx');ev('rekon_download',{demo:S.demo})}
var RE=/^FA-\d{6}-rekon-edc-[A-Z2-9]{8}$/;
function cek(oid){return fetch('/api/pay/check?order_id='+encodeURIComponent(oid)+'&prod='+PROD,{cache:'no-store'}).then(function(r){return r.json()}).then(function(x){if(x&&x.ok){S.buka=true;try{localStorage.setItem(KEY,oid)}catch(e){}return true}throw Error(x&&x.error||'Nomor order belum bisa diverifikasi.')})}
function beli(){ev('begin_checkout',{currency:'IDR',value:24900,items:[{item_id:PROD}]});var go=function(){location.href='/bayar/?produk='+PROD+'&back='+encodeURIComponent(PATH)};if(!S.files)return go();var kirim=S.files.map(function(f){return{name:f.name,buf:f.buf}});db('readwrite',function(o){return o.put(kirim,'last')}).then(go,go)}
function hapus(){db('readwrite',function(o){return o.delete('last')}).catch(function(){}).then(function(){S.h=S.d=S.files=null;$('rk-hasil').hidden=true;$('rk-hasil').innerHTML='';$('rk-file').value='';msg('Data sudah dihapus dari browser ini.','ok')})}
function contoh(){msg('Memuat data contoh...','jalan');fetch('/unduh/contoh-rekon-edc-qris.xlsx').then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(b){return proses([{name:'contoh.xlsx',buf:b}],true)}).catch(function(){msg('Data contoh gagal dimuat. Coba lagi.','salah')})}
function ambil(L){var a=[].slice.call(L);if(!a.length)return;if(a.some(function(f){return!/\.(xlsx|xls|xlsm|csv)$/i.test(f.name)})){msg('Upload file .xlsx, .xls, atau .csv.','salah');return}Promise.all(a.map(buffer)).then(function(fs){return proses(fs,false)},function(){msg('File gagal dibaca. Coba lagi.','salah')})}
function mulai(){if(!$('rk'))return;
 $('rk-file').addEventListener('change',function(e){ambil(e.target.files);e.target.value=''});var dz=$('rk-drop');
 ['dragover','dragenter'].forEach(function(n){dz.addEventListener(n,function(e){e.preventDefault();dz.classList.add('on')})});['dragleave','drop'].forEach(function(n){dz.addEventListener(n,function(e){e.preventDefault();dz.classList.remove('on')})});dz.addEventListener('drop',function(e){ambil(e.dataTransfer.files)});
 $('rk').addEventListener('click',function(e){var b=e.target.closest('[data-kan],[data-tab],[data-act]');if(!b)return;if(b.dataset.kan!=null){S.kan=+b.dataset.kan;gambar()}else if(b.dataset.tab){S.tab=b.dataset.tab;gambar()}else if(b.dataset.act==='xlsx'){if(terbuka())excel()}else if(b.dataset.act==='beli')beli();else if(b.dataset.act==='hapus')hapus();else if(b.dataset.act==='contoh')contoh()});
 $('rk').addEventListener('submit',function(e){if(e.target.id!=='rk-ord')return;e.preventDefault();var v=$('rk-oid').value.trim();if(!RE.test(v)){msg('Format nomor order belum benar. Contoh: FA-261225-rekon-edc-ABCD2345.','salah');$('rk-msg').scrollIntoView({block:'center'});return}cek(v).then(function(){msg('Hasil lengkap sudah terbuka.','ok');gambar()},function(x){msg(x.message,'salah');$('rk-msg').scrollIntoView({block:'center'})})});
 var oid=null;try{var q=new URLSearchParams(location.search).get('order_id');if(q&&RE.test(q)){localStorage.setItem(KEY,q);history.replaceState(null,'',location.pathname)}oid=localStorage.getItem(KEY)}catch(e){}
 if(oid&&RE.test(oid))cek(oid).then(function(){$('rk-lunas').hidden=false;if(S.h){gambar();return}return db('readonly',function(o){return o.get('last')}).then(function(f){if(f&&f.length)return proses(f,false)})}).catch(function(x){if(q)msg(x&&x.message||'Pembayaran belum bisa dicek. Muat ulang halaman ini.','salah')})}
if(document.readyState!=='loading')mulai();else document.addEventListener('DOMContentLoaded',mulai);
})();
