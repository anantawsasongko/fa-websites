# -*- coding: utf-8 -*-
"""26 Des 2026 malam (Bos: foto pendampingan audit pakai foto kegiatan sendiri, bukan foto gratisan, semua dipakai).
Ganti foto stok img/p16/audit.jpg dengan img/kegiatan/*.jpg (kiriman Bos; papan nama, spanduk, kartu ID, pelat mobil disamarkan karena klien anonim).
Idempoten, --dry. Jalankan sesudah beranda_lipat_20261226.py, sebelum fa_bahasa_20261224.py."""
import os, re, sys, json
A = os.path.dirname(os.path.abspath(__file__)); R = A + "/out/faindonesia/"; DRY = "--dry" in sys.argv; kena = 0
FOTO = [("teras-klien", 1312, 875, "Pertemuan bersama Tim Klien", "Meeting with a Client's Team", "与客户团队会面"),
        ("lobi-klien", 1200, 901, "Kunjungan ke Kantor Klien", "Visit to a Client's Office", "拜访客户办公室"),
        ("rapat-klien", 960, 652, "Rapat di Rumah Sakit Klien", "Meeting at a Client Hospital", "在客户医院开会"),
        ("kunjungan-klien", 1080, 720, "Kunjungan Lapangan ke Rumah Sakit", "Field Visit to a Hospital", "实地走访医院"),
        ("ruang-rapat", 1080, 720, "Bersama Manajemen Rumah Sakit Klien", "With a Client Hospital's Management", "与客户医院管理层")]
V = "?v=2"
CSS = """<style>.kg26{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:22px 14px;margin:30px 0 0}.kg26 figure{margin:0;min-width:0;display:flex;flex-direction:column}.kg26 figure{grid-column:span 2}.kg26 figure:nth-child(-n+2){grid-column:span 3}
.kg26 img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;filter:saturate(.72) contrast(1.04) brightness(.96);transition:filter .4s}.kg26 figure:hover img{filter:none}.kg26 figcaption{padding:9px 0 0;color:#c9c9c9;font-size:14px;line-height:1.35}
.p16-poster picture{display:contents}.p16-poster picture img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:72% 18%;filter:grayscale(.25) contrast(1.05) brightness(.95)}.p16-poster:after{background:linear-gradient(90deg,rgba(10,10,10,.93) 0%,rgba(10,10,10,.8) 30%,rgba(10,10,10,.12) 56%,rgba(10,10,10,.1) 100%),linear-gradient(0deg,#171717 0%,rgba(23,23,23,0) 26%)!important}.p16-poster h1,.p16-poster .lede{text-shadow:0 1px 14px rgba(0,0,0,.75);color:#fff!important}.p16-poster .btn.line{background:rgba(10,10,10,.55)}.p16-poster .wrap{padding-block:60px!important}.p16-poster .wrap>*{max-width:min(450px,40%)!important}.p16-poster h1{font-size:clamp(32px,3.7vw,50px)!important;line-height:1.08!important}
@media(max-width:760px){.kg26{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 10px}.kg26 figure,.kg26 figure:nth-child(-n+2){grid-column:auto}.kg26 figure:first-child{grid-column:span 2!important}.kg26 figcaption{font-size:13px}}
@media(min-width:1500px){.p16-poster:after{background:linear-gradient(90deg,rgba(10,10,10,.93) 0%,rgba(10,10,10,.82) 38%,rgba(10,10,10,.12) 60%,rgba(10,10,10,.1) 100%),linear-gradient(0deg,#171717 0%,rgba(23,23,23,0) 26%)!important}}
@media(max-width:900px){.p16-poster picture img{inset:0 0 auto 0;height:min(118vw,620px);object-position:50% 0}.p16-poster:after{background:linear-gradient(0deg,#0d0d0d calc(100% - min(112vw,590px)),rgba(13,13,13,.86) calc(100% - min(84vw,440px)),rgba(13,13,13,.62) calc(100% - min(58vw,310px)),rgba(13,13,13,0) calc(100% - min(38vw,200px)))!important}.p16-poster .wrap{padding-block:min(58vw,310px) 36px!important}.p16-poster .wrap>*{max-width:none!important}}</style>"""


def tulis(p, a, b):
    global kena
    if a != b:
        kena += 1; print("ubah", p)
        if not DRY: open(p, "w", encoding="utf-8").write(b)


def baca(p): return open(p, encoding="utf-8").read()


p = R + "index.html"; a = baca(p); b = re.sub(r"/img/(?:p16/audit|kegiatan/[a-z-]+)\.jpg(?:\?v=\d+)?", "/img/kegiatan/teras-klien.jpg" + V, a); assert "/img/kegiatan/teras-klien.jpg" in b; tulis(p, a, b)
p = R + "jasa-pendampingan-audit/index.html"; a = b = baca(p)
b = re.sub(r'<section class="p16-poster">(?:<picture>.*?</picture>|<img [^>]*>)', '<section class="p16-poster"><picture><source media="(max-width:900px)" srcset="/img/kegiatan/teras-hero.jpg?v=2"/><img src="/img/kegiatan/teras-lebar.jpg?v=1" alt="" width="1920" height="1000" fetchpriority="high" decoding="async"/></picture>', b)
b = re.sub(r'(<div class="p16-end">)<img [^>]*>', r'\1', b)   # penutup tanpa foto
G = "<!--kg26-->" + CSS + '<div class="kg26">' + "".join('<figure><img src="/img/kegiatan/%s.jpg?v=2" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"/><figcaption>%s</figcaption></figure>' % (f, c, w, h, c) for f, w, h, c, _, _ in FOTO) + "</div><!--/kg26-->"
if "<!--kg26-->" in b: b = b[:b.index("<!--kg26-->")] + G + b[b.index("<!--/kg26-->") + 12:]
else:
    i = b.index("</section>", b.index('id="pengalaman"')); j = b.rindex("</div>", 0, i); b = b[:j] + G + b[j:]
tulis(p, a, b)
p = A + "/fa_content/bahasa/tambahan.json"; a = baca(p); K = json.loads(a); L = json.dumps(K, ensure_ascii=False)
for *_, c, en, zh in FOTO: K["umum"][c] = [en, zh]
if json.dumps(K, ensure_ascii=False) != L: tulis(p, a, json.dumps(K, ensure_ascii=False, indent=1 if '\n "' in a else (0 if a.count("\n") > 3 else None)))
p = R + "sitemap.xml"; a = baca(p); tulis(p, a, re.sub(r"(<loc>https://faindonesia\.co\.id/jasa-pendampingan-audit/</loc>\s*<lastmod>)[^<]*", r"\g<1>2026-12-26", a))
print("berubah", kena)
