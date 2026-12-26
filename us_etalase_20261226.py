#!/usr/bin/env python3
"""26 Des 2026 (9): UpdateSAK jadi etalase keahlian FA Indonesia (Bos 21.56: "Update SAK juga. Itu lebih ke showroom keahlian FA").
MENCABUT "US tanpa WA" dan "sebut FA hanya di beranda". Idempoten, --dry. Sesudah seo_ctr_tautan dan ca_wa. JANGAN rerun caus_pisah_20261216.py."""
import re,os,sys,glob,html as H
from urllib.parse import quote
DRY='--dry' in sys.argv; US='out/updatesak/'; NO='6282245260121'; V='20261226g'; FA='https://faindonesia.co.id'
wa=lambda m:f'https://wa.me/{NO}?text='+quote('Halo Pak Ananta, saya dari UpdateSAK. '+m)
A=lambda m,l,k='btn wa26':f'<a class="{k}" href="{wa(m)}" rel="nofollow noopener" target="_blank">{l}</a>'
rd=lambda p:open(p,encoding='utf-8',newline='').read()
# studi kasus: slug, siapa, masalah, pos, sebelum, sesudah, satuan, catatan, topik. Angka dari halaman /materi/ masing-masing (perusahaan dummy).
K=[
('pendapatan-proyek-kontraktor-psak-115','Kontraktor','Pendapatan dicatat dari tagihan','Pendapatan',3500,5800,'Rp juta','PSAK 115','pengakuan pendapatan proyek (PSAK 115)'),
('cadangan-piutang-ecl-distributor','Distributor','Cadangan piutang dipukul rata 1%','Cadangan piutang',125,515,'Rp juta','PSAK 109','cadangan piutang (PSAK 109)'),
('imbalan-kerja-belum-dicatat-penyajian-kembali','Ritel','Pesangon tidak pernah dicatat','Liabilitas imbalan kerja',0,1450,'Rp juta','PSAK 219','imbalan kerja (PSAK 219)'),
('persediaan-usang-dan-cut-off','Elektronik','Barang lambat laku belum diturunkan','Persediaan',9700,9110,'Rp juta','PSAK 202','persediaan dan cut-off (PSAK 202)'),
('covenant-kredit-dilanggar-reklasifikasi','Debitur bank','Covenant dilanggar di akhir tahun','Rasio lancar',1.58,1.32,'kali','PSAK 201','covenant bank dan klasifikasi utang (PSAK 201)'),
('kapitalisasi-bunga-gudang-baru','Pangan','Bunga proyek dibebankan semua','Aset tetap',6000,6270.6,'Rp juta','PSAK 223','kapitalisasi bunga dan aset tetap (PSAK 223)'),
]
KS={'115':0,'109':1,'107':1,'219':2,'208':2,'202':3,'201':4,'210':4,'223':5,'216':5}
KL={'116':'sewa-gudang-dibayar-di-muka-psak-116','212':'rekonsiliasi-fiskal-dan-pajak-tangguhan','224':'calon-emiten-viii-g7-materialitas-pihak-berelasi','232':'calon-emiten-viii-g7-materialitas-pihak-berelasi'}
D0=['Memo dampak ke angka perusahaan Anda','Kertas kerja dan jurnal penyesuaian','Kalimat CALK yang siap diperiksa auditor']
# hasil kerja khas per standar
P={
'118':['Peta akun laba rugi ke kategori baru','Laba rugi 2026 yang disajikan ulang sebagai pembanding','Rekonsiliasi ukuran kinerja manajemen'],
'115':['Perhitungan progres dan aset kontrak per proyek','Provisi kontrak merugi','Kebijakan pendapatan untuk CALK'],
'116':['Register sewa dan uji ruang lingkup','Jadwal aset hak guna dan liabilitas sewa','Jurnal transisi dan pengungkapannya'],
'109':['Matriks provisi dari data gagal bayar perusahaan','Koreksi cadangan dan pajak tangguhannya','Dokumentasi asumsi untuk auditor'],
'219':['Data karyawan yang siap dihitung aktuaris','Mutasi liabilitas dan jurnalnya','Penyajian kembali bila tahun lalu belum dicatat'],
'212':['Rekonsiliasi fiskal yang cocok dengan SPT','Aset dan liabilitas pajak tangguhan','Rekonsiliasi tarif efektif untuk CALK'],
'110':['Peta pengendalian grup','Kertas kerja eliminasi antarperusahaan','Laporan konsolidasian dan kepentingan nonpengendali'],
'103':['Alokasi harga beli ke aset dan liabilitas','Perhitungan goodwill','Neraca gabungan setelah akuisisi'],
'201':['Klasifikasi utang lancar dan jangka panjang','Uji covenant sebelum tutup buku','Struktur laporan yang diminta auditor'],
'202':['Uji umur dan nilai realisasi neto persediaan','Uji cut-off akhir tahun','Penyisihan dan jurnalnya'],
'216':['Register aset tetap per unit','Perhitungan penyusutan ulang','Rekonsiliasi register ke buku besar'],
'223':['Perhitungan bunga yang boleh dikapitalisasi','Tanggal mulai dan berhentinya','Jurnal aset dalam penyelesaian'],
'208':['Uji: kesalahan, estimasi, atau kebijakan','Penyajian kembali angka tahun lalu','Pengungkapan dampaknya per pos'],
'224':['Daftar pihak berelasi yang lengkap','Rincian saldo dan transaksinya','Tabel pengungkapan untuk CALK'],
'237':['Daftar kewajiban dan perkara berjalan','Uji provisi atau kontinjensi','Perhitungan dan pengungkapannya'],
'236':['Penentuan unit penghasil kas','Model nilai pakai','Analisis sensitivitas untuk auditor'],
}
F={'118':'118','109':'109','115':'115','116':'116','117':'117','212':'212','219':'219'}
SA0=['Daftar dokumen per akun sebelum auditor meminta','Rekonsiliasi dan rincian saldo yang cocok ke buku besar','Jawaban tertulis atas pertanyaan auditor']
S={
'505':['Daftar konfirmasi bank, piutang, dan utang','Rekonsiliasi selisih jawaban','Bukti pengganti untuk yang tidak menjawab'],
'501':['Rencana stock opname bersama auditor','Rekonsiliasi hasil hitung ke kartu stok','Daftar perkara dan surat dari penasihat hukum'],
'510':['Bukti saldo awal per akun','Koreksi tahun lalu yang masih terbawa','Penjelasan untuk auditor pengganti'],
'540':['Model perhitungan estimasi','Dasar tiap asumsi','Perbandingan estimasi tahun lalu dengan kenyataan'],
'550':['Daftar pihak berelasi yang lengkap','Rincian saldo dan syarat transaksinya','Tabel pengungkapan untuk CALK'],
'560':['Daftar peristiwa setelah tanggal neraca','Uji: disesuaikan atau diungkapkan','Kalimat pengungkapannya'],
'570':['Proyeksi arus kas 12 bulan','Rencana manajemen beserta buktinya','Kalimat kelangsungan usaha untuk CALK'],
'580':['Daftar hal yang akan dinyatakan manajemen','Bukti pendukung tiap pernyataan','Review draf sebelum direksi tanda tangan'],
'600':['Paket pelaporan anak usaha','Eliminasi antarperusahaan','Jadwal audit grup'],
'700':['Laporan keuangan dan CALK yang siap diuji','Daftar koreksi yang sudah dibereskan','Pendampingan sampai laporan auditor terbit'],
'705':['Bedah alasan opini tahun lalu','Bukti pengganti untuk akun yang dikecualikan','Rencana perbaikan sebelum audit berikutnya'],
'240':['Peta titik rawan di kas, pembelian, dan gaji','Uji transaksi yang tidak wajar','Perbaikan kontrol yang bisa dijalankan'],
'315':['Peta proses bisnis dan titik kontrolnya','Daftar risiko per akun','Dokumen yang membuktikan kontrol berjalan'],
}
LEWAT=re.compile(r'^(ananta-w-sasongko|dosen|jadwal-ujian|frontiers|artikel/(gaji-akuntan|peta-belajar))')   # pelajar, dosen, pelamar: tanpa WA
def isi(u,t):
    """judul, hasil kerja, pesan, label tombol, (link contoh), (link FA)"""
    m=re.match(r'psak/(\d+)/$',u)
    if m:
        n=m[1]; g=P.get(n,['Uji akad dan perlakuan akuntansinya','Jurnal per akad','Pengungkapan syariah untuk CALK'] if n[0]=='4' else D0)
        c=K[KS[n]][0] if n in KS else KL.get(n)
        j='/jasa-konsolidasi-laporan-keuangan-psak-110/' if n in('110','103') else (f'/jasa-implementasi-psak-{F[n]}/' if n in F else '/jasa-implementasi-psak/')
        return f'PSAK {n} di Perusahaan Anda',g,f'Kami perlu bantuan menerapkan PSAK {n}.',f'Tanya PSAK {n}',c,j
    if u.startswith('standar-audit/') and u!='standar-audit/':
        n=u.split('/')[1]; x=n.upper().replace('-',' ') if n!='kerangka-asurans' else 'Kerangka Asurans'
        return ('Auditor Sudah Mulai Bertanya?',S.get(n[3:],SA0) if n.startswith('sa-') else SA0,f'Kami sedang menghadapi audit dan perlu pendampingan ({x}).','Tanya Pendampingan Audit',None,'/jasa-pendampingan-audit/')
    if re.search(r'audit|komite',u): return 'Auditor Sudah Mulai Bertanya?',SA0,'Kami perlu pendampingan menghadapi audit.','Tanya Pendampingan Audit',None,'/jasa-pendampingan-audit/'
    if u.startswith('materi/') and u!='materi/':
        r=next((k for k in K if k[0] in u),None); q=r[8] if r else 'studi kasus '+re.sub('<[^>]+>','',re.search(r'<h1[^>]*>(.*?)</h1>',t,re.S)[1]).strip()
        return 'Kasusnya Mirip dengan Perusahaan Anda?',['Bedah angka dan dokumennya','Koreksi dan jurnal seperti di pembahasan ini','Penjelasan untuk auditor dan bank'],f'Kasus kami mirip dengan {q}.','Tanya Kasus Serupa',None,'/jasa-pendampingan-audit/'
    m=re.search(r'psak-(1\d\d|2\d\d)',u)
    if m and m[1] in P: x=isi(f'psak/{m[1]}/',t); return x
    if re.search(r'unit-cost|activity-based|step-down|anggaran|manajemen-bulanan|ebitda|menganggur',u): return 'Angka Manajemen yang Bisa Dipakai Memutuskan',['Struktur biaya per layanan atau produk','Model perhitungan di Excel yang bisa diulang','Laporan bulanan untuk direksi'],'Kami perlu bantuan akuntansi manajemen atau unit cost.','Tanya Akuntansi Manajemen',None,'/konsultan-manajemen/'
    m=re.match(r'akuntansi-([a-z-]+)/$',u)
    if m:
        n={'umkm':'UMKM','rumah-sakit':'Rumah Sakit','travel-umrah':'Travel Umrah','restoran-cafe':'Restoran dan Cafe'}.get(m[1],m[1].capitalize())
        return f'Pembukuan {n} yang Siap Diperiksa',['Daftar akun yang sesuai usahanya','Kebijakan akuntansi dan contoh jurnal','Laporan keuangan dan CALK'],f'Kami perlu bantuan akuntansi untuk usaha {n.lower() if n!="UMKM" else n}.','Tanya Akuntansi '+n,None,'/jasa-penyusunan-laporan-keuangan/'
    if re.search(r'kovenan|kredit|kur-|investor|investee|saham-preferen|nilai-usaha|viii-g7',u): return 'Laporan Anda Akan Dibaca Bank atau Investor?',['Uji rasio dan covenant','Penyajian pos yang sering dipertanyakan','Penjelasan tertulis untuk analis'],'Laporan keuangan kami akan dibaca bank atau investor.','Tanya Laporan untuk Bank',None,'/pendampingan-pendanaan/'
    if re.search(r'2027|update-psak|update-isak|penomoran|penerapan',u): return 'Berubah Standar, Siapa yang Mengerjakan?',['Daftar standar yang kena ke perusahaan Anda','Perhitungan dampak dan angka pembanding','Kebijakan, jurnal, dan CALK versi baru'],'Kami perlu bantuan menerapkan perubahan SAK.','Tanya Penerapan SAK',None,'/jasa-implementasi-psak/'
    return 'Laporan Keuangan yang Tahan Diperiksa',['Pembukuan dan saldo awal yang dirapikan','Laporan keuangan dan CALK lengkap','Pendampingan saat auditor memeriksa'],'Kami perlu bantuan laporan keuangan dan CALK.','Tanya Laporan Keuangan',None,'/jasa-penyusunan-laporan-keuangan/'
IK=['<path d="M5 4h10l4 4v12H5z M9 12h6 M9 16h6"/>','<path d="M4 5h16v14H4z M4 10h16 M10 5v14"/>','<path d="M5 12.500l4.500 4.500L19 7.500"/>']
def kotak(u,t):
    j,g,m,l,c,f=isi(u,t)
    li=''.join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{IK[i]}</svg><span>{x}</span></li>' for i,x in enumerate(g))
    return f'<!--et26--><section class="et26" aria-label="Dikerjakan tim FA Indonesia"><div class="a"><h2>{j}</h2><p>Hasil kerja yang Anda terima dari tim FA Indonesia:</p><ul>{li}</ul></div><div class="b">{A(m,l)}'+(f'<a href="/materi/{c}/">Lihat contoh pengerjaannya</a>' if c else '')+f'<a href="{FA}{f}">Layanan FA Indonesia</a></div></section><!--/et26-->'
def rp(x,s): return (f'{x:.2f}'.replace('.',',')+'x') if s=='kali' else f'{x:,.0f}'.replace(',','.') if x==int(x) else f'{x:,.1f}'.replace(',','_').replace('.',',').replace('_','.')
def etalase():
    k=''
    for i,(s,w,m,pos,a,b,sat,ps,q) in enumerate(K):
        mx=max(a,b); pc=lambda x:max(2,round(100*x/mx))
        k+=f'''<article style="--i:{i}"><div class="t"><span>{w}</span><a href="/psak/{ps[5:]}/">{ps}</a></div><h3>{m}</h3><div class="n"><span class="p">{pos}{', Rp juta' if sat!='kali' else ''}</span><div class="s"><i style="--w:{pc(a)}%"></i><b>{rp(a,sat)}</b><small>sebelum</small></div><div class="s z"><i style="--w:{pc(b)}%"></i><b>{rp(b,sat)}</b><small>sesudah</small></div></div><div class="c"><a href="/materi/{s}/">Lihat pembahasannya</a>{A('Kasus kami mirip dengan '+q+'.','Kasus saya mirip','w')}</div></article>'''
    return '<!--et26--><section class="etl" id="etalase"><div class="wrap"><div class="h"><h2>Etalase: Angka yang Berubah Setelah Diperiksa</h2><p>Enam masalah umum di laporan keuangan, dibedah tim FA Indonesia sampai jurnal dan kalimat CALK. Nama perusahaan dan angkanya contoh.</p></div><div class="g">'+k+'</div><div class="f"><p><b>56 ringkasan PSAK, 49 ringkasan standar audit, 9 studi kasus.</b> Semuanya disusun tim CA dan CPA FA Indonesia.</p>'+A('Saya mau tanya penerapan standar akuntansi di perusahaan kami.','Bawa Kasus Anda')+'</div></div></section><!--/et26-->'
CSS=re.search(r"CSS='''(.*?)'''",rd('ca_wa_20261226.py'),re.S)[1]
CSS=CSS[:CSS.index('.wa26h{')].replace('#12915a','#0f8452')+'.wa26f{display:none}\n@media(max-width:760px){.wa26f{'+CSS.split('.wa26f{display:flex;')[1].join(['display:flex;',''])
CSS+='''.et26{border:0;padding:0;margin:44px 0 28px;background:#0f241f;color:#fff;border-radius:14px;display:grid;grid-template-columns:minmax(0,1fr) auto;overflow:hidden}.et26 .a{padding:28px 30px}.et26 h2{color:#fff;margin:0 0 6px;font-size:1.45rem;line-height:1.25;border:0;padding:0}.et26 h2:after,.et26 h2:before{display:none!important}.et26 p{margin:0 0 16px;color:#bcd3ca}.et26 ul{list-style:none;margin:0;padding:0;display:grid;gap:11px}.et26 li{display:flex;gap:12px;align-items:flex-start;margin:0;padding:0;line-height:1.45}.et26 li:before{display:none}.et26 li svg{width:21px;height:21px;flex:none;fill:none;stroke:#6fd3a8;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;margin-top:1px}.et26 .b{background:#15332b;padding:28px 26px;display:flex;flex-direction:column;justify-content:center;gap:13px;align-items:flex-start}.et26 .b a:not(.btn){color:#cfe9de;font-size:.94rem;text-underline-offset:3px}.et26 .btn.wa26{background:#0f8452!important;border-color:#0f8452!important}
.etl{background:#0f241f;color:#fff;border:0}.etl .h{max-width:46rem}.etl h2{color:#fff;margin:0 0 12px;font-size:clamp(1.7rem,3.4vw,2.5rem);line-height:1.15}.etl h2:after,.etl h2:before{display:none!important}.etl .h p{color:#bcd3ca;margin:0 0 30px}.etl .g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.etl article{background:#fff;color:#0f241f;border-radius:12px;padding:20px 22px;display:flex;flex-direction:column}.etl .t{display:flex;justify-content:space-between;font-size:.9rem;color:#4f625c}.etl .t a{color:#0b6a42;font-weight:600;text-decoration:none}.etl h3{font-size:1.16rem;line-height:1.3;margin:8px 0 16px;color:#0f241f}.etl .n{margin-top:auto;border-top:1px solid #d9e3df;padding-top:12px}.etl .p{font-size:.86rem;color:#4f625c;display:block;margin-bottom:8px}.etl .s{display:grid;grid-template-columns:minmax(0,1fr) 4.300em 4.300em;gap:10px;align-items:center;padding:4px 0}.etl .s i{height:12px;border-radius:3px;background:#c3d1cb;width:var(--w)}.etl .z i{background:#0f8452}.etl .s b{text-align:right;font-variant-numeric:tabular-nums}.etl .s small{color:#4f625c;font-size:.84rem}.etl .on .s i{animation:et-w .8s calc(.08s*var(--i)) ease-out both}.etl .on .z i{animation-delay:calc(.08s*var(--i) + .35s)}@keyframes et-w{from{width:0}}.etl .c{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:16px;font-size:.93rem}.etl .c a{color:#0f241f}.etl .c .w{color:#0b6a42;font-weight:600}.etl .f{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;margin-top:28px}.etl .f p{margin:0;color:#bcd3ca}.etl .f b{color:#fff}.etl .btn.wa26,.hero .btn.wa26{background:#0f8452!important;border-color:#0f8452!important}
@media(max-width:980px){.etl .g{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:760px){.et26{grid-template-columns:minmax(0,1fr)}.et26 .a{padding:22px 20px}.et26 .b{padding:20px}.et26 .btn{width:100%;justify-content:center;box-sizing:border-box}.etl .g{grid-template-columns:minmax(0,1fr)}.etl .f .btn{width:100%;justify-content:center;box-sizing:border-box}}
@media(prefers-reduced-motion:reduce){.etl .on .s i{animation:none}}
'''
JS=rd('out/cariakuntan/js/wa26.js').split('\n')[0]+"\n(function(){var g=document.querySelector('.etl .g');if(!g||!('IntersectionObserver' in window))return;new IntersectionObserver(function(e,o){if(e[0].isIntersecting){g.classList.add('on');o.disconnect()}},{threshold:.15}).observe(g)})();"
def main():
    n=0; L={}
    def tulis(p,s):
        nonlocal n
        if (rd(p) if os.path.exists(p) else None)!=s:
            n+=1
            if not DRY: open(p,'w',encoding='utf-8',newline='').write(s)
    tulis(US+'css/wa26.css',CSS); tulis(US+'js/wa26.js',JS)
    for p in sorted(glob.glob(US+'**/index.html',recursive=True)):
        u=p[len(US):-10]; t=rd(p)
        t=re.sub(r'<!--(et26|waf26)-->.*?<!--/\1-->\n?','',t,flags=re.S); t=re.sub(r'<link href="/css/wa26\.css[^>]*>','',t)
        t=t.replace('<span>© UpdateSAK, since 2016</span>','<span>© UpdateSAK by FA Indonesia, since 2016</span>')
        if LEWAT.match(u): tulis(p,t); continue
        if u=='':
            m,l='Saya mau tanya penerapan standar akuntansi di perusahaan kami.','Tanya Tim FA Indonesia'
            i=t.index('<section class="rx-s alt" id="mulai-cepat">'); t=t[:i]+etalase()+'\n'+t[i:]
            i=t.index('<div class="cta">',t.index('<section class="hero')) if '<div class="cta">' in t else None; assert i
            i+=len('<div class="cta">'); t=t[:i]+'<!--et26-->'+A(m,l)+'<!--/et26-->'+t[i:]
            t=t.replace('</b><p>Dokumen, pertanyaan, dan temuan yang biasa muncul.</p>','</b><p>Dokumen, pertanyaan, dan temuan yang biasa muncul.</p>')
        else:
            b=kotak(u,t); m,l=isi(u,t)[2:4]
            t=re.sub(r'<aside class="cta-box dark">.*?</aside>\n?','',t,flags=re.S)   # kotak lama tanpa tombol
            if '<nav class="pn">' in t: i=t.rindex('<nav class="pn">')
            elif re.search(r'</div></article>\s*</main>',t): i=[x.start() for x in re.finditer(r'</div></article>\s*</main>',t)][-1]
            else: i=t.rindex('</main>'); b=b.replace('<!--et26-->','<!--et26--><div class="wrap">').replace('<!--/et26-->','</div><!--/et26-->')
            t=t[:i]+b+'\n'+t[i:]
        L[l if not l.startswith('Tanya PSAK') else 'Tanya PSAK']=L.get(l if not l.startswith('Tanya PSAK') else 'Tanya PSAK',0)+1
        t=t.replace('</head>',f'<link href="/css/wa26.css?v={V}" rel="stylesheet"/></head>',1); i=t.rindex('</body>')
        tulis(p,t[:i]+'<!--waf26-->'+A(m,l,'wa26 wa26f')+f'<script defer src="/js/wa26.js?v={V}"></script><!--/waf26-->\n'+t[i:])
    print('US:',n,'file berubah;',L)
main()
