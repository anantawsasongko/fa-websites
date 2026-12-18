#!/usr/bin/env python3
"""FA: sitemap SEMENTARA berisi URL yang sudah dibekukan (18 Des 2026).

Tujuan: mempercepat Google meng-crawl ulang halaman yang sudah 301 (lebur 13 Des, 4 produk 16 Des)
atau noindex (pangkas 12 dan 16 Des), supaya keluar dari indeks. Per 13 Des GSC masih mencatat
5,12rb halaman terindeks, padahal yang seharusnya index hanya ratusan.

Yang dikerjakan (idempoten, --dry):
- Menulis out/faindonesia/sitemap-beku.xml: semua halaman FA di out/ yang (a) kena redirect 301 worker
  (fungsi lebur LEBUR13 atau daftar P16/P16P PROD16), atau (b) noindex tanpa redirect.
- TIDAK mengubah halaman, robots.txt, sitemap.xml, maupun worker. Tidak ada halaman baru.
- Sitemap ini hanya di-submit di GSC (tidak ditulis di robots.txt).

HAPUS file ini dan cabut dari GSC bila angka terindeks FA sudah turun ke kisaran sitemap.xml
(cek tiap Senin), paling lambat akhir Maret 2027. JALANKAN PALING AKHIR untuk FA (sesudah fa_lebur
dan script lain yang mengubah noindex/redirect), supaya daftarnya sama dengan keadaan live.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
FA = os.path.join(ROOT, "out", "faindonesia")
DRY = "--dry" in sys.argv
LASTMOD = "2026-12-16"  # tanggal terakhir aturan beku berubah (fa_lebur diulang 16 Des)

# aturan redirect diambil dari fa_lebur (bagian scan + lebur saja, tanpa efek samping)
src = open(os.path.join(ROOT, "fa_lebur_20261213.py"), encoding="utf-8").read()
cut = src.index("# ---------- 1. cek aturan")
ns = {"__file__": os.path.join(ROOT, "fa_lebur_20261213.py"), "__name__": "lebur_rules"}
exec(compile(src[:cut], "fa_lebur_20261213.py", "exec"), ns)
PAGES, lebur = ns["PAGES"], ns["lebur"]

w = open(os.path.join(FA, "_worker.js"), encoding="utf-8").read()
P16 = json.loads(re.search(r"const P16 = (\{.*?\});", w).group(1))
P16P = json.loads(re.search(r"const P16P = (\[.*?\]);", w).group(1))


def prod16(p):
    t = lebur(p)
    b = (t or p).split("#")[0]
    if b in P16:
        return P16[b]
    for x in P16P:
        if b.startswith(x):
            return P16[x]
    return None


# folder yang bukan halaman publik (aplikasi, pembayaran, file)
SKIP = re.compile(r"^/(api|kkx|bayar|toko|files|js|css|img|media)/")
red, noi = [], []
for p, ni in sorted(PAGES.items()):
    if SKIP.match(p):
        continue
    if prod16(p) or lebur(p):
        red.append(p)
    elif ni:
        noi.append(p)

sm = set()
for f in ("sitemap.xml", "sitemap-audit.xml"):
    sm |= set(re.findall(r"<loc>https://faindonesia\.co\.id([^<]*)</loc>", open(os.path.join(FA, f), encoding="utf-8").read()))
bentrok = sorted(sm & set(red + noi))
print("halaman FA:", len(PAGES), "| redirect 301:", len(red), "| noindex tanpa redirect:", len(noi),
      "| sitemap utama:", len(sm), "| bentrok dengan sitemap utama:", len(bentrok))
if bentrok:
    print("BENTROK (URL beku masih ada di sitemap utama):", bentrok[:20])
    sys.exit(1)

urls = red + noi
assert len(urls) < 50000
xml = ['<?xml version="1.0" encoding="UTF-8"?>',
       "<!-- SEMENTARA (fa_sitemap_beku_20261218.py): URL yang sudah 301 atau noindex, agar cepat di-crawl ulang. Hapus bila indeks sudah bersih. -->",
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
xml += ["<url><loc>https://faindonesia.co.id%s</loc><lastmod>%s</lastmod></url>" % (u, LASTMOD) for u in urls]
xml.append("</urlset>")
out = "\n".join(xml) + "\n"
dst = os.path.join(FA, "sitemap-beku.xml")
old = open(dst, encoding="utf-8").read() if os.path.exists(dst) else ""
print("sitemap-beku.xml:", len(urls), "URL |", "tidak berubah" if old == out else "BERUBAH", "| ukuran", len(out) // 1024, "KB")
if not DRY and old != out:
    open(dst, "w", encoding="utf-8").write(out)
