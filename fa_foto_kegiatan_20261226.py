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
CSS = """<style>.kg26{display:grid;grid-template-columns:2fr 1fr 1fr;gap:22px 14px;margin:30px 0 0}.kg26 figure{margin:0;min-width:0;display:flex;flex-direction:column}.kg26 figure:first-child{grid-row:span 2}
.kg26 img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;filter:saturate(.72) contrast(1.04) brightness(.96);transition:filter .4s}.kg26 figure:first-child img{flex:1 1 0;min-height:0;aspect-ratio:auto}.kg26 figure:hover img{filter:none}.kg26 figcaption{padding:9px 0 0;color:#c9c9c9;font-size:14px;line-height:1.35}
.p16-poster>img{left:auto;right:max(0px,calc(50vw - 640px));width:min(60%,768px);transform:none!important;object-position:50% 45%;filter:grayscale(.45) contrast(1.05) brightness(.95);-webkit-mask:linear-gradient(90deg,transparent,#000 15%);mask:linear-gradient(90deg,transparent,#000 15%)}.p16-poster:after{background:linear-gradient(0deg,#171717 0%,rgba(23,23,23,0) 16%)!important}.p16-poster .wrap{padding-block:52px!important}.p16-poster .wrap>*{max-width:min(450px,39%)!important}.p16-poster h1{font-size:clamp(32px,3.5vw,46px)!important;line-height:1.1!important}
@media(min-width:1340px){.p16-poster>img{-webkit-mask:linear-gradient(90deg,transparent,#000 15%,#000 88%,transparent);mask:linear-gradient(90deg,transparent,#000 15%,#000 88%,transparent)}}
.p16-end>img{left:auto;right:0;width:56%;object-position:50% 24%;opacity:1!important;filter:grayscale(.55) brightness(.85)!important;-webkit-mask:linear-gradient(90deg,transparent,#000 45%);mask:linear-gradient(90deg,transparent,#000 45%)}.p16-end>div{max-width:46%}
@media(max-width:760px){.kg26{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 10px}.kg26 figure:first-child{grid-column:span 2;grid-row:auto}.kg26 figure:first-child img{flex:none;aspect-ratio:3/2}.kg26 figcaption{font-size:13px}
.p16-end{padding-top:0!important}.p16-end>img{position:relative;display:block;width:calc(100% + 64px);max-width:none;margin:0 -32px 18px;height:auto;aspect-ratio:3/2;-webkit-mask:linear-gradient(#000 70%,transparent);mask:linear-gradient(#000 70%,transparent)}.p16-end>div{max-width:none}}
@media(max-width:1180px){.p16-poster{display:block!important;min-height:0!important}.p16-poster>img{position:relative!important;right:0;width:100%;height:auto;aspect-ratio:4/3;max-height:58vh;object-position:50% 38%;transform:none!important;-webkit-mask:linear-gradient(#000 72%,transparent);mask:linear-gradient(#000 72%,transparent)}.p16-poster:after{display:none}.p16-poster .wrap{padding-block:8px 40px!important}.p16-poster .wrap>*{max-width:none!important}}</style>"""


def tulis(p, a, b):
    global kena
    if a != b:
        kena += 1; print("ubah", p)
        if not DRY: open(p, "w", encoding="utf-8").write(b)


def baca(p): return open(p, encoding="utf-8").read()


p = R + "index.html"; a = baca(p); b = re.sub(r"/img/(?:p16/audit|kegiatan/[a-z-]+)\.jpg(?:\?v=\d+)?", "/img/kegiatan/teras-klien.jpg" + V, a); assert "/img/kegiatan/teras-klien.jpg" in b; tulis(p, a, b)
p = R + "jasa-pendampingan-audit/index.html"; a = b = baca(p)
b = re.sub(r'<img src="/img/(?:p16/audit|kegiatan/[a-z-]+)\.jpg(?:\?v=\d+)?" alt="" width="\d+" height="\d+" fetchpriority="high"', '<img src="/img/kegiatan/lobi-klien.jpg%s" alt="" width="1200" height="901" fetchpriority="high"' % V, b)
b = re.sub(r'(<div class="p16-end">)<img [^>]*>', r'\1<img src="/img/kegiatan/teras-klien.jpg%s" alt="" loading="lazy" width="1312" height="875"/>' % V, b)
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
