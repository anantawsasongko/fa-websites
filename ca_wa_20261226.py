#!/usr/bin/env python3
"""26 Des 2026 (8): CariAkuntan mengarah ke WhatsApp (Bos 21.13: "CA lebih arahkan ke WA ya bukan malah cuma ngelist akuntan yang ada di kota terkait").
MENCABUT keputusan 16 Des "CA tanpa WA". JANGAN jalankan caus_pisah_20261216.py lagi (membuang tombol WA).
Idempoten, --dry. Halaman kota dibuat shared/pppk/kota.py (dipanggil dari sini); sisanya di file ini. Jalankan sesudah seo_ctr_tautan."""
import re,os,sys,glob,subprocess
from urllib.parse import quote
DRY='--dry' in sys.argv; CA='out/cariakuntan/'; NO='6282245260121'; V='20261226g'
wa=lambda m:f'https://wa.me/{NO}?text='+quote('Halo Pak Ananta, saya dari CariAkuntan. '+m)
A=lambda m,label,kls='btn btn-wa wa26':f'<a class="{kls}" href="{wa(m)}" rel="nofollow noopener" target="_blank">{label}</a>'
# topik: (pola slug, judul kotak, keterangan, label tombol, pesan)
T=[
('forensik|penipuan|penggelapan|kerugian|investigasi','Perlu Menghitung Kerugian?','Ceritakan kejadiannya dan bukti yang sudah ada. Kami bantu susun langkah pertamanya.','Tanya Perhitungan Kerugian','Saya mau tanya perhitungan kerugian atau audit investigasi.'),
('fractional|cfo','Perlu CFO Paruh Waktu?','Ceritakan ukuran perusahaan dan masalah keuangan yang paling mendesak.','Tanya CFO Paruh Waktu','Saya mau tanya CFO paruh waktu.'),
('unit-cost|konsultan-rumah-sakit','Perlu Menghitung Unit Cost Rumah Sakit?','Sebutkan kelas rumah sakit dan data yang sudah tersedia.','Tanya Unit Cost','Saya mau tanya unit cost atau konsultasi rumah sakit.'),
('kjpp|penilai|agunan','Perlu Penilaian Aset?','Sebutkan jenis aset, lokasi, dan bank atau pihak yang meminta laporannya.','Tanya Penilaian Aset','Saya mau tanya penilaian aset oleh KJPP.'),
('audit|kap-|/kap|opini|auditor|sabh|rups|omzet-50|wtp|ojk-|yayasan|tender|rat-koperasi|koperasi|kdmp|akuntan-publik','Perlu Audit Laporan Keuangan?','Kirim tahun buku, perkiraan omzet, dan siapa yang meminta laporannya. Kami bantu sampai siap diaudit KAP.','Tanya Audit','Kami perlu audit laporan keuangan.'),
('ipo|ihsg|investor|pitching|msci|obligasi','Menyiapkan Investor atau IPO?','Ceritakan target dan tahun buku terakhir yang sudah rapi.','Tanya Persiapan Investor','Saya mau tanya persiapan investor atau IPO.'),
('kredit|bank|kur-|gwm|bpr|plafon|proyeksi','Mau Mengajukan Kredit Bank?','Sebutkan bank tujuan, plafon, dan laporan keuangan yang sudah ada.','Tanya Laporan untuk Bank','Kami perlu laporan keuangan untuk kredit bank.'),
('pajak|coretax|spt|pkp|sp2dk|pmk-|djp|restitusi|lkpm|ppn','Ada Urusan Pajak atau Lapor?','Sebutkan jenis usaha dan surat atau tenggat yang sedang dihadapi.','Tanya Pajak','Saya mau tanya pajak dan pelaporan perusahaan.'),
('','Perlu Laporan Keuangan yang Rapi?','Sebutkan jenis usaha, tahun buku, dan catatan yang sudah ada. Berantakan juga tidak apa-apa.','Tanya Laporan Keuangan','Kami perlu dibantu menyusun laporan keuangan.'),
]
KHUSUS={
'artikel/tanya-jawab':('Pertanyaan Anda Belum Terjawab?','Tulis saja lewat WhatsApp, sekalian sebutkan kota dan jenis usahanya.','Tanya Lewat WhatsApp','Saya mau bertanya.'),
'cek-izin':('Bingung Memilih Kantornya?','Sebutkan kota dan kebutuhannya. Kami bantu cek izin dan kecocokannya.','Tanya Lewat WhatsApp','Saya mau tanya kantor akuntan yang cocok.'),
'kota':('Tidak Perlu Memilih Sendiri','Sebutkan kota dan kebutuhannya. Kami bantu dari menyiapkan data sampai bertemu kantor yang sesuai.','Tanya Lewat WhatsApp','Saya mencari akuntan untuk perusahaan kami.'),
'kalender-kewajiban':('Ada Tenggat yang Mepet?','Sebutkan kewajiban dan tanggalnya. Kami bantu urutkan mana yang harus dikerjakan dulu.','Tanya Tenggat Saya','Saya mau tanya kewajiban lapor perusahaan kami.'),
'artikel':('Belum Ketemu Jawabannya?','Tulis saja lewat WhatsApp, sekalian sebutkan kota dan jenis usahanya.','Tanya Lewat WhatsApp','Saya mau bertanya.'),
}
KHUSUS['cek-kebutuhan']=KHUSUS['cara-kerja']=KHUSUS['screening']=KHUSUS['artikel/tanya-jawab']
LEWAT={'','magang','ananta-w-sasongko','en','zh','hokkien'}
def topik(u):
    if u in KHUSUS: return KHUSUS[u]
    x=u.replace('artikel/','')
    for p,*r in T:
        if re.search(p,x): return r
CSS='''.wa26{display:inline-flex;align-items:center;gap:9px}.wa26:before{content:"";width:19px;height:19px;flex:none;background:currentColor;-webkit-mask:var(--wai) center/contain no-repeat;mask:var(--wai) center/contain no-repeat}
:root{--wai:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 2a10 10 0 0 0-8.6 15L2 22l5.1-1.3A10 10 0 1 0 12 2zm0 18.2a8.200 8.200 0 0 1-4.200-1.150l-.3-.18-3 .78.8-2.930-.2-.3A8.200 8.200 0 1 1 12 20.200zm4.500-6.140c-.25-.12-1.470-.72-1.690-.8-.23-.09-.39-.13-.56.120-.16.25-.64.8-.78.970-.15.16-.29.18-.54.060-.25-.12-1.050-.39-1.990-1.230-.74-.66-1.230-1.470-1.380-1.720-.14-.25-.01-.38.110-.5.110-.110.250-.29.370-.43.120-.15.160-.25.250-.42.080-.16.040-.31-.02-.43-.060-.12-.56-1.340-.76-1.840-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.060-.66.310-.23.250-.86.850-.86 2.070s.89 2.400 1.010 2.560c.120.170 1.750 2.670 4.230 3.740.59.260 1.050.41 1.410.52.590.190 1.130.160 1.560.1.480-.07 1.470-.6 1.670-1.180.210-.58.210-1.070.150-1.180-.060-.1-.23-.16-.48-.29z'/%3E%3C/svg%3E")}
.btn.wa26{background:#0b7a4b!important;color:#fff!important;border-color:#0b7a4b!important;border-radius:8px!important}.btn.wa26:hover{background:#096740!important;filter:none}.rxh .btn.wa26,.hero .btn.wa26{background:#12915a!important;border-color:#12915a!important}.rxh .btn-line{background:transparent!important;color:#fff!important;border:1px solid rgba(255,255,255,.45)!important;border-radius:8px}
.wa26h{margin:24px 0 0}.wa26b{margin:44px 0 0;padding:26px 28px;border-radius:14px;background:#eef6f1;border:1px solid #cfe5d9;display:grid;gap:18px;grid-template-columns:minmax(0,1fr) auto;align-items:center}.wa26b h2,.wa26b h3{margin:0 0 6px;font-size:1.35rem;line-height:1.25;border:0;padding:0}.wa26b h2:after,.wa26b h2:before{display:none}.wa26b p{margin:0;color:#3d4a44;line-height:1.55}.wa26b .r{display:flex;flex-direction:column;gap:10px;align-items:flex-start}.wa26b .r a:not(.btn){font-size:.95rem;color:#0b5a39}
.wa26f{display:none}
@media(max-width:760px){.wa26b{grid-template-columns:minmax(0,1fr);padding:22px 20px}.wa26b .btn{width:100%;justify-content:center;box-sizing:border-box}
.wa26f{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:60;background:#0b7a4b;color:#fff!important;text-decoration:none;font-weight:600;font-size:1rem;justify-content:center;padding:15px 16px calc(15px + env(safe-area-inset-bottom,0px));transition:transform .25s}.wa26f.off{transform:translateY(110%)}body.wa26p{padding-bottom:54px}body.wa26p #faDonPill{bottom:66px!important}}
'''
# bar bawah HP; menyingkir saat tombol WA lain terlihat atau saat mengetik
JS='''(function(){var f=document.querySelector('.wa26f');if(!f||!('IntersectionObserver' in window))return;document.body.classList.add('wa26p');var n=new Set(),k=false;function u(){f.classList.toggle('off',k||n.size>0)}var o=new IntersectionObserver(function(e){e.forEach(function(x){x.isIntersecting?n.add(x.target):n.delete(x.target)});u()});document.querySelectorAll('main a[href*="wa.me/62"]').forEach(function(a){o.observe(a)});document.addEventListener('focusin',function(e){k=/INPUT|SELECT|TEXTAREA/.test(e.target.tagName);u()});document.addEventListener('focusout',function(){k=false;u()})})();
(function(){function b(){var e=location.hash&&document.getElementById(location.hash.slice(1)),d=e&&e.closest('details');if(d){d.open=true;e.scrollIntoView()}}b();addEventListener('hashchange',b);document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href="#cek-izin"]');if(a)setTimeout(b,0)})})();'''
def kerangka(t,m,label):
    """css, bar bawah, js"""
    t=re.sub(r'<!--waf26-->.*?<!--/waf26-->\n?','',t,flags=re.S); t=re.sub(r'<link href="/css/wa26\.css[^>]*>','',t)
    t=t.replace('</head>',f'<link href="/css/wa26.css?v={V}" rel="stylesheet"/></head>',1)
    i=t.rindex('</body>'); return t[:i]+'<!--waf26-->'+A(m,label,'wa26 wa26f')+f'<script defer src="/js/wa26.js?v={V}"></script><!--/waf26-->\n'+t[i:]
def halaman(u,t):
    h,p,l,m=topik(u); t=re.sub(r'<!--wa26-->.*?<!--/wa26-->\n?','',t,flags=re.S)
    kedua='<a href="/cek-wajib-audit/">Cek dulu, wajib audit atau tidak</a>' if l=='Tanya Audit' and u!='cek-wajib-audit' else ('<a href="/cek-kebutuhan/">Cek kebutuhan dulu</a>' if u!='cek-kebutuhan' else '')
    kotak=f'<!--wa26--><div class="wa26b"><div><h2>{h}</h2><p>{p}</p></div><div class="r">{A(m,l)}{kedua}</div></div><!--/wa26-->'
    if '<div class="cta-box">' in t: t,n=re.subn(r'<div class="cta-box">.*?</div>',lambda _:kotak,t,count=1,flags=re.S)
    else:
        i=t.find('<details class="fold"><summary>Wawasan Lainnya'); i=i if i>0 else (t.rindex('</main>') if '</main>' in t else t.index('<footer')); t=t[:i]+kotak+'\n'+t[i:]
    if not u.startswith('artikel') and '<header class="rxh' in t:   # halaman jasa: tombol juga di atas
        i=t.index('</header>',t.index('<header class="rxh')); t=t[:i]+f'<!--wa26--><div class="wa26h">{A(m,l)}</div><!--/wa26-->'+t[i:]
    return kerangka(t,m,l)
def main():
    subprocess.run([sys.executable,'shared/pppk/kota.py']+(['--dry'] if DRY else []),check=True)
    n=0; hit={}
    def tulis(p,s):
        nonlocal n
        a=open(p,encoding='utf-8',newline='').read() if os.path.exists(p) else None
        if a!=s:
            n+=1
            if not DRY: open(p,'w',encoding='utf-8',newline='').write(s)
    tulis(CA+'css/wa26.css',CSS); tulis(CA+'js/wa26.js',JS)
    for p in sorted(glob.glob(CA+'**/index.html',recursive=True)):
        u=p[len(CA):-11]; t=open(p,encoding='utf-8',newline='').read()
        if u.startswith('kota') or u in LEWAT or '<main' not in t: continue
        l=topik(u)[2]; hit[l]=hit.get(l,0)+1; tulis(p,halaman(u,t))
    # beranda
    p=CA+'index.html'; t=open(p,encoding='utf-8',newline='').read(); m='Saya mau tanya kewajiban laporan keuangan perusahaan kami.'
    t,k=re.subn(r'(<h1>Kewajiban Laporan Keuangan PT.*?<div class="cta">).*?(</div>)',lambda x:x[1]+A(m,'Tanya Lewat WhatsApp')+'<a class="btn btn-line" href="/cek-wajib-audit/">Cek Wajib Audit, 1 Menit</a>'+x[2],t,count=1,flags=re.S); assert k
    t,k=re.subn(r'<section class="final"><div class="wrap">.*?<p class="more">',lambda x:'<section class="final"><div class="wrap"><h2>Ceritakan Kebutuhannya.</h2><p>Audit, laporan keuangan, pajak, atau penilaian aset. Sebutkan kota dan tahun bukunya.</p><span style="display:inline-flex;gap:10px;flex-wrap:wrap;justify-content:center">'+A(m,'Tanya Lewat WhatsApp')+'<a class="btn btn-line" href="/lk-siap-bank/">Buat LK Sendiri</a></span><p class="more">',t,count=1,flags=re.S); assert k
    tulis(p,kerangka(t,m,'Tanya Lewat WhatsApp'))
    # bahasa lain: kalimat bantuan yang kehilangan tombolnya
    for u,l in (('en','Ask on WhatsApp'),('zh','WhatsApp 咨询'),('hokkien','WhatsApp 問阮')):
        p=CA+u+'/index.html'; t=open(p,encoding='utf-8',newline='').read(); b=re.search(r'base="(https://wa\.me/[^"]+)"',t)[1]
        t=re.sub(r'<a id="swa".*?</a>','',t); t,k=re.subn(r'(<div class="help"><span>.*?</span>)',lambda x:x[1]+f'<a id="swa" class="btn wa26" href="{b}" rel="nofollow noopener" target="_blank">{l}</a>',t,count=1,flags=re.S); assert k,u
        t=re.sub(r'<link href="/css/wa26\.css[^>]*>','',t); tulis(p,t.replace('</head>',f'<link href="/css/wa26.css?v={V}" rel="stylesheet"/></head>',1))
    # hasil kuis wajib audit dan cek kebutuhan masuk ke WA
    p=CA+'js/kw30.js'; t=open(p,encoding='utf-8',newline='').read()
    lama="""<a class="btn btn-wa" href="https://faindonesia.co.id/jasa-pendampingan-audit/#cek-siap">Cek Kesiapan Audit</a>"""
    if lama in t:
        t=t.replace(lama,"'+btn('Tanya Audit, Bawa Hasil Ini',m,'wa26')+'").replace("""'<a class="btn btn-wa" href="/cek-kebutuhan/">Cek Kebutuhan Jasa</a>'""","btn('Tanya Laporan Keuangan',m,'wa26')")
    assert "btn('Tanya Audit" in t and "btn('Tanya Laporan" in t; tulis(p,t)
    p=CA+'cek-kebutuhan/index.html'; t=open(p,encoding='utf-8',newline='').read()
    if 'kb-wa26' not in t:
        k=t.index('r.innerHTML=h;r.hidden=false;'); t=t[:k]+"/*kb-wa26*/h+='<p style=\"margin-top:18px\"><a class=\"btn wa26\" rel=\"nofollow noopener\" target=\"_blank\" href=\"https://wa.me/"+NO+"?text='+encodeURIComponent(msg)+'\">Tanya, Bawa Hasil Ini</a></p>';"+t[k:]
    tulis(p,t)
    for q in ('cek-wajib-audit',):
        q=CA+q+'/index.html'; t=open(q,encoding='utf-8',newline='').read(); tulis(q,re.sub(r'/js/kw30\.js(\?v=\w+)?',f'/js/kw30.js?v={V}',t))
    p=CA+'lk-siap-bank/index.html'; t=open(p,encoding='utf-8',newline='').read()
    t,k=re.subn(r'(Mutasi hanya ada dalam PDF\?)\s*(?:<a [^>]*>[^<]*</a>)?\s*\.',lambda x:x[1]+' '+A('Mutasi rekening saya hanya ada dalam PDF.','Kirim lewat WhatsApp','kirim-pdf')+'.',t); assert k; tulis(p,t)
    print('halaman lain:',n,'file berubah;',hit)
main()
