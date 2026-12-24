# -*- coding: utf-8 -*-
"""Peta lipat 24 Des 2026: halaman sumber (kunci) dilipat ke halaman induk (nilai)."""
A = "/artikel/%s/"
ART = {
 # audit
 "kapan-perusahaan-wajib-diaudit": ["apakah-perusahaan-butuh-audit-kap", "mengembangkan-pt-tanpa-audit-kap"],
 "biaya-audit-kap-faktor-penentu": ["kap-murah-apakah-bijak", "cara-membaca-surat-penawaran-audit-kap"],
 "laporan-audit-lama-keluar": ["audit-selesai-sebelum-akhir-tahun-target-realistis"],
 "kja-vs-kap": ["kap-dan-kja-mitra-fa-indonesia", "kompilasi-review-audit"],
 "laporan-keuangan-audited-untuk-tender-migas-bumn": ["audit-laporan-keuangan-perusahaan-tambang-kontraktor-kalimantan"],
 # laporan keuangan
 "menyusun-laporan-keuangan-dari-rekening-koran": ["laporan-keuangan-berantakan-cara-merapikan", "pertanyaan-sebelum-menyusun-laporan-keuangan-pt", "pisahkan-uang-pribadi-dan-perusahaan"],
 "laporan-keuangan-untuk-kredit-bank": ["laporan-keuangan-bankable-investor-ready", "keaslian-data-laporan-keuangan-untuk-bank", "laporan-keuangan-bank-dan-pajak-harus-sejalan", "laporan-keuangan-interim-triwulan-untuk-kredit"],
 # kredit
 "prosedur-pengajuan-kredit-perusahaan-ke-bank": ["cara-mendapatkan-pinjaman-bank-untuk-usaha", "kenapa-pengajuan-kredit-usaha-lama-diproses", "rencana-kerja-3-bulan-sebelum-mengajukan-kredit"],
 "alasan-kredit-bank-ditolak": ["laba-naik-kredit-ditolak-cara-bank-membaca-laba-utang-arus-kas"],
 "dscr-adalah-cara-menghitung-kredit-bank": ["berapa-pinjaman-bank-yang-aman-untuk-usaha"],
 "syarat-biaya-cara-take-over-kredit-usaha": ["perpanjangan-prk-sambil-mengajukan-ke-bank-lain", "cara-menaikkan-plafon-kredit-top-up"],
 "cara-rm-bank-mencari-debitur-korporasi": ["cara-mencapai-target-penyaluran-kredit-korporasi"],
 # investor dan valuasi
 "cara-investor-mencari-target-akuisisi-indonesia": ["menilai-kesiapan-calon-investee-sebelum-term-sheet"],
 "cara-menjual-perusahaan-atau-sebagian-saham": ["business-wrapping-sebelum-menjual-perusahaan", "data-room-penjual-struktur-folder-kesalahan-umum", "menawarkan-usaha-kecil-ke-investor-langkah"],
 "valuasi-perusahaan-swasta-dcf-multiple-ebitda": ["valuasi-indikatif-vs-valuasi-lengkap", "menentukan-harga-saham-usaha-keluarga-partner-baru", "valuasi-usaha-umkm-penjualan-marketplace"],
 "checklist-persiapan-ipo": ["usaha-keluarga-siap-ipo-langkah-awal", "cara-memilih-cfo-untuk-ipo", "peran-cfo-perusahaan-calon-emiten"],
 # rumah sakit
 "harga-jual-rumah-sakit-cara-menghitung": ["valuasi-rumah-sakit-swasta", "taksasi-bank-vs-penilaian-kjpp-rumah-sakit", "jual-rsia-rumah-sakit-ibu-dan-anak"],
 "menjual-rumah-sakit-persiapan-sisi-penjual": ["menjual-rumah-sakit-dan-klinik-di-beberapa-pt"],
 "cara-menghitung-unit-cost-rumah-sakit": ["unit-cost-vs-tarif-ina-cbgs-rumah-sakit-swasta", "unit-cost-rumah-sakit-surabaya-activity-based-costing", "time-driven-abc-kamar-operasi-rumah-sakit-semarang", "unit-cost-hemodialisis-rumah-sakit-makassar-abc"],
 "idrg-pengganti-ina-cbg-persiapan-rumah-sakit": ["konsultan-idrg-rumah-sakit", "unit-cost-clinical-pathway-menghadapi-idrg"],
 "konsultan-rumah-sakit-swasta-kapan-dibutuhkan": ["memilih-konsultan-rumah-sakit-pertanyaan-pemilik", "data-awal-konsultasi-keuangan-rumah-sakit", "pendampingan-keuangan-rsia-90-hari-pertama"],
 "manajemen-biaya-rumah-sakit-berbasis-produk": ["titik-impas-rumah-sakit-per-dpjp"],
 "kredit-bank-untuk-rumah-sakit-swasta": ["rumah-sakit-sesak-napas-pendanaan", "pendanaan-rumah-sakit-bali-private-equity-venture-capital", "private-equity-global-rumah-sakit-jakarta-valuasi-term-sheet", "investor-asing-rumah-sakit-batam-due-diligence-data-room"],
 # CFO
 "cfo-paruh-waktu-untuk-perusahaan-menengah": ["fractional-cfo-pabrik-kawasan-industri-bekasi", "fractional-cfo-grup-usaha-keluarga-medan", "fractional-cfo-kontraktor-tambang-migas-balikpapan", "fractional-cfo-usaha-fesyen-kuliner-bandung"],
 "financial-advisor-untuk-pemilik-usaha": ["financial-advisor-jakarta-surabaya-malang"],
 # forensik
 "metode-menghitung-kerugian-keuangan": ["dokumen-menghitung-kerugian-penggelapan", "kerja-sama-kuasa-hukum-pembuktian-kerugian", "laporan-penghitungan-kerugian-proyek-akuntan-publik", "ahli-akuntansi-di-penyidikan-dan-persidangan"],
}
AUD = "/jasa-pendampingan-audit/"
LK = "/jasa-penyusunan-laporan-keuangan/"
SEKTOR_AUDIT = [("rumah-sakit", "Rumah Sakit"), ("klinik", "Klinik dan Apotek"), ("kontraktor", "Kontraktor dan Jasa Konstruksi"), ("yayasan", "Yayasan dan Sekolah")]
SEKTOR_LK = [("perusahaan", "Perusahaan PT dan CV"), ("manufaktur", "Manufaktur"), ("kontraktor", "Kontraktor"), ("toko-distributor", "Toko dan Distributor"),
 ("cafe-restoran", "Cafe dan Restoran"), ("hotel", "Hotel dan Penginapan"), ("rumah-sakit", "Rumah Sakit"), ("klinik", "Klinik dan Apotek"),
 ("developer-properti", "Developer Properti"), ("pertambangan", "Tambang"), ("perkebunan-sawit", "Perkebunan Sawit"), ("agribisnis", "Agribisnis"),
 ("logistik", "Logistik"), ("data-center", "Data Center"), ("startup-teknologi", "Startup Teknologi"), ("e-commerce", "Toko Online"),
 ("pma", "PT PMA"), ("spbu", "SPBU"), ("travel-umrah", "Travel Umrah dan Haji"), ("farmasi-pbf", "PBF dan Alkes"),
 ("koperasi", "Koperasi dan BUMDes"), ("yayasan-sekolah", "Yayasan dan Sekolah"), ("bumd", "BUMD")]
# url lama -> (halaman induk, id lipatan)
PETA = {A % s: (A % t, s) for t, l in ART.items() for s in l}
PETA.update({"/audit-laporan-keuangan-%s/" % s: (AUD, "audit-" + s) for s, _ in SEKTOR_AUDIT})
PETA.update({"/laporan-keuangan-%s/" % s: (LK, "lk-" + s) for s, _ in SEKTOR_LK})
PETA["/indonesia-timur/"] = (AUD, "kota")
