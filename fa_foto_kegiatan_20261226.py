# -*- coding: utf-8 -*-
"""26 Des 2026 malam (Bos: foto pendampingan audit pakai foto kegiatan sendiri, bukan foto gratisan, semua dipakai).
Ganti foto stok img/p16/audit.jpg dengan img/kegiatan/*.jpg (kiriman Bos; papan nama, spanduk, kartu ID, pelat mobil disamarkan karena klien anonim).
Idempoten, --dry. Jalankan sesudah beranda_lipat_20261226.py, sebelum fa_bahasa_20261224.py."""
import os, re, sys, json
A = os.path.dirname(os.path.abspath(__file__)); R = A + "/out/faindonesia/"; DRY = "--dry" in sys.argv; kena = 0
FOTO = [("rapat-klien", 1200, 800, "Rapat di Rumah Sakit Klien", "Meeting at a Client Hospital", "在客户医院开会"),
        ("lobi-klien", 1000, 750, "Kunjungan ke Kantor Klien", "Visit to a Client's Office", "拜访客户办公室"),
        ("teras-klien", 1080, 720, "Pertemuan bersama Tim Klien", "Meeting with a Client's Team", "与客户团队会面"),
        ("kunjungan-klien", 1080, 720, "Kunjungan Lapangan ke Rumah Sakit", "Field Visit to a Hospital", "实地走访医院"),
        ("ruang-rapat", 1200, 800, "Bersama Manajemen Rumah Sakit Klien", "With a Client Hospital's Management", "与客户医院管理层")]
CSS = """<style>.kg26{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:26px 0 0}.kg26 figure{position:relative;margin:0;overflow:hidden;aspect-ratio:4/3;background:#111;border:1px solid var(--line)}.kg26 figure:first-child{grid-column:span 2;grid-row:span 2;aspect-ratio:auto}
.kg26 img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(.85) contrast(1.05) brightness(.8);transition:filter .5s,transform .8s}.kg26 figure:hover img{filter:none;transform:scale(1.03)}.kg26 figcaption{position:absolute;inset:auto 0 0 0;padding:34px 14px 12px;background:linear-gradient(transparent,rgba(0,0,0,.85));color:#fff;font-size:14px;line-height:1.35}.kg26 figure:first-child figcaption{font-size:17px;padding:50px 20px 18px}
.p16-poster>img{object-position:50% 82%}.p16-end>img{object-position:50% 14%}
@media(max-width:760px){.kg26{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.kg26 figure{aspect-ratio:1}.kg26 figure:first-child{grid-row:auto;aspect-ratio:3/2}.kg26 figcaption{font-size:13px;padding:28px 10px 9px}.p16-poster>img{object-position:72% 82%}}
@media(prefers-reduced-motion:reduce){.kg26 img{transition:none}}</style>"""


def tulis(p, a, b):
    global kena
    if a != b:
        kena += 1; print("ubah", p)
        if not DRY: open(p, "w", encoding="utf-8").write(b)


def baca(p): return open(p, encoding="utf-8").read()


p = R + "index.html"; a = baca(p); b = a.replace("/img/p16/audit.jpg", "/img/kegiatan/lobi-klien.jpg"); assert "/img/kegiatan/lobi-klien.jpg" in b; tulis(p, a, b)
p = R + "jasa-pendampingan-audit/index.html"; a = b = baca(p)
b = b.replace('<img src="/img/p16/audit.jpg" alt="" width="1400" height="934" fetchpriority="high"', '<img src="/img/kegiatan/rapat-klien.jpg" alt="" width="1200" height="800" fetchpriority="high"')
b = b.replace('<img src="/img/p16/audit.jpg" alt="" loading="lazy" width="1400" height="934"/>', '<img src="/img/kegiatan/teras-klien.jpg" alt="" loading="lazy" width="1080" height="720"/>').replace('<img src="/img/kegiatan/ruang-rapat.jpg" alt="" loading="lazy" width="1200" height="800"/>', '<img src="/img/kegiatan/teras-klien.jpg" alt="" loading="lazy" width="1080" height="720"/>'); assert "p16/audit.jpg" not in b
G = "<!--kg26-->" + CSS + '<div class="kg26">' + "".join('<figure><img src="/img/kegiatan/%s.jpg" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"/><figcaption>%s</figcaption></figure>' % (f, c, w, h, c) for f, w, h, c, _, _ in FOTO) + "</div><!--/kg26-->"
if "<!--kg26-->" in b: b = b[:b.index("<!--kg26-->")] + G + b[b.index("<!--/kg26-->") + 12:]
else:
    i = b.index("</section>", b.index('id="pengalaman"')); j = b.rindex("</div>", 0, i); b = b[:j] + G + b[j:]
tulis(p, a, b)
p = A + "/fa_content/bahasa/tambahan.json"; a = baca(p); K = json.loads(a); L = json.dumps(K, ensure_ascii=False)
for *_, c, en, zh in FOTO: K["umum"][c] = [en, zh]
if json.dumps(K, ensure_ascii=False) != L: tulis(p, a, json.dumps(K, ensure_ascii=False, indent=1 if '\n "' in a else (0 if a.count("\n") > 3 else None)))
p = R + "sitemap.xml"; a = baca(p); tulis(p, a, re.sub(r"(<loc>https://faindonesia\.co\.id/jasa-pendampingan-audit/</loc>\s*<lastmod>)[^<]*", r"\g<1>2026-12-26", a))
print("berubah", kena)
