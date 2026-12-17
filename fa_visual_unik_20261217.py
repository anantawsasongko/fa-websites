# -*- coding: utf-8 -*-
"""17 Des 2026: bagan dan animasi kembar diganti yang unik (Bos 12.37: "Bagan dan animasi masih banyak yang copy paste, gak unik").
1. Bagan orbit yang sama (svg.hub, 5 lingkaran + garis putus) dipakai 3 halaman. Diganti satu bagan khusus per halaman:
   /cariakuntan-dan-updatesak/  -> pohon ekosistem FA (5 cabang dengan alamat situs, garis tergambar, titik berjalan)
   /frontiers-in-accounting-and-assurance/ (+ subhalaman bila ada) -> alur double-blind review (naskah, desk, 2 reviewer anonim, keputusan, terbit)
   /penerbit-fa/ -> rak buku (punggung buku per kategori, satu buku bergantian tertarik keluar)
   Teks di dalam bagan dijaga muat (tidak keluar lingkaran/kotak seperti bagan lama).
2. Alur Audit (ol.flow5) di halaman audit per industri: 4 langkah identik di 23 industri. Langkah "Pekerjaan lapangan" dan dokumen
   perikatan sekarang khas tiap industri.
Bekerja di out/faindonesia. Idempoten, --dry. JALANKAN PALING AKHIR (fa_keluarga_20261216.py dan fa_jurnal_20261217.py menulis bagan lama).
"""
import os, re, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
FA = os.path.join(ROOT, "out", "faindonesia")
DRY = "--dry" in sys.argv
N = {"n": 0}
FONT = 'font-family="Poppins,sans-serif"'


def eco_svg():
    nodes = [("CariAkuntan", "Direktori kantor berizin", "ca.faindonesia.co.id", "#2f9e8f", 95, 150),
             ("UpdateSAK", "Standar akuntansi, audit", "us.faindonesia.co.id", "#5b7cff", 260, 150),
             ("FA Apps", "Jupiter, Saturn, Venus", "/apps/", "#f2994a", 425, 150),
             ("Penerbit FA", "Buku dan e-book", "/penerbit-fa/", "#b07cf5", 177, 292),
             ("Jurnal Accurance", "Akuntansi dan asurans", "open access", "#c9a227", 343, 292)]
    o = ['<svg class="vu-eco" viewBox="0 0 520 380" role="img" aria-label="Ekosistem FA Indonesia: CariAkuntan, UpdateSAK, FA Apps, Penerbit FA, Jurnal Accurance">'
         '<style>.vu-eco{width:100%;height:auto}.vu-eco .ln{stroke-dasharray:420;stroke-dashoffset:420;animation:vuD 1.6s ease forwards}'
         '.vu-eco .cd{opacity:0;animation:vuF .6s ease forwards}@keyframes vuD{to{stroke-dashoffset:0}}@keyframes vuF{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}'
         '@media(prefers-reduced-motion:reduce){.vu-eco .ln,.vu-eco .cd{animation:none;stroke-dashoffset:0;opacity:1}.vu-eco .dt{display:none}}</style>'
         '<rect x="180" y="18" width="160" height="58" rx="12" fill="#14161b" stroke="#E9B949" stroke-width="1.6"/>',
         '<text x="260" y="44" fill="#fff" font-size="17" text-anchor="middle" font-family="Georgia,serif">FA Indonesia</text>',
         '<text x="260" y="62" fill="#E9B949" font-size="9.5" letter-spacing="1.5" text-anchor="middle" %s>faindonesia.co.id</text>' % FONT,
         '<path class="ln" d="M260 76 V112 M95 112 H425 M95 112 V150 M260 112 V150 M425 112 V150 M177 112 V292 M343 112 V292" fill="none" stroke="#6b6f78" stroke-width="1.4"/>']
    for i, (n, s, u, c, x, y) in enumerate(nodes):
        o.append('<g class="cd" style="animation-delay:%.1fs"><rect x="%d" y="%d" width="150" height="66" rx="10" fill="#101216" stroke="%s" stroke-width="1.5"/>'
                 '<rect x="%d" y="%d" width="4" height="46" rx="2" fill="%s"/>'
                 '<text x="%d" y="%d" fill="#fff" font-size="13" %s>%s</text><text x="%d" y="%d" fill="#b9bdc6" font-size="9.8" %s>%s</text>'
                 '<text x="%d" y="%d" fill="%s" font-size="8.8" font-family="ui-monospace,Menlo,monospace">%s</text></g>'
                 % (.9 + i * .18, x - 75, y, c, x - 67, y + 10, c, x - 56, y + 22, FONT, n, x - 56, y + 38, FONT, s, x - 56, y + 54, c, u))
    o.append('<circle class="dt" r="3.2" fill="#E9B949"><animateMotion dur="5.5s" repeatCount="indefinite" path="M260 76 V112 H95 V150 M95 150 V112 H425 V150 M425 150 V112 H343 V292 M343 292 V112 H177 V292"/></circle>')
    o.append("</svg>")
    return "".join(o)


def review_svg():
    gold = "#c9a227"
    o = ['<svg class="vu-rev" viewBox="0 0 520 400" role="img" aria-label="Alur double-blind review Accurance: naskah, desk screening, dua reviewer anonim, keputusan, terbit">'
         '<style>.vu-rev{width:100%;height:auto}.vu-rev .rv{transform-box:fill-box;transform-origin:center;animation:vuR 3.2s ease-in-out infinite}'
         '.vu-rev .rv2{animation-delay:1.6s}@keyframes vuR{0%,100%{opacity:.55}50%{opacity:1}}'
         '.vu-rev .pg{animation:vuP 6s ease-in-out infinite}@keyframes vuP{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}'
         '@media(prefers-reduced-motion:reduce){.vu-rev *{animation:none!important}.vu-rev .dt{display:none}}</style>',
         # garis alur
         '<path d="M98 200 H160 M220 200 C255 200 258 120 292 118 M220 200 C255 200 258 280 292 282 M352 118 C390 120 392 200 410 200 M352 282 C390 280 392 200 410 200 M458 200 H470" fill="none" stroke="#4a4e57" stroke-width="1.4" stroke-dasharray="4 5"/>',
         # naskah
         '<g class="pg"><rect x="34" y="150" width="64" height="86" rx="4" fill="#f3efe4"/><path d="M80 150 L98 168 H80 Z" fill="#d9d2bf"/>'
         '<path d="M44 176 H86 M44 186 H88 M44 196 H80 M44 206 H88 M44 216 H70" stroke="#9a937f" stroke-width="2"/></g>'
         '<text x="66" y="258" fill="#b9bdc6" font-size="10.5" text-anchor="middle" %s>Naskah</text>' % FONT,
         # desk
         '<circle cx="190" cy="200" r="30" fill="#14161b" stroke="%s" stroke-width="1.6"/><path d="M178 200 l8 8 l16 -16" fill="none" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>'
         '<text x="190" y="250" fill="#b9bdc6" font-size="10.5" text-anchor="middle" %s>Desk screening</text>' % (gold, gold, FONT)]
    for cls, y, lb in (("rv", 118, "Reviewer A"), ("rv rv2", 282, "Reviewer B")):
        o.append('<g class="%s"><circle cx="322" cy="%d" r="30" fill="#14161b" stroke="#5b7cff" stroke-width="1.6"/>'
                 '<circle cx="322" cy="%d" r="8" fill="none" stroke="#9fb1ff" stroke-width="1.6"/><path d="M308 %d q14 -14 28 0" fill="none" stroke="#9fb1ff" stroke-width="1.6"/>'
                 '<rect x="309" y="%d" width="26" height="6" rx="3" fill="#5b7cff"/></g>'
                 '<text x="322" y="%d" fill="#b9bdc6" font-size="10.5" text-anchor="middle" %s>%s</text>'
                 % (cls, y, y - 6, y + 16, y - 9, y + (46 if y > 200 else -38), FONT, lb))
    o += ['<path d="M434 176 L458 200 L434 224 L410 200 Z" fill="#14161b" stroke="%s" stroke-width="1.6"/>'
          '<text x="434" y="246" fill="#b9bdc6" font-size="10.5" text-anchor="middle" %s>Keputusan</text>' % (gold, FONT),
          '<g><rect x="474" y="176" width="34" height="48" rx="3" fill="#0f1114" stroke="%s"/><rect x="478" y="181" width="26" height="3" fill="%s"/>'
          '<rect x="470" y="182" width="34" height="48" rx="3" fill="#0f1114" stroke="%s" opacity=".5"/></g>'
          '<text x="489" y="246" fill="#b9bdc6" font-size="10.5" text-anchor="middle" %s>Terbit</text>' % (gold, gold, gold, FONT),
          '<text x="322" y="205" fill="#6b6f78" font-size="9.5" text-anchor="middle" letter-spacing="1" %s>IDENTITAS DISAMARKAN</text>' % FONT,
          '<circle class="dt" r="3.4" fill="%s"><animateMotion dur="6s" repeatCount="indefinite" path="M98 200 H220 C255 200 258 120 292 118 H352 C390 120 392 200 458 200 H470"/></circle>' % gold,
          '<circle class="dt" r="3.4" fill="#9fb1ff"><animateMotion dur="6s" begin="3s" repeatCount="indefinite" path="M98 200 H220 C255 200 258 280 292 282 H352 C390 280 392 200 458 200 H470"/></circle>',
          '<text x="260" y="380" fill="#E9B949" font-size="11" letter-spacing="2" text-anchor="middle" %s>DOUBLE-BLIND, MINIMAL DUA REVIEWER</text>' % FONT,
          "</svg>"]
    return "".join(o)


def shelf_svg():
    books = [("Bahasa Jepang", "#c9a227", 280), ("Linguistik", "#2f9e8f", 236), ("Manajemen", "#f2994a", 262), ("Bisnis UMKM", "#e86f6f", 248),
             ("Pendidikan", "#5b7cff", 272), ("Sains", "#19b5a5", 226), ("Sastra", "#b07cf5", 258), ("Budaya", "#d9a066", 240)]
    o = ['<svg class="vu-shelf" viewBox="0 0 520 400" role="img" aria-label="Rak buku Penerbit FA: Bahasa Jepang, Linguistik, Manajemen, Bisnis UMKM, Pendidikan, Sains, Sastra, Budaya">'
         '<style>.vu-shelf{width:100%;height:auto}.vu-shelf .bk{transition:transform .3s;animation:vuB 16s ease-in-out infinite}'
         '@keyframes vuB{0%,9%,100%{transform:translateY(0)}3%,6%{transform:translateY(-26px)}}'
         '@media(prefers-reduced-motion:reduce){.vu-shelf .bk{animation:none}}</style>'
         '<rect x="24" y="352" width="472" height="10" rx="2" fill="#3a3d44"/><rect x="34" y="362" width="10" height="22" fill="#2a2c31"/><rect x="476" y="362" width="10" height="22" fill="#2a2c31"/>']
    x = 44
    for i, (lb, c, h) in enumerate(books):
        w = 50
        y = 352 - h
        o.append('<g class="bk" style="animation-delay:%ds"><rect x="%d" y="%d" width="%d" height="%d" rx="3" fill="#121418" stroke="%s" stroke-width="1.5"/>'
                 '<rect x="%d" y="%d" width="%d" height="6" fill="%s"/><rect x="%d" y="%d" width="%d" height="6" fill="%s"/>'
                 '<text transform="translate(%d %d) rotate(-90)" fill="#fff" font-size="12.5" %s>%s</text></g>'
                 % (i * 2, x, y, w, h, c, x + 6, y + 14, w - 12, c, x + 6, 352 - 22, w - 12, c, x + w / 2 + 4, 352 - 34, FONT, lb))
        x += w + 4
    o.append('<text x="260" y="40" fill="#E9B949" font-size="11" letter-spacing="2" text-anchor="middle" %s>KATALOG PENERBIT FA</text>' % FONT)
    o.append("</svg>")
    return "".join(o)


HUB = re.compile(r'<svg class="(?:hub|vu-eco|vu-rev|vu-shelf)"[^>]*>.*?</svg>', re.S)
PAGES = {"cariakuntan-dan-updatesak": eco_svg, "frontiers-in-accounting-and-assurance": review_svg, "penerbit-fa": shelf_svg}

# Alur audit per industri: (perikatan, pekerjaan lapangan)
IND = {
    "agribisnis": ("Surat perikatan dan daftar dokumen: kontrak plasma, data panen, populasi ternak atau tanaman.", "Aset biologis dan nilai wajarnya, persediaan pakan dan pupuk, penghitungan fisik di kebun atau kandang."),
    "bumd": ("Surat perikatan dan daftar dokumen: perda pendirian, RKA, penyertaan modal pemda.", "Penyertaan modal, pendapatan usaha dan subsidi, aset tetap dari hibah, kepatuhan pada perda."),
    "data-center": ("Surat perikatan dan daftar dokumen: kontrak kolokasi, tagihan listrik, daftar perangkat.", "Pengakuan pendapatan kontrak sewa rak, aset tetap dan penyusutan perangkat, sewa lahan (PSAK 116)."),
    "developer-properti": ("Surat perikatan dan daftar dokumen: PPJB, AJB, uang muka konsumen, izin proyek.", "Persediaan unit dan tanah, pengakuan pendapatan saat serah terima, uang muka konsumen, biaya pinjaman proyek."),
    "distributor": ("Surat perikatan dan daftar dokumen: daftar principal, kontrak, rekap rabat.", "Persediaan di gudang dan konsinyasi, piutang toko, rabat dan diskon principal, konfirmasi saldo."),
    "e-commerce": ("Surat perikatan dan daftar dokumen: laporan settlement marketplace, payment gateway.", "Rekonsiliasi settlement marketplace dan bank, retur, biaya iklan dan komisi, persediaan di fulfillment."),
    "farmasi-pbf": ("Surat perikatan dan daftar dokumen: izin PBF, daftar produk, kontrak rumah sakit dan apotek.", "Persediaan obat dan alkes termasuk kedaluwarsa, piutang rumah sakit, harga pokok, konfirmasi pelanggan."),
    "hotel": ("Surat perikatan dan daftar dokumen: laporan night audit, OTA, kontrak korporat.", "Pendapatan kamar dan F&B dari night audit, piutang OTA, aset tetap dan renovasi, service charge."),
    "klinik": ("Surat perikatan dan daftar dokumen: klaim BPJS, kapitasi, daftar obat.", "Pendapatan kapitasi dan non-kapitasi, piutang BPJS, persediaan obat, jasa medis dokter."),
    "kontraktor": ("Surat perikatan dan daftar dokumen: kontrak proyek, BAST, termin, retensi.", "Pendapatan berdasarkan progres (PSAK 115), retensi, uang muka proyek, biaya proyek per kontrak."),
    "koperasi": ("Surat perikatan dan daftar dokumen: RAT, daftar anggota, simpanan dan pinjaman.", "Simpanan dan pinjaman anggota, cadangan kerugian piutang, SHU dan pembagiannya, konfirmasi ke anggota."),
    "logistik": ("Surat perikatan dan daftar dokumen: kontrak angkutan, daftar armada, klaim asuransi.", "Pendapatan per pengiriman, armada dan penyusutan, sewa kendaraan (PSAK 116), klaim kerusakan barang."),
    "manufaktur": ("Surat perikatan dan daftar dokumen: BOM, kartu stok, kontrak pemasok.", "Harga pokok produksi, persediaan bahan dan barang jadi, penghitungan fisik pabrik, mesin dan penyusutan."),
    "perkebunan-sawit": ("Surat perikatan dan daftar dokumen: HGU, data TBS, kontrak plasma dan PKS.", "Tanaman menghasilkan dan belum menghasilkan, aset biologis TBS, plasma, persediaan CPO bila ada pabrik."),
    "pertambangan": ("Surat perikatan dan daftar dokumen: IUP, laporan produksi, kontrak jasa tambang.", "Persediaan batubara atau bijih (survei stockpile), provisi reklamasi, royalti, aset eksplorasi."),
    "pma": ("Surat perikatan dan daftar dokumen: akta PMA, LKPM, transaksi induk perusahaan.", "Transaksi dengan pihak berelasi, mata uang fungsional, utang ke induk, kepatuhan LKPM dan transfer pricing."),
    "restoran-cafe": ("Surat perikatan dan daftar dokumen: laporan POS, sewa tempat, kontrak ojek online.", "Penjualan POS dan ojek online, bahan baku dan food cost, sewa tempat (PSAK 116), kas per gerai."),
    "retail": ("Surat perikatan dan daftar dokumen: laporan POS per toko, kontrak sewa, daftar SKU.", "Persediaan per toko dan susut, penjualan POS dan EDC, sewa toko (PSAK 116), program loyalitas."),
    "rumah-sakit": ("Surat perikatan dan daftar dokumen: klaim BPJS INA-CBG, tarif, kontrak dokter.", "Pendapatan BPJS dan klaim pending, piutang pasien, persediaan farmasi, jasa medis, alat kesehatan."),
    "spbu": ("Surat perikatan dan daftar dokumen: kontrak Pertamina, laporan totalisator, penebusan DO.", "Persediaan BBM (tera dan dipping tangki), losses, penjualan per nozzle, margin dan penebusan."),
    "startup-teknologi": ("Surat perikatan dan daftar dokumen: perjanjian investor, cap table, kontrak pelanggan.", "Pengakuan pendapatan langganan, biaya pengembangan aplikasi, instrumen investor (SAFE, saham preferen), going concern."),
    "travel-umrah": ("Surat perikatan dan daftar dokumen: izin PPIU, daftar jemaah, kontrak hotel dan maskapai.", "Uang muka jemaah, pendapatan saat keberangkatan, deposit ke hotel dan maskapai, rekonsiliasi per grup."),
    "yayasan": ("Surat perikatan dan daftar dokumen: akta yayasan, data siswa, hibah dan donasi.", "Pendapatan SPP dan dana pendidikan, hibah terikat dan tidak terikat, aset tetap sekolah, ISAK 335."),
}
FLOW = re.compile(r'(<ol class="flow5">.*?<li><b>Perikatan</b>)(.*?)(</li><li><b>Pekerjaan lapangan</b>)(.*?)(</li>)', re.S)


def wr(p, h, o):
    if o != h:
        N["n"] += 1
        if not DRY:
            open(p, "w", encoding="utf-8").write(o)


def main():
    for slug, fn in PAGES.items():
        base = os.path.join(FA, slug)
        for d, _, fs in os.walk(base):
            if "index.html" not in fs:
                continue
            p = os.path.join(d, "index.html")
            h = open(p, encoding="utf-8").read()
            o = HUB.sub(lambda m: fn(), h)
            wr(p, h, o)
    for key, (per, lap) in IND.items():
        base = os.path.join(FA, "audit-laporan-keuangan-" + key)
        assert os.path.isdir(base), base
        for d, _, fs in os.walk(base):
            if "index.html" not in fs:
                continue
            p = os.path.join(d, "index.html")
            h = open(p, encoding="utf-8").read()
            o = FLOW.sub(lambda m: m.group(1) + per.replace("Surat perikatan", "Surat perikatan dengan KAP DHN &amp; Rekan", 1) + m.group(3) + lap + m.group(5), h, count=1)
            wr(p, h, o)
    print("file berubah:", N["n"], "| dry" if DRY else "")


if __name__ == "__main__":
    main()
