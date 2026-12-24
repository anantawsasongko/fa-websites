#!/usr/bin/env python3
"""FA, CA, US: <title> panjang dipendekkan, description kembar dan terlalu pendek ditulis ulang, lastmod sitemap (24 Des 2026).
Hanya <title>, meta description, dan sitemap. H1, URL, isi, og: tidak berubah. Akhiran nama merek dibuang bila title lebih dari 65
karakter (Google menampilkan nama situs sendiri). Idempoten, --dry. JALANKAN PALING AKHIR, sesudah bagan_lipat_20261224.py."""
import html, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv; TGL = "2026-12-24"
T = {"faindonesia": """
komite-audit-komisaris-independen | Komite Audit dan Komisaris Independen untuk Tbk dan Pra-IPO
cfo-direktur-keuangan-ipo | CFO dan Direktur Keuangan Berpengalaman IPO dan Emiten BEI
audit-ready | Jupiter: Aplikasi Laporan Keuangan Audit Ready dari General Ledger
cek-psak-118 | Konverter Laba Rugi PSAK 201 ke PSAK 118 Gratis
saturn | Saturn: Software Kertas Kerja Audit untuk KAP
galaxy | Galaxy: Panduan Audit, Laporan Keuangan, dan Valuasi
artikel/komite-audit-tugas-dan-syarat | Komite Audit Tbk: Tugas dan Syarat Anggota Menurut POJK 55/2015
artikel/kompilasi-review-audit | Kompilasi, Review, dan Audit Laporan Keuangan: Apa Bedanya
artikel/amendemen-psak-228-opsi-nilai-wajar | Amendemen PSAK 228: Opsi Nilai Wajar Entitas Asosiasi
kalkulator-penyusutan-fiskal | Kalkulator Penyusutan Fiskal dan Komersial Gratis
kalkulator-cicilan-pinjaman | Kalkulator Cicilan Pinjaman Usaha: Anuitas, Flat, Efektif
kalkulator-valuasi-dcf | Kalkulator Valuasi DCF dan WACC Gratis
artikel/dokumen-pengajuan-kredit-korporasi | Syarat dan Dokumen Pengajuan Kredit Korporasi 2026
artikel/permenkes-6-2026-rumah-sakit-kelas-dihapus-dampak-rs-swasta | Permenkes 6/2026: Kelas RS A-D Dihapus, Dampak bagi RS Swasta
artikel/rumah-sakit-future-proof-medical-tourism-layanan-unggulan | Medical Tourism dan Layanan Unggulan Rumah Sakit yang Untung
artikel/penyusutan-fiskal-vs-komersial-cara-hitung-pajak-tangguhan | Penyusutan Fiskal vs Komersial dan Pajak Tangguhan
artikel/bunga-flat-efektif-anuitas-cara-hitung-cicilan-kredit-usaha | Bunga Flat, Efektif, Anuitas: Cara Hitung Cicilan Kredit Usaha
artikel/cara-menghitung-wacc-dan-valuasi-dcf-perusahaan-indonesia | Cara Menghitung WACC dan Valuasi DCF: Contoh di Indonesia
artikel/aplikasi-laporan-keuangan-gratis-sesuai-sak-emkm-ep-psak | Aplikasi Laporan Keuangan Gratis Sesuai SAK EMKM, EP, dan PSAK
artikel/software-audit-untuk-kap-kecil-kertas-kerja-digital | Software Audit untuk KAP Kecil: Kertas Kerja Digital
kalkulator-pajak | Kalkulator Pajak Online Gratis 2026: PPh 21, PPh Badan, PPN
kalkulator-keuangan | Kalkulator Keuangan Perusahaan Gratis: DSCR, Cicilan, Valuasi
aplikasi-akuntansi-gratis | Aplikasi Akuntansi dan Laporan Keuangan Gratis Berbasis Web
aplikasi-audit-kap | Software Audit untuk KAP: Kertas Kerja dan Materialitas
akuntan-forensik | Akuntan Forensik: Hitung Kerugian Penipuan dan Penggelapan
artikel/ihsg-turun-persiapan-perusahaan-privat-cari-investor | IHSG Turun: Persiapan Perusahaan Privat Mencari Investor
cek-kelayakan-ipo | Cek Kelayakan IPO Gratis: Syarat Papan BEI 2026
frontiers-in-accounting-and-assurance | Accurance: Frontiers in Accounting and Assurance
""", "cariakuntan": """
artikel/laporan-keuangan-kdmp-pakai-sak-apa-panduan-pengurus | Laporan Keuangan Koperasi Desa Merah Putih Pakai SAK Apa?
artikel/opini-tidak-menyatakan-pendapat-langkah-perbaikan | Opini Tidak Menyatakan Pendapat (Disclaimer): Cara Memperbaiki
artikel/restrukturisasi-kredit-bank-sebelum-macet-kolektibilitas-slik | Restrukturisasi Kredit Bank Sebelum Macet: Opsi dan Dokumen
artikel/audit-laporan-tahunan-pt-sabh-jadwal-sanksi | Audit Laporan Tahunan PT di SABH: Siapa Wajib dan Sanksinya
artikel/audit-perusahaan-peternakan-agribisnis-aset-biologis | Audit Perusahaan Peternakan dan Agribisnis: Aset Biologis
artikel/jasa-audit-non-kap-organisasi-nirlaba | Jasa Audit Non KAP untuk Nirlaba: Sah atau Tidak?
artikel/jasa-pembukuan-usaha-kecil-menengah | Jasa Pembukuan untuk Usaha Kecil dan Menengah
artikel/proses-audit-kap-jadwal-dan-dokumen | Proses Audit KAP: Jadwal dan Dokumen yang Diminta
artikel/pembiayaan-bank-rumah-sakit-muhammadiyah-aisyiyah-persiapan | Pembiayaan Bank untuk RS Muhammadiyah dan Aisyiyah
artikel/audit-pertama-rumah-sakit-amal-usaha-syarat-bank | Audit Pertama Rumah Sakit Amal Usaha: Cara Menyiapkannya
artikel/audit-pajak-kredit-bank-jakarta-tangerang-bekasi | Audit, Pajak, dan Kredit Bank di Jakarta, Tangerang, Bekasi
artikel/audit-pajak-kredit-bank-kalimantan-barat-selatan | Audit dan Laporan Keuangan di Kalimantan Barat dan Selatan
artikel/audit-rumah-sakit-swasta-piutang-bpjs-aset-medis | Audit Rumah Sakit Swasta: Piutang BPJS dan Aset Medis
artikel/pengurus-bpr-pencadangan-kredit-permodalan-laporan-audited | Pencadangan Kredit dan Permodalan BPR: Peran Laporan Audited
artikel/audit-hotel-pma-lkpm-transaksi-induk-mata-uang-fungsional | Audit Hotel PMA: LKPM, Transaksi Induk, Mata Uang Fungsional
artikel/waralaba-makanan-jaringan-gerai-audit-pembukuan | Waralaba Makanan: Kapan Wajib Audit, Cara Membukukan Gerai
artikel/laporan-keuangan-distributor-grosir-kredit-modal-kerja | Laporan Keuangan Distributor dan Grosir untuk Kredit Modal Kerja
artikel/cara-menyusun-laporan-keuangan-perusahaan-pertama-kali | Cara Menyusun Laporan Keuangan Perusahaan Pertama Kali
artikel/sak-emkm-sak-ep-atau-sak-indonesia | SAK EMKM, SAK EP, atau SAK Indonesia: Pilih yang Mana?
artikel/catatan-atas-laporan-keuangan-calk-isi-minimal | Catatan Atas Laporan Keuangan (CALK): Isi Minimalnya
artikel/opini-audit-wtp-wdp-tidak-wajar-disclaimer-dampak-kredit | Opini Audit WTP, WDP, Tidak Wajar, Disclaimer dan Dampaknya
artikel/restitusi-dipercepat-syarat-opini-wtp-tiga-tahun | Restitusi Pajak Dipercepat: Syarat Opini WTP Tiga Tahun
artikel/kredit-tumbuh-13-persen-kredit-umkm-2-persen | Kredit Bank Tumbuh 13 Persen, UMKM Hanya 2 Persen
artikel/coretax-13-juta-spt-djp-pakai-ai | 13,5 Juta SPT di Coretax, DJP Mulai Memakai AI
artikel/investasi-luar-jawa-salip-jawa-sulteng-malut | Investasi Luar Jawa Salip Jawa: Sulteng dan Malut Lima Besar
artikel/relaksasi-ojk-merger-bpr-setoran-modal-aset-ckpn-ayda | OJK Beri Relaksasi Merger BPR: Setoran Modal Aset dan CKPN
artikel/12-bpr-dicabut-izin-2026-pelajaran-pemilik-bpr | 12 BPR Dicabut Izinnya hingga Agustus 2026: Pelajarannya
artikel/inflasi-september-2026-tarif-listrik-hitung-ulang-hpp-harga-jual | Inflasi 3,28%: Cara Menghitung Ulang HPP dan Harga Jual
artikel/target-pajak-2027-naik-12-persen-tanpa-kenaikan-tarif | Target Pajak 2027 Naik 12 Persen Tanpa Kenaikan Tarif
artikel/cicilan-pertama-kopdes-merah-putih-september-2026 | Cicilan Pertama Kopdes Merah Putih dan Verifikasi BPKP
artikel/djp-sita-aset-penunggak-pajak-juni-2026 | DJP Sita Aset Penunggak Pajak: Cara Menghindarinya
artikel/pmk-33-2026-tarif-pnbp-izin-akuntan-publik-kap | PMK 33/2026: Tarif Izin Akuntan Publik dan KAP
artikel/sorotan-insentif-kawasan-industri-morowali-kepatuhan-pajak | Insentif Kawasan Industri Morowali Disorot: Tugas Pemasok Lokal
""", "updatesak": """
artikel/checklist-psak-analis-kredit-membaca-laporan-keuangan-debitur | Checklist PSAK untuk Analis Kredit dan RM Bank
artikel/red-flag-psak-due-diligence-calon-investee | Red Flag PSAK dalam Due Diligence Calon Investee
artikel/membaca-nilai-usaha-dari-laporan-keuangan | Membaca Nilai Usaha dari Laporan Keuangan dan EBITDA
artikel/laporan-keuangan-untuk-pengajuan-kur-dan-kredit-usaha-kecil | Laporan Keuangan untuk Pengajuan KUR: Format dan Contoh
artikel/sak-untuk-kdkmp-koperasi-desa-merah-putih-permenkop-2-2024 | SAK untuk Koperasi Desa Merah Putih (KDKMP): Pilih yang Mana?
artikel/contoh-jurnal-penyusutan-aset-tetap-psak-216 | Contoh Jurnal Penyusutan Aset Tetap PSAK 216 dan Tarif Pajak
artikel/peraturan-viii-g7-penyajian-laporan-keuangan-emiten | Peraturan VIII.G.7: Penyajian Laporan Keuangan Emiten
materi/pendapatan-proyek-kontraktor-psak-115 | Studi Kasus PSAK 115: Pendapatan Proyek Kontraktor
materi/sewa-gudang-dibayar-di-muka-psak-116 | Studi Kasus PSAK 116: Sewa Gudang 3 Tahun Dibayar di Muka
materi/kapitalisasi-bunga-gudang-baru | Studi Kasus: Kapitalisasi Bunga Pinjaman Gudang Baru
materi/calon-emiten-viii-g7-materialitas-pihak-berelasi | Studi Kasus VIII.G.7: Materialitas dan Pihak Berelasi
dosen/bahan-ajar | Bahan Ajar Akuntansi Keuangan PDF Gratis: PSAK dan SAK EMKM
"""}
D = {"faindonesia": """
galaxy/prosedur-audit | Cara kerja audit per akun: tujuan, asersi, prosedur, dan bukti yang dicari, dari perikatan sampai laporan auditor, termasuk yang boleh dikurangi untuk entitas kecil.
galaxy/buka-kap | Panduan akuntan publik yang mau pindah KAP atau membuka KAP sendiri: tenggat lapor, syarat izin usaha, dokumen, dan urutan kerjanya.
""", "cariakuntan": """
en | Need an auditor, bookkeeper, tax adviser, or valuer in Indonesia? Answer a short screening and see which licensed firm fits your need, with licence check.
artikel/cara-menghitung-kerugian-penipuan-untuk-laporan-polisi | Cara menghitung kerugian penipuan untuk laporan polisi: data yang dikumpulkan, cara merinci angka, dan bukti yang mempercepat penyidikan.
artikel/jasa-audit-non-kap-organisasi-nirlaba | Hanya KAP yang boleh memberi opini audit. Ini pilihan yang sah untuk yayasan, LSM, dan organisasi nirlaba, serta kapan audit memang wajib.
artikel/syarat-biaya-cara-mendirikan-pt-2026 | Syarat, langkah, dan biaya mendirikan PT tahun 2026, termasuk PNBP pendirian PT yang naik mulai 1 Agustus 2026 (PP 30/2026).
artikel/biaya-audit-kap-komponen-dan-cara-menghemat | Biaya audit ditentukan jam kerja auditor. Lihat komponen yang membentuknya dan tujuh cara menekan jam audit tanpa menurunkan mutu.
""", "updatesak": """
dosen/call-for-paper | 22 call for paper akuntansi dan keuangan yang masih dibuka: konferensi dan special issue jurnal, diurutkan dari tenggat terdekat.
"""}
baca = lambda s: {"/%s/" % a.strip(): b.strip() for a, b in (l.split(" | ", 1) for l in s.strip().splitlines())}
n = m = 0
for s in ("faindonesia", "cariakuntan", "updatesak"):
    R = os.path.join(ROOT, "out", s); ti, de = baca(T[s]), baca(D[s]); sp = R + "/sitemap.xml"; x = x0 = open(sp, encoding="utf-8").read()
    U = re.findall(r"<loc>https?://[^/]+(/[^<]*)</loc>", x)
    for k in list(ti) + list(de): assert k in U, k
    for u in U:
        if not u.endswith("/"): continue
        f = R + u + "index.html"; t = a = open(f, encoding="utf-8").read()
        j = html.unescape(re.search(r"<title>(.*?)</title>", t, re.S).group(1)); b = ti.get(u) or (j.rsplit(" | ", 1)[0] if len(j) > 65 and " | " in j else j)
        if b != j: t = re.sub(r"<title>.*?</title>", lambda _: "<title>%s</title>" % html.escape(b, False), t, count=1, flags=re.S)
        if u in de:
            t = re.sub(r'<meta(?=[^>]*\sname="description")[^>]*>', lambda _: '<meta content="%s" name="description"/>' % html.escape(de[u]), t, count=1)
        if t != a:
            n += 1
            if not DRY: open(f, "w", encoding="utf-8").write(t)
        x = re.sub(r"(<loc>https?://[^/]+%s</loc>\s*<lastmod>)[^<]*" % re.escape(u), r"\g<1>" + TGL, x) if "<!--b24-->" in t else x
    if x != x0:
        m += 1
        if not DRY: open(sp, "w", encoding="utf-8").write(x)
p = os.path.join(ROOT, "out", "updatesak", "dosen", "call-for-paper", "index.html"); t = open(p, encoding="utf-8").read()
b = t.replace('"description": "29 call', '"description": "22 call')
if b != t and not DRY: open(p, "w", encoding="utf-8").write(b)
p = os.path.join(ROOT, "out", "updatesak", "dosen", "index.html"); t = open(p, encoding="utf-8").read()
b = t.replace("29 konferensi dan special issue. Tenggat terdekat 30 November 2026.", "22 konferensi dan special issue. Tenggat terdekat 31 Desember 2026.")
if b != t and not DRY: open(p, "w", encoding="utf-8").write(b)
print("title/description berubah", n, "sitemap", m)
