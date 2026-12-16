/* Saturn by FA Indonesia: modul ITGC (B-6I). Dibuat fa_peta_apps_20261216.py. Data tersimpan di browser (localStorage). */
(function(){
var KEY='fa_saturn_itgc_v1',WA='https://wa.me/6282245260121?text=';
var D=[
 {k:'APD',n:'Akses ke Program dan Data',ic:'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z',c:[
  ['Kebijakan keamanan informasi dan manajemen akses disetujui manajemen',0,'Tahunan'],
  ['User baru dan perubahan hak akses lewat permintaan tertulis yang disetujui pemilik data',1,'Saat terjadi'],
  ['User karyawan keluar atau mutasi dinonaktifkan tepat waktu',1,'Saat terjadi'],
  ['Review hak akses user berkala oleh pemilik proses',1,'Kuartalan'],
  ['Akses administrator (super user) dibatasi dan aktivitasnya dimonitor',1,'Bulanan'],
  ['Parameter password dan autentikasi (panjang, kedaluwarsa, MFA) sesuai kebijakan',0,'Tahunan'],
  ['Segregasi tugas di aplikasi: pembuat dan penyetuju jurnal, master vendor dan pembayaran',1,'Berulang per hari'],
  ['Akses langsung ke database dan koreksi data langsung dibatasi dan disetujui',1,'Saat terjadi']]},
 {k:'PC',n:'Perubahan Program',ic:'M4 4v6h6M20 20v-6h-6M5 15a8 8 0 0 0 14 2M19 9A8 8 0 0 0 5 7',c:[
  ['Permintaan perubahan program dicatat dan disetujui sebelum dikerjakan',1,'Saat terjadi'],
  ['Perubahan diuji pengguna (UAT) dan hasilnya didokumentasikan',1,'Saat terjadi'],
  ['Pemindahan ke produksi disetujui dan dilakukan pihak di luar developer',1,'Saat terjadi'],
  ['Lingkungan development, testing, dan production terpisah',0,'Tahunan'],
  ['Perubahan darurat dicatat dan disetujui setelahnya',0,'Saat terjadi'],
  ['Perubahan konfigurasi dan parameter (tarif pajak, metode penyusutan, harga) disetujui',1,'Saat terjadi']]},
 {k:'PD',n:'Pengembangan dan Implementasi Sistem',ic:'M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6',c:[
  ['Proyek sistem baru punya persetujuan dan rencana implementasi',0,'Saat terjadi'],
  ['Migrasi data (saldo awal, master data) direkonsiliasi dan disetujui',1,'Saat terjadi'],
  ['Uji sistem dan UAT sebelum go-live',1,'Saat terjadi'],
  ['Go-live disetujui manajemen',0,'Saat terjadi'],
  ['Aplikasi atau layanan pihak ketiga dievaluasi (laporan SOC 1 / ISAE 3402 bila ada)',0,'Tahunan']]},
 {k:'CO',n:'Operasi Komputer',ic:'M4 5h16v10H4zM8 19h8M12 15v4',c:[
  ['Job terjadwal dan interface antarsistem dimonitor, kegagalan ditindaklanjuti',1,'Harian'],
  ['Backup data berkala dan uji restore',1,'Mingguan'],
  ['Rencana pemulihan bencana (DRP) dan kelangsungan usaha diuji',0,'Tahunan'],
  ['Insiden dan masalah sistem dicatat sampai selesai',0,'Saat terjadi'],
  ['Keamanan fisik ruang server dan perangkat',0,'Kuartalan'],
  ['Antivirus dan patch keamanan diperbarui',0,'Bulanan']]},
 {k:'EUC',n:'Spreadsheet Kritis (EUC)',ic:'M4 4h16v16H4zM4 10h16M10 4v16',opt:1,c:[
  ['Daftar spreadsheet yang memengaruhi laporan keuangan dipelihara',1,'Kuartalan'],
  ['Rumus dan sel input dikunci, versi tersimpan',1,'Bulanan'],
  ['Hasil spreadsheet direview orang lain dan dicocokkan ke sumber',1,'Bulanan'],
  ['Akses folder spreadsheet dibatasi',0,'Kuartalan']]}
];
var FREQ={'Tahunan':'1','Kuartalan':'2','Bulanan':'2 sampai 5','Mingguan':'5 sampai 15','Harian':'20 sampai 40','Berulang per hari':'25 sampai 60','Saat terjadi':'25 atau seluruh populasi bila kurang dari 25'};
var IPE=['Umur piutang (aging)','Daftar aset tetap dan penyusutan','Mutasi dan saldo persediaan','Daftar utang dan jatuh tempo','Register gaji','Laporan penjualan per pelanggan','Laporan pendapatan SIMRS / ERP'];
var S;
function blank(){return {app:[{n:'',t:'Aplikasi akuntansi',h:'Cloud',r:'Ya'}],ctl:{},ipe:{},def:[],euc:true};}
var W;
function load(){try{W=JSON.parse(localStorage.getItem(KEY))}catch(e){W=null}
 if(!W||!W.items){W={cur:'e1',items:{e1:{n:'Engagement 1',d:(W&&W.app)?W:blank()}}}}S=W.items[W.cur].d}
function save(){W.items[W.cur].d=S;W.items[W.cur].u=Date.now();try{localStorage.setItem(KEY,JSON.stringify(W))}catch(e){}var t=g('itg-saved');if(t){t.textContent='Tersimpan otomatis '+new Date().toLocaleTimeString('id-ID',{hour:'2-digit',minute:'2-digit'})}}
function engHtml(){return Object.keys(W.items).map(function(k){return '<option value="'+k+'"'+(k===W.cur?' selected':'')+'>'+esc(W.items[k].n)+'</option>'}).join('')}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function g(id){return document.getElementById(id)}
function cs(d,i){var k=d.k+i;return S.ctl[k]||(S.ctl[k]={s:'',t:'Belum',n:''})}
function dom(){return D.filter(function(d){return !d.opt||S.euc})}
function rate(d){var dfc=0,key=0,miss=0,part=0,done=0,unt=0;d.c.forEach(function(c,i){var x=cs(d,i);if(x.s==='Tidak ada'){miss++;if(c[1])key++}if(x.s==='Sebagian')part++;if(x.t==='Ada pengecualian'){dfc++;if(c[1])key++}if(x.s)done++;if(c[1]&&x.s==='Ada dan berjalan'&&x.t!=='Efektif')unt++});
 var r='Belum dinilai';if(done){r=(key>=2||miss+dfc>=3)?'Tinggi':(key||miss||dfc||part)?'Sedang':(done<d.c.length?'Belum lengkap':(unt?'Sedang':'Rendah'))}return {r:r,dfc:dfc+miss,part:part,done:done,n:d.c.length,unt:unt}}
var COL={'Tinggi':'#e5484d','Sedang':'#f5c542','Rendah':'#30a46c','Belum dinilai':'#666','Belum lengkap':'#8a93a6'};
function appsHtml(){return S.app.map(function(a,i){return '<tr><td><input data-a="'+i+'" data-f="n" value="'+esc(a.n)+'" placeholder="Nama sistem, mis. Accurate, SAP, SIMRS"/></td>'+
 '<td>'+sel('data-a="'+i+'" data-f="t"',['Aplikasi akuntansi','ERP','SIMRS / sistem industri','Payroll','Internet banking','Excel / spreadsheet'],a.t)+'</td>'+
 '<td>'+sel('data-a="'+i+'" data-f="h"',['Cloud','On-premise','Vendor / SaaS'],a.h)+'</td>'+
 '<td>'+sel('data-a="'+i+'" data-f="r"',['Ya','Tidak'],a.r)+'</td><td><button type="button" class="x" data-del="'+i+'" aria-label="Hapus baris">&times;</button></td></tr>'}).join('')}
function sel(attr,opts,v){return '<select '+attr+'>'+opts.map(function(o){return '<option'+(o===v?' selected':'')+'>'+esc(o)+'</option>'}).join('')+'</select>'}
function domHtml(){return dom().map(function(d){var R=rate(d);return '<details class="dm" open><summary><svg viewBox="0 0 24 24"><path d="'+d.ic+'"/></svg><b>'+d.k+'</b><span>'+esc(d.n)+'</span><i style="background:'+COL[R.r]+'">'+R.r+'</i><em>'+R.done+'/'+R.n+'</em></summary>'+
 '<div class="tw"><table class="ct"><thead><tr><th>Kontrol</th><th>Frekuensi</th><th>Sampel uji</th><th>Status</th><th>Hasil uji</th><th>Catatan</th></tr></thead><tbody>'+
 d.c.map(function(c,i){var x=cs(d,i);return '<tr class="'+(x.s==='Tidak ada'||x.t==='Ada pengecualian'?'bad':x.s==='Sebagian'?'mid':x.t==='Efektif'?'ok':'')+'"><td>'+(c[1]?'<u title="Kontrol kunci">K</u> ':'')+esc(c[0])+'<small>'+d.k+'-'+(i+1)+'</small></td><td>'+esc(c[2])+'</td><td>'+esc(FREQ[c[2]])+'</td>'+
  '<td>'+sel('data-c="'+d.k+i+'" data-f="s"',['','Ada dan berjalan','Sebagian','Tidak ada'],x.s)+'</td><td>'+sel('data-c="'+d.k+i+'" data-f="t"',['Belum','Efektif','Ada pengecualian'],x.t)+'</td>'+
  '<td><input data-c="'+d.k+i+'" data-f="n" value="'+esc(x.n)+'" placeholder="Bukti, nama file, temuan"/></td></tr>'}).join('')+'</tbody></table></div></details>'}).join('')}
function ipeHtml(){return IPE.map(function(t,i){var x=S.ipe[i]||{};return '<label class="ip"><span>'+esc(t)+'</span>'+
 '<span><input type="checkbox" data-i="'+i+'" data-f="u"'+(x.u?' checked':'')+'/> dipakai audit</span><span><input type="checkbox" data-i="'+i+'" data-f="k"'+(x.k?' checked':'')+'/> uji kelengkapan</span><span><input type="checkbox" data-i="'+i+'" data-f="a"'+(x.a?' checked':'')+'/> uji akurasi</span></label>'}).join('')}
function concl(){var rs=dom().map(rate),done=rs.filter(function(r){return r.done}).length;
 if(!done)return {c:'#666',t:'Isi status kontrol untuk melihat kesimpulan.',d:''};
 var hi=rs.filter(function(r){return r.r==='Tinggi'}).length,md=rs.filter(function(r){return r.r==='Sedang'}).length;
 var tot=rs.reduce(function(a,r){return a+r.n},0),dn=rs.reduce(function(a,r){return a+r.done},0),un=rs.reduce(function(a,r){return a+r.unt},0);
 if(!hi&&!md&&dn<tot)return {c:COL['Belum lengkap'],t:'Penilaian belum lengkap.',d:dn+' dari '+tot+' kontrol sudah dinilai. Kesimpulan mengandalkan ITGC baru bisa diambil setelah semua kontrol dinilai dan kontrol kunci diuji.'};
 var relApp=S.app.filter(function(a){return a.r==='Ya'&&a.t!=='Excel / spreadsheet'}).length;
 var ipeGap=IPE.filter(function(t,i){var x=S.ipe[i]||{};return x.u&&!(x.k&&x.a)}).length;
 var o;if(hi)o={c:COL.Tinggi,t:'Tidak mengandalkan ITGC.',d:'Risiko pengendalian (CR) untuk asersi yang bergantung pada sistem dinilai Maksimal di B-8. Pendekatan substantif penuh, uji langsung kelengkapan dan akurasi laporan sistem (IPE), dan perluas saringan jurnal X-2 (jurnal di luar jam kerja, user tidak lazim, angka bulat).'};
 else if(md)o={c:COL.Sedang,t:'Mengandalkan sebagian.',d:(un?un+' kontrol kunci belum diuji efektivitas operasinya. ':'')+'Kontrol otomatis hanya diandalkan di domain berisiko Rendah. Untuk domain Sedang tambahkan uji langsung atas IPE dan pertimbangkan sampel substantif yang lebih besar. CR di B-8 paling rendah Sedang untuk asersi terkait.'};
 else o={c:COL.Rendah,t:'ITGC dapat diandalkan.',d:'Kontrol aplikasi otomatis dan laporan sistem dapat dipakai sebagai bukti, dengan syarat uji efektivitas operasi selesai untuk seluruh periode. CR di B-8 dapat dinilai Rendah untuk asersi yang didukung kontrol otomatis.'};
 if(!relApp)o.d+=' Tidak ada sistem selain spreadsheet yang relevan: fokus ke kontrol spreadsheet (EUC) dan uji langsung angka.';
 if(ipeGap)o.d+=' Ada '+ipeGap+' laporan sistem dipakai audit tanpa uji kelengkapan dan akurasi lengkap.';
 return o}
function defs(){var L=[];dom().forEach(function(d){d.c.forEach(function(c,i){var x=cs(d,i);if(x.s==='Tidak ada'||x.t==='Ada pengecualian')L.push([d.k+'-'+(i+1),c[0],c[1]?'Defisiensi signifikan (kontrol kunci)':'Defisiensi',x.n])})});return L}
function summ(){var o=concl(),rs=dom().map(function(d){return [d,rate(d)]});
 g('itg-sum').innerHTML='<div class="hm">'+rs.map(function(p){return '<div style="--c:'+COL[p[1].r]+'"><b>'+p[0].k+'</b><span>'+esc(p[0].n)+'</span><i>'+p[1].r+'</i><em>'+p[1].dfc+' defisiensi</em></div>'}).join('')+'</div>'+
 '<div class="cc" style="border-color:'+o.c+'"><b>'+esc(o.t)+'</b><p>'+esc(o.d)+'</p></div>'+
 (function(){var L=defs();return L.length?'<h4>Ringkasan Defisiensi (SA 265)</h4><div class="tw"><table class="ct"><thead><tr><th>Ref</th><th>Kontrol</th><th>Klasifikasi awal</th><th>Catatan</th></tr></thead><tbody>'+L.map(function(r){return '<tr class="bad"><td>'+r[0]+'</td><td>'+esc(r[1])+'</td><td>'+r[2]+'</td><td>'+esc(r[3])+'</td></tr>'}).join('')+'</tbody></table></div><p class="nt">Klasifikasi akhir (defisiensi, defisiensi signifikan, kelemahan material) diputuskan partner setelah menimbang kontrol pengganti. Defisiensi signifikan dikomunikasikan tertulis ke TCWG.</p>':''})();
 var txt='Halo Tim FA Indonesia, saya memakai modul ITGC Saturn. Kesimpulan: '+o.t+' Domain: '+rs.map(function(p){return p[0].k+' '+p[1].r}).join(', ')+'. Saya minta kertas kerja ITGC lengkap (B-6I).';
 g('itg-wa').href=WA+encodeURIComponent(txt)}
function render(){g('itg-eng').innerHTML=engHtml();g('itg-apps').innerHTML=appsHtml();g('itg-dom').innerHTML=domHtml();g('itg-ipe').innerHTML=ipeHtml();g('itg-euc').checked=!!S.euc;summ()}
function on(e){var t=e.target,f=t.getAttribute('data-f');
 if(t.id==='itg-eng'){save();W.cur=t.value;S=W.items[W.cur].d;save();render();return}
 if(t.id==='itg-euc'){S.euc=t.checked;save();render();return}
 if(t.hasAttribute('data-a')){S.app[+t.getAttribute('data-a')][f]=t.value;save();summ();return}
 if(t.hasAttribute('data-c')){var k=t.getAttribute('data-c');S.ctl[k]=S.ctl[k]||{s:'',t:'Belum',n:''};S.ctl[k][f]=t.value;save();if(f!=='n'){var op=[].map.call(document.querySelectorAll('#itg-dom details'),function(x){return x.open});render();[].forEach.call(document.querySelectorAll('#itg-dom details'),function(x,i){x.open=op[i]})}else summ();return}
 if(t.hasAttribute('data-i')){var i=+t.getAttribute('data-i');S.ipe[i]=S.ipe[i]||{};S.ipe[i][f]=t.checked;save();summ()}}
function demo(){S=W.items[W.cur].d=blank();S.app=[{n:'Aplikasi akuntansi cloud',t:'Aplikasi akuntansi',h:'Cloud',r:'Ya'},{n:'Internet banking',t:'Internet banking',h:'Vendor / SaaS',r:'Ya'},{n:'Rekap penjualan Excel',t:'Excel / spreadsheet',h:'On-premise',r:'Ya'}];
 var pick=['Ada dan berjalan','Ada dan berjalan','Sebagian','Ada dan berjalan','Tidak ada','Ada dan berjalan','Ada dan berjalan','Sebagian'];
 D.forEach(function(d){d.c.forEach(function(c,i){var s=pick[(i+d.k.length)%pick.length];S.ctl[d.k+i]={s:s,t:s==='Ada dan berjalan'?((i+d.k.length)%5===0?'Ada pengecualian':'Efektif'):'Belum',n:s==='Tidak ada'?'Data dummy: belum ada bukti':''}})});
 S.ipe={0:{u:1,k:1,a:1},1:{u:1,k:1,a:0},2:{u:1}};save();render()}
function init(){if(!g('itg'))return;load();render();var r=g('itg');r.addEventListener('change',on);r.addEventListener('input',function(e){if(e.target.getAttribute('data-f')==='n')on(e)});
 r.addEventListener('click',function(e){var t=e.target;if(t.hasAttribute('data-del')){S.app.splice(+t.getAttribute('data-del'),1);if(!S.app.length)S.app=blank().app;save();render()}
  if(t.id==='itg-add'){S.app.push({n:'',t:'Aplikasi akuntansi',h:'Cloud',r:'Ya'});save();render()}
  if(t.id==='itg-new'){var n=prompt('Nama klien / engagement baru','Engagement '+(Object.keys(W.items).length+1));if(n){save();var id='e'+Date.now();W.items[id]={n:n.slice(0,60),d:blank()};W.cur=id;S=W.items[id].d;save();render()}}
  if(t.id==='itg-ren'){var m=prompt('Ganti nama engagement',W.items[W.cur].n);if(m){W.items[W.cur].n=m.slice(0,60);save();render()}}
  if(t.id==='itg-demo')demo();if(t.id==='itg-reset'&&confirm('Kosongkan isian engagement ini?')){S=W.items[W.cur].d=blank();save();render()}})}
if(document.readyState!=='loading')init();else document.addEventListener('DOMContentLoaded',init);
})();
