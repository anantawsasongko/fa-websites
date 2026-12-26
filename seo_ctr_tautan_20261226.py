#!/usr/bin/env python3
"""26 Des 2026 (7): jawaban langsung + judul untuk artikel FA ber-CTR rendah, link internal relevan di FA, CA, US.
Idempoten, --dry. Tanpa URL baru. Jalankan sesudah fa_pojk25 (menimpa sebagian judul), sebelum fa_bahasa.
Peta link: fa_content/tautan26/peta.json (dibuat sekali dengan --peta; jangan dibuat ulang tanpa alasan)."""
import re,os,sys,json,math,html as H,collections
DRY='--dry' in sys.argv; TGL='2026-12-26'; TGLT='26 Desember 2026'; PETA='fa_content/tautan26/peta.json'
S={'faindonesia':'https://faindonesia.co.id','cariakuntan':'https://ca.faindonesia.co.id','updatesak':'https://us.faindonesia.co.id'}
# slug: (judul, description atau None, jawaban)
J={
'jenis-opini-audit-dan-dampaknya-ke-bank':('WTP, WDP, TW, TMP Adalah: Arti Opini Audit dan Dampaknya',
 'Arti opini audit WTP/WTM, WDP, tidak wajar (TW), dan tidak menyatakan pendapat (TMP), plus reaksi bank dan investor terhadap masing-masing opini.',
 '<b>WTP, WDP, TW, dan TMP adalah empat jenis opini audit.</b> WTP/WTM berarti laporan keuangan wajar, WDP berarti wajar kecuali untuk hal tertentu, TW berarti tidak wajar secara keseluruhan, dan TMP berarti auditor tidak mendapat cukup bukti untuk berpendapat.'),
'dari-opini-wdp-ke-wtp':('WDP Artinya Apa? Beda dengan WTP dan Cara Membenahinya',
 'WDP adalah opini wajar dengan pengecualian. Bedanya dengan WTP, penyebab yang paling sering, dan langkah membenahi laporan keuangan sebelum diaudit lagi.',
 '<b>WDP artinya Wajar Dengan Pengecualian:</b> laporan keuangan dinilai wajar, kecuali untuk akun atau hal tertentu yang disebut auditor. Pada WTP/WTM, pengecualian itu tidak ada.'),
'opini-tidak-menyatakan-pendapat-disclaimer':('Opini Tidak Menyatakan Pendapat (Disclaimer): Arti, Penyebab',
 'Disclaimer opinion adalah opini saat auditor tidak mendapat cukup bukti untuk berpendapat. Penyebab, dampaknya ke kredit bank, dan jalan keluarnya.',None),
'kja-vs-kap':('Perbedaan KJA dan KAP: Wewenang, Jasa, dan Kapan Dipakai',
 'Perbedaan KJA dan KAP: KAP boleh mengaudit dan memberi opini, KJA menyusun pembukuan dan laporan keuangan. Dasar hukum, jenis jasa, dan kapan perlu keduanya.',
 '<b>Perbedaan KJA dan KAP ada pada wewenangnya.</b> KAP boleh mengaudit dan memberi opini atas laporan keuangan. KJA menyusun pembukuan dan laporan keuangan, tetapi tidak boleh memberi opini audit.'),
'laporan-audit-lama-keluar':('Audit Laporan Keuangan Berapa Lama? Penyebab Lama Keluar',
 'Berapa lama audit laporan keuangan? Tergantung ukuran perusahaan dan kesiapan dokumen. Penyebab laporan audit lama keluar dan cara mempercepatnya.',
 '<b>Lama audit tidak ada angka bakunya.</b> Yang menentukan adalah ukuran perusahaan, jumlah lokasi, dan terutama kesiapan dokumen. Bila laporan keuangan belum siap saat audit dimulai, laporan auditor bisa baru keluar tiga sampai enam bulan kemudian.'),
'biaya-audit-kap-faktor-penentu':('Biaya Audit Akuntan Publik (KAP) 2026: 8 Faktor Penentu',None,
 '<b>Biaya audit akuntan publik dihitung dari jam kerja tim dikalikan tarif tiap level staf.</b> Karena itu angkanya ditentukan ukuran usaha, jumlah transaksi, kerapian pembukuan, dan tenggat, bukan hanya omzet.'),
'kapan-perusahaan-wajib-diaudit':('Kapan Perusahaan Wajib Diaudit? 6 Kriteria Pasal 68 UU PT',
 'PT wajib diaudit bila memenuhi salah satu kriteria Pasal 68 UU PT, termasuk aset atau omzet minimal Rp50 miliar. Juga pemicu praktis: kredit bank dan RUPS.',
 '<b>PT wajib diaudit akuntan publik bila memenuhi salah satu dari enam kriteria Pasal 68 UU PT.</b> Yang paling sering kena: aset atau omzet setahun minimal Rp50 miliar. Di luar itu, bank, investor, atau panitia tender tetap bisa memintanya.'),
'kmk-vs-kredit-investasi':('Perbedaan KMK dan KI: Tujuan, Tenor, dan Cara Hitung Plafon',None,
 '<b>KMK (Kredit Modal Kerja) membiayai perputaran usaha</b> seperti persediaan dan piutang, umumnya bertenor sekitar satu tahun. <b>KI (Kredit Investasi) membiayai aset jangka panjang</b> seperti mesin dan gedung, dibayar dengan angsuran.'),
'psak-119-entitas-anak-tanpa-akuntabilitas-publik':('PSAK 119 Tentang Apa? Isi, Syarat, dan Berlaku Mulai 2027',None,
 '<b>PSAK 119 mengatur pengungkapan yang lebih ringkas untuk entitas anak tanpa akuntabilitas publik.</b> Penerapannya pilihan, bukan kewajiban, dan pengukuran akunnya tidak berubah.'),
'psak-120-aset-liabilitas-regulatori':('PSAK 120 Tentang Apa? Aset dan Liabilitas Regulatori 2029',None,
 '<b>PSAK 120 mengatur akuntansi aset dan liabilitas regulatori</b> bagi entitas yang tarifnya diatur regulator, misalnya listrik, air, gas, dan jalan tol.'),
'syarat-komisaris-independen':('Syarat Menjadi Komisaris Independen Menurut POJK 33/2014',
 'Syarat menjadi komisaris independen: tidak punya saham, afiliasi, atau hubungan usaha dengan emiten. Lengkap dengan jumlah minimum dan masa jabatan.',
 '<b>Syarat utama menjadi komisaris independen:</b> tidak bekerja di emiten dalam enam bulan terakhir, tidak memiliki sahamnya, serta tidak punya hubungan afiliasi maupun hubungan usaha dengan emiten itu.'),
'komite-audit-tugas-dan-syarat':(None,None,
 '<b>Menurut POJK 55/2015, komite audit beranggota paling sedikit tiga orang</b> dan diketuai komisaris independen. Tugas pokoknya menelaah informasi keuangan, kepatuhan, dan pelaksanaan audit.'),
'syarat-direktur-rumah-sakit-permenkes-6-2026':('Syarat Direktur Rumah Sakit 2026: Apakah Harus Dokter?',
 'Direktur rumah sakit tidak harus dokter. Syarat terbaru menurut Permenkes 6/2026: kompetensi manajemen RS, WNI, berpengalaman, dan bukan pemilik.',
 '<b>Direktur rumah sakit tidak harus dokter.</b> Tenaga medis, tenaga kesehatan, atau tenaga profesional boleh, asalkan punya kompetensi manajemen rumah sakit. Pimpinan tertinggi harus WNI dan berpengalaman bekerja di rumah sakit.'),
}
A='/artikel/'
# halaman FA yang nyaris tanpa link masuk <= artikel yang menaut
FA={
A+'syarat-direktur-rumah-sakit-permenkes-6-2026/':['permenkes-6-2026-rumah-sakit-kelas-dihapus-dampak-rs-swasta','akreditasi-rumah-sakit-dan-kerja-sama-bpjs-dampak-keuangan','konsultan-rumah-sakit-swasta-kapan-dibutuhkan'],
A+'rumah-sakit-future-proof-medical-tourism-layanan-unggulan/':['strategi-layanan-pasien-umum-dan-asuransi-rumah-sakit','strategi-rumah-sakit-swasta-bertahan'],
A+'pertanyaan-komisaris-atas-laporan-keuangan/':['syarat-komisaris-independen','komite-audit-tugas-dan-syarat','jenis-opini-audit-dan-dampaknya-ke-bank'],
'/konsultan-penerapan-psak/':['daftar-psak-isak-2026-2027','panduan-implementasi-psak-118','amendemen-psak-109-107-berlaku-2026'],
'/jasa-implementasi-psak-219/':['dari-opini-wdp-ke-wtp','laporan-keuangan-rumah-sakit-swasta-sesuai-psak'],
'/jasa-implementasi-psak-117/':['daftar-psak-isak-2026-2027','psak-119-entitas-anak-tanpa-akuntabilitas-publik'],
A+'bunga-flat-efektif-anuitas-cara-hitung-cicilan-kredit-usaha/':['syarat-biaya-cara-take-over-kredit-usaha','kmk-vs-kredit-investasi','dscr-adalah-cara-menghitung-kredit-bank'],
A+'syarat-bunga-cara-mengajukan-kur-2026/':['bunga-flat-efektif-anuitas-cara-hitung-cicilan-kredit-usaha','prosedur-pengajuan-kredit-perusahaan-ke-bank'],
A+'kredit-bank-klinik-dental-kecantikan-cabang-baru/':['tata-kelola-keuangan-klinik-menjadi-rumah-sakit','kredit-bank-untuk-rumah-sakit-swasta'],
A+'melanggar-kovenan-bank-langkah-pemilik-usaha/':['restrukturisasi-kredit-perusahaan-skema-dokumen','rasio-keuangan-yang-dilihat-bank','utang-pemegang-saham-dijadikan-modal-atau-tetap-pinjaman'],
A+'menjual-bpr-persiapan-penjual-persetujuan-ojk/':['cara-menjual-perusahaan-atau-sebagian-saham','menjual-rumah-sakit-persiapan-sisi-penjual'],
A+'penjualan-tunai-dan-money-changer-dibaca-bank/':['menyusun-laporan-keuangan-dari-rekening-koran','syarat-dokumen-kredit-modal-kerja-perusahaan-2026'],
A+'pre-ipo-funding-investor-sebelum-ipo/':['checklist-persiapan-ipo','biaya-ipo-di-bei-rincian','private-equity-vs-utang-bank'],
A+'cash-flow-forecast-13-minggu-perusahaan-menengah/':['cfo-paruh-waktu-untuk-perusahaan-menengah','melanggar-kovenan-bank-langkah-pemilik-usaha'],
A+'kredit-konstruksi-developer-perumahan-dokumen/':['kredit-investasi-pabrik-gudang-mesin-syarat','prosedur-pengajuan-kredit-perusahaan-ke-bank'],
A+'outsourcing-accounting-vs-rekrut-staf-biaya/':['kja-vs-kap','cfo-paruh-waktu-untuk-perusahaan-menengah'],
A+'proyeksi-keuangan-untuk-bank-dan-investor/':['laporan-keuangan-untuk-kredit-bank','rasio-keuangan-yang-dilihat-bank','dscr-adalah-cara-menghitung-kredit-bank'],
A+'studi-kelayakan-proyek-wisata-pemegang-saham/':['laporan-keuangan-usaha-pariwisata-bali','kredit-investasi-pabrik-gudang-mesin-syarat'],
A+'metode-menghitung-kerugian-keuangan/':['penjualan-tunai-dan-money-changer-dibaca-bank','laporan-keuangan-kontraktor-psak-115'],
'/galaxy/prosedur-audit/':['software-audit-untuk-kap-kecil-kertas-kerja-digital','persiapan-audit-pertama-kali-saldo-awal','laporan-audit-lama-keluar'],
'/galaxy/buka-kap/':['software-audit-untuk-kap-kecil-kertas-kerja-digital','kja-vs-kap'],
}
IND={'akuntan-distributor':'Distributor','akuntan-hotel':'Hotel','akuntan-kontraktor':'Kontraktor','akuntan-manufaktur':'Manufaktur','akuntan-restoran-cafe':'Restoran dan Cafe','akuntan-travel-umrah':'Travel Umrah','akuntan-umkm':'UMKM'}

rd=lambda p:open(p,encoding='utf-8',newline='').read()
buf={}; berubah=set()
def get(p):
    if p not in buf: buf[p]=rd(p)
    return buf[p]
def put(p,s):
    if s!=get(p): buf[p]=s; berubah.add(p)
fp=lambda s,u:f'out/{s}{u}index.html'
esc=lambda x:H.escape(H.unescape(x),quote=True)
def h1(s,u):
    m=re.search(r'<h1[^>]*>(.*?)</h1>',get(fp(s,u)),re.S); return ' '.join(H.unescape(re.sub('<[^>]+>',' ',m[1])).split())
def urls(s): return [u.replace(S[s],'') for u in re.findall(r'<loc>(.*?)</loc>',rd(f'out/{s}/sitemap.xml'))]

def peta():
    """Artikel terdekat per artikel CA dan US (tf-idf isi), dibatasi supaya link masuk merata."""
    out={}
    for s,k in (('cariakuntan',5),('updatesak',4)):
        P=[u for u in urls(s) if u.startswith(A) and u!=A]
        D={}
        for u in P:
            t=get(fp(s,u)); m=re.search(r'<main.*?</main>',t,re.S); t=m[0] if m else t
            t=re.split(r'<summary>Wawasan Lainnya|<h2>Baca Juga',t)[0]
            t=re.sub(r'<(script|style|nav).*?</\1>',' ',t,flags=re.S); t=H.unescape(re.sub('<[^>]+>',' ',t)).split()[:900]
            D[u]=collections.Counter(re.findall(r'[a-z0-9]{3,}',((h1(s,u)+' ')*8+' '.join(t)).lower()))
        df=collections.Counter(w for c in D.values() for w in c); V={}
        for u,c in D.items():
            v={w:(1+math.log(n))*math.log(len(D)/df[w]) for w,n in c.items()}; z=math.sqrt(sum(x*x for x in v.values())) or 1
            V[u]={w:x/z for w,x in v.items()}
        sim={u:sorted(((sum(x*V[q].get(w,0) for w,x in V[u].items()),q) for q in P if q!=u),reverse=True) for u in P}
        L={u:[q for _,q in sim[u][:k]] for u in P}
        for u in P:   # tiap artikel minimal 3 link masuk, dari artikel yang paling dekat
            n=sum(u in L[h] for h in P)
            for _,h in sim[u]:
                if n>=3: break
                if u not in L[h] and len(L[h])<k+3: L[h].append(u); n+=1
        out[s]=L
    os.makedirs(os.path.dirname(PETA),exist_ok=True); json.dump(out,open(PETA,'w'),ensure_ascii=False,indent=0,sort_keys=True)

def ganti_meta(t,judul,desc):
    if judul:
        assert len(judul)<=62,(len(judul),judul)
        t=re.sub(r'<title>.*?</title>',lambda m:f'<title>{H.escape(judul,quote=False)}</title>',t,count=1,flags=re.S)
        for a in ('property="og:title"','name="twitter:title"'):
            t=re.sub(r'<meta (?=[^>]*'+a+r')[^>]*>',lambda m:re.sub(r'content="[^"]*"',lambda _:f'content="{esc(judul)}"',m[0]),t)
    if desc:
        assert 110<=len(desc)<=160,(len(desc),desc)
        for a in ('name="description"','property="og:description"','name="twitter:description"'):
            t=re.sub(r'<meta (?=[^>]*'+a+r')[^>]*>',lambda m:re.sub(r'content="[^"]*"',lambda _:f'content="{esc(desc)}"',m[0]),t)
    return t

def main():
    if '--peta' in sys.argv: peta()
    # 1. FA: jawaban langsung, judul, tanggal
    sm=rd('out/faindonesia/sitemap.xml'); sm0=sm
    for a,(judul,desc,jwb) in J.items():
        u=A+a+'/'; p=fp('faindonesia',u); t=ganti_meta(get(p),judul,desc)
        t=re.sub(r'<!--jwb26-->.*?<!--/jwb26-->\n?','',t,flags=re.S)
        m=re.search(r'<p class="meta">.*?</p>\n?',t,re.S); assert m,a
        meta=re.sub(r'· (?:Diperbarui )?\d{1,2} \w+ 20\d\d ·',f'· Diperbarui {TGLT} ·',m[0]); assert TGLT in meta,(a,m[0])
        t=t[:m.start()]+meta+(f'<!--jwb26--><p>{jwb}</p><!--/jwb26-->\n' if jwb else '')+t[m.end():]
        t,n=re.subn(r'("dateModified": ?")[^"]*"',rf'\g<1>{TGL}T21:00:00+07:00"',t); assert n,a
        put(p,t)
        sm,n=re.subn(r'(<loc>'+re.escape(S['faindonesia']+u)+r'</loc>\s*<lastmod>)[^<]*',rf'\g<1>{TGL}',sm); assert n==1,u
    # 2. FA: link masuk
    masuk=collections.defaultdict(list)
    for u,hs in FA.items():
        for h in hs: masuk[h].append(u)
    for h,us in masuk.items():
        p=fp('faindonesia',A+h+'/'); t=re.sub(r'<!--tl26-->.*?<!--/tl26-->','',get(p),flags=re.S)
        us=[u for u in us if f'href="{u}"' not in re.sub(r'<header.*?</header>|<footer.*?</footer>','',t,flags=re.S)]
        if us:
            li='<!--tl26-->'+''.join(f'<li><a href="{u}">{H.escape(h1("faindonesia",u),quote=False)}</a></li>' for u in us)+'<!--/tl26-->'
            t,n=re.subn(r'(<h2[^>]*>Baca Juga</h2>\s*<ul[^>]*>)',lambda m:m[1]+li,t,count=1)
            if not n:
                i=t.find('<div class="cbtns"'); assert i>0,h
                t=t[:i]+'<!--tl26--><h2>Baca Juga</h2><ul>'+li[11:-12]+'</ul><!--/tl26-->'+t[i:]
        put(p,t)
    # 3. CA dan US: daftar artikel terdekat
    L=json.load(open(PETA))
    for u,qs in L['cariakuntan'].items():
        p=fp('cariakuntan',u); isi=''.join(f'<a href="{q}">{H.escape(h1("cariakuntan",q),quote=False)}</a>' for q in qs)
        # 35 artikel menutup <details> dengan </div>; sekalian dibetulkan
        t,n=re.subn(r'(<details class="fold"><summary>Wawasan Lainnya</summary>)(?:\s*<a [^>]*>[^<]*</a>)*\s*(?:</details>|</div>)',lambda m:m[1]+isi+'</details>',get(p),count=1)
        if not n:
            i=t.rfind('</main>'); assert i>0,u; print('  CA blok baru:',u)
            t=t[:i]+'<details class="fold"><summary>Wawasan Lainnya</summary>'+isi+'</details>\n'+t[i:]
        put(p,t)
    for u,qs in L['updatesak'].items():
        p=fp('updatesak',u); t=get(p); m=re.search(r'<h2[^>]*>Baca Juga</h2>\s*<div class="reads">(.*?)</div>',t,re.S)
        if not m: print('  US tanpa Baca Juga:',u); continue
        kat=lambda q:(re.search(r'<nav[^>]*>.*?</nav>',get(fp('updatesak',q)),re.S) or [''])[0]
        lab={}
        for x in buf_us_label(): lab.setdefault(*x)
        isi=''.join(f'<a href="{q}"><b>{H.escape(h1("updatesak",q),quote=False)}</b>'+(f'<small>{lab[q]}</small>' if q in lab else '')+'</a>' for q in qs)
        put(p,t[:m.start(1)]+isi+t[m.end(1):])
    # 4. CA: halaman akuntan per industri saling menaut
    for a in IND:
        p=fp('cariakuntan',f'/{a}/'); t=re.sub(r'<!--ind26-->.*?<!--/ind26-->\n*','',get(p),flags=re.S)
        blok='<!--ind26--><div class="prose"><h2>Akuntan untuk Industri Lain</h2><p>'+' · '.join(f'<a href="/{b}/">{n}</a>' for b,n in IND.items() if b!=a)+'</p><p>Lihat juga <a href="/layanan/kja/">cara memilih Kantor Jasa Akuntansi (KJA)</a>.</p></div><!--/ind26-->\n'
        i=t.find('<div class="prose"><h2>Cari Kantor di Kota Anda'); assert i>0,a
        put(p,t[:i]+blok+t[i:])
    # 4b. US: studi kasus saling menaut (3 berikutnya, melingkar)
    M=[u for u in urls('updatesak') if u.startswith('/materi/') and u!='/materi/']
    for i,u in enumerate(M):
        p=fp('updatesak',u); t=re.sub(r'<!--sk26-->.*?<!--/sk26-->','',get(p),flags=re.S)
        isi=''.join(f'<a href="{q}"><b>{H.escape(h1("updatesak",q),quote=False)}</b><small>Studi Kasus</small></a>' for q in (M[(i+k)%len(M)] for k in (1,2,3)))
        m=re.search(r'<h2[^>]*>Standar Terkait</h2><div class="pchips">.*?</div>',t,re.S)
        if not m: print('  US materi tanpa Standar Terkait:',u); continue
        put(p,t[:m.end()]+'<!--sk26--><h2>Studi Kasus Lain</h2><div class="reads">'+isi+'</div><!--/sk26-->'+t[m.end():])
    # 5. CA /artikel/: berita otomatis berhenti 12 Des, blok basi dibuang
    p=fp('cariakuntan',A); t=re.sub(r'<section class="feed">.*?</section>','',get(p),count=1,flags=re.S)
    put(p,t.replace('Berita terkini dan panduan ringkas bagi direksi','Panduan ringkas bagi direksi'))
    print(len(berubah),'halaman berubah;',collections.Counter(x.split('/')[1] for x in berubah),'; sitemap',sm!=sm0)
    if not DRY:
        for p in berubah: open(p,'w',encoding='utf-8',newline='').write(buf[p])
        if sm!=sm0: open('out/faindonesia/sitemap.xml','w',newline='').write(sm)
_lab=None
def buf_us_label():
    """Label kategori US dibaca dari kartu yang sudah ada."""
    global _lab
    if _lab is None:
        _lab=[]
        for f in ['out/updatesak/eksplor/index.html']+[fp('updatesak',u) for u in urls('updatesak') if u.startswith(A) and u!=A]:
            if os.path.isfile(f): _lab+=re.findall(r'<a href="(/artikel/[^"#]+/)"><b>[^<]*</b><small>([^<]*)</small>',rd(f))
    return _lab
main()
