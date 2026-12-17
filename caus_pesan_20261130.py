#!/usr/bin/env python3
"""CA = Pesan Jasa + edukasi kewajiban lapor dan deadline; US = Pesan Konsultan (30 Nov 2026).
Bos 30 Nov: "CA itu harusnya bisnisnya sesimpel Grab ... Pesan Jasa aja jangan Pesan Akuntan"; "US juga gitu. Kalau US itu Pesan Konsultan";
"CA lebih ke edukasi aturan kewajiban lapor aja dan nakut nakutin deadline"; "Jalankan semua".
BEKERJA DI out/cariakuntan + out/updatesak, idempoten, --dry. Konten: fa_content/kw20261130/.
JALANKAN PALING AKHIR untuk CA dan US (sesudah caus_reach_20261128.py, toko_tab_20261129.py, caus_hero_sendiri_20261129.py,
fa_dampingi_audit_20261129.py), lalu `python3 shared/thin_noindex.py out cariakuntan`.
CA:
 1. Halaman baru: /kalender-kewajiban/, /cek-wajib-audit/, /kewajiban/{lkpm,spt-tahunan-badan,rups-laporan-tahunan,audit-yayasan,rat-koperasi}/,
    /artikel/tutup-buku-31-desember-kapan-pesan-auditor/ (template: artikel live /artikel/beda-kap-kja-kkp-kjpp/).
 2. Beranda: hero "Pesan Jasa ... Sebelum Deadline" + deadline terdekat + form Pesan Jasa (blok <!--pj30-home-->); hero LK Siap Bank turun jadi H2.
 3. Tabel rx28 di semua halaman: judul "Pesan Jasa: ...", tombol "Pesan Jasa", pesan WA memuat "Pesan jasa.".
 4. Footer: link Kalender Kewajiban + Cek Wajib Audit (<!--kw30f-->); kartu artikel di /artikel/; sitemap; llms.
US:
 5. Tabel rx28: judul "Pesan Konsultan: ...", tombol "Pesan Konsultan", pesan WA memuat "Pesan konsultan."; tombol hero beranda "Pesan Konsultan"."""
import os, re, sys, json, hashlib, html, urllib.parse
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, 'fa_content', 'kw20261130'))
import konten as K, konten2 as K2
CA = os.path.join(ROOT, 'out', 'cariakuntan'); US = os.path.join(ROOT, 'out', 'updatesak')
DRY = '--dry' in sys.argv; changed = []
WA = 'https://wa.me/6282245260121?text='
TODAY = '2026-11-30'
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s):
    old = rd(p) if os.path.exists(p) else None
    if old == s: return
    changed.append(os.path.relpath(p, ROOT))
    if not DRY:
        os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
def sub1(pat, rep, s, flags=re.S):
    out, n = re.subn(pat, lambda m: rep, s, count=1, flags=flags)
    assert n == 1, 'pola tidak ketemu: ' + pat[:80]
    return out
def q(s): return urllib.parse.quote(s, safe='')
def esc(s): return html.escape(s, quote=True)
KW30F = '<!--kw30f--> · <a href="/kalender-kewajiban/">Kalender Kewajiban</a> · <a href="/cek-wajib-audit/">Cek Wajib Audit</a> · <a href="/lk-siap-bank/">LK Siap Bank</a> · <a href="/cara-kerja/">Cara Kerja</a><!--/kw30f-->'
FOOT_NEW = '<!--rx13n-->' + KW30F + ' · <a href="/magang/">Magang</a>'
NAV_OLD = re.compile(r'(<nav aria-label="Menu" class="tabs">)<a (aria-current="page" )?href="/lk-siap-bank/">LK Siap Bank</a>')
def nav_fix(t, rel):
    cur = rel.startswith('kalender-kewajiban/') or rel.startswith('kewajiban/')
    t = NAV_OLD.sub(lambda m: m.group(1) + '<a %shref="/kalender-kewajiban/">Kalender Kewajiban</a>' % ('aria-current="page" ' if cur else ''), t, count=1)
    return t
SRC = os.path.join(ROOT, 'fa_content', 'kw20261130')
CSS = rd(os.path.join(SRC, 'kw30.css')); JS = rd(os.path.join(SRC, 'kw30.js'))
vc = hashlib.md5(CSS.encode()).hexdigest()[:8]; vj = hashlib.md5(JS.encode()).hexdigest()[:8]
wr(os.path.join(CA, 'css', 'kw30.css'), CSS); wr(os.path.join(CA, 'js', 'kw30.js'), JS)
CSSLINK = '<link href="/css/kw30.css?v=%s" id="kw30-css" rel="stylesheet"/>' % vc
JSTAG = '<script defer id="kw30-js" src="/js/kw30.js?v=%s"></script>' % vj
def add_assets(t):
    t = re.sub(r'<link href="/css/kw30\.css\?v=[^"]*" id="kw30-css" rel="stylesheet"/>', '', t)
    t = re.sub(r'<script defer id="kw30-js" src="/js/kw30\.js\?v=[^"]*"></script>', '', t)
    t = t.replace('</head>', CSSLINK + '</head>', 1)
    return t.replace('</body>', JSTAG + '</body>', 1)

# ---------- kota untuk datalist ----------
src_c = rd(os.path.join(ROOT, 'cariakuntan', 'cities.py'))
KOTA = re.findall(r'^\("([^"]+)"', src_c, re.M)
for d in sorted(os.listdir(os.path.join(CA, 'kota'))):
    if os.path.isdir(os.path.join(CA, 'kota', d)):
        n = ' '.join(w.capitalize() for w in d.split('-'))
        if n not in KOTA: KOTA.append(n)
KOTA = sorted(set(KOTA))
DATALIST = '<datalist id="kw-kota">' + ''.join('<option value="%s"></option>' % esc(k) for k in KOTA) + '</datalist>'

def pesan_box(src, jasa=None, kep=None, h='h2', judul='Pesan Jasa', intro='Pilih jasa dan kota, lalu kirim lewat WhatsApp. Tanpa form panjang, diskusi awal tanpa biaya.'):
    oj = ''.join('<option%s>%s</option>' % (' selected' if j == jasa else '', esc(j)) for j in K.JASA)
    ok = '<option value="">Pilih keperluan</option>' + ''.join('<option%s>%s</option>' % (' selected' if k == kep else '', esc(k)) for k in K.KEP)
    default = 'Halo, saya dari cariakuntan.com (%s). Mau pesan jasa.' % src
    return ('<section class="kw-pesan" id="pesan-jasa" aria-label="Pesan Jasa"><%s>%s</%s><p>%s</p>' % (h, judul, h, intro)
        + '<form class="kw-form" action="https://wa.me/6282245260121" method="get" target="_blank" data-src="%s">' % esc(src)
        + '<label><span>1. Jasa</span><select data-k="jasa">%s</select></label>' % oj
        + '<label><span>2. Kota</span><input data-k="kota" list="kw-kota" placeholder="Contoh: Surabaya" autocomplete="off"/></label>'
        + '<label><span>3. Keperluan</span><select data-k="kep">%s</select></label>' % ok
        + '<input type="hidden" name="text" value="%s"/>' % esc(default)
        + '<button class="btn btn-wa arrow" type="submit">Pesan via WhatsApp</button></form>' + DATALIST
        + '<p class="kw-note">Audit dikerjakan Kantor Akuntan Publik yang independen, penyusunan laporan keuangan oleh Kantor Jasa Akuntansi berizin, penilaian oleh KJPP. Perikatan audit ditandatangani langsung antara perusahaan Anda dan KAP. <a href="/cara-kerja/">Lihat cara kerja</a>.</p></section>')

def cards(items=None):
    items = items or K.DEADLINES
    out = []
    for iso, judul, siapa, href, sanksi in items:
        tag = 'a' if href else 'div'
        out.append('<%s class="kw-card" data-kw-d="%s"%s><span class="kw-d">%s</span><b>%s</b><span class="kw-n">&nbsp;</span><p>%s. %s</p></%s>'
                   % (tag, iso, (' href="%s"' % href) if href else '', K.tgl(iso), esc(judul), esc(siapa), esc(sanksi), tag))
    return '<div class="kw-cd">' + ''.join(out) + '</div>'

def table_all():
    rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (K.tgl(i), ('<a href="%s">%s</a>' % (h, esc(j))) if h else esc(j), esc(s), esc(x)) for i, j, s, h, x in K.DEADLINES)
    return '<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Tanggal</th><th>Kewajiban</th><th>Siapa</th><th>Bila Terlambat atau Terlewat</th></tr></thead><tbody>%s</tbody></table></div>' % rows

def faq_html(faq):
    return '<h2 id="tanya-jawab">Pertanyaan Umum</h2>' + ''.join('<details class="fold"><summary>%s</summary><p>%s</p></details>' % (esc(a), esc(b)) for a, b in faq)

# ---------- template halaman ----------
TPL = rd(os.path.join(CA, 'artikel', 'beda-kap-kja-kkp-kjpp', 'index.html'))
T_OT = 'Beda KAP, KJA, KKP, dan KJPP: Siapa Mengerjakan Apa'
T_OD = 'Penjelasan singkat perbedaan Kantor Akuntan Publik, Kantor Jasa Akuntansi, Kantor Konsultan Pajak, dan Kantor Jasa Penilai Publik.'
T_OU = 'https://ca.faindonesia.co.id/artikel/beda-kap-kja-kkp-kjpp/'
OGIMG = 'https://ca.faindonesia.co.id/img/og-page/beranda.jpg'
NAV_W = '<a aria-current="page" href="/artikel/">Wawasan</a>'

def build(slug, title, desc, h1, label, sub, inner, ldtype, faq, crumb2=None, is_article=False, waq=None):
    assert len(title) <= 65, (slug, len(title)); assert len(desc) <= 158, (slug, len(desc))
    url = 'https://ca.faindonesia.co.id/%s/' % slug
    t = TPL
    t = sub1(r'<title>.*?</title>', '<title>%s</title>' % esc(title), t)
    t = t.replace(T_OD, esc(desc)).replace(T_OU, url).replace(esc(T_OT), esc(title)).replace(T_OT, esc(title))
    t = t.replace('https://ca.faindonesia.co.id/img/og-art/beda-kap-kja-kkp-kjpp.jpg', OGIMG)
    if not is_article: t = t.replace('<meta content="article" property="og:type"/>', '<meta content="website" property="og:type"/>').replace(NAV_W, '<a href="/artikel/">Wawasan</a>')
    old_q = q('Beda KAP, KJA, KKP, dan KJPP')
    t = t.replace(old_q, q(waq or h1))
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Beranda", "item": "https://ca.faindonesia.co.id/"}]
    if crumb2: crumbs.append({"@type": "ListItem", "position": 2, "name": crumb2[0], "item": "https://ca.faindonesia.co.id" + crumb2[1]})
    crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": h1, "item": url})
    node = {"@type": ldtype, "name" if ldtype != 'Article' else "headline": h1, "description": desc, "url": url, "inLanguage": "id-ID",
            "publisher": {"@type": "Organization", "name": "cariakuntan.com", "url": "https://ca.faindonesia.co.id/"}}
    if ldtype == 'Article': node.update({"datePublished": TODAY, "dateModified": TODAY, "author": {"@type": "Organization", "name": "cariakuntan.com"}, "image": OGIMG})
    if ldtype == 'WebApplication': node.update({"applicationCategory": "BusinessApplication", "operatingSystem": "Web", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "IDR"}})
    graph = [node, {"@type": "BreadcrumbList", "itemListElement": crumbs}]
    if faq: graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in faq]})
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + '</script>'
    t = sub1(r'<script type="application/ld\+json">.*?</script>', ld, t)
    cr = '<a href="/">Beranda</a>' + (' / <a href="%s">%s</a>' % (crumb2[1], crumb2[0]) if crumb2 else '')
    head = ('<header class="rxh"><p class="crumb">%s</p><p class="label" style="margin-top:14px">%s</p><h1>%s</h1><p class="sub">%s</p>%s</header>'
            % (cr, esc(label), esc(h1), esc(sub), ('<p class="meta-line">Tim cariakuntan.com · %s</p>' % K.tgl(TODAY)) if is_article else ''))
    rx28s = re.search(r'<!--rx28s-->.*?<!--/rx28s-->', TPL, re.S).group(0)
    t = sub1(r'(?<=<main class="wrap art">).*?(?=</main>)', head + rx28s + '<!--kw30-page-->' + inner + '<!--/kw30-page-->', t)
    t = nav_fix(t, slug + '/')
    if '<!--kw30f-->' in t: t = re.sub(r'<!--kw30f-->.*?<!--/kw30f-->', lambda m: KW30F, t, count=1, flags=re.S)
    elif '<!--rx13n--> · <a href="/magang/">Magang</a>' in t: t = t.replace('<!--rx13n--> · <a href="/magang/">Magang</a>', '<!--rx13n-->' + KW30F + ' · <a href="/magang/">Magang</a>', 1)
    t = add_assets(t)
    assert t.count('<h1') == 1 and '—' not in t[t.find('<main'):], slug
    wr(os.path.join(CA, slug, 'index.html'), t)
    return url

NEW = []
# 1a. halaman kewajiban
for slug, p in K.PAGES.items():
    iso = p['deadline']
    top = cards([d for d in K.DEADLINES if d[0] == iso][:1])
    inner = (top + '<article class="prose">' + p['body'] + faq_html(p['faq']) + '<p class="src">' + esc(p['src']) + '</p></article>'
             + pesan_box(p['h1'], p['jasa'], p['kep'])
             + '<p class="more" style="margin-top:18px"><a href="/kalender-kewajiban/">Lihat semua deadline di Kalender Kewajiban Lapor 2027 →</a></p>')
    NEW.append(build(slug, p['title'], p['desc'], p['h1'], p['label'], p['sub'], inner, 'WebPage', p['faq'], crumb2=('Kalender Kewajiban', '/kalender-kewajiban/')))
# 1b. kalender
k = K2.KALENDER
inner = ('<article class="prose">' + K2.KALENDER_BODY_ATAS + '</article>' + cards()
         + '<article class="prose"><h2 id="semua">Semua Deadline 2027 dalam Satu Tabel</h2>' + table_all() + K2.KALENDER_BODY_BAWAH
         + faq_html(K2.KALENDER_FAQ) + '<p class="src">' + esc(K.SUMBER) + '</p></article>' + pesan_box('Kalender Kewajiban 2027'))
NEW.insert(0, build(k['slug'], k['title'], k['desc'], k['h1'], k['label'], k['sub'], inner, 'WebPage', K2.KALENDER_FAQ))
# 1c. kuis
k = K2.KUIS
inner = (K2.kuis_html() + '<article class="prose">' + K2.KUIS_BODY + faq_html(K2.KUIS_FAQ)
         + '<p class="src">Dasar: UU 40/2007 tentang Perseroan Terbatas Pasal 68; UU 16/2001 jo. UU 28/2004 tentang Yayasan Pasal 52. Ringkasan informatif, bukan nasihat hukum.</p></article>'
         + pesan_box('Cek Wajib Audit', 'Audit Laporan Keuangan (KAP)'))
NEW.insert(1, build(k['slug'], k['title'], k['desc'], k['h1'], k['label'], k['sub'], inner, 'WebApplication', K2.KUIS_FAQ))
# 1c2. cara kerja (Bos 30 Nov 07.35: langsung ke KAP, fee tidak diumbar, pendampingan dan audit pihak berbeda)
CK_BODY = '''
<h2 id="langkah">Empat Langkah</h2>
<ol>
<li><b>Pesan lewat WhatsApp.</b> Pilih jasa, kota, dan keperluan di form Pesan Jasa. Pesan Anda langsung terbuka di WhatsApp, tanpa daftar akun.</li>
<li><b>Diskusi awal.</b> Kami tanyakan keperluan, tahun buku, jumlah transaksi, dan tenggat Anda, lalu menyarankan jenis kantor yang tepat: KAP untuk audit, KJA untuk penyusunan laporan keuangan, KJPP untuk penilaian.</li>
<li><b>Perikatan langsung dengan kantor berizin.</b> Untuk audit, perusahaan Anda menandatangani surat perikatan langsung dengan Kantor Akuntan Publik. Opini dan laporan auditor sepenuhnya tanggung jawab KAP tersebut.</li>
<li><b>Pendampingan bila diperlukan.</b> Bila pembukuan perlu dirapikan dulu supaya siap diaudit, pendampingan dikerjakan pihak yang berbeda dari auditor.</li>
</ol>
<h2 id="independen">Pendampingan dan Audit Selalu Pihak Berbeda</h2>
<p>Kode Etik Profesi Akuntan Publik mewajibkan auditor independen dari laporan yang diauditnya. Karena itu, pihak yang membantu menyusun atau merapikan laporan keuangan tidak ikut mengaudit laporan yang sama. Penyusun laporan keuangan dan auditor selalu dua pihak yang berbeda, dan Anda bisa melihat izin masing-masing kantor di <a href="/cek-izin/">Cek Izin</a>.</p>
<h2 id="sebelum-pesan">Yang Membantu Saat Pesan</h2>
<ul>
<li>Keperluan laporan: RUPS dan SABH, SPT Badan, kredit bank, tender, investor, atau pemberi hibah.</li>
<li>Tahun buku dan tenggat yang dikejar. Lihat <a href="/kalender-kewajiban/">Kalender Kewajiban Lapor 2027</a>.</li>
<li>Bentuk badan usaha dan perkiraan total aset atau omzet. Cek dulu lewat <a href="/cek-wajib-audit/">Cek Wajib Audit</a>.</li>
<li>Apakah laporan tahun lalu pernah diaudit.</li>
</ul>
'''
CK_FAQ = [("Apakah kontrak audit dengan cariakuntan.com?", "Tidak. Perikatan audit ditandatangani langsung antara perusahaan Anda dan Kantor Akuntan Publik yang mengaudit."),
          ("Boleh pihak yang menyusun laporan keuangan sekaligus mengaudit?", "Tidak. Sesuai kode etik profesi akuntan publik, penyusun laporan keuangan dan auditor harus pihak yang berbeda."),
          ("Bisa minta kantor di kota saya?", "Bisa. Tulis kotanya di form Pesan Jasa. Daftar kantor berizin per kota juga ada di menu Cari Kantor.")]
inner = ('<article class="prose">' + CK_BODY + faq_html(CK_FAQ) + '</article>' + pesan_box('Cara Kerja'))
NEW.insert(2, build('cara-kerja', 'Cara Kerja Pesan Jasa: Langsung ke KAP, KJA, dan KJPP Berizin',
    'Cara pesan jasa audit, laporan keuangan, dan penilaian. Perikatan langsung dengan kantor berizin; pendampingan dan audit selalu dikerjakan pihak berbeda.',
    'Cara Kerja Pesan Jasa', 'Pesan Jasa · Cara Kerja', 'Pesan lewat WhatsApp, perikatan langsung dengan kantor berizin, dan pendampingan yang selalu terpisah dari audit.',
    inner, 'WebPage', CK_FAQ))
# 1d. artikel
k = K2.ARTIKEL
inner = ('<p class="tldr"><b>Intinya:</b> Tunjuk auditor sebelum 31 Desember 2026 supaya stock opname, kas opname, dan pisah batas akhir tahun bisa disaksikan. Bila terlambat, saldo akhir tahun harus dibuktikan dengan prosedur alternatif yang lebih panjang dan berisiko pada opini.</p>'
         + cards([d for d in K.DEADLINES if d[0] in ('2026-12-31', '2027-04-30', '2027-06-30')][:3])
         + '<article class="prose">' + K2.ARTIKEL_BODY + faq_html(K2.ARTIKEL_FAQ) + '<p class="src">' + esc(K2.ARTIKEL_SRC) + '</p></article>'
         + pesan_box('Tutup Buku 31 Desember', 'Audit Laporan Keuangan (KAP)'))
NEW.append(build(k['slug'], k['title'], k['desc'], k['h1'], k['label'], k['sub'], inner, 'Article', K2.ARTIKEL_FAQ, crumb2=('Wawasan', '/artikel/'), is_article=True))

# ---------- 2. beranda CA ----------
p = os.path.join(CA, 'index.html'); h = rd(p)
nxt = ''.join('<li data-kw-d="%s"><span class="kw-n">&nbsp;</span><a href="%s">%s<span>%s</span></a></li>' % (i, hr or '/kalender-kewajiban/', esc(j), K.tgl(i)) for i, j, s, hr, x in K.DEADLINES)
HERO = ('<!--pj30-home--><section class="hero kw-hero"><div class="wrap rx-hg"><div><p class="label">Pesan Jasa · Kalender Kewajiban 2027</p>'
        '<h1>Pesan Jasa Audit dan Laporan Keuangan, <em>Sebelum Deadline.</em></h1>'
        '<p class="sub">Tutup buku 31 Desember tinggal hitungan hari. Setelah itu blokir SABH, LKPM, SPT Badan, dan RUPS tahunan datang berurutan. Pilih jasanya, kirim lewat WhatsApp, kantor berizin yang mengerjakan.</p>'
        '<div class="cta"><a class="btn btn-wa arrow" href="#pesan-jasa">Pesan Jasa</a><a class="btn btn-line" href="/kalender-kewajiban/">Kalender Kewajiban 2027</a></div>'
        '<a class="rx-link" href="/cek-wajib-audit/">Cek: apakah perusahaan saya wajib audit?</a></div>'
        '<div class="kw-next" aria-label="Deadline terdekat"><b>Deadline Terdekat</b><ol>' + nxt + '</ol><a class="kw-all" href="/kalender-kewajiban/">Semua deadline 2027 →</a></div></div></section>'
        + pesan_box('beranda', h='h2', intro='Pilih jasa, kota, dan keperluan. Pesan Anda langsung terbuka di WhatsApp, tanpa form panjang dan tanpa biaya diskusi awal.')
        + '<!--/pj30-home-->')
if '<!--pj30-home-->' in h: h = sub1(r'<!--pj30-home-->.*?<!--/pj30-home-->', HERO, h)
else: h = sub1(r'<!--lsb20-home-->', HERO + '<!--lsb20-home-->', h)
# hero LK Siap Bank turun jadi H2 (tetap tampil di bawah form)
h = h.replace('<h1>Laporan Keuangan Siap Bank, <em>Jadi dalam 10 Menit.</em></h1>', '<h2 class="kw-h1b">Laporan Keuangan Siap Bank, <em>Jadi dalam 10 Menit.</em></h2>')
if '.kw-h1b{' not in CSS: pass
H_TITLE = 'Pesan Jasa Audit dan Laporan Keuangan Sebelum Deadline | CariAkuntan'
H_TITLE = 'Pesan Jasa Audit dan LK Sebelum Deadline | CariAkuntan'
H_DESC = 'Pesan jasa audit, penyusunan laporan keuangan, dan penilaian lewat WhatsApp. Plus kalender deadline 2027: blokir SABH, LKPM, SPT Badan, RUPS, dan RAT.'
assert len(H_TITLE) <= 65 and len(H_DESC) <= 158, (len(H_TITLE), len(H_DESC))
OT = re.search(r'<title>(.*?)</title>', h).group(1)
OD = re.search(r'<meta content="([^"]*)" name="description"/>', h).group(1)
if OT != esc(H_TITLE): h = h.replace(OT, esc(H_TITLE))
if OD != esc(H_DESC): h = h.replace(OD, esc(H_DESC))
assert h[h.find('<main'):].count('<h1') == 1
h = add_assets(h)
wr(p, h)

# ---------- 3 + 4. sapu semua halaman CA dan US ----------
def rx28_fix(t, word, wtext):
    def f(m):
        b = m.group(0)
        b = re.sub(r'<h2><i aria-hidden="true"></i>(?!%s: )' % word, '<h2><i aria-hidden="true"></i>%s: ' % word, b)
        b = re.sub(r'(class="rx28w"[^>]*>)Chat WhatsApp</a>', r'\1%s</a>' % word, b)
        b = re.sub(r'(class="rx28w" data-rx28="[^"]+" href="https://wa\.me/6282245260121\?text=[^"]*?%29\.%20)(?!' + re.escape(q(wtext)) + ')', lambda mm: mm.group(1) + q(wtext), b)
        return b
    return re.sub(r'<!--rx28-->.*?<!--/rx28-->', f, t, flags=re.S)
FOOT_OLD = '<!--rx13n--> · <a href="/magang/">Magang</a>'
n_ca = n_us = 0
for base, word, wtext in ((CA, 'Pesan Jasa', 'Pesan jasa. '), (US, 'Pesan Konsultan', 'Pesan konsultan. ')):
    for dp, dn, fn in os.walk(base):
        for f in fn:
            if not f.endswith('.html'): continue
            fp = os.path.join(dp, f); t = rd(fp); o = t
            if '<!--rx28-->' in t: t = rx28_fix(t, word, wtext)
            if base == CA and FOOT_OLD in t and '<!--kw30f-->' not in t: t = t.replace(FOOT_OLD, FOOT_NEW, 1)
            if base == CA and '<!--kw30f-->' in t: t = re.sub(r'<!--kw30f-->.*?<!--/kw30f-->', lambda m: KW30F, t, count=1, flags=re.S)
            if base == CA: t = nav_fix(t, os.path.relpath(fp, CA))
            if t != o:
                wr(fp, t)
                if base == CA: n_ca += 1
                else: n_us += 1

# kartu artikel di /artikel/
p = os.path.join(CA, 'artikel', 'index.html'); t = rd(p)
CARD = ('<!--kw30a--><a class="card" data-t="Kepatuhan PT" href="/artikel/tutup-buku-31-desember-kapan-pesan-auditor/"><span class="label">Kepatuhan PT · %s</span><h2 style="font-size:1.2rem">%s</h2><p>%s</p></a>'
        '<a class="card" data-t="Kepatuhan PT" href="/kalender-kewajiban/"><span class="label">Kepatuhan PT · Kalender</span><h2 style="font-size:1.2rem">%s</h2><p>%s</p></a><!--/kw30a-->'
        % (TODAY, esc(K2.ARTIKEL['title']), esc(K2.ARTIKEL['desc']), esc(K2.KALENDER['title']), esc(K2.KALENDER['desc'])))
if '<!--kw30a-->' in t: t = sub1(r'<!--kw30a-->.*?<!--/kw30a-->', CARD, t)
else: t = sub1(r'<!--ca-dae15-->', CARD + '<!--ca-dae15-->', t)
wr(p, t)

# sitemap + llms
p = os.path.join(CA, 'sitemap.xml'); t = rd(p)
t = re.sub(r'\s*<!--kw30-->.*?<!--/kw30-->', '', t, flags=re.S)
add = '\n  <!--kw30-->' + ''.join('<url><loc>%s</loc><lastmod>%s</lastmod></url>' % (u, TODAY) for u in NEW) + '<!--/kw30-->'
t = t.replace('\n</urlset>', add + '\n</urlset>', 1); wr(p, t)
p = os.path.join(CA, 'llms.txt'); t = rd(p)
t = re.sub(r'\n<!--kw30-->.*?<!--/kw30-->\n?', '\n', t, flags=re.S).rstrip('\n') + '\n'
t += ('\n<!--kw30-->\n## Pesan Jasa dan Kalender Kewajiban Lapor (30 Nov 2026)\n'
      '- cariakuntan.com sekarang berfungsi sebagai tempat memesan jasa audit (KAP), penyusunan laporan keuangan (KJA), laporan tahunan PT untuk SABH, dan penilaian (KJPP) lewat satu WhatsApp, plus edukasi kewajiban lapor dan deadline.\n'
      + ''.join('- [%s](%s)\n' % (n, u) for n, u in zip(['Kalender Kewajiban Lapor 2027', 'Cek Wajib Audit (kuis)', 'Cara kerja Pesan Jasa', 'LKPM', 'SPT Tahunan Badan', 'RUPS dan laporan tahunan PT', 'Audit yayasan', 'RAT koperasi', 'Tutup buku 31 Desember: kapan pesan auditor'], NEW))
      + '<!--/kw30-->\n')
wr(p, t)

# ---------- 5. US hero beranda ----------
p = os.path.join(US, 'index.html'); t = rd(p)
o = '<div class="cta"><a class="btn arrow" href="/kertas-kerja/">Kertas Kerja PSAK</a>'
n = '<div class="cta"><a class="btn arrow" data-kw30="us-hero" href="#mulai-chat">Pesan Konsultan</a><a class="btn btn-ghost" href="/kertas-kerja/">Kertas Kerja PSAK</a>'
if o in t: t = t.replace(o, n, 1)
t = t.replace('<p class="label">Update SAK · Kertas Kerja · Kalkulator SAK</p>', '<p class="label">Update SAK · Kertas Kerja · Pesan Konsultan</p>', 1)
wr(p, t)

print('%s%d file berubah (CA sapu %d, US sapu %d). Halaman baru: %d' % ('[DRY] ' if DRY else '', len(changed), n_ca, n_us, len(NEW)))
for u in NEW: print(' ', u)
