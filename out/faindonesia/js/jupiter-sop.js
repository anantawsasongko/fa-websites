/* Jupiter by FA Indonesia: Generator SOP dan Sistem Informasi Akuntansi. Dibuat fa_peta_apps_20261216.py. Data tersimpan di browser. */
(function(){
var KEY='fa_jupiter_sop_v1',WA='https://wa.me/6282245260121?text=';
// peran: kode -> [nama besar, nama kecil]
var RL={sal:['Staf Penjualan','Admin Operasional'],gud:['Staf Gudang','Admin Operasional'],beli:['Staf Pembelian','Admin Operasional'],
 kas:['Kasir','Admin Keuangan'],akt:['Staf Akuntansi','Admin Keuangan'],spv:['Supervisor Akuntansi','Admin Keuangan'],
 mgr:['Manajer Keuangan','Pemilik / Direktur'],dir:['Direktur','Pemilik / Direktur'],hr:['Staf HR','Admin Keuangan'],
 usr:['Pengguna / Kepala Bagian','Admin Operasional'],prj:['Manajer Proyek','Pemilik / Direktur'],adm:['Petugas Admisi dan Billing','Admin Operasional'],
 kod:['Koder dan Verifikator Klaim','Admin Operasional'],prg:['Manajer Program','Pemilik / Direktur'],tax:['Staf Pajak','Admin Keuangan']};
// proses: k, n, std, akun, kpi, lap, langkah [peran, aktivitas, dokumen, kontrol(1/0)]
var P=[
{k:'JUAL',n:'Penjualan dan Piutang',std:'PSAK 72 / SAK EP Bab 23 / SAK EMKM; PSAK 71 untuk cadangan kerugian',ak:['1-1300 Piutang Usaha','1-1390 Cadangan Kerugian Piutang','4-1000 Pendapatan Usaha','2-1410 PPN Keluaran','5-1000 Harga Pokok Penjualan'],
 kpi:['Umur rata-rata piutang (DSO)','Piutang lewat 90 hari terhadap total piutang','Selisih kartu piutang dan buku besar = 0'],lap:['Laporan penjualan per pelanggan','Umur piutang (aging)','Kartu piutang'],
 s:[['sal','Terima pesanan dan cek batas kredit pelanggan','Sales Order',1],['mgr','Setujui pesanan yang melewati batas kredit','Sales Order bertanda tangan',1],['gud','Siapkan dan kirim barang, pelanggan tanda tangan terima','Surat Jalan',0],
  ['akt','Terbitkan faktur dan faktur pajak sesuai Surat Jalan','Faktur, e-Faktur',1],['akt','Catat jurnal piutang dan pendapatan','Jurnal penjualan',0],['kas','Terima pelunasan lewat rekening perusahaan','Bukti transfer, mutasi bank',0],
  ['akt','Cocokkan kartu piutang ke buku besar dan susun aging tiap bulan','Rekonsiliasi piutang',1],['mgr','Review aging dan cadangan kerugian piutang','Memo cadangan',1],['dir','Setujui penghapusan piutang','Memo penghapusan',1]]},
{k:'BELI',n:'Pembelian dan Utang',std:'PSAK 202 / SAK EMKM (persediaan, biaya); PSAK 71 untuk liabilitas keuangan',ak:['2-1100 Utang Usaha','1-1410 PPN Masukan','1-1500 Persediaan','6-1000 Beban Operasional'],
 kpi:['Pembelian tanpa PO = 0','Selisih konfirmasi pemasok','Ketepatan bayar sesuai jatuh tempo'],lap:['Daftar utang dan jatuh tempo','Rekap pembelian per pemasok'],
 s:[['usr','Ajukan permintaan pembelian','Purchase Request',0],['mgr','Setujui permintaan sesuai anggaran','Purchase Request bertanda tangan',1],['beli','Bandingkan penawaran pemasok untuk nilai di atas batas, terbitkan PO','Purchase Order, perbandingan harga',1],
  ['gud','Terima dan periksa barang','Bukti Penerimaan Barang',0],['akt','Cocokkan PO, bukti terima, dan tagihan (three way match)','Tagihan pemasok',1],['akt','Catat utang','Jurnal pembelian',0],
  ['mgr','Susun jadwal pembayaran','Daftar rencana bayar',0],['dir','Setujui pembayaran (maker dan checker di internet banking)','Otorisasi bank',1],['akt','Rekonsiliasi utang ke pernyataan pemasok','Rekonsiliasi utang',1]]},
{k:'KAS',n:'Kas dan Bank',std:'PSAK 207 (arus kas) / SAK EMKM',ak:['1-1100 Kas Kecil','1-1200 Bank','8-1000 Pendapatan Bunga','9-1000 Beban Administrasi Bank'],
 kpi:['Rekonsiliasi bank selesai paling lambat hari ke-5','Pos rekonsiliasi lewat 30 hari','Selisih kas opname'],lap:['Rekonsiliasi bank','Laporan kas harian','Proyeksi arus kas 13 minggu'],
 s:[['kas','Kelola kas kecil sistem imprest dengan batas saldo','Bukti kas keluar',0],['kas','Setor seluruh penerimaan tunai paling lambat hari kerja berikutnya','Slip setoran',1],
  ['akt','Siapkan pembayaran dengan bukti pendukung lengkap','Voucher pembayaran',0],['mgr','Periksa dan setujui voucher','Voucher bertanda tangan',1],['akt','Rekonsiliasi bank bulanan oleh orang yang tidak memegang kas','Rekonsiliasi bank',1],
  ['mgr','Review rekonsiliasi bank dan pos lama','Rekonsiliasi bertanda tangan',1],['spv','Kas opname mendadak','Berita acara kas opname',1]]},
{k:'SEDIA',n:'Persediaan',std:'PSAK 202 / SAK EP Bab 13 / SAK EMKM',ak:['1-1500 Persediaan','1-1590 Penyisihan Penurunan Nilai Persediaan','5-1000 Harga Pokok Penjualan'],
 kpi:['Selisih stock opname','Perputaran persediaan','Barang lambat bergerak lebih dari 180 hari'],lap:['Kartu stok','Mutasi persediaan','Berita acara stock opname'],
 s:[['gud','Terima barang hanya dengan PO','Bukti Penerimaan Barang',1],['gud','Keluarkan barang dengan permintaan yang disetujui','Bon permintaan barang',1],['akt','Catat mutasi di kartu stok dan sistem','Kartu stok',0],
  ['akt','Hitung harga pokok (FIFO atau rata-rata) secara konsisten','Kertas kerja HPP',0],['spv','Stock opname berkala bersama pihak di luar gudang','Berita acara stock opname',1],
  ['mgr','Setujui penyesuaian selisih opname','Memo penyesuaian',1],['mgr','Uji nilai realisasi neto dan barang lambat bergerak','Kertas kerja NRV',1]]},
{k:'ASET',n:'Aset Tetap',std:'PSAK 216 / SAK EP Bab 16 / SAK EMKM; PSAK 236 penurunan nilai',ak:['1-2000 Aset Tetap','1-2900 Akumulasi Penyusutan','6-5000 Beban Penyusutan','7-1000 Laba Rugi Pelepasan Aset'],
 kpi:['Aset tanpa kode atau label = 0','Selisih register aset dan buku besar = 0','Inventarisasi fisik selesai tiap tahun'],lap:['Register aset tetap','Jadwal penyusutan','Berita acara inventarisasi'],
 s:[['usr','Ajukan belanja modal dengan justifikasi','Usulan capex',0],['dir','Setujui belanja modal sesuai anggaran','Persetujuan capex',1],['akt','Kapitalisasi sesuai batas kapitalisasi dan kebijakan','Kertas kerja kapitalisasi',1],
  ['akt','Beri kode, label, dan catat di register aset','Register aset',0],['akt','Hitung penyusutan bulanan','Jadwal penyusutan',0],['spv','Inventarisasi fisik tahunan','Berita acara inventarisasi',1],
  ['dir','Setujui pelepasan atau penghapusan aset','Memo pelepasan',1],['mgr','Review indikasi penurunan nilai','Memo penurunan nilai',0]]},
{k:'GAJI',n:'Penggajian',std:'PSAK 219 imbalan kerja; PPh 21 TER; BPJS',ak:['6-2000 Beban Gaji dan Tunjangan','2-1300 Utang PPh 21','2-1350 Utang BPJS','2-2000 Liabilitas Imbalan Kerja'],
 kpi:['Gaji dibayar tepat tanggal','Selisih register gaji dan transfer = 0','Karyawan fiktif = 0'],lap:['Register gaji','Rekap PPh 21 dan BPJS','Daftar karyawan aktif'],
 s:[['hr','Kelola data induk karyawan dan perubahan gaji','Formulir perubahan data',0],['dir','Setujui karyawan baru dan perubahan gaji','SK atau memo persetujuan',1],['hr','Rekap kehadiran dan lembur','Rekap absensi',0],
  ['akt','Hitung gaji, PPh 21 TER, dan BPJS','Register gaji',0],['mgr','Review register gaji terhadap bulan lalu','Register bertanda tangan',1],['dir','Setujui transfer gaji','Otorisasi bank',1],
  ['akt','Catat jurnal gaji dan setor potongan','Jurnal gaji, bukti setor',0],['akt','Cocokkan daftar karyawan di payroll ke data HR tiap kuartal','Rekonsiliasi karyawan',1]]},
{k:'TUTUP',n:'Tutup Buku Bulanan',std:'PSAK 201 penyajian LK / SAK EP / SAK EMKM',ak:['Seluruh akun neraca dan laba rugi'],
 kpi:['LK bulanan terbit paling lambat hari ke-10','Jurnal manual tanpa persetujuan = 0','Akun neraca tanpa rekonsiliasi = 0'],lap:['Neraca saldo','Laporan keuangan bulanan','Analisis fluktuasi'],
 s:[['akt','Pastikan cut off penjualan dan pembelian','Daftar cut off',1],['akt','Catat akrual, beban dibayar di muka, dan penyusutan','Jurnal penyesuaian',0],['akt','Rekonsiliasi bank, piutang, utang, persediaan','Paket rekonsiliasi',1],
  ['spv','Review dan setujui jurnal manual','Daftar jurnal manual',1],['akt','Susun neraca saldo dan laporan keuangan','Neraca saldo, LK',0],['mgr','Analisis fluktuasi bulan ini terhadap bulan lalu dan anggaran','Analisis fluktuasi',1],
  ['dir','Setujui laporan keuangan bulanan','LK bertanda tangan',1],['akt','Kunci periode di sistem','Log kunci periode',1]]},
{k:'PAJAK',n:'Kepatuhan Pajak',std:'UU PPh, UU PPN, PMK terkait; PSAK 212 pajak penghasilan',ak:['2-1300 Utang Pajak','1-1410 PPN Masukan','2-1410 PPN Keluaran','2-1500 Liabilitas Pajak Tangguhan'],
 kpi:['SPT masa terlapor tepat waktu','Selisih PPN keluaran dan pendapatan','Sanksi pajak = 0'],lap:['Rekap PPN','Rekap PPh potput','Rekonsiliasi fiskal'],
 s:[['tax','Rekap faktur keluaran dan masukan dari e-Faktur','Rekap PPN',0],['tax','Cocokkan PPN keluaran ke pendapatan buku besar','Ekualisasi PPN',1],['tax','Hitung PPh potput dan buat bukti potong','Bukti potong',0],
  ['mgr','Review SPT masa sebelum lapor','SPT masa',1],['tax','Setor dan lapor sebelum jatuh tempo','Bukti setor dan lapor',0],['tax','Susun rekonsiliasi fiskal dan pajak tangguhan','Kertas kerja fiskal',0],['dir','Setujui SPT Tahunan','SPT Tahunan',1]]},
{k:'PROYEK',n:'Kontrak dan Proyek',std:'PSAK 72 pendapatan sepanjang waktu (metode input atau output)',ak:['1-1350 Aset Kontrak','2-1600 Liabilitas Kontrak','1-1360 Piutang Retensi','5-2000 Biaya Proyek'],
 kpi:['Margin proyek aktual terhadap RAB','Tagihan termin tertunda','Proyek merugi teridentifikasi dini'],lap:['Laporan biaya per proyek','Progres fisik dan keuangan','Jadwal termin dan retensi'],
 s:[['prj','Susun RAB dan anggaran per kode proyek','RAB',0],['dir','Setujui kontrak dan RAB','Kontrak, RAB disetujui',1],['akt','Catat biaya ke kode proyek','Jurnal biaya proyek',1],
  ['prj','Ukur progres (opname) bersama pemberi kerja','Berita acara progres',1],['akt','Hitung pendapatan sesuai progres dan aset atau liabilitas kontrak','Kertas kerja PSAK 72',0],
  ['akt','Terbitkan tagihan termin dan catat retensi','Invoice termin',0],['mgr','Review margin dan estimasi biaya sampai selesai','Laporan proyek bulanan',1]]},
{k:'PASIEN',n:'Pendapatan Layanan Pasien',std:'PSAK 72; ketentuan INA-CBG dan BPJS Kesehatan',ak:['1-1310 Piutang Pasien Umum','1-1320 Piutang Klaim BPJS','4-1100 Pendapatan Rawat Jalan','4-1200 Pendapatan Rawat Inap'],
 kpi:['Klaim pending dan dispute','Hari klaim sampai bayar','Selisih pendapatan SIMRS dan buku besar = 0'],lap:['Rekap pendapatan per unit','Status klaim BPJS','Umur piutang penjamin'],
 s:[['adm','Registrasi pasien dan penjamin','Data registrasi SIMRS',0],['adm','Catat tindakan dan obat di SIMRS','Order dan resep',0],['adm','Tutup billing saat pulang','Rincian tagihan',1],
  ['kod','Verifikasi resume medis dan koding INA-CBG','Lembar koding',1],['kod','Ajukan klaim dan pantau pending','Berkas klaim',0],['akt','Cocokkan pendapatan SIMRS ke buku besar tiap bulan','Rekonsiliasi pendapatan',1],['mgr','Review klaim pending dan cadangan','Laporan klaim',1]]},
{k:'DANA',n:'Penerimaan dan Penyaluran Dana',std:'ISAK 335 entitas berorientasi nonlaba',ak:['3-1000 Aset Neto Tanpa Pembatasan','3-2000 Aset Neto Dengan Pembatasan','4-3000 Pendapatan Donasi','6-7000 Beban Program'],
 kpi:['Dana terikat terpakai sesuai tujuan','Laporan ke donatur tepat waktu'],lap:['Laporan penghasilan komprehensif','Laporan perubahan aset neto','Laporan per program'],
 s:[['kas','Terima donasi ke rekening yayasan dan beri tanda terima','Tanda terima donasi',1],['akt','Klasifikasikan dana terikat atau tidak terikat','Register donasi',1],['prg','Ajukan penyaluran sesuai program','Proposal program',0],
  ['dir','Setujui penyaluran','Persetujuan pengurus',1],['akt','Catat beban program dan pelepasan pembatasan','Jurnal program',0],['prg','Laporkan pemakaian dana ke donatur','Laporan donatur',0]]}
];
var IND={dagang:['Dagang / Distributor',['JUAL','BELI','KAS','SEDIA','ASET','GAJI','TUTUP','PAJAK']],jasa:['Jasa',['JUAL','BELI','KAS','ASET','GAJI','TUTUP','PAJAK']],
 manuf:['Manufaktur',['JUAL','BELI','KAS','SEDIA','ASET','GAJI','TUTUP','PAJAK']],kontr:['Kontraktor',['PROYEK','BELI','KAS','ASET','GAJI','TUTUP','PAJAK']],
 rs:['Rumah Sakit / Klinik',['PASIEN','BELI','KAS','SEDIA','ASET','GAJI','TUTUP','PAJAK']],yay:['Yayasan / Nirlaba',['DANA','BELI','KAS','ASET','GAJI','TUTUP']]};
var S,CUR='';
function blank(){return {co:'',ind:'dagang',sk:'b',sys:'Aplikasi akuntansi',sel:IND.dagang[1].slice()}}
function load(){try{S=JSON.parse(localStorage.getItem(KEY))||blank()}catch(e){S=blank()}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}var t=g('sop-saved');if(t)t.textContent='Tersimpan otomatis '+new Date().toLocaleTimeString('id-ID',{hour:'2-digit',minute:'2-digit'})}
function g(id){return document.getElementById(id)}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function role(k){return RL[k][S.sk==='k'?1:0]}
function pr(k){for(var i=0;i<P.length;i++)if(P[i].k===k)return P[i]}
function lanes(p){var L=[];p.s.forEach(function(x){var r=role(x[0]);if(L.indexOf(r)<0)L.push(r)});return L}
function flow(p){var L=lanes(p),W=880,lw=150,cw=Math.max(118,(W-lw)/p.s.length),H=L.length*74+20,w=lw+cw*p.s.length+10;
 var o='<svg class="fl" viewBox="0 0 '+w+' '+H+'" role="img" aria-label="Bagan alir '+esc(p.n)+'"><defs><marker id="ah'+p.k+'" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#bbb"/></marker></defs>';
 L.forEach(function(r,i){o+='<rect x="0" y="'+(10+i*74)+'" width="'+w+'" height="74" fill="'+(i%2?'#1b1b1b':'#151515')+'"/><text x="12" y="'+(52+i*74)+'" fill="#ddd" font-size="13" font-weight="600">'+esc(r)+'</text>'});
 var pt=[];p.s.forEach(function(x,i){var li=L.indexOf(role(x[0])),cx=lw+cw*i+cw/2,cy=10+li*74+37;pt.push([cx,cy]);
  var t=x[1].length>34?x[1].slice(0,32)+'…':x[1];var a=t.split(' '),l1='',l2='';a.forEach(function(wd){if((l1+' '+wd).length<=18&&!l2)l1=(l1?l1+' ':'')+wd;else l2=(l2?l2+' ':'')+wd});if(l2.length>19)l2=l2.slice(0,18)+'…';
  o+='<g class="nd" style="animation-delay:'+(i*0.12)+'s"><rect x="'+(cx-cw/2+6)+'" y="'+(cy-27)+'" width="'+(cw-12)+'" height="54" rx="8" fill="'+(x[3]?'#2a2410':'#222')+'" stroke="'+(x[3]?'#E9B949':'#666')+'"/>'+
   '<text x="'+cx+'" y="'+(cy-6)+'" fill="#eee" font-size="11" text-anchor="middle">'+esc(l1)+'</text><text x="'+cx+'" y="'+(cy+9)+'" fill="#eee" font-size="11" text-anchor="middle">'+esc(l2)+'</text>'+
   '<text x="'+(cx-cw/2+12)+'" y="'+(cy-16)+'" fill="#999" font-size="9">'+(i+1)+(x[3]?' · K':'')+'</text></g>'});
 for(var i=1;i<pt.length;i++){var a=pt[i-1],b=pt[i];o+='<path d="M'+(a[0]+cw/2-6)+' '+a[1]+' C '+(a[0]+cw/2+10)+' '+a[1]+', '+(b[0]-cw/2-10)+' '+b[1]+', '+(b[0]-cw/2+6)+' '+b[1]+'" fill="none" stroke="#bbb" stroke-width="1.3" marker-end="url(#ah'+p.k+')"/>'}
 return o+'</svg>'}
function raci(p){var L=lanes(p),appr=S.sk==='k'?['Pemilik / Direktur']:[role('mgr'),role('dir')];
 return '<div class="tw"><table class="st"><thead><tr><th>Aktivitas</th>'+L.map(function(r){return '<th class="c">'+esc(r)+'</th>'}).join('')+'</tr></thead><tbody>'+
 p.s.map(function(x){var me=role(x[0]);return '<tr><td>'+esc(x[1])+'</td>'+L.map(function(r){var v=r===me?'R':(x[3]&&appr.indexOf(r)>=0?'A':(appr.indexOf(r)>=0?'I':''));return '<td class="c"><span class="rc rc'+v+'">'+v+'</span></td>'}).join('')+'</tr>'}).join('')+'</tbody></table></div>'}
function sop(p,no){var co=S.co||'[Nama Perusahaan]',d=new Date().toLocaleDateString('id-ID',{day:'numeric',month:'long',year:'numeric'}),L=lanes(p),ctl=p.s.filter(function(x){return x[3]});
 var comp=S.sk==='k'?'<p class="cp"><b>Kontrol pengganti untuk usaha kecil.</b> Karena satu orang merangkap beberapa peran, pemilik mereview mutasi bank, daftar transaksi, dan laporan bulanan sendiri, dan setiap pembayaran memakai dua tingkat otorisasi di internet banking.</p>':'';
 return '<article class="sop" id="sop-'+p.k+'"><table class="hd"><tr><td rowspan="2" class="lg">'+esc(co)+'</td><td><b>STANDAR PROSEDUR OPERASIONAL</b><br/>'+esc(p.n)+'</td><td>No. SOP-'+p.k+'-01<br/>Revisi 0</td></tr><tr><td>Sistem: '+esc(S.sys)+'</td><td>Berlaku '+d+'</td></tr></table>'+
 '<h4>1. Tujuan</h4><p>Memastikan setiap transaksi '+esc(p.n.toLowerCase())+' di '+esc(co)+' sah, tercatat lengkap dan akurat pada periode yang benar, dan didukung dokumen yang siap diperiksa auditor.</p>'+
 '<h4>2. Ruang Lingkup</h4><p>Berlaku untuk seluruh transaksi '+esc(p.n.toLowerCase())+' mulai dari '+esc(p.s[0][1].toLowerCase())+' sampai '+esc(p.s[p.s.length-1][1].toLowerCase())+'.</p>'+
 '<h4>3. Referensi</h4><p>'+esc(p.std)+'. Kerangka pengendalian internal COSO 2013.</p>'+
 '<h4>4. Peran</h4><ul>'+L.map(function(r){return '<li>'+esc(r)+'</li>'}).join('')+'</ul>'+comp+
 '<h4>5. Prosedur</h4><div class="tw"><table class="st"><thead><tr><th>No</th><th>Aktivitas</th><th>Pelaksana</th><th>Dokumen</th><th class="c">Kontrol</th></tr></thead><tbody>'+
 p.s.map(function(x,i){return '<tr'+(x[3]?' class="k"':'')+'><td>'+(i+1)+'</td><td>'+esc(x[1])+'</td><td>'+esc(role(x[0]))+'</td><td>'+esc(x[2])+'</td><td class="c">'+(x[3]?'K':'')+'</td></tr>'}).join('')+'</tbody></table></div>'+
 '<h4>6. Bagan Alir</h4><div class="tw">'+flow(p)+'</div>'+
 '<h4>7. Matriks RACI</h4>'+raci(p)+'<p class="nt">R = pelaksana, A = penyetuju, I = diinformasikan.</p>'+
 '<h4>8. Titik Kontrol Kunci</h4><ol>'+ctl.map(function(x){return '<li>'+esc(x[1])+' <small>('+esc(role(x[0]))+', bukti: '+esc(x[2])+')</small></li>'}).join('')+'</ol>'+
 '<h4>9. Akun Terkait</h4><p class="ak">'+p.ak.map(esc).join('<br/>')+'</p>'+
 '<h4>10. Laporan dan Ukuran Kinerja</h4><div class="two"><ul>'+p.lap.map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ul><ul>'+p.kpi.map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ul></div>'+
 '<table class="sg"><tr><td>Disusun<br/><br/>'+esc(role('akt'))+'</td><td>Diperiksa<br/><br/>'+esc(role('mgr'))+'</td><td>Disetujui<br/><br/>'+esc(role('dir'))+'</td></tr></table></article>'}
function peta(){var sel=S.sel.map(pr).filter(Boolean),h=Math.max(300,sel.length*44+40);
 var o='<svg class="pm" viewBox="0 0 900 '+h+'" role="img" aria-label="Peta sistem informasi akuntansi">';
 sel.forEach(function(p,i){var y=30+i*44;o+='<g class="nd" style="animation-delay:'+(i*0.08)+'s"><rect x="10" y="'+y+'" width="210" height="34" rx="6" fill="#222" stroke="#777"/><text x="22" y="'+(y+22)+'" fill="#eee" font-size="13">'+esc(p.n)+'</text></g>'+
  '<path class="ln" d="M220 '+(y+17)+' C 300 '+(y+17)+', 300 '+(h/2)+', 380 '+(h/2)+'" fill="none" stroke="#666"/>'});
 var bx=[[380,'Buku Besar','Jurnal dari tiap siklus'],[540,'Neraca Saldo','Ditutup tiap bulan'],[700,'Laporan Keuangan','Neraca, Laba Rugi, Arus Kas, CALK']];
 bx.forEach(function(b,i){o+='<g class="nd" style="animation-delay:'+(0.5+i*0.2)+'s"><rect x="'+b[0]+'" y="'+(h/2-40)+'" width="'+(i===2?190:140)+'" height="80" rx="10" fill="'+(i===2?'#2a2410':'#1d1d1d')+'" stroke="'+(i===2?'#E9B949':'#aaa')+'"/>'+
  '<text x="'+(b[0]+12)+'" y="'+(h/2-8)+'" fill="#fff" font-size="15" font-weight="600">'+b[1]+'</text><text x="'+(b[0]+12)+'" y="'+(h/2+14)+'" fill="#aaa" font-size="10.5">'+b[2]+'</text></g>'+(i<2?'<path d="M'+(b[0]+140)+' '+(h/2)+' H '+(bx[i+1][0])+'" stroke="#bbb" fill="none"/>':'')});
 o+='<text x="700" y="'+(h/2+64)+'" fill="#E9B949" font-size="11">Siap audit: lead schedule dan PBC</text>';
 return o+'</svg>'}
function coa(){var seen={},rows=[];S.sel.map(pr).filter(Boolean).forEach(function(p){p.ak.forEach(function(a){if(!seen[a]&&/^\d/.test(a)){seen[a]=1;rows.push([a.split(' ')[0],a.slice(a.indexOf(' ')+1),p.n])}})});
 rows.sort(function(a,b){return a[0]<b[0]?-1:1});
 return '<div class="tw"><table class="st"><thead><tr><th>Kode</th><th>Nama Akun</th><th>Siklus</th></tr></thead><tbody>'+rows.map(function(r){return '<tr><td>'+r[0]+'</td><td>'+esc(r[1])+'</td><td>'+esc(r[2])+'</td></tr>'}).join('')+'</tbody></table></div>'}
function render(){g('sop-co').value=S.co;g('sop-ind').value=S.ind;g('sop-sk').value=S.sk;g('sop-sys').value=S.sys;
 g('sop-pick').innerHTML=P.map(function(p){return '<label class="pk'+(S.sel.indexOf(p.k)>=0?' on':'')+'"><input type="checkbox" value="'+p.k+'"'+(S.sel.indexOf(p.k)>=0?' checked':'')+'/>'+esc(p.n)+'</label>'}).join('');
 var sel=S.sel.filter(function(k){return pr(k)});if(sel.indexOf(CUR)<0)CUR=sel[0]||'';
 g('sop-tabs').innerHTML=sel.map(function(k){return '<button type="button" data-t="'+k+'" class="'+(k===CUR?'on':'')+'">'+esc(pr(k).n)+'</button>'}).join('');
 g('sop-doc').innerHTML=CUR?sop(pr(CUR)):'<p class="nt">Pilih minimal satu proses.</p>';
 g('sop-map').innerHTML=peta();g('sop-coa').innerHTML=coa();
 var n=sel.reduce(function(a,k){return a+pr(k).s.length},0),c=sel.reduce(function(a,k){return a+pr(k).s.filter(function(x){return x[3]}).length},0);
 g('sop-kpi').innerHTML='<div><b>'+sel.length+'</b><span>SOP</span></div><div><b>'+n+'</b><span>langkah prosedur</span></div><div><b>'+c+'</b><span>titik kontrol</span></div><div><b>'+sel.length+'</b><span>bagan alir dan RACI</span></div>';
 g('sop-wa').href=WA+encodeURIComponent('Halo Tim FA Indonesia, saya memakai Generator SOP Jupiter untuk '+(S.co||'perusahaan saya')+' ('+IND[S.ind][0]+'). Proses: '+sel.map(function(k){return pr(k).n}).join(', ')+'. Saya minta paket SOP dan sistem informasi lengkap dalam file Word.')}
function init(){if(!g('sop'))return;load();
 g('sop-ind').innerHTML=Object.keys(IND).map(function(k){return '<option value="'+k+'">'+IND[k][0]+'</option>'}).join('');render();
 var r=g('sop');r.addEventListener('change',function(e){var t=e.target;
  if(t.id==='sop-ind'){S.ind=t.value;S.sel=IND[t.value][1].slice();CUR=''}
  else if(t.id==='sop-sk')S.sk=t.value;else if(t.id==='sop-sys')S.sys=t.value;
  else if(t.closest&&t.closest('#sop-pick')){var k=t.value,i=S.sel.indexOf(k);if(t.checked&&i<0)S.sel.push(k);if(!t.checked&&i>=0)S.sel.splice(i,1)}
  save();render()});
 g('sop-co').addEventListener('input',function(e){S.co=e.target.value.slice(0,80);save();var y=window.scrollY;g('sop-doc').innerHTML=CUR?sop(pr(CUR)):'';window.scrollTo(0,y)});
 r.addEventListener('click',function(e){var t=e.target.closest('[data-t]');if(t){CUR=t.getAttribute('data-t');render()}
  if(e.target.id==='sop-demo'){S={co:'PT Contoh Dummy Sejahtera',ind:'dagang',sk:'b',sys:'Aplikasi akuntansi',sel:IND.dagang[1].slice()};CUR='';save();render()}})}
if(document.readyState!=='loading')init();else document.addEventListener('DOMContentLoaded',init);
})();
