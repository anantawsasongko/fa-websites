#!/usr/bin/env python3
"""13 Des 2026: blok pengalaman audit anonim (industri, jumlah, wilayah) di FA, CA, US.

Bos 13 Des: "Pengalaman audit FA CA US tuliskan juga ratusan klien DHN anonim dan semua klien saya anonim,
industri dan lokasi kota aja." Ko Dwi sudah menyuruh promosi (telepon 13 Des).
Sumber data (tanpa nama di halaman): Daftar Penugasan Pelita Bos (21 penugasan 2026) dan daftar antrean per tim
KAP DHN yang dikirim Ko Dwi lewat WA 20 Nov 2026. Jumlah di bawah hanya yang jenis usahanya jelas dari sumber;
wilayah hanya ditulis bila tercatat di sumber. JANGAN menambah angka atau kota tanpa sumber.
Idempoten, --dry. Penanda <!--pf13-->. JALANKAN PALING AKHIR (sesudah fa_lebur_20261213.py).
"""
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
DRY = "--dry" in sys.argv

ROWS = [
    ("Bank Perekonomian Rakyat (BPR)", "18", "antara lain Bali dan Papua"),
    ("Perdagangan, distribusi, dan ritel", "8", "antara lain Bali"),
    ("Logistik, freight, dan pelayaran", "5 grup usaha", "laporan konsolidasian"),
    ("Rumah sakit", "4", "antara lain Jawa Tengah dan Nusa Tenggara Timur"),
    ("Koperasi simpan pinjam dan koperasi konsumen", "3", "antara lain Bali"),
    ("Penjaminan kredit daerah", "2", "Nusa Tenggara Timur dan Nusa Tenggara Barat"),
    ("Yayasan", "2", ""),
    ("Telekomunikasi", "1 grup usaha", "laporan konsolidasian"),
    ("Hotel", "1", "Bali"),
    ("Biro perjalanan wisata", "1", ""),
    ("Properti", "1", ""),
    ("Peternakan ayam terintegrasi", "1", "Jawa Barat"),
    ("Dana pensiun", "1", ""),
    ("Kantor jasa penilai publik", "1", ""),
]
INTRO = ("Daftar ini anonim: hanya jenis usaha, jumlah, dan wilayah yang tercatat. Isinya penugasan audit laporan keuangan "
         "KAP DHN &amp; Rekan sepanjang 2026, baik yang laporannya sudah terbit maupun yang sedang berjalan. "
         "Di luar tabel masih ada lebih dari 15 perusahaan swasta lain, sehingga totalnya lebih dari 60 klien.")
PAGAR = ("Audit dan opini sepenuhnya milik KAP DHN &amp; Rekan sebagai auditor independen. "
         "FA Indonesia mendampingi sisi perusahaan sampai datanya siap diaudit.")


def tabel():
    tr = "".join('<tr><td>%s</td><td data-l="Jumlah">%s</td><td data-l="Wilayah atau Catatan">%s</td></tr>' % (a, b, c or "-") for a, b, c in ROWS)
    return ('<div class="tblwrap"><table class="twr-s tbl"><thead><tr><th>Jenis Usaha</th><th>Jumlah</th><th>Wilayah atau Catatan</th></tr></thead>'
            '<tbody>%s</tbody></table></div>' % tr)


def daftar():
    return "<ul>" + "".join("<li>%s: %s%s</li>" % (a, b, (", " + c) if c else "") for a, b, c in ROWS) + "</ul>"


# 13 Des 2026 (Bos: "Yang ditangani melalui FA Indonesia"): klien FA sendiri, anonim. Sumber: Database Klien FA (status Klien)
# dan baris "Klien dan konsultasi lainnya" yang sudah tayang di /layanan/ sejak 29 Nov. Calon klien TIDAK dimasukkan.
FA_SENDIRI = [
    "Peternakan ayam terintegrasi di Sukabumi: pendampingan audit laporan keuangan untuk pelaporan SABH",
    "Perusahaan di Bekasi: pendampingan kredit bank",
    "Perusahaan di Jakarta Selatan: penyiapan pendanaan investor",
    "Rumah sakit di Jawa Tengah: pendampingan penjualan saham dari sisi pemilik",
    "Lima BPR di Jawa Tengah dan investor akuisisi BPR dan BPRS",
    "Rumah sakit swasta di Jawa Barat dan Banten, RSUD dan RSIA di Sumatera, Banten, dan Nusa Tenggara Timur",
    "PT PMA di Bali, vendor BUMN dan migas, kontraktor dan developer, kargo dan logistik, UMKM kuliner",
]
FA_BLOK = ('<!--pf13--><h2 id="klien-audit-2026">Sebagian Klien Audit KAP DHN &amp; Rekan Sepanjang 2026</h2><p>%s</p>%s<p>%s</p>'
           '<h3 id="melalui-fa-indonesia">Yang Ditangani melalui FA Indonesia</h3>'
           '<p>Klien dan konsultasi yang masuk dan didampingi lewat tim FA Indonesia, juga anonim:</p><ul>%s</ul><!--/pf13-->'
           % (INTRO, tabel(), PAGAR, "".join("<li>%s</li>" % x for x in FA_SENDIRI)))
CA_BLOK = ('<!--pf13--><details><summary><h2>Pengalaman Audit: Sebagian Klien KAP DHN &amp; Rekan 2026</h2><small>Anonim, per jenis usaha</small></summary>'
           '<div><p>%s</p>%s<p>%s</p></div></details><!--/pf13-->' % (INTRO, daftar(), PAGAR.replace("FA Indonesia", "Tim FA Indonesia")))
US_BLOK = ('<!--pf13--><h2>Pengalaman Audit: Sebagian Klien KAP DHN &amp; Rekan 2026</h2><p>%s</p>%s<p>%s</p><!--/pf13-->\n'
           % (INTRO, daftar(), PAGAR.replace("FA Indonesia", "Tim FA Indonesia")))

TARGET = [
    ("faindonesia/jasa-audit-laporan-keuangan/index.html", "<h2>Pertanyaan Umum</h2>", FA_BLOK),
    ("faindonesia/jasa-pendampingan-audit/index.html", "<h2>Pertanyaan Umum</h2>", FA_BLOK),
    ("faindonesia/kap-dhn/index.html", "<h2>Pertanyaan Umum</h2>", FA_BLOK),
    ("cariakuntan/index.html", "<details><summary><h2>Siapa Kami dan Cara Kami Bekerja</h2>", CA_BLOK),
    ("updatesak/menghadapi-auditor/index.html", "<h2>Bacaan Terkait</h2>", US_BLOK),
]
n = 0
for rel, anchor, blok in TARGET:
    p = os.path.join(OUT, rel)
    h = open(p, encoding="utf-8").read()
    h2 = re.sub(r"<!--pf13-->.*?<!--/pf13-->\n?", "", h, flags=re.S)
    assert h2.count(anchor) == 1, (rel, h2.count(anchor))
    h2 = h2.replace(anchor, blok + anchor, 1)
    if h2 != h:
        n += 1
        if not DRY:
            open(p, "w", encoding="utf-8").write(h2)
print("halaman berubah:", n, "dari", len(TARGET))
