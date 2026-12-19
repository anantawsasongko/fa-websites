#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FA Galaxy: Cara Kerja Audit per Akun dan Asersi, bisa dicari (Bos, 19 Des 2026).

Arahan Bos: "Jangan banyak tulisan. Cara kerja dan metodologi tetap dituliskan lengkap tapi masuk FA Galaxy dan bisa di search."
  - Saturn tetap ringkas: tiap prosedur hanya punya link "Cara kerja" ke halaman ini (lihat fa_saturn_psp_program_20261219.py).
  - Halaman baru /galaxy/prosedur-audit/: alur 4 tahap + seluruh PSP per akun (dari pustaka Saturn) + program kerja rinci
    dari fa_content/saturn_psp_program.json. Kotak cari menyaring semua butir. Hash #E.1 membuka butir itu.
BEKERJA LANGSUNG DI out/faindonesia (template: halaman live /saturn/metodologi/). Idempoten. Dry run: --dry.
"""
import os, sys, re, json, html

ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
OUT = J("out", "faindonesia")
URL = "https://faindonesia.co.id/galaxy/prosedur-audit/"
TITLE = "Cara Kerja Audit per Akun dan Asersi: Prosedur, Dokumen, Kertas Kerja"
DESC = "Cara kerja audit per tahap dan prosedur substantif per akun dan asersi: tujuan, dokumen diminta, langkah kerja, dan kolom kertas kerja. Bisa dicari."
e = html.escape

app = open(J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"), encoding="utf-8").read()
i = app.index("var PSPD=") + len("var PSPD=")
PSPD = json.JSONDecoder().raw_decode(app[i:])[0]
PX = json.load(open(J("fa_content", "saturn_psp_program.json"), encoding="utf-8"))

TAHAP = [  # 5 tahap: buku Prosedur Audit Substantif Primer bab 1.2, nama dan letak dari Bos (19 Des 2026)
 ("1", "Pra Perikatan (Pre Engagement)", [("B-1", "Profil entitas, industri, dan kompleksitas", "SA 220, SA 300"), ("B-2", "Penerimaan dan keberlanjutan perikatan", "SA 210, SA 220"),
                         ("B-3", "Independensi dan etika tim", "Kode Etik Profesi AP, SA 220"), ("B-4", "Surat perikatan audit", "SA 210"),
                         ("B-4A", "Anggaran jam dan jadwal audit: jam per tahap dan per anggota, realisasi, kewajaran imbalan jasa", "SA 300, SA 220")]),
 ("2", "Perencanaan (Planning)", [("B-3A", "Penyelesaian etik (ethics clearance): pernyataan tim, ancaman dan pengaman, clearance awal dan akhir", "Kode Etik Profesi AP, SA 220"), ("B-5", "UTB (understanding the business): pemahaman bisnis, entitas, dan lingkungannya", "SA 315"), ("B-5A", "Lingkungan TI dan ITGC", "SA 315"),
                         ("B-6A", "Pemilihan SCOT (SCOT pick): alur transaksi signifikan, titik rawan, kontrol kunci, cek cakupan akun", "SA 315"),
                         ("B-6", "Walkthrough (WT) per SCOT: telusuri satu transaksi dari awal sampai buku besar, kenali kontrol kunci", "SA 315"),
                         ("B-6E", "TOC (test of controls): uji efektivitas operasi kontrol kunci yang akan diandalkan", "SA 330"), ("B-5E", "Pengujian ITGC", "SA 330"),
                         ("B-7", "Materialitas perencanaan", "SA 320"), ("B-8", "CRA (combined risk assessment) per akun dan asersi", "SA 315, SA 330"),
                         ("B-8A", "Penilaian risiko kecurangan (fraud risk assessment): diskusi tim, wawancara, faktor risiko, respons", "SA 240"),
                         ("B-9", "Strategi dan rencana audit", "SA 300"), ("B-10", "ASM (audit strategy memorandum), disetujui Partner", "SA 300")]),
 ("3", "Eksekusi (Execution)", [("B-7E", "Pembaruan materialitas", "SA 320"), ("C s.d. V", "Uji akun per asersi (PSP), prosedur di bawah", "SA 330, SA 500"),
                         ("X-1", "Estimasi akuntansi", "SA 540"), ("X-2", "Pengujian jurnal", "SA 240"), ("X-3", "Pihak berelasi", "SA 550"), ("X-4", "Kontrol konfirmasi eksternal", "SA 505"),
                         ("A-1", "Neraca saldo, koreksi, dan kesimpulan asersi per akun", "SA 330, SA 500"), ("A-2", "Jurnal penyesuaian (AJE) dan ringkasan salah saji tidak dikoreksi (SAD)", "SA 450"),
                         ("Z-1", "Peristiwa setelah periode pelaporan (subsequent events)", "SA 560")]),
 ("4", "Kesimpulan (Conclusion)", [("SRM", "SRM (summary review memorandum), disetujui Partner", "SA 220, SA 230"), ("Z-2", "Kelangsungan usaha", "SA 570"),
                         ("Z-5", "Kesimpulan audit dan perumusan opini", "SA 700, SA 705, SA 706")]),
 ("5", "Pelaporan (Reporting)", [("Z-3", "Surat representasi manajemen", "SA 580"), ("Z-7", "Persetujuan pencetakan laporan auditor independen: 20 prasyarat sebelum cetak", "SA 700, SA 220"), ("Z-4", "Komunikasi dengan manajemen dan pihak tata kelola (management letter)", "SA 260, SA 265"),
                         ("Z-6", "Laporan auditor independen", "SA 700")]),
]
AS = {"bs": {"E": "Keberadaan", "V": "Penilaian", "C": "Kelengkapan", "R": "Hak dan kewajiban", "P": "Penyajian"},
      "pl": {"E": "Keterjadian", "V": "Akurasi", "C": "Kelengkapan", "R": "", "P": "Penyajian"}}


def li(a, tag):
    return "<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % e(x) for x in a), tag)


def proc(code, n, p, typ):
    ref = "%s.%d" % (code, n)
    asr = " · ".join(AS[typ][x] for x in p[1] if AS[typ].get(x))
    x = PX.get(ref)
    body = "<p>%s</p>" % e(p[2])
    if x:
        body = ("<p><b>Tujuan.</b> %s</p><p><b>Dokumen diminta</b></p>%s<p><b>Langkah kerja</b></p>%s<p><b>Kolom kertas kerja.</b> %s</p><p><b>Bila ada pengecualian.</b> %s</p>"
                % (e(x["t"]), li(x["d"], "ul"), li(x["l"], "ol"), " · ".join(e(k) for k in x["k"]), e(x["x"])))
    return ('<details class="pa-i" id="%s"><summary><span class="pa-r">%s</span><b>%s</b><small>%s</small></summary><div class="pa-b">%s</div></details>'
            % (ref, ref, e(p[0]), e(asr), body))


ATL = {"B-4A": "A130", "B-3A": "A110, A150", "B-6A": "B160", "B-8A": "B140, B150", "Z-7": "D150, D170, E110", "B-1": "A110", "B-2": "A120", "B-3": "A150", "B-4": "A140", "B-5": "B140", "B-5A": "B140", "B-6": "B160", "B-6E": "B160", "B-5E": "B160", "B-7": "B120",
       "B-8": "B150, B170", "B-9": "A130", "B-10": "A130, A170", "B-7E": "D110", "C s.d. V": "C110", "X-1": "C120", "X-2": "C110", "X-3": "C130", "X-4": "C110",
       "A-1": "C110", "A-2": "C110", "Z-1": "C140", "SRM": "D160", "Z-2": "C150", "Z-5": "D140, D150", "Z-3": "C160", "Z-4": "B180", "Z-6": "E110"}
TAHAP = [(no, nm, [(r, t, sa + (" · ATLAS " + ATL[r] if r in ATL else "")) for r, t, sa in rows]) for no, nm, rows in TAHAP]
sec = []
for no, nm, rows in TAHAP:
    sec.append('<section class="pa-g"><h2>Tahap %s · %s</h2>%s</section>' % (no, e(nm), "".join(
        '<div class="pa-i pa-row"><span class="pa-r">%s</span><b>%s</b><small>%s</small></div>' % (e(r), e(t), e(s)) for r, t, s in rows)))
for c in PSPD["order"]:
    L = PSPD["lib"][c]
    sec.append('<section class="pa-g" id="akun-%s"><h2><span class="pa-r">%s</span> %s</h2>%s</section>' % (c, c, e(L[0]), "".join(proc(c, n, p, L[1]) for n, p in enumerate(L[2], 1))))
NCE = [  # riset 19 Des 2026: SA (IAPI) yang berlaku; ISA for LCE belum berlaku di Indonesia
 ("Boleh dikurangi", "Uji pengendalian (TOC)", "Hanya wajib bila auditor berniat mengandalkan kontrol, atau bila prosedur substantif saja tidak cukup (SA 330 par. 8). NCE umumnya substantif penuh. Pengecualian: transaksi sangat banyak dan terotomasi sehingga bukti substantif saja tidak memadai."),
 ("Boleh dikurangi", "Uji ITGC", "Mengikuti TOC. Tidak perlu bila tidak ada kontrol otomatis atau laporan sistem yang diandalkan. Pemahaman lingkungan TI tetap wajib."),
 ("Boleh dikurangi", "Walkthrough", "Cukup naratif singkat per SCOT dari wawancara dan inspeksi dokumen. Desain dan implementasi kontrol tetap dinilai untuk risiko signifikan dan jurnal (SA 315)."),
 ("Boleh dikurangi", "Rencana pakar dan auditor lain", "Hanya bila memang dipakai, misalnya aktuaris atau penilai (SA 620, SA 600)."),
 ("Boleh dikurangi", "Dokumentasi", "Boleh lebih ringkas dan digabung dalam satu dokumen, selama auditor berpengalaman lain tetap bisa memahami pekerjaan dan kesimpulannya (SA 230)."),
 ("Boleh dikurangi", "Strategi audit dan diskusi tim", "Memo strategi boleh singkat. Tim kecil cukup diskusi singkat yang dicatat; praktisi tunggal tidak perlu diskusi tim (SA 300, SA 315)."),
 ("Boleh dikurangi", "Penelaahan mutu perikatan dan hal audit utama", "Penelaahan mutu perikatan mengikuti kebijakan kantor dan regulasi; hal audit utama hanya untuk entitas tercatat di bursa (SA 220, SA 701)."),
 ("Tidak boleh dikurangi", "Pemahaman entitas, pengendalian internal, dan lingkungan TI", "Wajib di semua audit, kedalamannya menyesuaikan (SA 315)."),
 ("Tidak boleh dikurangi", "Materialitas dan penilaian risiko per asersi", "Wajib di semua audit (SA 320, SA 315)."),
 ("Tidak boleh dikurangi", "Risiko kecurangan", "Diskusi atau pertimbangan auditor, wawancara manajemen, risiko anggapan atas pendapatan, dan respons atas pengabaian pengendalian: uji jurnal, telaah bias estimasi, transaksi tidak biasa (SA 240 par. 26 dan 32)."),
 ("Tidak boleh dikurangi", "Prosedur substantif tiap akun material", "Wajib untuk setiap golongan transaksi, saldo akun, dan pengungkapan yang material, berapa pun risikonya (SA 330 par. 18), termasuk prosedur atas proses tutup buku."),
 ("Tidak boleh dikurangi", "Estimasi akuntansi", "Selama ada estimasi (penyusutan, cadangan, imbalan kerja), SA 540 berlaku."),
 ("Tidak boleh dikurangi", "Pihak berelasi", "SA 550 berlaku di semua audit; di entitas milik keluarga justru risikonya lebih tinggi."),
 ("Tidak boleh dikurangi", "Konfirmasi eksternal", "Auditor wajib mempertimbangkan konfirmasi sebagai prosedur substantif (SA 330, SA 505)."),
 ("Tidak boleh dikurangi", "Peristiwa kemudian, kelangsungan usaha, representasi manajemen", "Wajib di semua audit (SA 560, SA 570, SA 580)."),
 ("Tidak boleh dikurangi", "Komunikasi dengan pihak tata kelola", "Wajib; bila pemilik sekaligus pengelola, cukup satu komunikasi (SA 260, SA 265)."),
 ("Status standar", "ISA for LCE", "Standar internasional khusus entitas kurang kompleks sudah berlaku secara internasional untuk periode mulai 15 Desember 2025. Di Indonesia masih proses adopsi oleh IAPI dengan target berlaku untuk periode yang dimulai pada atau setelah 31 Desember 2027. Sampai berlaku, audit NCE memakai SA penuh yang diterapkan proporsional."),
]
sec.insert(len(TAHAP), '<section class="pa-g" id="nce"><h2>NCE dan CE: apa yang boleh dikurangi</h2>%s</section>' % "".join(
    '<details class="pa-i" id="nce-%d"><summary><span class="pa-r" style="min-width:150px">%s</span><b>%s</b></summary><div class="pa-b" style="padding-left:160px"><p>%s</p></div></details>'
    % (i, e(a), e(b), e(c)) for i, (a, b, c) in enumerate(NCE, 1)))
NPROC = sum(len(PSPD["lib"][c][2]) for c in PSPD["order"])

MAIN = ('<main class="wrap"><!--pa-audit--><style>'
        '.pa-top{position:sticky;top:0;z-index:3;background:var(--bg,#111);padding:12px 0;border-bottom:1px solid var(--line)}'
        '.pa-top input{width:100%%;box-sizing:border-box;padding:12px 14px;font:inherit;font-size:16px;border:1px solid var(--line);border-radius:8px;background:transparent;color:inherit}'
        '.pa-top small{display:block;margin-top:6px;color:var(--muted)}.pa-g{margin:28px 0}.pa-g h2{font-size:20px;margin:0 0 8px}'
        '.pa-i{border-bottom:1px solid var(--line)}.pa-i summary,.pa-row{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;padding:10px 0;cursor:pointer}.pa-row{cursor:default}'
        '.pa-i small{color:var(--muted)}.pa-r{display:inline-block;min-width:46px;font-size:12px;font-weight:700;letter-spacing:.04em}'
        '.pa-b{padding:0 0 14px 56px;line-height:1.6}.pa-b p{margin:6px 0}.pa-b ul,.pa-b ol{margin:4px 0 8px 20px;padding:0}'
        '@media (max-width:600px){.pa-b{padding-left:0!important}}[hidden]{display:none!important}</style>'
        '<h1>Cara Kerja Audit per Akun dan Asersi</h1>'
        '<p class="lead">Lima tahap audit dan %d prosedur substantif untuk %d akun. Ketik akun, asersi, dokumen, atau nomor SA.</p>'
        '<div class="pa-top"><input id="pa-q" type="search" placeholder="Cari: piutang, pisah batas, konfirmasi, SA 505 ..." aria-label="Cari prosedur audit" autocomplete="off"><small id="pa-n"></small></div>'
        '%s'
        '<script>(function(){var q=document.getElementById("pa-q"),n=document.getElementById("pa-n"),it=[].slice.call(document.querySelectorAll(".pa-i")),gs=[].slice.call(document.querySelectorAll(".pa-g"));'
        'it.forEach(function(x){x._t=(x.textContent+" "+(x.closest(".pa-g").querySelector("h2").textContent)).toLowerCase()});'
        'function run(){var w=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean),c=0;it.forEach(function(x){var ok=w.every(function(k){return x._t.indexOf(k)>=0});x.hidden=!ok;if(ok)c++;if(x.tagName==="DETAILS")x.open=!!w.length&&ok&&c<=6});'
        'gs.forEach(function(g){g.hidden=!g.querySelector(".pa-i:not([hidden])")});n.textContent=w.length?c+" butir cocok":""}'
        'q.addEventListener("input",run);function hash(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;var x=document.getElementById(h);if(x){if(x.tagName==="DETAILS")x.open=true;x.scrollIntoView({block:"center"})}}'
        'window.addEventListener("hashchange",hash);hash()})();</script></main>') % (NPROC, len(PSPD["order"]), "".join(sec))

t = open(J(OUT, "saturn", "metodologi", "index.html"), encoding="utf-8").read()
a = t.index("<main"); b = t.index("</main>") + len("</main>")
head, tail = t[:a], t[b:]
head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % e(TITLE), head, count=1, flags=re.S)
head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + e(DESC), head, count=1)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + e(TITLE), head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + e(DESC), head)
head = re.sub(r'(<meta name="twitter:(?:title)" content=")[^"]*', lambda m: m.group(1) + e(TITLE), head)
head = re.sub(r'(<meta name="twitter:(?:description)" content=")[^"]*', lambda m: m.group(1) + e(DESC), head)
head = re.sub(r'<script type="application/ld\+json">.*?</script>', "", head, flags=re.S)
head = head.replace("https://faindonesia.co.id/saturn/metodologi/", URL)
head = head.replace("</head>", '<script type="application/ld+json">%s</script></head>' % json.dumps(
    {"@context": "https://schema.org", "@type": "TechArticle", "headline": TITLE, "description": DESC, "url": URL, "inLanguage": "id",
     "author": {"@type": "Organization", "name": "FA Indonesia"}, "dateModified": "2026-12-19"}, ensure_ascii=False), 1)
page = head + MAIN + tail.replace("https://faindonesia.co.id/saturn/metodologi/", URL)

dst = J(OUT, "galaxy", "prosedur-audit", "index.html")
log = []
if not DRY:
    os.makedirs(os.path.dirname(dst), exist_ok=True); open(dst, "w", encoding="utf-8").write(page)
log.append("halaman: %d prosedur, %d dengan program kerja rinci" % (NPROC, sum(1 for c in PSPD["order"] for n in range(1, len(PSPD["lib"][c][2]) + 1) if "%s.%d" % (c, n) in PX)))

# ubin di Galaxy
g = J(OUT, "galaxy", "index.html"); s = open(g, encoding="utf-8").read()
if "/galaxy/prosedur-audit/" not in s:
    m = re.search(r'<a class="pa16-rv" href="/saturn/metodologi/">(<svg.*?</svg>)<b>.*?</b><span>.*?</span></a>', s, flags=re.S)
    if m:
        s = s[:m.end()] + '<a class="pa16-rv" href="/galaxy/prosedur-audit/">%s<b>Cara Kerja per Akun</b><span>Tujuan, dokumen, langkah, dan kertas kerja tiap prosedur. Bisa dicari.</span></a>' % m.group(1) + s[m.end():]
        if not DRY: open(g, "w", encoding="utf-8").write(s)
        log.append("ubin Galaxy dipasang")
    else:
        log.append("PERINGATAN: ubin Galaxy tidak ditemukan")
# sitemap
sm = J(OUT, "sitemap.xml"); s = open(sm, encoding="utf-8").read()
if URL not in s:
    s = s.replace("</urlset>", "<url><loc>%s</loc><lastmod>2026-12-19</lastmod><priority>0.7</priority></url></urlset>" % URL, 1)
    if not DRY: open(sm, "w", encoding="utf-8").write(s)
    log.append("sitemap ditambah")
print("; ".join(log))
