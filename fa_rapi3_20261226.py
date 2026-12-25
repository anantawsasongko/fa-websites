# -*- coding: utf-8 -*-
"""26 Des 2026 (Bos: "Rapikan 3 situs, lebih banyak animasi dan bagan, tulisan dilipat, optimalkan audit LK dan pendampingan audit, bereskan error").
Idempoten, --dry. Jalankan sesudah semua script 24 dan 25 Des, SEBELUM fa_bahasa_20261224.py. Tanpa halaman atau URL baru. Sumber: fa_content/rapi26/."""
import re, os, sys, glob, json, collections
R = os.path.dirname(os.path.abspath(__file__)); O = R + "/out/"; B = R + "/fa_content/rapi26/"; DRY = "--dry" in sys.argv
sys.path.insert(0, B); sys.dont_write_bytecode = True
import telusur
rd = lambda p: open(p, encoding="utf-8").read()
LOG = collections.Counter()


def blok(t, nama, isi, sebelum=None, sesudah=None):
    """pasang blok berpenanda; jangkar = teks persis"""
    a, z = "<!--%s-->" % nama, "<!--/%s-->" % nama; b = a + isi + z
    if a in t: return t[:t.index(a)] + b + t[t.index(z) + len(z):]
    j = sebelum or sesudah
    assert t.count(j) >= 1, (nama, "jangkar hilang", j[:80])
    i = t.index(j) + (len(j) if sesudah else 0)
    return t[:i] + b + t[i:]


def ganti(t, a, b, n=0, kunci=None):
    u, k = re.subn(a, b, t, count=n, flags=re.S)
    if k: LOG[kunci or a[:50]] += k
    return u


def kabel(kanan):
    o = ""
    for i in range(4):
        y = 12.5 + 25 * i; d = "M0 50C50 50 50 %s 100 %s" % (y, y) if kanan else "M0 %s C50 %s 50 50 100 50" % (y, y)
        o += '<path d="%s"/><path class="g" pathLength="100" style="animation-delay:-%.1fs" d="%s"/>' % (d, i * .7, d)
    return o


BARIS = [("Kas dan bank", "rekening koran, konfirmasi bank"), ("Piutang usaha", "faktur, konfirmasi pelanggan"), ("Persediaan", "stock opname, kartu stok"), ("Aset tetap", "bukti beli, cek fisik"), ("Utang bank", "perjanjian kredit, konfirmasi")]
CK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12l6 6L20 6"/></svg>'
AUD = rd(B + "beranda_audit.html").strip().replace("%KIRI%", kabel(0)).replace("%KANAN%", kabel(1)).replace("%BARIS%", "".join('<li style="--i:%d"><b>%s</b><span>%s</span><i>%s</i></li>' % (i, a, b, CK) for i, (a, b) in enumerate(BARIS)))
JAGA = {}   # f -> teks baru


def fa(f, t):
    u = f[len(O + "faindonesia"):-10] if f.endswith("index.html") else f
    # 1. kicker di atas judul; di artikel jadi remah roti biasa
    if "frontiers-in" not in u:
        def bc(m):
            LOG["fa kicker jadi breadcrumb"] += 1
            return '<nav class="bc26" aria-label="Breadcrumb" style="font-size:14px;color:var(--muted);margin:0 0 12px"><a href="/artikel/">Artikel</a> / %s</nav>' % m.group(1)
        t = ganti(t, r'<p class="eyebrow"[^>]*><a href="/artikel/"[^>]*>Eksplor · ([^<]*)</a></p>', bc)
        t = ganti(t, r'<p class="(?:kick )?(?:eyebrow|ey)"[^>]*>(?:(?!</p>).)*</p>\s*', "", kunci="fa kicker dibuang")
        if u in ("/penerbit-fa/", "/cariakuntan-dan-updatesak/"): t = ganti(t, r'<p class="key"[^>]*>(?:(?!</p>).)*</p>\s*', "", kunci="fa kicker dibuang")
    # 2. sisa promosi tanpa link
    t = ganti(t, r'<aside class="us-x".*?</aside>\s*', "", kunci="fa kotak UpdateSAK mati (tulisan tak terbaca)")
    t = ganti(t, r'(</a>)\s*Cari AkuntanUpdate SAK\s*(<a)', r'\1\2', kunci="fa teks mati footer")
    t = t.replace("Terima beres tiap bulan", "Pembukuan dan tutup buku bulanan")
    t = ganti(t, r'<!--fa-pb--><div style="[^"]*"><p [^>]*>Jasa Pembukuan Terima Beres</p>.*?</div><!--/fa-pb-->', "", kunci="fa kartu mati Terima Beres"); t = t.replace(" · Jasa Pembukuan Terima Beres", "").replace("Laporan Keuangan Konsolidasian Terima Beres, Singkatnya", "Laporan Keuangan Konsolidasian, Singkatnya")
    for a, b in [('"/toko/#free"', '"/toko/"'), ("/cek-kesiapan-pendanaan/#investor", "/cek-kesiapan-pendanaan/"), ('<link rel="icon" href="/favicon.svg">', '<link rel="icon" href="/favicon-192.png" type="image/png">'),
                 ('href="/saturn/kk/umum/PSP_Pustaka-Prosedur-Substantif-Primer.xlsx">Unduh Pustaka PSP (Excel)', 'href="/saturn/lihat/umum/PSP_Pustaka-Prosedur-Substantif-Primer.pdf">Lihat Pustaka PSP (PDF)'),
                 ('<link href="https://faindonesia.co.id/audit-laporan-keuangan-pma/" hreflang="id" rel="alternate"/>', ""), ('<link href="https://faindonesia.co.id/cfo-paruh-waktu/" hreflang="id" rel="alternate"/>', "")]:
        if a in t: t = t.replace(a, b); LOG["fa link mati"] += 1
    if u == "/saturn/": t = ganti(t, r'<h2>(Saturn by FA Indonesia: Software Kertas Kerja Audit[^<]*)</h2>', r'<h1 style="font-size:20px;line-height:1.3;margin:0 0 10px">\1</h1>', kunci="fa saturn diberi H1")
    if u == "/apps/venus/": t = t.replace('href="#app-venus"', 'href="#alat"').replace('href="#alat"', 'href="#peta-venus"')
    if u in ("/", "/konsultan-manajemen/"):
        t = t.replace('<div class="p16-ics" style="grid-template-columns:repeat(3,minmax(0,1fr))">', '<div class="p16-ics k3">')
        t = blok(t, "k326", '<style>.p16-ics.k3{grid-template-columns:repeat(3,minmax(0,1fr))}@media(max-width:760px){.p16-ics.k3{grid-template-columns:minmax(0,1fr);gap:10px}.p16-ics.k3>div{display:grid;grid-template-columns:34px minmax(0,1fr);column-gap:16px;padding:18px 16px}.p16-ics.k3 svg{grid-row:span 2;margin-top:2px}.p16-ics.k3 b{margin:0 0 4px}}</style>', sesudah=re.search(r'<main[^>]*>', t).group(0))
    if u == "/":
        t = blok(t, "a26", AUD, sebelum='<section class="s" id="cara-kerja">')
        # audit di kartu pertama
        k = re.findall(r'<a class="rv" href="/(?:pendampingan-pendanaan|jasa-pendampingan-audit)/">.*?</a>', t, re.S)[:2]
        if "pendampingan-pendanaan" in k[0]:
            t = t.replace(k[0] + k[1], k[1].replace("<small>02<", "<small>01<") + k[0].replace("<small>01<", "<small>02<")); LOG["fa kartu audit pertama"] += 1
        t = t.replace('<a class="btn line" href="#produk">Lihat Layanan</a>', '<a class="btn line" href="/jasa-pendampingan-audit/#cek-siap">Cek Kesiapan Audit, 2 Menit</a>')
        t = t.replace("FA Indonesia | Pendanaan, Pendampingan Audit, Konsultan Manajemen", "FA Indonesia | Pendampingan Audit Laporan Keuangan dan Pendanaan")
        t = t.replace("FA Indonesia mendampingi perusahaan menyiapkan pendanaan bank dan investor, audit laporan keuangan, dan keputusan biaya, dengan aplikasi buatan sendiri. Sejak 2016.", "FA Indonesia mendampingi audit laporan keuangan, pendanaan bank dan investor, serta keputusan biaya perusahaan di seluruh Indonesia. Sejak 2016.")
    if u == "/cek-kesiapan-pendanaan/": t = t.replace("var n=T?Q[T].filter", "var n=T&&Q[T]?Q[T].filter").replace("$('fp_cnt').textContent=T?n+", "$('fp_cnt').textContent=T&&Q[T]?n+").replace("var qs=Q[T];for(var k=0", "var qs=Q[T];if(!qs)return;for(var k=0").replace("Paket pembukuan terima beres, Anda cukup upload bon ke Drive.", "Mulai dari pembukuan bulanan: upload bon ke Drive, laporan disusun tim.")
    if u == "/konsultan-manajemen/": t = blok(t, "km26", '<style>@media(max-width:900px){.p16 .p16-tim{gap:10px}.p16 .p16-tim a{display:grid;grid-template-columns:92px minmax(0,1fr);align-items:center}.p16 .p16-tim img{height:112px;aspect-ratio:auto}.p16 .p16-tw .p16-t{min-width:660px}}</style>', sesudah="<!--/k326-->")
    if u == "/metode/merger-akuisisi/": t = blok(t, "pf26", "<style>main button.pf-more{display:flex!important;width:max-content;max-width:100%}</style>", sebelum="</head>")
    if u == "/jasa-pendampingan-audit/":
        t = blok(t, "tl26", telusur.html(), sebelum='<section class="s" id="alur">')
        t = blok(t, "tim26", '<style>@media(max-width:900px){.p16 .p16-tim{gap:10px}.p16 .p16-tim a{display:grid;grid-template-columns:92px minmax(0,1fr);align-items:center}.p16 .p16-tim img{height:112px;aspect-ratio:auto}}</style>', sebelum='<section class="s" id="tim">')
    if u == "/jasa-penyusunan-laporan-keuangan/":
        if 'id="industri26"' not in t:
            a = t.index('<details class="lp24 lp24b" id="lk-perusahaan">'); z = t.index('<p>Usaha mikro dan kecil: <a href="/laporan-keuangan-umkm/">')
            t = t[:a] + '<details class="lp24" id="industri26"><summary>Lihat 23 jenis usaha</summary><div class="isi">' + t[a:z] + "</div></details>" + t[z:]; LOG["fa industri LK dilipat"] += 1
            assert t[a:z].count('lp24b" id=') == 23, t[a:z].count('lp24b" id=')
        t = ganti(t, r'</ul></div><!--/fa-lead11--><!--fa-baru1117--><div class="wrap"><h2 id="bacaan-seputar-penyusunan-laporan-keuangan">[^<]*</h2><ul>', "<!--/fa-lead11--><!--fa-baru1117-->", kunci="fa judul kembar digabung")
    if u == "/artikel/": t = indeks(t)
    return t


PINDAH = {"audit-laporan-keuangan-sbu-kontraktor-syarat-dokumen-alur": "t-audit-kap", "proyeksi-keuangan-untuk-bank-dan-investor": "t-kredit-bank", "melanggar-kovenan-bank-langkah-pemilik-usaha": "t-kredit-bank",
          "laporan-keuangan-konsolidasian-grup-usaha-keluarga": "t-laporan-keuangan", "menjual-bpr-persiapan-penjual-persetujuan-ojk": "t-investor-ipo", "dokumen-transfer-pricing-master-file-local-file": "t-pajak",
          "pre-ipo-funding-investor-sebelum-ipo": "t-investor-ipo", "cash-flow-forecast-13-minggu-perusahaan-menengah": "t-cfo-tata-kelola", "utang-pemegang-saham-dijadikan-modal-atau-tetap-pinjaman": "t-laporan-keuangan"}
URUT = ["t-audit-kap", "t-laporan-keuangan", "t-kredit-bank", "t-investor-ipo", "t-rumah-sakit", "t-penilaian-kjpp", "t-pajak", "t-psak", "t-cfo-tata-kelola", "t-forensik"]


def indeks(t):
    """/artikel/: 9 artikel salah topik dipindah, audit paling atas, jumlah dihitung ulang, berita 12 Des yang berhenti dibuang, galeri dilipat"""
    m = [x.start() for x in re.finditer(r'<div class="topic" id="', t)]
    awal = m[0]; akhir = tutup(t, m[-1]); T = {}
    for i, a in enumerate(m):
        s = t[a:(m[i + 1] if i + 1 < len(m) else akhir)]; k = re.match(r'<div class="topic" id="([^"]+)', s).group(1)
        kartu = re.findall(r'<a class="card2".*?</a>', s, re.S); T[k] = [re.search(r'<h2>.*?</h2>', s, re.S).group(0), re.search(r'</span>(<p>.*?</p>)</div>', s, re.S).group(1), kartu]
    slug = lambda c: re.search(r'href="/artikel/([^"/]+)/', c).group(1)
    for k in T:
        for c in list(T[k][2]):
            d = PINDAH.get(slug(c))
            if d and d != k: T[k][2].remove(c); T[d][2].insert(0, c); LOG["fa artikel salah topik dipindah"] += 1
    h = ""; N = 0
    for k in URUT:
        j, p, c = T[k]; c = list(collections.OrderedDict((slug(x), x) for x in c).values()); n = len(c); N += n; atas = c[:6 if k == "t-audit-kap" else 3]; sisa = c[len(atas):]
        h += '<div class="topic" id="%s"><div class="topic-h">%s<span class="n">%d artikel</span>%s</div><div class="cards2">%s</div>' % (k, j, n, p, "".join(atas))
        if sisa: h += '<details class="lp24 eks-more"><summary>Lihat %d artikel lainnya</summary><div class="isi"><div class="cards2">%s</div></div></details>' % (len(sisa), "".join(sisa))
        h += "</div>\n"
    t = t[:awal] + h.rstrip() + t[akhir:]
    chip = "".join('<a href="#%s">%s<i>%d</i></a>' % (k, re.sub("<[^>]+>", "", T[k][0]), len(set(map(slug, T[k][2])))) for k in URUT)
    t = ganti(t, r'(<div class="chips2"[^>]*>).*?(</div>)', lambda m: m.group(1) + chip + m.group(2), 1, "fa chip topik")
    t = re.sub(r"<p>\d+ artikel dalam 10 topik\.</p>", "<p>%d artikel dalam 10 topik.</p>" % N, t)
    t = t.replace("Eksplor: Berita, Artikel, dan Galeri</h1>", "Artikel Audit, Laporan Keuangan, dan Pendanaan</h1>").replace("Artikel Laporan Keuangan UMKM, Kredit Bank dan IPO | FA Indonesia", "Artikel Audit, Laporan Keuangan, Kredit Bank | FA Indonesia")
    if "bagan24.css" not in t:
        x = rd(O + "faindonesia/jasa-penyusunan-laporan-keuangan/index.html"); c = re.search(r'<link rel="stylesheet" href="/css/bagan24\.css[^>]*><script[^>]*bagan24\.js[^>]*></script>', x).group(0); t = t.replace("</head>", c + "</head>", 1)
    if "galeri26" not in t:
        i = t.index('<div class="gallery bento">'); j = tutup(t, i); t = t[:i] + '<!--galeri26--><details class="lp24"><summary>Lihat galeri</summary><div class="isi">' + t[i:j] + "</div></details>" + t[j:]; LOG["fa galeri dilipat"] += 1
    t = ganti(t, r'<span id="berita"[^>]*></span><section aria-label="Berita Terkini" class="ca-feed">.*?</section>', "", kunci="fa berita basi dibuang"); t = t.replace('<a href="#berita">Berita Terkini</a>', "")
    return t


def tutup(t, a):
    """posisi sesudah </div> penutup div di posisi a"""
    d = 0
    for m in re.finditer(r"<(/?)div\b[^>]*>", t[a:]):
        d += -1 if m.group(1) else 1
        if d == 0: return a + m.end()


WA = [("<b>Pesan lewat WhatsApp</b>", "<b>Cek kebutuhan</b>"), ("<li><b>Pesan lewat WhatsApp.</b> Pilih jasa, kota, dan keperluan di form Pesan Jasa. Pesan Anda langsung terbuka di WhatsApp, tanpa daftar akun.</li>", '<li><b>Cek kebutuhan.</b> Jawab lima pertanyaan di <a href="/cek-kebutuhan/">Cek Kebutuhan</a>. Hasilnya menunjukkan jasa dan jenis kantor yang sesuai.</li>'),
      ("Melalui WhatsApp untuk diskusi cepat dengan Ananta, CPA, atau email ananta@faindonesia.co.id untuk permintaan resmi.", "Lewat email ananta@faindonesia.co.id."), (", tanyakan lewat WhatsApp bila butuh rujukan notaris.", "."), (" Bila perlu pendapat kedua, tanyakan lewat WhatsApp.", ""), ("Bingung mulai dari mana? Diskusi awal lewat WhatsApp tanpa biaya.", "Bingung mulai dari mana? Jawab lima pertanyaan di Cek Kebutuhan."),
      (" Diskusi awal lewat WhatsApp tanpa biaya.", ""), (" Chat lewat tombol WhatsApp di halaman ini, konsultasi awal gratis.", ""), (", koordinator dan kontak lewat tombol WhatsApp di halaman ini", ", koordinator"), (" Tanya dulu lewat WhatsApp, gratis.", ""), (" Tanya dulu lewat WhatsApp.", ""),
      (" Ceritakan kasusnya lewat tombol WhatsApp.", ""), ("Ceritakan kasusnya lewat tombol WhatsApp.", ""), (" Indikasi langsung tampil termasuk jalur IPO BEI, lalu kirim ke WhatsApp.", " Indikasi langsung tampil, termasuk jalur IPO BEI."), ("Ragu? Tanya Ananta, CPA lewat WhatsApp.", ""), ("Tanya Ananta, CPA lewat WhatsApp.", ""),
      (" Diskusi singkat lewat WhatsApp.", ""), ("Diskusi singkat lewat WhatsApp.", ""), ("Tanya lewat WhatsApp bila perlu", "Dipakai sendiri, tanpa pendamping"), ("bisa mulai dengan tanya jawab lewat WhatsApp ke Ananta, CPA, lalu dilanjutkan daring atau kunjungan", "bisa didampingi daring atau lewat kunjungan"),
      ("The indication appears right here; then send it to our WhatsApp to discuss.", "The indication appears right here."), (" Send it to our WhatsApp to discuss a realistic path.", ""), ("Ratios and Path, Send to WhatsApp", "Ratios and Path"), ("Indikasi langsung tampil di sini, lalu kirim hasilnya ke WhatsApp kami untuk dibahas.", "Indikasi langsung tampil di sini."),
      (" Kirim ke WhatsApp untuk pembahasan jalur yang realistis.", ""), ("Hasil langsung tampil di halaman ini, lalu bisa dikirim ke WhatsApp kami untuk dibahas.", "Hasil langsung tampil di halaman ini."), (" Ringkasan baru terkirim bila Anda sendiri menekan tombol WhatsApp.", " Jawaban Anda tidak dikirim ke mana pun."),
      (" Data baru berpindah saat Anda sendiri menekan tombol kirim lewat WhatsApp, dan yang terkirim hanya angka ringkas per bulan, bukan daftar transaksi.", ""), ("Laporan lengkap disiapkan tim, rinciannya dibahas lewat WhatsApp.", "Laporan lengkap disiapkan tim."),
      ("Pesan lewat WhatsApp, perikatan langsung", "Perikatan langsung"), (" Kalau Anda butuh rekomendasi yang cocok dengan bank atau kebutuhan Anda, hubungi kami lewat tombol WhatsApp.", ""), ("指标即时显示，然后发送到我们的 WhatsApp 详谈。", "指标即时显示。"), ("发送到 WhatsApp，我们一起讨论可行路线。", ""), ("比率与路线，发送到 WhatsApp", "比率与路线"),
      ("指標馬上出來，才寄去阮的 WhatsApp 討論。", "指標馬上出來。"), ("寄去 WhatsApp，做伙討論會行的路。", ""), ("比率佮路線，寄去 WhatsApp", "比率佮路線")]


def apps(t):
    """blok Apps di CA dan US: rincian modul dilipat; di beranda empat kartu sejajar"""
    if 'class="pa16"' not in t: return t
    a = t.index("<!--pa16-->"); z = t.index("<!--/pa16-->"); s = t[a:z]
    s = re.sub(r'<p class="ey">[^<]*</p>', "", s)
    if "pa16-d" not in s:
        s, n = re.subn(r'(<div class="pa16-two">(?:(?!<div class="pa16-act">).)*</div>)(<div class="pa16-act">(?:(?!</div>).)*</div>)', r'\2<details class="pa16-d"><summary>Lihat modul dan alat</summary>\1</details>', s, flags=re.S); assert n, "pa16-two"
        i = s.find('<div style="margin-top:36px"><div class="pa16-tw')
        if s.count('class="pa16-app') == 4:
            j = s.index('<div class="pa16-app'); assert i > j
            k = tutup(s, i); s = s[:j] + '<div class="pa16-4">' + s[j:i] + '</div><details class="pa16-d"><summary>Sistem lengkap atau satu alat saja</summary>' + s[i:k] + "</details>" + s[k:]
        LOG["blok apps diringkas"] += 1
    css = '<!--ap26--><style>.pa16 details.pa16-d{margin:16px 0 0!important;border:0!important;padding:0!important;background:none!important;max-width:none}.pa16-4 .pa16-rv,.pa16-4 .pa16-app{opacity:1!important;transform:none!important}.pa16 .pa16-d>summary{cursor:pointer;display:inline-flex!important;width:auto;padding:0 15px!important;margin:0;font-family:Poppins,system-ui,sans-serif!important;font-weight:500!important;align-items:center;gap:8px;min-height:40px;padding:0 15px;border:1px solid var(--ln);border-radius:999px;font-size:13.5px;list-style:none;color:#e8e8e8}.pa16-d>summary::-webkit-details-marker{display:none}.pa16 .pa16-d>summary:before{content:none!important}.pa16 .pa16-d>summary:after{position:static!important;content:"+";font-size:17px;color:var(--c,#fff)}.pa16 .pa16-d[open]>summary:after{content:"\\2212"}.pa16-d>*:not(summary){margin-top:14px}.pa16-d .pa16-ch span,.pa16-d .pa16-ch a{opacity:1;transform:none}.pa16-4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:34px;align-items:start}.pa16-4 .pa16-app{display:block;padding:0;border:0}.pa16-4 .pa16-v{max-width:none;margin-bottom:16px}.pa16-4 .pa16-two{grid-template-columns:minmax(0,1fr)}.pa16-4 .pa16-app h3 small{display:block;margin:4px 0 0;font-size:11.5px}.pa16-4 .pa16-act{margin-top:0}.pa16-4 .pa16-act a{height:40px;padding:0 14px}@media(max-width:900px){.pa16-4{grid-template-columns:repeat(4,minmax(230px,72%));overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:12px;gap:14px}.pa16-4 .pa16-app{scroll-snap-align:start}}.pa16-app:not(.pa16-4 *){border-top:0;padding-top:8px}.pa16-app:not(.pa16-4 *) .pa16-v{max-width:220px}</style><!--/ap26-->'
    s = re.sub(r"<!--ap26-->.*?<!--/ap26-->", "", s, flags=re.S); s = s.replace('<div class="pw">', css.replace("\\2212", "\\2212") + '<div class="pw">', 1)
    return t[:a] + s + t[z:]


B24 = '<link rel="stylesheet" href="/css/bagan24.css?v=%s"/>'


def pasang24(t, situs):
    if "/css/bagan24.css" in t: return t
    rujuk = rd(O + {"cariakuntan": "cariakuntan/layanan/kap/index.html", "updatesak": "updatesak/menghadapi-auditor/index.html"}[situs])
    c = re.search(r'<link[^>]*bagan24\.css[^>]*>(?:\s*<style[^>]*>:root\{--b-.*?</style>)?', rujuk, re.S).group(0); j = re.search(r'<script[^>]*bagan24\.js[^>]*></script>', rujuk).group(0)
    LOG["pasang bagan24 " + situs] += 1
    return t.replace("</head>", c + "</head>", 1).replace("</body>", j + "</body>", 1)


ALUR = '<figure class="b24" aria-label="Bagan: jalur audit"><figcaption>%s</figcaption><div class="b24-alur b4h">%s</div></figure>'


def alur(judul, tahap):
    o = ""
    for i, k in enumerate(tahap):
        if i: o += '<i class="b4p" style="--i:%d"></i>' % i
        o += '<div class="b4k%s">%s</div>' % (" b4z" if i == len(tahap) - 1 else "", "".join('<span class="b4n" style="--i:%d">%s</span>' % (i, x) for x in k))
    return ALUR % (judul, o)


def ca(f, t):
    u = f[len(O + "cariakuntan"):-10] if f.endswith("index.html") else f
    for a, b in WA:
        n = t.count(a)
        if n: t = t.replace(a, b); LOG["ca sisa kalimat WhatsApp"] += n
    t = re.sub(r"<p(?: style=\"[^\"]*\")?>\s*</p>", "", t)  # p ber-id atau ber-class diisi JS, jangan dibuang
    # kredensial kantor yang sudah tidak terkait (24 Des) ikut lepas
    t = ganti(t, r'<tr><th scope="row">[^<]*</th><td>(?:(?!</td>).)*(?:592/KM\.1/2023|232/KM\.1/PPPK/2020)(?:(?!</td>).)*</td></tr>', "", kunci="ca izin kantor lama dilepas")
    # langkah terakhir screening: dulu mengaku "terkirim lewat WhatsApp" padahal tidak ada pengiriman
    if 'id="f_done"' in t:
        x = {"/en/": "Your indication is in the result panel. Nothing you typed was sent anywhere.", "/zh/": "结果已显示在结果栏。您填写的内容没有发送到任何地方。", "/hokkien/": "結果已經佇結果欄。你填的資料無寄去任何所在。"}.get(u, "Indikasi Anda ada di panel hasil. Angka yang diketik tidak dikirim ke mana pun.")
        t = ganti(t, r'<label>[^<]*<input([^>]*id="f_nm"[^>]*?)/?></label>\s*<label>[^<]*<input([^>]*id="f_wa"[^>]*?)/?></label>', r'<input\1 hidden=""><input\2 hidden="">', kunci="ca form screening jujur")
        t = re.sub(r'<div class="done" id="f_done"[^>]*>.*?</div>', '<div class="done" id="f_done" style="display:block">%s</div>' % x, t, flags=re.S)
        t = re.sub(r'(id="f_done" style="display:block">.*?</div>)\s*<p class="privacy">.*?</p>', r"\1", t, flags=re.S)
    t = t.replace("· Kebijakan Privasi</span>", '· <a href="https://faindonesia.co.id/kebijakan-privasi/" rel="nofollow">Kebijakan Privasi</a></span>')
    t = ganti(t, r'<details class="fold"><summary>Rincian Layanan di FA Indonesia</summary><div class="citylist">[^<]*</div></details>', "", kunci="ca lipatan kosong")
    for a, b in [(" Rincian layanan ada di FA Indonesia: Konsultan Rumah Sakit, dan alat hitung gratisnya di Venus by FA Indonesia Rumah Sakit.", ""), (" Rincian layanan penerapan ada di FA Indonesia: Konsultan Penerapan PSAK, dan langkah per standar di UpdateSAK.", ""), ("Panduan lengkapnya ada di UpdateSAK: Buku Besar.", ""),
                 ("Penjelasan lengkap ada di UpdateSAK: Laporan Keuangan untuk SABH dan FA Indonesia: Panduan dan Template SABH.", ""), ("<p>Standar yang dipakai auditor bisa dibaca ringkas di UpdateSAK: Menghadapi Auditor.</p>", ""), (", atau langsung .</p></noscript>", ".</p></noscript>"),
                 (" Rincian layanan pendampingan ada di FA Indonesia: Pendampingan Audit.", "")]:
        if a in t: t = t.replace(a, b); LOG["ca rujukan tanpa link"] += 1
    # kotak penutup artikel dulu tanpa tombol
    aud = re.search(r"audit|kap-|auditor", u) and not re.search(r"kampanye", u) and "https://faindonesia.co.id/jasa-pendampingan-audit/" not in re.sub(r'<div class="cta-box">.*?</div>', "", t, flags=re.S)
    if aud: x = '<div class="cta-box"><h3>Audit Sudah Dekat?</h3><p style="color:var(--muted)">Delapan pertanyaan tentang data yang biasa diminta auditor. Hasilnya langsung tampil.</p><a class="btn btn-wa" href="https://faindonesia.co.id/jasa-pendampingan-audit/#cek-siap">Cek Kesiapan Audit</a></div>'
    else: x = '<div class="cta-box"><h3>Belum Yakin Butuh Jasa Apa?</h3><p style="color:var(--muted)">Lima pertanyaan. Hasilnya langsung menunjukkan jasa dan jenis kantor yang sesuai.</p><a class="btn btn-wa" href="/cek-kebutuhan/">Mulai Cek Kebutuhan</a></div>'
    t = ganti(t, r'<div class="cta-box"><h3>[^<]*</h3>\s*<p[^>]*>[^<]*</p>(?:\s*<a class="btn[^>]*>[^<]*</a>)?\s*</div>', x, kunci="ca kotak penutup " + ("audit" if aud else "umum"))
    t = apps(t)
    if u == "/cek-kebutuhan/" and '</p></header><form class="kb"' not in t:
        t = t.replace('</p><form class="kb" id="kb"', '</p></header><form class="kb" id="kb"', 1); i = t.index('id="kb-r"'); j = t.index("</header>", i); t = t[:j] + t[j + 9:]; LOG["ca cek-kebutuhan: pilihan kuis tak terbaca"] += 1
    if u == "/":
        t = pasang24(t, "cariakuntan")
        t = blok(t, "au26", '<section class="rx-s" id="audit"><div class="wrap"><div class="rx-hd"><h2 class="rx-h">Perlu Audit atau Tidak?</h2><p class="rx-lead">Cukup satu pemicu, laporan keuangan perlu diperiksa KAP.</p></div>' + alur("Pemicu sampai Laporan Auditor", [["Aset atau omzet Rp50 miliar", "Diminta bank, tender, investor", "Diatur OJK atau undang-undang"], ["Data dan laporan keuangan disiapkan"], ["KAP memeriksa"], ["Laporan auditor"]]) + '<p style="display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 0"><a class="btn btn-wa" href="/cek-wajib-audit/">Cek Wajib Audit, 1 Menit</a><a class="btn btn-line" href="/pendampingan-audit/">Dokumen yang Diminta Auditor</a></p></div></section>', sebelum='<section class="rx-s" id="peta">')
    if u == "/pendampingan-audit/":
        t = pasang24(t, "cariakuntan")
        t = t.replace('<span style="color:var(--muted);font-size:.9rem">Diskusi Awal tanpa Biaya</span>', '<a class="btn btn-wa" href="https://faindonesia.co.id/jasa-pendampingan-audit/">Lihat Jasa Pendampingan Audit</a>')
        t = blok(t, "ms26", rd(B + "ca_musim.html").strip(), sebelum='<div class="prose"><h2>Dokumen yang Biasa Diminta Auditor (PBC)</h2>')
        L = '<details class="lp24"><summary>%s</summary><div class="isi">%s</div></details>'
        if "lipat26" not in t:
            a, z = "<h2>Cara Menjawab Pertanyaan Auditor</h2>", "<h2>Kapan Perlu Pendamping</h2>"
            m = re.search(re.escape(a) + r"(<ol>.*?</ol>)", t, re.S)
            t = t.replace(m.group(0), a + "<!--lipat26-->" + '<figure class="b24" aria-label="Bagan: cara menjawab auditor"><div class="b24-lk b4h" style="--n:4"><ol style="display:contents">' + "".join('<li style="--i:%d">%s<span class="b4o">%d</span><span><b>%s</b></span></li>' % (i, "<i></i>" if i < 3 else "", i + 1, x) for i, x in enumerate(["Jawab tertulis", "Cocokkan angka", "Beri tanggal", "Hitung dampak koreksi"])) + "</ol></div></figure>" + L % ("Lihat rinciannya", m.group(1)))
            m = re.search(r"<h2>Tanya Jawab</h2>(.*?)</div>", t, re.S)
            q = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", m.group(1), re.S); assert len(q) == 3
            t = t.replace(m.group(0), "<h2>Tanya Jawab</h2>" + "".join('<details class="fold"><summary>%s</summary><p>%s</p></details>' % x for x in q) + "</div>"); LOG["ca pendampingan-audit dilipat"] += 1
    if 'class="pk-f"' in t and '<div class="pk-r"' not in t:   # wadah hasil cari izin ikut terbuang, kolom cari diam saja
        i = t.index("</form>", t.index('class="pk-f"')) + 7; t = t[:i] + '<div class="pk-r" hidden aria-live="polite"></div>' + t[i:]; LOG["ca cari izin hidup lagi"] += 1
    t = t.replace(", atau minta kami carikan yang mau datang ke ", " untuk kantor yang mau datang ke ")
    t = t.replace("/js/kw30.js?v=8203eccc", "/js/kw30.js?v=20261226")
    if u == "/cek-wajib-audit/" and 'class="kw-res"' not in t:   # wadah hasil ikut terbuang 16 Des, kuis berhenti di klik pertama
        a = "<noscript><p>Kuis ini memerlukan JavaScript."; assert a in t; t = t.replace(a, '<div class="kw-res" hidden aria-live="polite"></div>' + a, 1); LOG["ca kuis wajib audit hidup lagi"] += 1
    if u == "/cek-wajib-audit/" and "<!--pa16-->" in t:
        t = pasang24(t, "cariakuntan")
        i, j = t.index("<!--pa16-->"), t.index("<!--/pa16-->"); t = t[:i] + "<!--/kw26-->" + t[j + 12:] if 0 else t[:i] + t[j + 12:]
        k = t.index('<h2 id="pt">'); t = t[:k] + "<!--al26-->" + alur("Kalau Wajib Audit, Ini Alurnya", [["Tutup buku 31 Desember"], ["Laporan keuangan disusun"], ["KAP memeriksa"], ["Laporan auditor"], ["RUPS dan SABH", "SPT Badan"]]) + "<!--/al26-->" + t[k:]; LOG["ca cek-wajib-audit: bagan"] += 1
        t = t.replace("<p>Di lapangan, alasan audit", '<p><a href="/pendampingan-audit/">Lihat dokumen yang diminta auditor dan contoh jadwalnya</a>.</p><p>Di lapangan, alasan audit', 1)
    if u == "/layanan/kap/" and "kota26" not in t:
        a = t.index('<h2 id="sumatera"'); m = [x for x in re.finditer(r'<h2 id="(\w[\w-]*)"[^>]*>(KAP di [^<]*)</h2>(<div class="citylist">.*?</div>)', t[a:], re.S)]; assert len(m) == 6
        z = a + m[-1].end(); t = t[:a] + '<!--kota26--><h2>KAP per Wilayah</h2>' + "".join('<details class="lp24" id="%s"><summary>%s</summary><div class="isi">%s</div></details>' % x.groups() for x in m) + t[z:]; LOG["ca kota KAP dilipat"] += 1
    return t


def us(f, t):
    u = f[len(O + "updatesak"):-10] if f.endswith("index.html") else f
    t = t.replace("Tanya lewat WhatsApp bila perlu", "Dipakai sendiri, tanpa pendamping"); t = apps(t)
    t = t.replace("/js/app.js?v=5a9349dc", "/js/app.js?v=20261226")
    if u == "/": t = t.replace("</a>Cek PSAK 118</div>", "</a></div>").replace("<li>Cek PSAK 118</li>", "")
    if u.startswith("/standar-audit/"): t = t.replace('style="--c:#F59E0B"', 'style="--c:#B45309"')
    if u.startswith("/psak/"):
        for k in ("contoh-27", "kesalahan-27"):
            if 'id="%s"' % k not in t: t = ganti(t, r'<li><a href="#%s">[^<]*</a></li>' % k, "", kunci="us daftar isi mati")
    if u == "/dosen/bahan-ajar/":
        i = t.index('<header class="rxh"'); h = t.index("</header>", i); g = t.index('<div class="ds-grid">')
        if g < h: t = t[:h] + t[h + 9:]; t = t[:g] + "</header>" + t[g:]; LOG["us bahan-ajar: judul tak terbaca"] += 1
    if u in ("/menghadapi-auditor/", "/standar-audit/"):
        r = rd(B + "us_rel.html").strip()
        if u == "/menghadapi-auditor/":
            t = blok(t, "rl26", r, sebelum='<h2 id="permintaan-auditor-dan-dasar-standarnya">')
            a = "Pendamping tidak memengaruhi opini dan untuk satu entitas tidak boleh sekaligus menjadi auditornya.</p>"
            if "faindonesia.co.id/jasa-pendampingan-audit/" not in t: assert a in t; t = t.replace(a, a[:-4] + ' Layanannya ada di <a href="https://faindonesia.co.id/jasa-pendampingan-audit/">pendampingan audit FA Indonesia</a>.</p>')
    return t


DESC = {("faindonesia", k): v for k, v in {
    "/apps/": "Empat aplikasi buatan FA Indonesia: Jupiter untuk laporan keuangan siap audit, Saturn untuk audit KAP, Venus untuk valuasi dan kredit, Galaxy untuk belajar.",
    "/saturn/": "Saturn by FA Indonesia: software kertas kerja audit untuk KAP. Materialitas, risiko per asersi, program audit, review notes, sign-off berjenjang. Demo gratis.",
    "/fa-venus-rumah-sakit/": "Toolkit rumah sakit Venus by FA Indonesia: unit cost berbasis ABC, analisis ABC-VEN obat, cek koding BPJS INA-CBG, dan analis AI. Gratis dicoba.",
    "/aplikasi-audit-kap/": "Software audit untuk KAP: kertas kerja digital, materialitas, penilaian risiko, dan sign-off berjenjang di Saturn by FA Indonesia."}.items()}
DESC.update({("cariakuntan", k): v for k, v in {
    "/layanan/kap/": "Cari KAP dan jasa audit laporan keuangan di 113 kota, dari Aceh sampai Papua: kapan wajib audit, kelas KAP yang diminta bank, dan perkiraan waktunya.",
    "/artikel/jasa-audit-laporan-keuangan-cara-memilih-kap/": "Jasa audit laporan keuangan: kapan wajib, cara memilih KAP berizin, apa yang menentukan biaya, dan alur dari penawaran sampai laporan terbit.",
    "/artikel/audit-perusahaan-peternakan-agribisnis-aset-biologis/": "Audit peternakan dan agribisnis: aset biologis menurut PSAK 241, kemitraan plasma, mortalitas, dan stok pakan. Ini yang disiapkan sebelum KAP datang.",
    "/artikel/cara-lapor-spt-tahunan-badan-coretax/": "Cara lapor SPT Tahunan PPh Badan di Coretax: batas waktu, dokumen, langkah pengisian, denda Rp1.000.000, dan kesalahan yang sering terjadi.",
    "/artikel/syarat-cara-cek-nib-oss-rba-2026/": "Cara cek dan mengurus NIB di OSS RBA setelah PP 28/2025: tingkat risiko, izin yang dibutuhkan, dan pembaruan KBLI untuk kredit bank dan tender."}.items()})
DESC.update({("updatesak", k): v for k, v in {
    "/dosen/panduan-submit-scopus/": "Langkah submit artikel akuntansi ke jurnal Scopus: memilih jurnal, cek jurnal bajakan, struktur naskah, cover letter, dan balasan reviewer.",
    "/buku-besar/": "Buku besar akuntansi: pengertian, struktur bagan akun, contoh posting jurnal, neraca saldo, rekonsiliasi, dan kesalahan yang ditolak auditor.",
    "/menghadapi-auditor/": "Panduan perusahaan yang diaudit KAP: daftar PBC, konfirmasi, stock opname, koreksi audit, representasi manajemen, dan opini, dengan rujukan SA IAPI.",
    "/akuntansi-rumah-sakit/": "Akuntansi rumah sakit: SAK EP, ISAK 335, atau SAP; pendapatan BPJS INA-CBG (PSAK 115), piutang klaim, sewa alat medis (PSAK 116), dan persediaan obat."}.items()})
assert all(100 <= len(v) <= 160 for v in DESC.values()), [(k, len(v)) for k, v in DESC.items() if not 100 <= len(v) <= 160]


def desc(s, f, t):
    v = DESC.get((s, f[len(O + s):-10]))
    if not v: return t
    m = re.search(r'<meta(?=[^>]*name="description")[^>]*content="([^"]*)"', t); a = m.group(1)
    if a == v: return t
    LOG["description dirapikan"] += 1; return t.replace('"%s"' % a, '"%s"' % v)


kena = 0
for s, fn in (("faindonesia", fa), ("cariakuntan", ca), ("updatesak", us)):
    for f in sorted(glob.glob(O + s + "/**/*.html", recursive=True)):
        t = rd(f)
        if "<html" not in t[:400].lower() and "<!doctype" not in t[:200].lower(): continue
        try:
            n = desc(s, f, fn(f, t))
            if f.endswith("/ananta-w-sasongko/index.html"):   # keterangan sertifikat hilang, tombol lihat sertifikat error
                n = re.sub(r'(<div class="lb" id="lb"[^>]*>(?:(?!</div>).)*?<img alt="">)(?:<p>\s*</p>)?</div>', r'\1<p class="cp"></p></div>', n); n = n.replace("<span>Profil di CariAkuntan · Profil di UpdateSAK · ", "<span>")
        except Exception as e: print("GAGAL", f, repr(e)[:300]); raise
        if n != t:
            kena += 1
            if not DRY: open(f, "w", encoding="utf-8").write(n)
f = O + "cariakuntan/js/kw30.js"; t = rd(f); a = "btn('Pesan Jasa via WhatsApp',m)"
if a in t:
    kena += 1; t = t.replace(a, "((w||luar)?'<a class=\"btn btn-wa\" href=\"https://faindonesia.co.id/jasa-pendampingan-audit/#cek-siap\">Cek Kesiapan Audit</a><a class=\"btn btn-line\" href=\"/pendampingan-audit/\">Dokumen yang Diminta Auditor</a>':'<a class=\"btn btn-wa\" href=\"/cek-kebutuhan/\">Cek Kebutuhan Jasa</a>')")
    if not DRY: open(f, "w", encoding="utf-8").write(t)
f = O + "updatesak/js/app.js"; t = rd(f); a = '$("#form").reset();'
if a in t:   # tombol ber-id "reset" menutupi form.reset(), jadi Kosongkan error
    kena += 1; t = t.replace(a, 'HTMLFormElement.prototype.reset.call($("#form"));')
    if not DRY: open(f, "w", encoding="utf-8").write(t)
# lastmod hanya untuk halaman yang isinya memang berubah
UBAH = {"faindonesia": ["/", "/jasa-pendampingan-audit/", "/jasa-penyusunan-laporan-keuangan/", "/artikel/"], "cariakuntan": ["/", "/pendampingan-audit/", "/cek-wajib-audit/", "/cek-kebutuhan/", "/layanan/kap/", "/cara-kerja/"], "updatesak": ["/", "/menghadapi-auditor/", "/dosen/bahan-ajar/"]}
for s, L in UBAH.items():
    f = O + s + "/sitemap.xml"; t = n = rd(f); host = {"faindonesia": "faindonesia.co.id", "cariakuntan": "ca.faindonesia.co.id", "updatesak": "us.faindonesia.co.id"}[s]
    for u in L: n = re.sub(r"(<loc>https://%s%s</loc>\s*<lastmod>)[^<]*" % (re.escape(host), re.escape(u)), r"\g<1>2026-12-26", n)
    if n != t:
        kena += 1
        if not DRY: open(f, "w", encoding="utf-8").write(n)
for k, v in LOG.most_common(): print(v, k)
print("berubah", kena)
