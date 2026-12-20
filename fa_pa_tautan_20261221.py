"""FA /jasa-pendampingan-audit/: tautan internal ke halaman audit yang belum terindeks (21 Des 2026).

Data GSC 21 Des (filter sitemap.xml): 66 URL sitemap belum terindeks (39 Discovered, 27 Crawled).
Halaman audit paling dekat ke lead WA justru tidak ditaut dari halaman uang /jasa-pendampingan-audit/.
- Tag "Situasi Khusus per Sektor": tambah KDMP dan SPPG (halaman sudah ada, inlink cuma 1).
- Bagian baru di halaman yang sama (bukan halaman baru): "Bacaan Sebelum Audit", 6 artikel audit.
Pakai kelas p16-tag yang sudah ada. Idempoten (penanda pa-tautan). Jalankan sesudah fa_produk_20261216.py.
"""
import os, sys
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out/faindonesia/jasa-pendampingan-audit/index.html")
t = open(F).read()
if "<!--pa-tautan-->" in t:
    print("pa-tautan: sudah ada"); sys.exit()
tag_old = '<a href="/laporan-keuangan-sabh/">Laporan Tahunan PT di SABH</a></div>'
assert t.count(tag_old) == 1
t = t.replace(tag_old, '<a href="/laporan-keuangan-sabh/">Laporan Tahunan PT di SABH</a>'
              '<!--pa-tautan--><a href="/audit-koperasi-desa-merah-putih/">Koperasi Desa Merah Putih</a>'
              '<a href="/laporan-keuangan-audit-sppg/">SPPG, Yayasan Mitra MBG</a><!--/pa-tautan--></div>')
ART = [
    ("/artikel/audit-laporan-keuangan-sbu-kontraktor-syarat-dokumen-alur/", "Audit LK untuk SBU kontraktor"),
    ("/artikel/cara-membaca-surat-penawaran-audit-kap/", "Membaca surat penawaran KAP"),
    ("/artikel/audit-selesai-sebelum-akhir-tahun-target-realistis/", "Audit selesai akhir tahun?"),
    ("/artikel/pertanyaan-sebelum-menyusun-laporan-keuangan-pt/", "5 hal sebelum menyusun LK PT"),
    ("/artikel/laporan-keuangan-berantakan-cara-merapikan/", "LK berantakan, rapi dalam 30 hari"),
    ("/artikel/audit-laporan-keuangan-perusahaan-tambang-kontraktor-kalimantan/", "Tambang dan kontraktor Kalimantan"),
]
for u, _ in ART:
    assert os.path.exists(os.path.join(os.path.dirname(F), "..", u.strip("/"), "index.html")), u
sec = ('<!--pa-tautan--><section class="s" id="bacaan"><div class="wrap"><h2>Bacaan Sebelum Audit</h2><div class="p16-tag">'
       + "".join(f'<a href="{u}">{l}</a>' for u, l in ART) + '</div></div></section><!--/pa-tautan-->')
anchor = '<section class="s" id="batas">'
assert t.count(anchor) == 1
t = t.replace(anchor, sec + anchor)
open(F, "w").write(t)
print("pa-tautan: 2 tag sektor + 6 bacaan")
