#!/usr/bin/env python3
"""13 Des 2026: Lead magnet "Checklist Dokumen Audit Laporan Keuangan PT" (PDF) + kotak unduh dan tombol WA.

Bos 13 Des: quick win lead tanpa menunggu SEO pulih. PDF dibangun shared/checklist/build_checklist.py,
disalin ke out/faindonesia/unduh/checklist-dokumen-audit-sabh.pdf (di luar /files/ yang 302 ke project apps).
Kotak <!--cl13--> dipasang di FA /jasa-pendampingan-audit/, /jasa-audit-laporan-keuangan/, /laporan-keuangan-sabh/
dan US /menghadapi-auditor/. Tanpa harga, tanpa nama Bos, WA hanya tombol.
Idempoten, --dry. JALANKAN PALING AKHIR (sesudah fa_portofolio_20261213.py).
"""
import os, re, sys, shutil, subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
DRY = "--dry" in sys.argv
SRC = os.path.join(ROOT, "shared", "checklist", "checklist-dokumen-audit-sabh.pdf")
if not os.path.exists(SRC):
    subprocess.run(["python3", os.path.join(ROOT, "shared", "checklist", "build_checklist.py")], check=True)
PDF = "/unduh/checklist-dokumen-audit-sabh.pdf"
WA = ("https://wa.me/6282245260121?text=" +
      "Halo%20tim%20FA%20Indonesia%2C%20saya%20sudah%20mengisi%20checklist%20dokumen%20audit.%20"
      "Bagian%20yang%20belum%20lengkap%3A%20...%20Tujuan%20audit%20(SABH%2Fbank%2Ftender%2FSBU%2FRUPS)%3A%20...")
CSS = ('<style>.cl13{box-sizing:border-box;max-width:760px;margin:22px 0;padding:16px 18px;border:1px solid rgba(233,185,73,.55);'
       'border-left:4px solid #E9B949;border-radius:12px;background:rgba(233,185,73,.08)}.cl13 b.h{display:block;font-size:17px;margin:0 0 6px}'
       '.cl13 p{margin:.3em 0 .7em;line-height:1.55}.cl13 .r{display:flex;flex-wrap:wrap;gap:10px}'
       '.cl13 .r a{display:inline-block;padding:10px 16px;border-radius:10px;font-weight:600;text-decoration:none;border:1px solid rgba(233,185,73,.75)}'
       '.cl13 .r a.d{background:#E9B949;color:#0B2545;border-color:#E9B949}.cl13 .r a.w{color:inherit}@media(max-width:760px){.cl13{padding:14px}.cl13 .r a{flex:1 1 100%;text-align:center}}</style>')


def blok(pdf_url):
    return ('<!--cl13-->' + CSS + '<div class="cl13" id="checklist-audit"><b class="h">Checklist Dokumen Audit (PDF, gratis)</b>'
            '<p>Daftar dokumen yang biasa diminta auditor KAP, dari legal, kas dan bank, piutang, persediaan, aset tetap, utang, '
            'sampai pajak. Centang yang sudah ada, lalu kirim bagian yang belum lengkap ke tim kami untuk dicek bersama. '
            'Berguna untuk PT yang mengejar laporan tahunan SABH sebelum blokir 2 Januari 2027, juga untuk bank, tender, dan SBU.</p>'
            '<div class="r"><a class="d" href="%s" target="_blank" rel="noopener" download>Download Checklist (PDF)</a>'
            '<a class="w" href="%s" target="_blank" rel="noopener">Kirim Hasil Checklist via WhatsApp</a></div></div><!--/cl13-->'
            % (pdf_url, WA))


TARGET = [
    ("faindonesia/jasa-pendampingan-audit/index.html", "<!--pf13-->", PDF),
    ("faindonesia/jasa-audit-laporan-keuangan/index.html", "<!--pf13-->", PDF),
    ("faindonesia/laporan-keuangan-sabh/index.html", "<h2>Pertanyaan Umum</h2>", PDF),
    ("updatesak/menghadapi-auditor/index.html", "<!--pf13-->", "https://faindonesia.co.id" + PDF + "?utm_source=updatesak"),
]
n = 0
for rel, anchor, url in TARGET:
    p = os.path.join(OUT, rel)
    h = open(p, encoding="utf-8").read()
    h2 = re.sub(r"<!--cl13-->.*?<!--/cl13-->", "", h, flags=re.S)
    assert h2.count(anchor) == 1, (rel, h2.count(anchor))
    h2 = h2.replace(anchor, blok(url) + anchor, 1)
    if h2 != h:
        n += 1
        if not DRY:
            open(p, "w", encoding="utf-8").write(h2)
dst = os.path.join(OUT, "faindonesia", PDF.lstrip("/"))
if not DRY:
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(SRC, dst)
print("halaman berubah:", n, "dari", len(TARGET), "| pdf:", dst)

# og:image /jasa-pendampingan-audit/ masih gambar "Jasa Penyusunan LK untuk UKM" (catatan 12 Des): ganti poster khusus.
sys.path.insert(0, os.path.join(ROOT, "shared"))
import share_all
OG = share_all._poster("fa", "Pendampingan Audit", "Checklist Dokumen Audit dan Pendampingan sampai Siap Diaudit",
                       "jasa-pendampingan-audit", os.path.join(OUT, "faindonesia")) if not DRY else "/img/og-page/jasa-pendampingan-audit.jpg"
pp = os.path.join(OUT, "faindonesia/jasa-pendampingan-audit/index.html")
h = open(pp, encoding="utf-8").read()
h2 = h.replace("https://faindonesia.co.id/img/og-page/jasa-penyusunan-laporan-keuangan.jpg", "https://faindonesia.co.id" + OG)
if h2 != h and not DRY:
    open(pp, "w", encoding="utf-8").write(h2)
print("og pendampingan:", "diganti" if h2 != h else "sudah")
