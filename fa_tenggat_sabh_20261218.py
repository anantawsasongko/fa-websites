#!/usr/bin/env python3
"""18 Des 2026: pembaruan tenggat AHU/SABH di 3 halaman FA yang sudah terindeks (tanpa halaman baru).

Bos 12.00: push SEO 3 situs tanpa langgar spam policy, mulai dari data GSC; 18.40: "Jalankan".
Fakta (dicek 18 Des dari DDTCNews 29 Okt dan 14 Des 2026, IKPI 28 Okt, Ortax, IZIN.co.id): Ditjen AHU menjadwalkan
teguran tertulis 1 sampai 31 Des 2026 dan pemblokiran akses SABH mulai 2 Jan 2027 bagi PT yang belum menyampaikan
laporan tahunan periode 2025; laporan tahunan periode 2026 dapat disampaikan mulai 2 Jan sampai 30 Jun 2027.
Pasal 68 UU PT: laporan keuangan wajib audit tidak dapat disahkan RUPS sebelum diaudit.

Pagar: hanya 3 halaman yang sudah ada, teks terlihat (bukan tersembunyi), tanpa harga, tanpa "murah", tanpa janji
opini atau tanggal selesai, tanpa kalimat yang menonjolkan nama. H1, URL, JSON-LD tidak berubah.
Bekerja di out/faindonesia. Idempoten, --dry. Jalankan PALING AKHIR (setelah fa_lead_artikel_20261127.py).
"""
import os, re, sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv
WA = "https://wa.me/6282245260121?text="
MAIL = "ananta@faindonesia.co.id"

DASAR = ("Dasar: pengumuman Ditjen AHU yang diberitakan DDTCNews (29 Okt dan 14 Des 2026) dan IKPI (28 Okt 2026); "
         "Pasal 68 UU PT.")

PAGES = {
    "artikel/laporan-tahunan-pt-permenkum-49-2025": {
        "title_old": "Laporan Tahunan PT Wajib Akta Notaris: Panduan Permenkum 49/2025",
        "title_new": "Teguran AHU dan Blokir SABH 2 Januari 2027: Panduan Laporan Tahunan PT",
        "desc_old": "Apa yang diwajibkan Permenkum 49/2025: isi minimal laporan tahunan, RUPS dalam akta notaris, penyampaian lewat SABH, tenggat, dan sanksi blokir akses.",
        "desc_new": "Teguran AHU 1 sampai 31 Desember 2026, blokir SABH mulai 2 Januari 2027. Apa yang wajib dipenuhi PT, kapan wajib audit, dan alur Permenkum 49/2025.",
        "box": ("<strong>Pembaruan 18 Des 2026.</strong> Ditjen AHU menjadwalkan teguran tertulis pada 1 sampai 31 Desember 2026, "
                "lalu pemblokiran akses SABH mulai 2 Januari 2027 bagi PT yang belum menyampaikan laporan tahunan periode 2025. "
                "Laporan tahunan periode 2026 baru bisa disampaikan mulai 2 Januari sampai 30 Juni 2027. "
                "Bila PT Anda termasuk yang wajib audit, laporan keuangannya tidak dapat disahkan RUPS sebelum diaudit (Pasal 68 UU PT), "
                "jadi cek kategori wajib audit lebih dulu. " + DASAR),
        "lead": False,
    },
    "artikel/kapan-perusahaan-wajib-diaudit": {
        "title_old": None,
        "desc_old": "Kapan perusahaan wajib diaudit? Kriteria Pasal 68 UU PT, ambang Rp50 miliar, aturan OJK dan laporan tahunan, serta pemicu praktis seperti kredit bank.",
        "desc_new": "Kapan perusahaan wajib diaudit? Kriteria Pasal 68 UU PT, ambang Rp50 miliar, aturan OJK, kaitannya dengan RUPS dan SABH, serta pemicu praktis seperti kredit bank.",
        "box": ("<strong>Pembaruan 18 Des 2026.</strong> Tenggat laporan tahunan periode 2025 di SABH berakhir 31 Desember 2026, "
                "dan pemblokiran akses SABH dijadwalkan mulai 2 Januari 2027 bagi PT yang belum menyampaikannya. "
                "Karena laporan keuangan wajib audit tidak dapat disahkan RUPS sebelum diaudit, kepastian apakah PT Anda wajib audit "
                "sebaiknya dipastikan sekarang, bukan setelah RUPS. Lama audit bergantung pada kesiapan data dan bukti, jadi tidak ada tanggal yang bisa dijanjikan. " + DASAR),
        "lead": False,
    },
    "laporan-tahunan-pt": {
        "title_old": None,
        "desc_old": "Laporan tahunan PT untuk RUPS dan pelaporan AHU: laporan keuangan, laporan direksi, dan catatan sesuai UU PT, disusun dengan tools FA berstandar auditor.",
        "desc_new": "Laporan tahunan PT untuk RUPS dan SABH sebelum blokir 2 Januari 2027: laporan keuangan, laporan direksi, catatan, dan audit KAP terdaftar OJK bila wajib.",
        "box": ("<strong>Pembaruan 18 Des 2026.</strong> Teguran tertulis AHU berlaku 1 sampai 31 Desember 2026 dan pemblokiran akses SABH "
                "dijadwalkan mulai 2 Januari 2027 bagi PT yang belum menyampaikan laporan tahunan periode 2025. "
                "Kirim laporan keuangan terakhir dan tenggat dari notaris; tim FA Indonesia memeriksa kesiapannya, apakah wajib audit atau tidak, "
                "dan menyusun yang kurang. Laporan keuangan disusun KJA berizin dan audit dilakukan KAP terdaftar OJK secara independen, tanpa janji opini. " + DASAR),
        "lead": True,
        "topik": "laporan tahunan PT dan tenggat SABH",
    },
}

# kalimat usang (transisi 31 Okt 2026) yang bertentangan dengan jadwal AHU terbaru
STALE = [
    ("Masa transisi untuk tahun buku 2025 diberitakan sampai 31 Oktober 2026, dan sanksi mulai November 2026.",
     "Masa transisi laporan tahunan periode 2025 diperpanjang sampai 31 Desember 2026; teguran tertulis 1 sampai 31 Desember 2026, "
     "pemblokiran akses SABH mulai 2 Januari 2027 (per 18 Des 2026)."),
    ("Pemberitaan September 2026 menyebut masa transisi implementasi sampai 31 Oktober 2026.",
     "Masa transisi implementasi yang semula sampai 31 Oktober 2026 kemudian diperpanjang Ditjen AHU sampai 31 Desember 2026, "
     "dengan pemblokiran akses SABH dijadwalkan mulai 2 Januari 2027."),
]

CSS = ('<style id="fa-tgd18-css">.fa-tgd18{margin:18px 0 22px;padding:16px 18px;border:1px solid rgba(233,185,73,.55);'
       'border-radius:10px;background:rgba(233,185,73,.07)}.fa-tgd18 p{margin:0 0 12px;font-size:.98em;line-height:1.55}'
       '.fa-tgd18 .r{display:flex;flex-wrap:wrap;gap:10px}</style>')


def box(cfg):
    html = '<!--fa-tgd18--><aside class="fa-tgd18" aria-label="Pembaruan tenggat SABH"><p>%s</p>' % cfg["box"]
    if cfg.get("lead"):
        pesan = "Halo Pak Ananta, saya baca halaman %s di faindonesia.co.id. Saya pemilik/pengurus PT, mau tanya: " % cfg["topik"]
        subj = "Tanya %s (dari faindonesia.co.id)" % cfg["topik"]
        body = "Nama dan perusahaan:\nKeperluan:\nTenggat:\n"
        html += ('<div class="r"><a class="btn solid" href="%s" target="_blank" rel="noopener" data-tgd18="wa">Chat Ananta, CPA</a>'
                 '<a class="btn line" href="mailto:%s?subject=%s&amp;body=%s" data-tgd18="email">Kirim Email</a></div>'
                 % (WA + quote(pesan, safe="/"), MAIL, quote(subj), quote(body)))
    return html + "</aside><!--/fa-tgd18-->"


def swap_title(s, old, new):
    for pat in (r'(<title>)%s(</title>)', r'(<meta[^>]*property="og:title"[^>]*content=")%s(")',
                r'(<meta[^>]*content=")%s("[^>]*property="og:title")', r'(<meta[^>]*name="twitter:title"[^>]*content=")%s(")',
                r'(<meta[^>]*content=")%s("[^>]*name="twitter:title")'):
        s = re.sub(pat % re.escape(old), lambda m: m.group(1) + new + m.group(2), s)
    return s


n = 0
for rel, cfg in PAGES.items():
    f = os.path.join(ROOT, "out", "faindonesia", rel, "index.html")
    s = open(f, encoding="utf-8").read()
    s2 = re.sub(r"<!--fa-tgd18-->.*?<!--/fa-tgd18-->", "", s, flags=re.S)
    for old, new in STALE:
        s2 = s2.replace(old, new)
    # description (meta, og, twitter, mungkin juga JSON-LD description yang sama persis)
    if cfg["desc_old"] in s2:
        s2 = s2.replace(cfg["desc_old"], cfg["desc_new"])
    else:
        assert cfg["desc_new"] in s2, "description tidak dikenali: " + rel
    if cfg.get("title_old"):
        if ("<title>%s</title>" % cfg["title_old"]) in s2:
            s2 = swap_title(s2, cfg["title_old"], cfg["title_new"])
        else:
            assert ("<title>%s</title>" % cfg["title_new"]) in s2, "title tidak dikenali: " + rel
    # sisipan: sebelum kotak lead27 bila ada, kalau tidak sebelum Peta Isi
    if "<!--fa-lead27-->" in s2:
        anchor = "<!--fa-lead27-->"
    else:
        anchor = '<nav aria-label="Peta Isi"'
    assert s2.count(anchor) == 1, (rel, anchor, s2.count(anchor))
    s2 = s2.replace(anchor, box(cfg) + anchor, 1)
    if 'id="fa-tgd18-css"' not in s2:
        assert s2.count("</head>") == 1
        s2 = s2.replace("</head>", CSS + "</head>", 1)
    if s2 != s:
        n += 1
        if not DRY:
            open(f, "w", encoding="utf-8").write(s2)
print("halaman berubah:", n, "(dry)" if DRY else "")
