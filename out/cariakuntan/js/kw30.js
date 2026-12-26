/* kw30: countdown deadline, form Pesan Jasa, kuis Cek Wajib Audit (CariAkuntan, 30 Nov 2026) */
(function(){
  var WA='https://wa.me/6282245260121?text=';
  function lead(k){try{if(window.gtag)gtag('event','generate_lead',{method:'whatsapp',kw30:k})}catch(e){}}
  function today(){var n=new Date();return new Date(n.getFullYear(),n.getMonth(),n.getDate()).getTime()}
  function sisa(iso){var p=iso.split('-');var t=new Date(+p[0],+p[1]-1,+p[2]).getTime();return Math.round((t-today())/86400000)}
  /* 1. countdown */
  [].forEach.call(document.querySelectorAll('[data-kw-d]'),function(el){
    var d=sisa(el.getAttribute('data-kw-d')),n=el.querySelector('.kw-n');
    if(d<0&&el.closest('.kw-next')){el.remove();return}
    if(d<0){el.classList.add('kw-past');if(n)n.innerHTML='Lewat';return}
    if(d<=45)el.classList.add('kw-soon');
    if(n)n.innerHTML=(d===0?'Hari ini':d+' <small>hari lagi</small>');
  });
  /* 2. form Pesan Jasa */
  [].forEach.call(document.querySelectorAll('form.kw-form'),function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var g=function(k){var x=f.querySelector('[data-k="'+k+'"]');return x?(x.value||'').trim():''};
      var jasa=g('jasa'),kota=g('kota'),kep=g('kep');
      var m='Halo, saya dari CariAkuntan ('+(f.getAttribute('data-src')||'beranda')+'). Mau pesan jasa: '+(jasa||'belum tahu, tolong arahkan');
      if(kota)m+=', di '+kota;
      if(kep)m+='. Keperluan: '+kep;
      m+='.';
      lead('pesan');
      window.open(WA+encodeURIComponent(m),'_blank','noopener');
    });
  });
  /* 3. kuis Cek Wajib Audit */
  var Q=document.getElementById('kw-kuis');
  if(!Q)return;
  var ans={},res=Q.querySelector('.kw-res');
  var FLOW={pt:['p1','p2','p3','p4','p5','x1'],yayasan:['y1','y2','x1'],koperasi:['x1'],lain:['x1']};
  function qs(id){return Q.querySelector('[data-q="'+id+'"]')}
  function hideAll(){[].forEach.call(Q.querySelectorAll('.kw-q'),function(q){if(q.getAttribute('data-q')!=='bentuk')q.hidden=true});res.hidden=true}
  function next(){
    var b=ans.bentuk;if(!b)return;var fl=FLOW[b];
    for(var i=0;i<fl.length;i++){var id=fl[i];qs(id).hidden=false;if(!(id in ans))return;
      if(b==='pt'&&id!=='x1'&&ans[id]==='ya'){for(var j=i+1;j<fl.length-1;j++)qs(fl[j]).hidden=true;if(!('x1' in ans)){qs('x1').hidden=false;return}break}
      if(b==='yayasan'&&id==='y1'&&ans[id]==='ya'){qs('y2').hidden=true;if(!('x1' in ans)){qs('x1').hidden=false;return}break}
    }
    show();
  }
  var DASAR={p1:'huruf a: menghimpun atau mengelola dana masyarakat',p2:'huruf b: menerbitkan surat pengakuan utang kepada masyarakat',p3:'huruf c dan d: Perseroan Terbuka atau Persero',p4:'huruf e: aset atau peredaran usaha paling sedikit Rp50 miliar',p5:'huruf f: diwajibkan peraturan perundang-undangan'};
  function btn(txt,msg,cls){return '<a class="btn '+(cls||'btn-wa')+' arrow" data-kw30="kuis" href="'+WA+encodeURIComponent(msg)+'" rel="noopener" target="_blank">'+txt+'</a>'}
  function show(){
    var b=ans.bentuk,h='',m='Halo, saya dari CariAkuntan (Cek Wajib Audit). Hasil kuis: ',luar=ans.x1==='ya',w=null;
    if(b==='pt'){['p1','p2','p3','p4','p5'].forEach(function(k){if(!w&&ans[k]==='ya')w=k});
      if(w){h='<h3>PT Anda Wajib Diaudit Akuntan Publik</h3><p>Dasar: Pasal 68 ayat (1) UU 40/2007 tentang Perseroan Terbatas, '+DASAR[w]+'. Bila tidak diaudit, laporan keuangan tidak disahkan RUPS, sehingga laporan tahunan, akta RUPS, dan penyampaian ke SABH ikut tertahan.</p><p>Untuk tahun buku 2026, laporan audited harus siap sebelum RUPS tahunan, paling lambat <b>30 Juni 2027</b>. Auditor sebaiknya sudah ditunjuk sebelum tutup buku 31 Desember supaya bisa hadir saat stock opname dan kas opname.</p>';m+='PT wajib audit ('+DASAR[w]+'). Mau pesan jasa audit untuk tahun buku 2026.'}
      else if(luar){h='<h3>Secara UU PT Belum Wajib, tetapi Tetap Perlu Audit</h3><p>Kriteria Pasal 68 UU PT tidak terpenuhi, tetapi bank, panitia tender, atau investor meminta laporan audited. Untuk keperluan itu audit oleh KAP tetap dibutuhkan, dan biasanya KAP-nya harus memenuhi syarat pihak yang meminta (misalnya kelas rekanan bank).</p>';m+='PT belum wajib audit menurut UU PT, tetapi diminta pihak luar. Mau pesan jasa audit.'}
      else{h='<h3>Belum Wajib Audit</h3><p>Menurut Pasal 68 UU PT, perusahaan Anda belum wajib diaudit. Yang tetap wajib: laporan keuangan untuk lampiran SPT Tahunan Badan (30 April 2027) dan laporan tahunan untuk RUPS (paling lambat 30 Juni 2027) yang lalu disampaikan lewat notaris ke SABH.</p>';m+='PT belum wajib audit. Mau pesan jasa penyusunan laporan keuangan tahun buku 2026.'}}
    else if(b==='yayasan'){w=ans.y1==='ya'?'y1':(ans.y2==='ya'?'y2':null);
      if(w){h='<h3>Yayasan Anda Wajib Diaudit Akuntan Publik</h3><p>Dasar: Pasal 52 UU 16/2001 jo. UU 28/2004 tentang Yayasan, karena '+(w==='y1'?'menerima bantuan Rp500 juta atau lebih dalam satu tahun buku':'kekayaan di luar harta wakaf Rp20 miliar atau lebih')+'. Ikhtisar laporan keuangan juga wajib diumumkan di surat kabar harian berbahasa Indonesia.</p><p>Laporan tahunan yayasan disusun paling lambat 5 bulan setelah tahun buku ditutup, yaitu <b>31 Mei 2027</b> untuk tahun buku 2026.</p>';m+='yayasan wajib audit (Pasal 52 UU Yayasan). Mau pesan jasa audit.'}
      else if(luar){h='<h3>Belum Wajib menurut UU Yayasan, tetapi Pemberi Dana Meminta</h3><p>Pemberi hibah, donor, atau bank sering meminta laporan audited walaupun ambang Pasal 52 belum tercapai. Untuk keperluan itu audit tetap dibutuhkan.</p>';m+='yayasan belum wajib audit, tetapi diminta pemberi dana. Mau pesan jasa audit.'}
      else{h='<h3>Belum Wajib Audit</h3><p>Yayasan tetap wajib menyusun laporan tahunan, termasuk laporan keuangan, paling lambat 31 Mei 2027 dan mengumumkan ikhtisarnya di papan pengumuman kantor yayasan.</p>';m+='yayasan belum wajib audit. Mau pesan jasa penyusunan laporan keuangan.'}}
    else if(b==='koperasi'){h='<h3>Perlu Dicek Sesuai Jenis dan Skala Koperasi</h3><p>Kewajiban audit koperasi diatur peraturan menteri koperasi menurut jenis dan skala usaha, terutama untuk koperasi simpan pinjam. Yang pasti: RAT paling lambat 30 Juni 2027 dan laporan pertanggungjawaban pengurus harus siap sebelum itu.'+(luar?' Karena ada pihak luar yang meminta laporan audited, audit tetap dibutuhkan.':'')+'</p>';m+='koperasi'+(luar?', diminta laporan audited oleh pihak luar':'')+'. Mau dicek kewajiban audit dan RAT.'}
    else{h=luar?'<h3>Tidak Wajib menurut Undang-Undang, tetapi Pihak Luar Meminta</h3><p>CV, firma, dan usaha perorangan tidak punya kewajiban audit umum seperti Pasal 68 UU PT. Bila bank, tender, atau investor meminta laporan audited, audit oleh KAP tetap diperlukan untuk keperluan itu.</p>':'<h3>Tidak Ada Kewajiban Audit Umum</h3><p>CV, firma, dan usaha perorangan tidak terkena Pasal 68 UU PT. Yang tetap wajib: SPT Tahunan (badan 30 April 2027, orang pribadi 31 Maret 2027) dengan laporan keuangan yang rapi.</p>';m+=(luar?'CV/usaha perorangan, diminta laporan audited pihak luar. Mau pesan jasa audit.':'CV/usaha perorangan, tidak wajib audit. Mau pesan jasa penyusunan laporan keuangan.')}
    h+='<div class="kw-act">'+((w||luar)?'<a class="btn btn-wa" href="https://faindonesia.co.id/jasa-pendampingan-audit/#cek-siap">Cek Kesiapan Audit</a><a class="btn btn-line" href="/pendampingan-audit/">Dokumen yang Diminta Auditor</a>':'<a class="btn btn-wa" href="/cek-kebutuhan/">Cek Kebutuhan Jasa</a>')+'<a class="btn btn-line" href="/kalender-kewajiban/">Lihat Kalender 2027</a></div><button class="kw-reset" type="button">Ulangi Kuis</button>';
    res.innerHTML=h;res.hidden=false;
    res.querySelector('.kw-reset').addEventListener('click',function(){ans={};[].forEach.call(Q.querySelectorAll('.kw-opt button'),function(x){x.classList.remove('on')});hideAll()});
    [].forEach.call(res.querySelectorAll('[data-kw30]'),function(a){a.addEventListener('click',function(){lead('kuis')})});
    try{if(window.gtag)gtag('event','kw30_kuis',{hasil:b+(w?'_wajib':(luar?'_diminta':'_tidak'))})}catch(e){}
  }
  Q.addEventListener('click',function(e){
    var t=e.target.closest&&e.target.closest('.kw-opt button');if(!t)return;
    var q=t.closest('.kw-q'),id=q.getAttribute('data-q');
    [].forEach.call(q.querySelectorAll('button'),function(x){x.classList.toggle('on',x===t)});
    if(id==='bentuk'){ans={bentuk:t.getAttribute('data-v')};[].forEach.call(Q.querySelectorAll('.kw-q:not([data-q="bentuk"]) button'),function(x){x.classList.remove('on')});hideAll()}
    else{var fl=FLOW[ans.bentuk]||[],i=fl.indexOf(id);fl.slice(i+1).forEach(function(k){delete ans[k];[].forEach.call(qs(k).querySelectorAll('button'),function(x){x.classList.remove('on')})});ans[id]=t.getAttribute('data-v');res.hidden=true}
    next();
  });
})();
