#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FA: halaman dikurangi, tulisan dilipat, satu halaman audit untuk semua kota besar (24 Des 2026 sore).
Bos 14.16: "Kerjakan SEO tanpa menambah halaman. Kalau bisa malah mengurangi halaman dan melipat banyak tulisan.
Tapi coverage nya masih semua kota besar di indonesia, khususnya yang audit karena compliance mandatory."

1. 88 halaman (peta di fa_content/lipat24/peta.py) dilipat ke halaman induknya sebagai <details>, lalu 301 ke induk#lipatan.
   Dasar pilih: GSC 3 bulan (8 Okt sampai 22 Des) dan Bing 3 bulan; niat pencari sama dengan induknya.
2. /jasa-pendampingan-audit/ memuat 113 kota (terlipat per pulau) dengan angka KAP aktif dari registri PPPK Kemenkeu,
   kewajiban audit, dan tabel dokumen yang diterima. /indonesia-timur/ masuk ke sini.
3. Daftar provinsi dan kabupaten yang tinggal teks mati (tanpa link) dihapus.
4. Redirect kota lama diperbaiki: /wilayah/surabaya/ dulu mendarat di halaman Indonesia Timur, sekarang ke #surabaya di halaman audit;
   halaman layanan per kota (klinik, forensik, dll.) kembali ke halaman layanannya sendiri.
5. Link internal, sitemap, sitemap-audit, sitemap-beku, llms.txt, hub artikel ikut diperbarui.

Isi sumber diambil sekali (--ambil) ke fa_content/lipat24/isi.json; sesudah itu halaman sumber dihapus dari out/.
Idempoten, --dry. JALANKAN sesudah semua script 24 Des, lalu fa_bahasa_20261224.py PALING AKHIR. Batal: git revert."""
import collections, glob, html, json, os, re, shutil, sys
from bs4 import BeautifulSoup, Comment
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(ROOT, "out", "faindonesia"); C = os.path.join(ROOT, "fa_content", "lipat24")
sys.dont_write_bytecode = True
sys.path[:0] = [C, os.path.join(ROOT, "cariakuntan")]
from peta import ART, PETA, AUD, LK, SEKTOR_AUDIT, SEKTOR_LK
from cities import CITIES
DRY = "--dry" in sys.argv; TGL = "2026-12-24"; DOM = "https://faindonesia.co.id"
E = html.escape
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
baca = lambda p: open(p, encoding="utf-8", newline="").read()
hal = lambda u: OUT + u + "index.html"
ubah = {}


def tulis(p, t):
    if not os.path.exists(p) or baca(p) != t:
        ubah[p] = 1
        if not DRY: open(p, "w", encoding="utf-8", newline="").write(t)


# ---------- 1. ambil isi sumber ----------
LEWAT_H2 = re.compile(r"FA Indonesia Membantu|Diskusi dengan (Tim )?FA|Kontak Audit|per Kota$|Baca Juga|Diskusikan Dulu|Tim Kami|Tim Konsultan|Bacaan", re.I)


def bersih(n):
    """rapikan satu elemen: tanpa bagan (teksnya ada di lipatan sebelahnya), tanpa lipatan bersarang, tanpa gaya."""
    for x in n.select("figure,script,style,svg,button,.lk2a,.cbtns,.fa-lead27,nav,img"): x.decompose()
    for x in n.find_all(string=lambda t: isinstance(t, Comment)): x.extract()
    for x in n.select("details.lp24"):
        s = x.find("summary", recursive=False)
        if s: s.decompose()
        i = x.find("div", class_="isi", recursive=False)
        if i: i.unwrap()
        x.unwrap()
    for x in n.select("div.pf-fold"): x.unwrap()
    return n


def rapikan(h):
    b = BeautifulSoup(h, "html.parser")
    for x in b.find_all(True):
        t = {k: v for k, v in x.attrs.items() if k in ("href", "target", "rel", "colspan", "rowspan", "data-l") or k == "class" and x.name in ("div", "table") and set(v) & {"tblwrap", "tx", "twr-s"}}
        x.attrs = t
        if x.name in ("h2", "h3", "h4"): x.name = "h4" if x.name != "h2" else "h3"
    for x in b.find_all("a"):
        if not x.get("href") or x["href"].startswith("#"): x.unwrap()
    for x in b.find_all("div"):
        if not x.get("class"): x.unwrap()
    return re.sub(r"\s*\n\s*", " ", str(b)).strip()


def faq(akar, buang=None):
    o = []
    for d in akar.select(".faq-i"):
        q = d.find("summary").get_text(" ", strip=True)
        if buang and buang.search(q): continue
        a = " ".join(str(p) for p in d.find_all("p"))
        o.append("<p><b>%s</b></p>%s" % (E(q, quote=False), a))
    return "".join(o)


def ambil_artikel(u):
    a = BeautifulSoup(baca(hal(u)), "html.parser").select_one("main .wrap.art")
    j = a.h1.get_text(" ", strip=True); f = faq(a); o = []; lewat = False; sumber = ""; mode = ""
    for n in list(a.h1.next_siblings):
        if not getattr(n, "name", None): continue
        k = n.get("class") or []
        if n.name == "h2":
            t = n.get_text(" ", strip=True); mode = t; lewat = bool(LEWAT_H2.search(t)) or t in ("Pertanyaan Umum", "Sumber")
            if not lewat: o.append(str(n))
            continue
        if mode == "Sumber" and n.name in ("ul", "ol", "p", "details"): sumber += str(bersih(n)); continue
        if lewat or "meta" in k or "eyebrow" in k or "cbtns" in k or n.name in ("figure", "button", "nav"): continue
        if n.name == "div" and not set(k) & {"tblwrap", "tx", "pf-fold"}: continue          # kotak ajakan, tim, penulis
        if n.name == "details" and n.select_one("nav.pf-map"): continue
        if n.name == "p" and re.match(r"(Butuh laporan audit tetapi pembukuan|Perlu laporan penilaian resmi)", n.get_text(strip=True)): continue
        o.append(str(BeautifulSoup(str(n), "html.parser") if n.name != "div" else n) if False else str(bersih(BeautifulSoup(str(n), "html.parser"))))
    h = "".join(o)
    if f: h += "<h2>Tanya Jawab</h2>" + f
    if sumber: h += "<h2>Sumber</h2>" + sumber
    return j, rapikan(h)


UMUM = re.compile(r"^(Siapa yang|Berapa lama|Laporan keuangan kami belum|Standar apa|Apakah melayani|Bisakah sekaligus|Apakah bisa sekalian|Adakah jasa audit)", re.I)


def ambil_sektor(u, audit):
    a = BeautifulSoup(baca(hal(u)), "html.parser").select_one("main .wrap.art"); o = []; ambil = False
    for n in a.children:
        if not getattr(n, "name", None): continue
        if n.name == "h2":
            t = n.get_text(" ", strip=True)
            ambil = bool(re.match(r"(Kapan |Situasi Khusus|Akun yang|Dokumen yang)" if audit else r"(Yang Kami Kerjakan|Bila Laporan)", t))
            if ambil: o.append("<h2>%s</h2>" % E(re.sub(r"^Bila Laporan Akan Diaudit$", "Dokumen Bila Laporan Akan Diaudit", t), quote=False))
            continue
        if ambil and n.name in ("p", "ul", "ol", "div", "details"):
            if n.name == "p" and re.match(r"(Peran tiap pihak|Belum lengkap\?|Laporan disusun dengan kertas)", n.get_text(strip=True)): continue
            s = bersih(BeautifulSoup(str(n), "html.parser"))
            for p in s.find_all("p"):
                if re.match(r"(Belum lengkap\?|Opini adalah)", p.get_text(strip=True)): p.decompose()
            o.append(str(s))
    f = faq(a, UMUM)
    return rapikan("".join(o) + ("<h2>Tanya Jawab</h2>" + f if f else ""))


ISI = os.path.join(C, "isi.json")
if "--ambil" in sys.argv:
    d = {}
    for t, l in ART.items():
        for s in l: d["/artikel/%s/" % s] = ambil_artikel("/artikel/%s/" % s)
    for s, n in SEKTOR_AUDIT: d["/audit-laporan-keuangan-%s/" % s] = [n, ambil_sektor("/audit-laporan-keuangan-%s/" % s, True)]
    for s, n in SEKTOR_LK: d["/laporan-keuangan-%s/" % s] = [n, ambil_sektor("/laporan-keuangan-%s/" % s, False)]
    json.dump(d, open(ISI, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
isi = json.load(open(ISI, encoding="utf-8"))
kata = lambda h: len(re.sub(r"<[^>]+>", " ", h).split())

# ---------- 2. link ----------
KOTA = {slug(c[0]): c for c in CITIES}


def tujuan(path, label=""):
    """alamat baru untuk path lama yang dilipat, atau None"""
    if path not in PETA: return None
    t, i = PETA[path]
    if path == "/indonesia-timur/" and slug(label) in KOTA: i = slug(label)
    return t, i


LINK = re.compile(r'(<a\b[^>]*?href=")(https://faindonesia\.co\.id)?(/[^"#?]*)(#[^"]*)?("[^>]*>)(.*?)(</a>)', re.S)


def link(t, kini):
    def f(m):
        r = tujuan(m[3], re.sub(r"<[^>]+>", "", m[6]))
        if not r: return m[0]
        a = "#" + r[1] if r[0] == kini and not m[2] else (m[2] or "") + r[0] + "#" + r[1]
        return m[1] + a + m[5] + m[6] + m[7]
    return LINK.sub(f, t)


# ---------- 3. buang daftar wilayah yang tinggal teks ----------
PROV = {c[1] for c in CITIES} | {"Aceh", "Bali", "Banten", "Papua", "Riau", "Lampung", "Maluku", "Jambi"}
JUDUL_MATI = re.compile(r'(?:<!--(?:fanas-hub|fa-kw3k|fa-forensik-kota|fa-forensik-kab)-->)?<h2[^>]*>[^<]*(?:per Provinsi|[Pp]er Kota|Semua Kabupaten dan Kota|Kabupaten dan Kota Lain)</h2>')
URUT = re.compile(r"\s*(<p\b(?:(?!<p\b).)*?</p>|<details\b(?:(?!<details\b).)*?</details>)", re.S)


def buang_mati(t):
    pos = 0
    while True:
        m = JUDUL_MATI.search(t, pos)
        if not m: break
        e = m.end(); n = 0
        while True:
            k = URUT.match(t, e)
            if not k or len(re.findall(r"<a\b", k[1])) < 1 or not (sum(p in k[1] for p in PROV) >= 1 or k[1].startswith("<details")): break
            e = k.end(); n += 1
        if not n: pos = m.end(); continue
        i = re.search(r'id="([^"]+)"', m[0])
        t = t[:m.start()] + re.sub(r"^\s*<!--/(?:fanas-hub|fa-kw3k|fa-forensik-kota|fa-forensik-kab)-->", "", t[e:])
        if i: t = re.sub(r'<li><a href="#%s">[^<]*</a></li>' % re.escape(i[1]), "", t)
        pos = 0
    return t


# ---------- 4. blok lipatan ----------
def blok(t, nama, isi_blok, jangkar):
    a, z = "<!--%s-->" % nama, "<!--/%s-->" % nama
    if a in t: return t[:t.index(a)] + a + isi_blok + z + t[t.index(z) + len(z):]
    m = re.search(jangkar, t, re.S); assert m, (nama, jangkar)
    return t[:m.start()] + a + isi_blok + z + t[m.start():]


lipat = lambda i, j, h: '<details class="lp24 lp24b" id="%s"><summary>%s</summary><div class="isi">%s</div></details>' % (i, E(j, quote=False), h)
BUKA = ('<script>(function(){function b(){var i;try{i=decodeURIComponent(location.hash.slice(1))}catch(e){return}var t=i&&document.getElementById(i);if(t&&t.tagName==="DETAILS"&&!t.open){t.open=true;setTimeout(function(){t.scrollIntoView()},60)}}addEventListener("hashchange",b);b()})();</script>')
GAYA = ('<style id="lipat24">details.lp24b{margin:0 0 10px!important;border-top:1px solid rgba(255,255,255,.14)!important;padding:10px 0 0!important}'
        'details.lp24b>summary{border:0!important;border-radius:0!important;padding:6px 0!important;font-size:16px!important;text-align:left;justify-content:space-between;width:100%!important;display:flex!important}'
        'details.lp24b>.isi{padding:4px 0 14px}details.lp24b{scroll-margin-top:90px}details.lp24b h3{font-size:19px!important;margin:1.3em 0 .4em!important}details.lp24b h4{font-size:16px!important;margin:1.1em 0 .3em!important;font-weight:600}</style>')


def induk_artikel(t, src):
    kini = "/artikel/%s/" % t; p = hal(kini); s = baca(p)
    b = GAYA + '<h2 id="bahasan-lanjutan">Bahasan Lanjutan</h2>' + "".join(lipat(x, isi["/artikel/%s/" % x][0], isi["/artikel/%s/" % x][1]) for x in src) + BUKA
    return p, link(blok(s, "lipat24", b, r"<h2[^>]*>Pertanyaan Umum</h2>"), kini)


# ---------- 5. halaman audit: kota ----------
SEK = {"bpr": "BPR dan lembaga keuangan", "bumd": "BUMD", "dagang": "Distributor dan perdagangan", "kesehatan": "Rumah sakit dan klinik", "konstruksi": "Kontraktor",
       "logistik": "Logistik", "manufaktur": "Pabrik", "migas": "Jasa migas", "pendidikan": "Yayasan dan kampus", "perikanan": "Perikanan", "properti": "Developer properti",
       "sawit": "Perkebunan sawit", "smelter": "Smelter dan pemasoknya", "tambang": "Tambang dan kontraktornya", "wisata": "Hotel dan pariwisata"}
PULAU = [("Jawa", ("DKI Jakarta", "Banten", "Jawa Barat", "Jawa Tengah", "DI Yogyakarta", "Jawa Timur")),
         ("Sumatera", ("Aceh", "Sumatera Utara", "Sumatera Barat", "Riau", "Kepulauan Riau", "Jambi", "Bengkulu", "Sumatera Selatan", "Kepulauan Bangka Belitung", "Lampung")),
         ("Bali dan Nusa Tenggara", ("Bali", "Nusa Tenggara Barat", "Nusa Tenggara Timur")),
         ("Kalimantan", ("Kalimantan Barat", "Kalimantan Tengah", "Kalimantan Selatan", "Kalimantan Timur", "Kalimantan Utara")),
         ("Sulawesi", ("Sulawesi Utara", "Gorontalo", "Sulawesi Tengah", "Sulawesi Barat", "Sulawesi Selatan", "Sulawesi Tenggara")),
         ("Maluku dan Papua", ("Maluku", "Maluku Utara", "Papua", "Papua Barat", "Papua Barat Daya", "Papua Tengah", "Papua Selatan", "Papua Pegunungan"))]
ANGKA = os.path.join(C, "kap_kota.json")      # angka per kota sama dengan direktori CariAkuntan (registri PPPK per 1 Des 2026)
if "--ambil" in sys.argv:
    k = {}
    for s in KOTA:
        m = re.search(r"<b>(\d+)</b><span>KAP berizin aktif", baca(os.path.join(ROOT, "out", "cariakuntan", "kota", s, "index.html")))
        k[s] = int(m[1]) if m else 0          # halaman CA menulis angka provinsi bila kotanya belum punya KAP
    reg = json.load(open(os.path.join(ROOT, "shared", "pppk", "registry.json"), encoding="utf-8"))
    pv = collections.Counter({"Nangroe Aceh Darussalam": "Aceh", "Papua Irian Jaya": "Papua"}.get(x["p"], x["p"]) for x in reg["sets"]["kap"] if x.get("s") == "Aktif")
    json.dump({"kota": k, "provinsi": pv, "total": sum(pv.values()), "per": reg["updated"]}, open(ANGKA, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
K = json.load(open(ANGKA, encoding="utf-8"))


def blok_kota():
    ring, rinci = "", ""; jum = 0
    for nama, pv in PULAU:
        l = sorted((c for c in CITIES if c[1] in pv), key=lambda c: (-K["kota"][slug(c[0])], c[0])); jum += len(l)
        n = sum(K["provinsi"].get(p, 0) for p in pv)
        ring += '<tr><td>%s</td><td class="c">%d</td><td class="c">%d</td></tr>' % (nama, n, len(l))
        br = "".join('<tr id="%s"><td><span class="notranslate">%s</span></td><td class="c">%d</td><td>%s</td></tr>' % (
            slug(c[0]), c[0], K["kota"][slug(c[0])], " · ".join("<span>%s</span>" % SEK[x] for x in c[3][:4])) for c in l)
        rinci += ('<details class="p16-more k24"><summary>%s</summary><div class="in"><div class="p16-tw"><table class="p16-t"><thead><tr><th>Kota</th><th class="c">KAP aktif</th>'
                  '<th>Yang paling sering perlu audit</th></tr></thead><tbody>%s</tbody></table></div></div></details>') % (nama, br)
    assert jum == len(CITIES) == 113, jum
    return ('<style>.k24{margin-top:0}.k24s{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}.k24s>.k24{max-width:100%}.k24s>.k24[open]{flex:1 0 100%}'
            '.k24s .in{max-width:none!important}.k24s .p16-t{width:100%}.s24 .p16-t td{vertical-align:top}.s24 h3{font-size:18px;margin:22px 0 8px}.s24 p,.s24 li{color:var(--muted);line-height:1.65}.s24 p{margin:0 0 10px}.s24 ul{padding-left:20px;margin:0 0 12px}.s24 b{color:var(--ink)}'
            '#kota tr:target td{background:rgba(255,255,255,.08)}#kota tr[id]{scroll-margin-top:90px}@media(max-width:600px){#kota .p16-t{font-size:14px}#kota .p16-t th{white-space:normal}}</style>'
            '<section class="s" id="kota"><div class="wrap"><h2>Audit Laporan Keuangan di 113 Kota Indonesia</h2>'
            '<p class="note" style="margin-bottom:16px">Data dikirim lewat Drive dan WhatsApp, rapat lewat Zoom, dan auditor datang ke lokasi bila perlu memeriksa persediaan atau aset.</p>'
            '<div class="p16-tw"><table class="p16-t"><thead><tr><th>Wilayah</th><th class="c">KAP aktif</th><th class="c">Kota dalam daftar</th></tr></thead><tbody>' + ring + '</tbody></table></div>'
            '<p class="note">Buka wilayah untuk melihat kota Anda.</p><div class="k24s">' + rinci + '</div>'
            '<p class="note">Angka KAP aktif: registri PPPK Kementerian Keuangan per 1 Desember 2026, kantor pusat dan cabang. Kota dengan angka 0 belum punya kantor KAP, jadi auditornya datang dari kota lain. Kabupaten di sekitar kota di atas dilayani dengan cara yang sama.</p>'
            '<div class="actions" style="margin-top:18px"><a class="btn solid" href="https://wa.me/6282245260121?text=Halo%2C%20saya%20ingin%20tanya%20audit%20laporan%20keuangan.%20Lokasi%20perusahaan%20kami%20di%20" rel="noopener" target="_blank">Tanya Audit di Kota Anda</a></div>'
            '</div></section>')


CEK = '<td class="c"><span class="y"><svg viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></svg></span></td>'
WAJIB = ('<!--wajib24--><tr><td>Persero (BUMN)</td><td>UU PT Pasal 68</td>' + CEK + '</tr><tr><td>Bank, BPR, asuransi, dan perusahaan pembiayaan</td><td>POJK 9/2023</td>' + CEK + '</tr><!--/wajib24-->')
HASIL = [("Sebelum audit", "Daftar kekurangan data dan jadwal kerja tertulis", "FA Indonesia"),
         ("Sebelum audit", "Laporan keuangan lengkap dengan catatan atas laporan keuangan", "Penyusun berizin"),
         ("Awal audit", "Surat perikatan audit: lingkup, jadwal, dan biaya", "KAP"),
         ("Selama audit", "Dokumen permintaan auditor yang sudah terisi", "FA Indonesia"),
         ("Selama audit", "Pendampingan rapat pembahasan koreksi audit", "FA Indonesia"),
         ("Selesai", "Laporan auditor independen berisi opini, bersama laporan keuangan yang sudah diaudit", "KAP")]
FAQ24 = ("Di kota kami belum ada KAP. Siapa yang mengaudit?", "KAP terdaftar OJK dari kota lain. Pemeriksaan dokumen berjalan online, dan auditor datang bila perlu menghadiri stock opname atau memeriksa aset tetap. Jadwal dan biaya perjalanannya tertulis di surat penawaran KAP.")
JUDUL = "Jasa Pendampingan Audit Laporan Keuangan Seluruh Indonesia"
DESK = "Audit laporan keuangan oleh KAP terdaftar OJK, didampingi dari data sampai laporan terbit. Jakarta, Surabaya, Medan, Makassar, dan 109 kota lain."


def induk_audit():
    p = hal(AUD); s = baca(p)
    lama_j = "Pendampingan Audit Laporan Keuangan sampai Siap Diperiksa KAP"
    lama_d = "Data dirapikan, laporan keuangan disusun penyusun berizin, lalu diaudit KAP terdaftar OJK secara independen. Untuk SABH, bank, tender, SBU, dan RUPS."
    i = s.index("</head>"); kep = s[:i].replace(lama_j, JUDUL).replace(lama_d, DESK); s = kep + s[i:]
    s = s.replace("<h1>Pendampingan Audit, dari Data Berantakan sampai Siap Diperiksa</h1>", "<h1>Jasa Pendampingan Audit Laporan Keuangan di Seluruh Indonesia</h1>")
    if "<!--wajib24-->" not in s:
        x = s.index("<tr><td>Yayasan dengan bantuan atau kekayaan di atas batas"); s = s[:x] + WAJIB + s[x:]
    tab = ('<div class="p16-tw" id="hasil24"><table class="p16-t"><thead><tr><th>Tahap</th><th>Dokumen atau hasil</th><th>Dari</th></tr></thead><tbody>'
           + "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % r for r in HASIL) + "</tbody></table></div>")
    if 'id="hasil24"' not in s:
        s, n = re.subn(r'(<section class="s" id="terima"><div class="wrap"><h2>Yang Anda Terima</h2>)<div class="p16-grid">.*?</div></div>(?=<details class="p16-more">)', lambda m: m[1] + tab, s, flags=re.S); assert n == 1
    sek = "".join('<details class="p16-more k24" id="audit-%s"><summary>%s</summary><div class="in">%s</div></details>' % (
        k, n, re.sub(r"<table[^>]*>", '<table class="p16-t">', re.sub(r'<div class="(?:tblwrap|tx)[^"]*">', '<div class="p16-tw">', isi["/audit-laporan-keuangan-%s/" % k][1]))) for k, n in SEKTOR_AUDIT)
    s, n = re.subn(r'<section class="s" id="sektor">.*?</section>', lambda m: '<section class="s" id="sektor"><div class="wrap s24"><h2>Situasi Khusus per Sektor</h2>'
                   '<p class="note">Kapan perlu audit, akun yang diperhatikan auditor, dan dokumen yang disiapkan.</p><div class="k24s">' + sek + '</div>' +
                   '<div class="p16-tag" style="margin-top:18px"><a href="/laporan-keuangan-sabh/">Laporan Tahunan PT di SABH</a></div></div></section>', s, count=1, flags=re.S); assert n == 1
    s = blok(s, "kota24", blok_kota(), r'<section class="s" id="pengalaman">')
    if FAQ24[0] not in s:
        x = s.index('<details><summary>Bisa dikerjakan jarak jauh dari luar Jawa?'); s = s[:x] + "<details><summary>%s</summary><p>%s</p></details>" % FAQ24 + s[x:]
        x = s.index('{"@type": "Question", "name": "Bisa dikerjakan jarak jauh'); s = s[:x] + json.dumps({"@type": "Question", "name": FAQ24[0], "acceptedAnswer": {"@type": "Answer", "text": FAQ24[1]}}, ensure_ascii=False) + ", " + s[x:]
    if 'id="buka24"' not in s:   # buka lipatan dari #anchor
        x = s.rindex("</body>")
        s = s[:x] + ('<script id="buka24">(function(){function b(){var i;try{i=decodeURIComponent(location.hash.slice(1))}catch(e){return}var t=i&&document.getElementById(i);if(!t)return;'
                     'var p=t,k=0;while(p){if(p.tagName==="DETAILS"&&!p.open){p.open=true;k=1}p=p.parentElement}if(k)setTimeout(function(){t.scrollIntoView()},60)}addEventListener("hashchange",b);b()})();</script>') + s[x:]
    return p, link(s, AUD)


def induk_lk():
    p = hal(LK); s = baca(p)
    s = buang_mati(s)
    s = re.sub(r'<h2>Laporan Keuangan per Jenis Usaha</h2><p class="t">.*?</p>(?:<!--/fanas-hub-->)?', "", s, flags=re.S)
    b = GAYA + '<h2 id="laporan-keuangan-per-industri">Laporan Keuangan per Industri</h2><p>Buka jenis usaha Anda untuk melihat yang dikerjakan dan dokumen yang disiapkan bila laporannya akan diaudit.</p>' + "".join(
        lipat("lk-" + k, n, isi["/laporan-keuangan-%s/" % k][1]) for k, n in SEKTOR_LK) + '<p>Usaha mikro dan kecil: <a href="/laporan-keuangan-umkm/">laporan keuangan UMKM</a>. BPR: <a href="/jasa-penyusunan-laporan-keuangan-bpr/">laporan keuangan BPR</a>.</p>' + BUKA
    a, z = "<!--fa-ind12-->", "<!--/fa-ind12-->"; assert a in s
    s = s[:s.index(a) + len(a)] + b + s[s.index(z):]
    return p, link(s, LK)


# ---------- jalankan ----------
sm_p = os.path.join(OUT, "sitemap.xml"); sm = baca(sm_p)
SAJI = [u for u in re.findall(r"<loc>https://[^/]+(/[^<]*)</loc>", sm) if u not in PETA]
for t, l in ART.items(): tulis(*induk_artikel(t, l))
tulis(*induk_audit()); tulis(*induk_lk())

FOOT = '<li><a href="/indonesia-timur/">Indonesia Tengah dan Timur</a></li>'
FOOT2 = '<li><a href="/jasa-pendampingan-audit/#kota">Audit di 113 Kota</a></li>'
lain = [os.path.relpath(p, OUT) for p in glob.glob(OUT + "/*.html")]
for p in [hal(u) for u in SAJI] + [os.path.join(OUT, x) for x in lain] + [hal("/" + x + "/") for x in ("bayar",) if os.path.exists(hal("/" + x + "/"))]:
    s = baca(p); a = s; kini = "/" + os.path.relpath(p, OUT)[:-len("index.html")]
    kini = "/" if kini in ("//", "/./") else kini
    s = buang_mati(s).replace(FOOT, FOOT2)
    if kini == "/artikel/":
        for t, l in ART.items():
            for x in l: s = re.sub(r'<a class="card2" href="/artikel/%s/">.*?</a>' % re.escape(x), "", s, flags=re.S)
    s = link(s, kini)
    if s != a: tulis(p, s)
for situs in ("cariakuntan", "updatesak", "kja-farhani"):
    for p in glob.glob(os.path.join(ROOT, "out", situs, "**", "*.html"), recursive=True):
        s = baca(p)
        if DOM in s:
            t = link(s, None)
            if t != s: tulis(p, t)

# sitemap
def buang_loc(t): return re.sub(r"\s*<url>(?:(?!</url>).)*?</url>", lambda m: "" if (lambda u: u and u[1] in PETA)(re.search(r"<loc>https://[^/]+(/[^<]*)</loc>", m[0])) else m[0], t, flags=re.S)
t = buang_loc(sm)
kena = {re.sub(r"index\.html$", "", "/" + os.path.relpath(p, OUT)) for p in ubah if p.startswith(OUT)}
def lm(m):
    u = re.search(r"<loc>https://[^/]+(/[^<]*)</loc>", m[0])
    return re.sub(r"<lastmod>[^<]*", "<lastmod>" + TGL, m[0]) if u and u[1] in kena else m[0]
t = re.sub(r"<url>.*?</url>", lm, t, flags=re.S); tulis(sm_p, t)
p = os.path.join(OUT, "sitemap-audit.xml"); s = buang_loc(baca(p)); s = re.sub(r"<url>.*?</url>", lm, s, flags=re.S); tulis(p, s)
p = os.path.join(OUT, "sitemap-beku.xml"); s = baca(p)
baru = [u for u in sorted(PETA) if "<loc>%s%s</loc>" % (DOM, u) not in s]
if baru: tulis(p, s.replace("</urlset>", "".join("<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n" % (DOM, u, TGL) for u in baru) + "</urlset>"))
# llms.txt
p = os.path.join(OUT, "llms.txt"); s = baca(p)
s = re.sub(r"https://faindonesia\.co\.id(/[a-z0-9/-]+/)(?=[\s)\].,;|]|$)", lambda m: DOM + "%s#%s" % PETA[m[1]] if m[1] in PETA else m[0], s)
s = s.replace("audit oleh KAP terdaftar OJK; penyusun dan auditor pihak berbeda)", "audit oleh KAP terdaftar OJK; penyusun dan auditor pihak berbeda; melayani 113 kota di seluruh Indonesia, daftar kota di #kota)", 1) if "113 kota di seluruh Indonesia" not in s else s
tulis(p, s)

# redirect: _redirects (path di luar worker) + worker
p = os.path.join(OUT, "_redirects"); s = baca(p)
s = re.sub(r"# lipat24\n.*?# /lipat24\n", "", s, flags=re.S)
# DI ATAS semua baris wildcard: Cloudflare menghitung aturan sesudah wildcard pertama sebagai dinamis (maks 100, sisanya diabaikan)
s = "# lipat24\n" + "".join("%s %s#%s 301\n%s %s#%s 301\n" % (u, *PETA[u], u.rstrip("/"), *PETA[u]) for u in sorted(PETA)) + "# /lipat24\n" + s
s = s.replace("/akuntan-publik-terdekat/ /akuntan-terdekat/ 301", "/akuntan-publik-terdekat/ /jasa-pendampingan-audit/ 301")
tulis(p, s)
p = os.path.join(OUT, "_worker.js"); s = baca(p)
L = {u: "%s#%s" % v for u, v in PETA.items() if not u.startswith("/artikel/")}
JS = ('/* LIPAT24:start (fa_lipat_halaman_20261224.py; jangan diedit manual) */\nconst L24 = ' + json.dumps(L, ensure_ascii=False) + ';\nconst K24 = new Set(' + json.dumps(sorted(KOTA)) + ''');
function lipat24(p) {
  if (/\\.[a-z0-9]{2,5}$/i.test(p)) return null;
  if (!p.endsWith("/")) p += "/";
  if (L24[p]) return L24[p];
  const s = p.split("/"), A = "/jasa-pendampingan-audit/";
  const k = (s[2] || "").replace(/^(kota|kabupaten)-/, ""), h = K24.has(k) ? "#" + k : "#kota";
  if (s[1] === "wilayah") return A + h;
  if (!s[2] || !(LB_FAM.test(p) || P16["/" + s[1] + "/"])) return null;
  if (LB_AUD.test(s[1])) return A + h;
  const f = "/" + s[1] + "/", t = P16[f] || f;
  return L24[t] || t;
}
/* LIPAT24:end */
''')
HOOK = '    const lp24 = lipat24(url.pathname); if (lp24) return new Response(null, { status: 301, headers: { location: lp24, "cache-control": "public, max-age=3600" } }); /* LIPAT24:hook */\n'
s = re.sub(r"/\* LIPAT24:start.*?/\* LIPAT24:end \*/\n", "", s, flags=re.S); s = re.sub(r"[^\n]*/\* LIPAT24:hook \*/\n", "", s)
s = s.replace("export default {\n", JS + "export default {\n", 1); x = s.index("    const pr16 = prod16("); s = s[:x] + HOOK + s[x:]; tulis(p, s)

# hapus halaman sumber
n = 0
for u in PETA:
    if os.path.exists(hal(u)):
        n += 1
        if not DRY:
            os.remove(hal(u)); d = os.path.dirname(hal(u))
            if not os.listdir(d): os.rmdir(d)
if len(ubah) < 6: print(*ubah)
print("berubah", len(ubah), "| sumber dihapus", n, "| sitemap", t.count("<loc>"), "| kata terlipat", sum(kata(v[1]) for v in isi.values()))
