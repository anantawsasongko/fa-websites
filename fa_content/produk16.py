# -*- coding: utf-8 -*-
"""Konten 4 produk unggulan FA Indonesia + beranda (16 Des 2026).
Ditulis tangan, ringkas, tanpa angka yang tidak bersumber. Sumber fakta rekam jejak: /layanan/ dan
/jasa-pendampingan-audit/ (tabel anonim 13 Des). Tanpa harga, tanpa janji hasil, tanpa kalimat menonjolkan nama.
"""
from urllib.parse import quote

WA_NO = "6282245260121"


def wa(text):
    return "https://wa.me/%s?text=%s" % (WA_NO, quote(text, safe=""))


# ---------------------------------------------------------------- PENDANAAN
PENDANAAN = {
    "path": "/pendampingan-pendanaan/",
    "title": "Pendampingan Pendanaan Usaha: Kredit Bank dan Investor",
    "desc": "Dari laporan keuangan sampai keputusan bank atau investor: diagnosis kesiapan, model keuangan, memo kredit atau materi investor, lalu didampingi.",
    "og": "/img/og-page/konsultan-kredit-bank.jpg",
    "eyebrow": "Produk 01 · Pendanaan",
    "h1": "Pendampingan Pendanaan, dari Laporan Keuangan sampai Dana Cair",
    "lede": "Bank dan investor membaca angka yang sama dengan cara yang berbeda dari pemilik usaha. Kami menyiapkan perusahaan Anda supaya angkanya terbaca jelas, wajar, dan bisa dipertahankan, sebelum berkas diajukan.",
    "cta1": ("Diskusikan Rencana Pendanaan", wa("Halo, saya ingin diskusi rencana pendanaan usaha (kredit bank / investor).")),
    "cta2": ("Cek Kapasitas Kredit", "/cek-kapasitas-kredit/"),
    "photo": ("/img/galeri/rapat-pendanaan-hybrid.jpg", 1200, 840, "Rapat pendanaan dengan calon investor, sebagian peserta hadir lewat video"),
    "jalur_h": "Empat Jalur yang Kami Dampingi",
    "jalur": [
        ("Kredit Bank", "Kredit investasi, modal kerja, take over, atau top up. Plafon yang masuk akal dihitung dulu dari arus kas, baru memilih bank dan strukturnya."),
        ("Kredit Sindikasi", "Untuk kebutuhan yang melampaui batas satu bank, termasuk sindikasi antar-BPR supaya tetap dalam batas maksimum pemberian kredit."),
        ("Investor dan IPO", "Private equity, venture capital, atau investor strategis. Valuasi, information memorandum, data room, sampai pembahasan term sheet."),
        ("Jual atau Beli Usaha", "Sisi penjual maupun pembeli, termasuk rumah sakit dan BPR: valuasi, NDA, uji tuntas, dan struktur transaksi."),
    ],
    "steps": [
        ("Diagnosis", "1 sampai 2 minggu", "Kami baca laporan keuangan 2 sampai 3 tahun, rekening koran, dan rencana penggunaan dana. Hasilnya rasio yang dilihat analis (DSCR, utang terhadap EBITDA, DER), titik lemah, dan plafon yang realistis."),
        ("Benahi", "sesuai temuan", "Yang mengganjal dibereskan dulu: laporan keuangan yang belum siap audit, biaya pribadi yang tercampur, agunan, atau legalitas."),
        ("Susun Berkas", "berkas siap ajukan", "Model keuangan tiga laporan dengan skenario, proyeksi arus kas, lalu memo pengajuan kredit atau information memorandum untuk investor."),
        ("Dampingi sampai Keputusan", "sampai akad", "Kami ikut menjawab pertanyaan analis, kunjungan lapangan, dan pembahasan syarat: bunga, tenor, kovenan, atau term sheet."),
    ],
    "cases_h": "Contoh dari Penugasan Kami",
    "cases": [
        ("Grup rumah sakit swasta, 2025-26", "Fasilitas kredit hingga Rp300 miliar untuk ekspansi, ditambah pendanaan investor hingga US$3 juta, dari information memorandum sampai dana diterima."),
        ("BPR, 2026", "Kebutuhan Rp5 sampai 15 miliar distrukturkan lewat sindikasi antar-BPR, supaya tetap di bawah batas maksimum pemberian kredit."),
        ("Tiga rumah sakit di Jawa Tengah, 2025-26", "Akuisisi dari sisi pembeli: uji tuntas, struktur pendanaan, penutupan transaksi, dan integrasi setelahnya."),
    ],
    "cases_note": "Identitas klien tidak dicantumkan karena terikat perjanjian kerahasiaan.",
    "terima": ["Laporan diagnosis kesiapan pendanaan", "Model keuangan dan proyeksi dengan beberapa skenario", "Memo pengajuan kredit atau information memorandum", "Daftar dokumen dan jadwal kerja", "Pendampingan di setiap pertemuan dengan bank atau investor"],
    "siapkan": ["Laporan keuangan 2 sampai 3 tahun terakhir, sudah diaudit atau belum", "Rekening koran 12 bulan", "Nilai dan rencana penggunaan dana", "Data agunan, bila ada"],
    "batas": [
        "Keputusan kredit dan investasi sepenuhnya milik bank atau investor. Kami tidak menjanjikan dana cair.",
        "Angka tidak dipoles. Proyeksi harus tetap masuk akal saat diuji analis.",
        "Biaya dijelaskan di depan setelah diagnosis, sebelum pekerjaan berjalan.",
    ],
    "tools_h": "Mau Cek Sendiri Dulu?",
    "tools": [("/cek-kapasitas-kredit/", "Cek Kapasitas Kredit", "Plafon wajar dari arus kas, per bunga dan tenor."), ("/kalkulator-dscr/", "Kalkulator DSCR", "Rasio yang paling sering menentukan kredit."), ("/cek-kesiapan-pendanaan/", "Cek Kesiapan Pendanaan", "Seberapa siap usaha bertemu investor."), ("/metode/pendanaan-investor/", "Modul Metode Pendanaan", "Delapan langkah kerja kami, bisa dibaca terbuka.")],
    "faq": [
        ("Apakah laporan keuangan harus sudah diaudit?", "Untuk plafon kecil, bank umumnya masih menerima laporan keuangan yang belum diaudit. Untuk plafon besar dan untuk investor, laporan audit hampir selalu diminta. Kebutuhan Anda kami pastikan di tahap diagnosis; bila perlu audit, alurnya lewat Pendampingan Audit."),
        ("Berapa lama prosesnya?", "Diagnosis umumnya 1 sampai 2 minggu setelah data lengkap. Lama keputusan setelah berkas masuk bergantung pada bank atau investornya, dan itu di luar kendali kami."),
        ("Apakah FA Indonesia menjamin kredit cair?", "Tidak. Yang kami pastikan adalah berkas yang jujur, rapi, dan siap diuji. Keputusan tetap milik bank atau investor."),
        ("Bank atau investor mana yang bisa dituju?", "Bank BUMN, bank swasta nasional, bank syariah, BPR, dan investor ekuitas, dipilih sesuai profil usaha dan nilai kebutuhan."),
        ("Bagaimana kerahasiaan data perusahaan?", "Data dipakai hanya untuk penugasan dan dapat diikat perjanjian kerahasiaan (NDA) sejak awal. Pekerjaan bisa jarak jauh lewat Drive dan WhatsApp, dari kota mana pun."),
    ],
    "end_h": "Ceritakan Kebutuhan Dananya, Kami Hitung Dulu",
    "end_p": "Kirim laporan keuangan terakhir dan perkiraan kebutuhan dana. Diskusi awal tidak dipungut biaya.",
    "end_cta": ("Diskusikan via WhatsApp", wa("Halo, saya ingin diskusi rencana pendanaan usaha. Kebutuhan dana kira-kira: ")),
}

# ---------------------------------------------------------------- AUDIT
AUDIT = {
    "path": "/jasa-pendampingan-audit/",
    "title": "Pendampingan Audit Laporan Keuangan sampai Siap Diperiksa KAP",
    "desc": "Data dirapikan, laporan keuangan disusun penyusun berizin, lalu diaudit KAP terdaftar OJK secara independen. Untuk SABH, bank, tender, SBU, dan RUPS.",
    "og": "/img/og-page/jasa-pendampingan-audit.jpg",
    "eyebrow": "Produk 02 · Pendampingan Audit",
    "h1": "Pendampingan Audit, dari Data Berantakan sampai Siap Diperiksa",
    "lede": "Audit sering molor karena data yang diminta auditor belum siap, bukan karena auditornya. Kami berdiri di sisi perusahaan: merapikan data, menyiapkan dokumen, dan menjawab pertanyaan auditor dengan bahasa yang sama.",
    "cta1": ("Kirim Neraca Saldo via WhatsApp", wa("Halo, saya ingin pendampingan audit laporan keuangan. Saya kirim neraca saldo dulu.")),
    "cta2": ("Download Checklist Dokumen (PDF)", "/unduh/checklist-dokumen-audit-sabh.pdf"),
    "sabh": "Tenggat SABH: teguran tertulis Ditjen AHU berjalan 1 sampai 31 Desember 2026, dan akses SABH diblokir mulai 2 Januari 2027 bagi PT yang belum menyampaikan laporan tahunan 2025 (Permenkum 49/2025). PT yang wajib audit perlu laporan auditor independen lebih dulu.",
    "pihak_h": "Empat Pihak, Peran yang Tidak Dicampur",
    "pihak": [
        ("Perusahaan Anda", "Pemilik data dan laporan keuangan."),
        ("Penyusun", "KJA Farhani K.N. (izin Menteri Keuangan) atau tim keuangan Anda sendiri. Merapikan pembukuan dan menyusun laporan keuangan sesuai SAK EMKM, SAK EP, atau PSAK."),
        ("Auditor", "KAP terdaftar OJK, misalnya KAP DHN & Rekan (anggota jaringan PA Global). Memeriksa secara independen dan menerbitkan opini."),
        ("FA Indonesia", "Pendamping di sisi perusahaan: mengatur alur, menyiapkan dokumen yang diminta auditor, dan menjawab pertanyaan teknis."),
    ],
    "pihak_note": "Penyusun dan auditor selalu pihak yang berbeda. KAP DHN & Rekan tidak menyusun laporan keuangan yang diauditnya.",
    "wajib_h": "Kapan Perusahaan Wajib Diaudit",
    "wajib": [
        "PT dengan aset atau peredaran usaha paling sedikit Rp50 miliar, PT yang menghimpun dana masyarakat, dan perusahaan terbuka (UU PT Pasal 68)",
        "Yayasan yang menerima bantuan atau memiliki kekayaan di atas batas UU Yayasan Pasal 52",
        "Kontraktor yang mengurus SBU kualifikasi Menengah atau Besar, dan peserta tender yang mensyaratkannya",
        "Pengajuan kredit dengan plafon besar, atau permintaan investor dan calon pembeli",
    ],
    "wajib_link": ("/artikel/kapan-perusahaan-wajib-diaudit/", "Baca penjelasan lengkap: kapan perusahaan wajib diaudit"),
    "steps": [
        ("Cek Data", "beberapa hari kerja", "Kirim neraca saldo, rekening koran, dan buku besar yang ada. Kami petakan apa yang kurang dan berapa lama perapiannya."),
        ("Rapikan dan Susun", "sesuai kondisi data", "Pembukuan yang tertinggal dirapikan, rekonsiliasi bank, piutang, dan utang dibereskan, lalu laporan keuangan disusun oleh penyusun berizin."),
        ("Audit oleh KAP", "jadwal di surat penawaran KAP", "Auditor menyusun rencana dan daftar permintaan dokumen. Kami siapkan dokumennya dan ikut membahas koreksi audit sampai selesai."),
        ("Laporan Dipakai", "SABH, bank, tender", "Laporan auditor independen siap dipakai untuk SABH, kredit bank, tender, SBU, vendor, atau RUPS."),
    ],
    "sektor_h": "Situasi Khusus per Sektor",
    "sektor": [("/audit-laporan-keuangan-rumah-sakit/", "Rumah Sakit"), ("/audit-laporan-keuangan-klinik/", "Klinik"), ("/audit-laporan-keuangan-kontraktor/", "Kontraktor dan SBU"), ("/audit-laporan-keuangan-yayasan/", "Yayasan"), ("/laporan-keuangan-sabh/", "Laporan Tahunan PT di SABH")],
    "terima": ["Daftar kekurangan data dan jadwal kerja tertulis", "Laporan keuangan lengkap dengan catatan atas laporan keuangan", "Dokumen permintaan auditor yang sudah terisi", "Pendampingan rapat pembahasan koreksi audit", "Laporan auditor independen dari KAP"],
    "siapkan": ["Neraca saldo atau laporan keuangan yang ada", "Rekening koran seluruh rekening perusahaan", "Akta, NIB, dan dokumen legal", "Kontrak dan bukti transaksi besar"],
    "batas": [
        "FA Indonesia tidak mengaudit. Opini sepenuhnya milik KAP sebagai auditor independen.",
        "Tidak ada janji opini tertentu, termasuk WTP. Yang kami kejar adalah data yang lengkap dan bisa diuji.",
        "Biaya pendampingan disepakati tertulis di depan; biaya audit tercantum di surat penawaran KAP.",
    ],
    "faq": [
        ("Apakah FA Indonesia yang mengaudit laporan keuangan kami?", "Tidak. Audit dan opini dikerjakan KAP terdaftar OJK secara independen. FA Indonesia mendampingi sisi perusahaan sampai data dan laporan keuangannya siap diperiksa."),
        ("Pembukuan kami tertinggal atau berantakan. Masih bisa?", "Bisa. Itu justru situasi yang paling sering kami temui. Kami mulai dari rekening koran dan bukti yang ada, lalu laporan keuangan disusun ulang oleh penyusun berizin sebelum masuk audit."),
        ("Apakah KAP DHN & Rekan juga menyusun laporan keuangan kami?", "Tidak. Penyusun dan auditor selalu pihak berbeda. Laporan keuangan disusun KJA Farhani K.N. atau tim keuangan Anda sendiri, lalu diperiksa KAP."),
        ("Apakah opini WTP bisa dijamin?", "Tidak bisa dan tidak boleh dijanjikan. Opini adalah kesimpulan auditor atas bukti. Peluang opini yang baik datang dari data yang lengkap, dan di situlah pekerjaan kami."),
        ("Bisa dikerjakan jarak jauh dari luar Jawa?", "Bisa. Data dikirim lewat Drive dan WhatsApp, termasuk untuk perusahaan di Indonesia tengah dan timur. Kunjungan dilakukan bila auditor memerlukannya."),
    ],
    "end_h": "Mulai dari Neraca Saldo",
    "end_p": "Kirim neraca saldo atau laporan keuangan terakhir. Kami balas dengan daftar kekurangan dan perkiraan jadwal.",
    "end_cta": ("Kirim via WhatsApp", wa("Halo, saya ingin pendampingan audit laporan keuangan. Tahun buku: ")),
}

# ---------------------------------------------------------------- MANAJEMEN
MANAJEMEN = {
    "path": "/konsultan-manajemen/",
    "title": "Konsultan Manajemen: Unit Cost RS, Manufaktur, Kontraktor",
    "desc": "Hitung biaya sebenarnya per layanan, produk, atau proyek, lalu putuskan tarif, margin, dan prioritas. Untuk rumah sakit, klinik, manufaktur, dan kontraktor.",
    "og": "/img/og-page/konsultan-unit-cost-rumah-sakit.jpg",
    "eyebrow": "Produk 03 · Konsultan Manajemen",
    "h1": "Konsultan Manajemen: Tahu Biaya Sebenarnya, Baru Ambil Keputusan",
    "lede": "Banyak usaha tahu omzetnya, tetapi tidak tahu layanan, produk, atau proyek mana yang sebenarnya rugi. Kami menghitungnya dari data Anda sendiri, lalu menerjemahkannya jadi keputusan: tarif, margin, efisiensi, dan prioritas.",
    "cta1": ("Ceritakan Masalahnya via WhatsApp", wa("Halo, saya ingin konsultasi manajemen (unit cost / biaya per produk / proyek). Usaha saya: ")),
    "cta2": ("Coba Kalkulator Unit Cost RS", "/kalkulator-unit-cost-rumah-sakit/"),
    "photo": ("/img/galeri/bersama-direksi-rs-klien.jpg", 1200, 1600, "Tim FA Indonesia bersama direksi rumah sakit klien"),
    "sektor_h": "Masalah yang Paling Sering Kami Temui",
    "sektor": [
        ("Rumah Sakit dan Klinik", "Tarif INA-CBG tidak menutup biaya layanan tertentu, klaim BPJS tertunda, dan biaya obat sulit dikendalikan.", "Unit cost per layanan dengan activity based costing, analisis ABC-VEN obat, dan persiapan keuangan untuk akreditasi."),
        ("Manufaktur", "Harga pokok dihitung rata-rata, sehingga produk yang laris belum tentu menguntungkan.", "Biaya dipecah per produk dan per lini, termasuk biaya kapasitas yang menganggur."),
        ("Kontraktor dan Developer", "Laba per proyek baru ketahuan setelah proyek selesai, kadang sudah terlambat.", "Anggaran biaya per proyek, pemantauan progres terhadap biaya, dan proyeksi arus kas proyek."),
        ("Dagang, Distribusi, dan Jasa", "Modal kerja terkunci di piutang dan persediaan, padahal penjualan naik.", "Siklus kas, margin per pelanggan dan per produk, serta kebutuhan modal kerja yang wajar."),
    ],
    "steps": [
        ("Mulai dari Keputusan", "minggu pertama", "Apa yang mau diputuskan: naikkan tarif, tutup layanan, tambah lini, atau ikut tender. Dari situ kami tentukan data yang benar-benar perlu."),
        ("Kumpulkan dan Hitung", "sesuai kelengkapan data", "Data dari buku besar, SIMRS atau sistem produksi, dan wawancara unit kerja. Biaya dialokasikan berdasar aktivitas, bukan dirata-rata."),
        ("Rekomendasi dengan Angka", "laporan dan paparan", "Beberapa pilihan beserta dampaknya ke laba dan arus kas, dipaparkan di depan direksi."),
        ("Dampingi Pelaksanaan", "masa awal", "SOP, laporan manajemen bulanan, dan indikator yang dipantau direksi sampai berjalan sendiri."),
    ],
    "juga_h": "Juga Tersedia",
    "juga": [
        ("CFO Paruh Waktu", "Fungsi CFO tanpa merekrut penuh waktu: laporan manajemen bulanan, anggaran, arus kas, dan hubungan dengan bank.", "/en/fractional-cfo-indonesia/"),
        ("Tata Kelola dan SOP Keuangan", "Pengendalian internal, pemisahan tugas, dan pelaporan yang membuat perusahaan auditable dan bankable.", None),
        ("PT PMA di Bali, NTB, NTT", "Pendampingan keuangan untuk PT PMA, dalam bahasa Inggris maupun Indonesia.", "/fractional-cfo-pt-pma-bali/"),
    ],
    "tim_h": "Tim untuk Rumah Sakit dan Klinik",
    "tim": [
        ("/img/dr-sigit-riyarto-mkes-aak.jpg", "dr. Sigit Riyarto, M.Kes, AAK", "Manajemen dan strategi rumah sakit, berlatar direksi rumah sakit.", "/dr-sigit-riyarto/"),
        ("/img/dr-amien-mujib-bahruddin-mkes.jpg", "dr. Amien Mujib Bahruddin, M.Kes", "Akreditasi, strategi, dan digitalisasi rumah sakit.", "/dr-amien-mujib-bahruddin/"),
        ("/img/ananta-w-sasongko-cpa-rs.jpg", "Dr. (C) Ananta W. Sasongko, CPA", "Konsultasi, business wrapping, dan valuasi; unit cost dan pendanaan.", "/ananta-w-sasongko/"),
    ],
    "cases_h": "Contoh dari Penugasan Kami",
    "cases": [
        ("Perusahaan swasta nasional, 2019 sampai kini", "Penataan tata kelola, SOP keuangan, pengendalian internal, dan pelaporan, sampai fungsi keuangan berjalan mandiri."),
        ("Laboratorium swasta di Jakarta, 2018-24", "Laporan keuangan, pengendalian internal, dan perpajakan sebagai klien berkelanjutan selama tujuh tahun."),
        ("Perusahaan jasa konstruksi, 2023-24", "Penyusunan laporan keuangan dari awal sampai akhir, dengan biaya dan pendapatan dipisah per proyek."),
    ],
    "cases_note": "Identitas klien tidak dicantumkan karena terikat perjanjian kerahasiaan.",
    "tools_h": "Alat Hitung yang Bisa Dicoba",
    "tools": [("/kalkulator-unit-cost-rumah-sakit/", "Kalkulator Unit Cost RS", "Biaya satuan per layanan dengan activity based costing."), ("/analisis-abc-ven-obat-rumah-sakit/", "Analisis ABC-VEN Obat", "Obat mana yang menyedot anggaran."), ("/cek-koding-bpjs-ina-cbg/", "Cek Koding BPJS", "Selisih tarif INA-CBG per kasus."), ("/kalkulator-rasio-keuangan/", "Rasio Keuangan", "Gambaran cepat kesehatan usaha.")],
    "faq": [
        ("Apa bedanya dengan jasa penyusunan laporan keuangan?", "Laporan keuangan disusun untuk pihak luar seperti bank, auditor, dan pemerintah. Konsultan manajemen memakai angka yang sama untuk keputusan di dalam perusahaan: tarif, margin, efisiensi, dan prioritas."),
        ("Data apa yang dibutuhkan?", "Umumnya buku besar 12 bulan, data volume layanan atau produksi, data SDM, dan daftar aset. Kalau ada yang belum tersedia, kami mulai dari yang ada dan menandai asumsinya."),
        ("Berapa lama satu penugasan?", "Bergantung pada keputusan yang mau diambil dan kelengkapan data. Perkiraan jadwal kami berikan tertulis setelah melihat datanya."),
        ("Apakah harus tatap muka?", "Tidak selalu. Sebagian besar pekerjaan bisa jarak jauh; kunjungan dilakukan untuk wawancara unit kerja atau paparan ke direksi bila diperlukan."),
        ("Bisakah dilanjutkan ke pendanaan?", "Bisa. Hasil perhitungan biasanya menjadi dasar proyeksi yang kuat untuk bank atau investor, lewat Pendampingan Pendanaan."),
    ],
    "end_h": "Mulai dari Satu Pertanyaan",
    "end_p": "Misalnya: layanan mana yang rugi, berapa harga pokok sebenarnya, atau proyek mana yang menyedot kas. Ceritakan, kami tentukan data yang perlu.",
    "end_cta": ("Ceritakan via WhatsApp", wa("Halo, saya ingin konsultasi manajemen. Pertanyaan utama saya: ")),
}

# ---------------------------------------------------------------- APPS
APPS = {
    "path": "/apps/",
    "title": "FA Apps: Aplikasi Laporan Keuangan, Audit, dan Valuasi",
    "desc": "Empat aplikasi web buatan FA Indonesia: FA Jupiter untuk laporan keuangan siap audit, FA Saturn untuk audit KAP, FA Venus untuk valuasi dan kredit, FA Galaxy untuk belajar.",
    "og": "/img/og-page/apps.jpg",
    "eyebrow": "Produk 04 · FA Apps",
    "h1": "FA Apps: Empat Aplikasi dari Pekerjaan Keuangan Sehari-hari",
    "lede": "Dibuat tim FA Indonesia dari pekerjaan yang kami lakukan untuk klien: menyusun laporan keuangan, mendampingi audit, dan menyiapkan pendanaan. Hasil ringkas bisa dicoba langsung di browser, tanpa instalasi dan tanpa akun.",
    "cta1": ("Buka FA Jupiter", "/apps/jupiter/"),
    "cta2": ("Tanya soal FA Apps", wa("Halo, saya ingin tanya soal FA Apps.")),
    "apps": [
        ("FA Jupiter", "Laporan keuangan siap audit", "Perusahaan, bagian akuntansi, dan konsultan yang menyusun laporan keuangan.", "Dari buku besar jadi laporan keuangan sesuai PSAK atau SAK EMKM, dengan kontrol tied up dan lead schedule seperti yang diminta auditor.", "/img/apps/fa-jupiter-app.webp", 1100, 627, "/apps/jupiter/", [("/audit-ready/", "Audit Ready"), ("/kalkulator-pph-badan/", "PPh Badan"), ("/kalkulator-penyusutan-fiskal/", "Penyusutan Fiskal")]),
        ("FA Saturn", "Audit KAP berbasis risiko", "KAP, auditor internal, dan akuntan yang menyusun kertas kerja audit.", "Alur perencanaan, penilaian risiko, respons, sampai pelaporan mengikuti Standar Audit IAPI yang merujuk ISA.", "/img/apps/fa-saturn-app.webp", 1100, 653, "/apps/saturn/", [("/saturn/", "Workspace"), ("/saturn/metodologi/", "Metodologi"), ("/aplikasi-audit-kap/", "Untuk KAP")]),
        ("FA Venus", "Valuasi, kredit, dan biaya", "Pemilik usaha, direksi, CFO, dan manajemen rumah sakit.", "Valuasi DCF dan WACC, kapasitas kredit dan DSCR, unit cost rumah sakit, dan kesiapan pendanaan, dihitung dalam hitungan menit.", "/img/apps/fa-venus-app.webp", 1100, 653, "/apps/venus/", [("/cek-kapasitas-kredit/", "Kapasitas Kredit"), ("/kalkulator-valuasi-dcf/", "Valuasi DCF"), ("/kalkulator-unit-cost-rumah-sakit/", "Unit Cost RS")]),
        ("FA Galaxy", "Belajar standar dan membaca hasil", "Mahasiswa, staf akuntansi, auditor, dan siapa saja yang ingin paham logika di balik angka.", "Rujukan SAK dan standar audit, kamus, serta panduan memakai tiga aplikasi lainnya.", "/img/apps/fa-galaxy-app.webp", 1100, 627, "/galaxy/", [("/cek-psak-118/", "Cek PSAK 118"), ("/psak-118-studio/", "PSAK 118 Studio")]),
    ],
    "alur_h": "Satu Alur, dari Angka Mentah sampai Keputusan",
    "alur": [("Angka mentah", "buku besar, rekening koran"), ("FA Jupiter", "laporan keuangan siap audit"), ("FA Saturn", "diperiksa KAP"), ("FA Venus", "valuasi, kredit, unit cost")],
    "harga_h": "Gratis Dicoba, Lanjut Sesuai Kebutuhan",
    "harga": [
        ("Coba Gratis", ["Hasil ringkas dan kalkulator di browser", "Tanpa instalasi dan tanpa akun", "Konsultasi awal lewat WhatsApp"]),
        ("Laporan Lengkap", ["Template Excel, laporan lengkap, dan kertas kerja", "Ketentuan tampil di halaman tiap aplikasi"]),
        ("Dikerjakan Tim FA", [("Pendampingan Pendanaan", "/pendampingan-pendanaan/"), ("Pendampingan Audit", "/jasa-pendampingan-audit/"), ("Konsultan Manajemen", "/konsultan-manajemen/")]),
    ],
    "faq": [
        ("Apa itu FA Apps?", "Kumpulan aplikasi web buatan FA Indonesia untuk pekerjaan akuntansi, audit, pajak, dan keuangan: FA Jupiter untuk laporan keuangan siap audit, FA Saturn untuk audit KAP, FA Venus untuk valuasi, kredit, dan strategi keuangan, serta FA Galaxy untuk belajar standar."),
        ("Apakah bisa dicoba gratis?", "Bisa. Hasil ringkas dan kalkulator dapat dicoba langsung di browser. File yang diunduh, seperti laporan lengkap, template Excel, dan kertas kerja, punya ketentuan sendiri di halaman masing-masing."),
        ("Apakah hasil aplikasi menggantikan auditor atau konsultan?", "Tidak. Aplikasi membantu menghitung, merapikan, dan menelusuri angka. Opini audit tetap diterbitkan KAP, dan hasil kalkulator adalah estimasi yang perlu ditinjau sebelum dipakai untuk keputusan atau pelaporan resmi."),
        ("Standar apa yang diikuti?", "FA Jupiter menyajikan laporan keuangan mengikuti PSAK dan SAK EMKM. FA Saturn mengikuti alur Standar Audit IAPI yang merujuk ISA. FA Galaxy memuat rujukan SAK dan standar audit."),
        ("Kalau laporan keuangan saya belum rapi, bisa dikerjakan tim?", "Bisa, lewat Pendampingan Audit atau Pendampingan Pendanaan. Mulai dari konsultasi lewat WhatsApp."),
    ],
    "end_h": "Coba Dulu, Lihat Hasilnya",
    "end_p": "Mulai dari aplikasi yang paling dekat dengan pekerjaan Anda hari ini.",
    "end_cta": ("Buka FA Venus", "/apps/venus/"),
}

# ---------------------------------------------------------------- BERANDA
BERANDA = {
    "title": "FA Indonesia | Pendanaan, Pendampingan Audit, Konsultan Manajemen",
    "desc": "FA Indonesia mendampingi perusahaan menyiapkan pendanaan bank dan investor, audit laporan keuangan, dan keputusan biaya, dengan aplikasi buatan sendiri. Sejak 2016.",
    "h1": "Angka Perusahaan yang Siap Dibaca <em>Bank, Auditor, dan Direksi.</em>",
    "lede": "Tiga layanan dan satu set aplikasi untuk satu tujuan: keuangan usaha Anda bisa dipercaya dan dipakai mengambil keputusan.",
    "produk": [
        ("01", "Pendampingan Pendanaan", "/pendampingan-pendanaan/", "Kredit bank, sindikasi, investor, sampai jual atau beli usaha.", ["Diagnosis kesiapan dan plafon realistis", "Model keuangan dan memo pengajuan", "Didampingi sampai keputusan"]),
        ("02", "Pendampingan Audit", "/jasa-pendampingan-audit/", "Dari data berantakan sampai siap diperiksa KAP terdaftar OJK.", ["Penyusun dan auditor pihak berbeda", "Dokumen auditor disiapkan", "Untuk SABH, bank, tender, SBU"]),
        ("03", "Konsultan Manajemen", "/konsultan-manajemen/", "Unit cost rumah sakit, harga pokok manufaktur, biaya proyek kontraktor.", ["Biaya sebenarnya per layanan atau produk", "Rekomendasi dengan angka", "Didampingi sampai berjalan"]),
        ("04", "FA Apps", "/apps/", "Empat aplikasi buatan sendiri: Jupiter, Saturn, Venus, Galaxy.", ["Laporan keuangan siap audit", "Audit KAP berbasis risiko", "Valuasi, kredit, dan unit cost"]),
    ],
    "prinsip_h": "Cara Kami Bekerja",
    "prinsip": [
        ("Mulai dari data, bukan janji", "Setiap penugasan dimulai dengan membaca angka Anda. Tidak ada janji dana cair atau opini tertentu."),
        ("Peran tidak dicampur", "Penyusun laporan keuangan dan auditor selalu pihak berbeda. FA Indonesia mendampingi sisi perusahaan."),
        ("Angka bisa ditelusuri", "Perhitungan dikerjakan dengan aplikasi buatan sendiri, sehingga setiap angka bisa ditelusuri asalnya."),
    ],
    "fakta": [("2016", "tahun berdiri"), ("10+", "mandat divestasi rumah sakit dan BPR"), ("4", "aplikasi buatan sendiri"), ("Jarak jauh", "seluruh Indonesia lewat Drive dan WhatsApp")],
    "end_h": "Tidak Yakin Mulai dari Mana?",
    "end_p": "Ceritakan kondisi usaha dan tujuan Anda. Kami arahkan ke layanan yang tepat, atau bilang terus terang kalau belum perlu.",
    "end_cta": ("Chat Ananta, CPA", wa("Halo, saya ingin konsultasi soal usaha saya.")),
}

# ================================================================ VISUAL (16 Des 19.19)
# Bos: tulisan untuk Google tetap ada, tapi yang tampil poster, gambar, animasi, tabel. Teks panjang dilipat.
PENDANAAN.update({
    "bg": "/img/p16/pendanaan.jpg",
    "jalur_ic": [("bank", "Kredit Bank", "Investasi, modal kerja, take over, top up"),
                 ("layers", "Kredit Sindikasi", "Antar-bank atau antar-BPR"),
                 ("trend", "Investor dan IPO", "PE, VC, investor strategis"),
                 ("hand", "Jual atau Beli Usaha", "Valuasi, uji tuntas, transaksi")],
    "rasio_h": "Yang Dilihat Analis Kredit",
    "rasio": [("DSCR", "Arus kas operasi dibagi cicilan pokok dan bunga", "minimal 1,25x"),
              ("Utang / EBITDA", "Berapa tahun laba operasi melunasi utang", "maksimal 3,5x"),
              ("DER", "Utang dibanding modal sendiri", "maksimal 2,5x"),
              ("LTV agunan", "Plafon dibanding nilai agunan", "sekitar 70%")],
    "rasio_note": "Patokan yang lazim dipakai analis, bukan peraturan. Tiap bank punya kebijakan sendiri.",
    "nums": [("Rp300 M", "fasilitas kredit grup rumah sakit, 2025-26"), ("US$3 jt", "pendanaan investor grup rumah sakit"),
             ("Rp5-15 M", "kredit sindikasi antar-BPR, 2026"), ("3 RS", "akuisisi dari sisi pembeli, Jawa Tengah")],
    "terima_ic": ["doc", "chart", "file", "list", "users"],
})
AUDIT.update({
    "bg": "/img/kegiatan/rapat-klien.jpg",
    "matrix_h": "Siapa Mengerjakan Apa",
    "matrix_cols": ["Anda", "Penyusun", "KAP", "FA"],
    "matrix": [("Menyerahkan data dan bukti transaksi", [1, 0, 0, 0]),
               ("Merapikan pembukuan dan rekonsiliasi", [0, 1, 0, 1]),
               ("Menyusun laporan keuangan", [0, 1, 0, 0]),
               ("Menyiapkan dokumen permintaan auditor", [1, 0, 0, 1]),
               ("Memeriksa dan menerbitkan opini", [0, 0, 1, 0]),
               ("Membahas koreksi audit", [1, 0, 1, 1])],
    "wajib_t": [("PT dengan aset atau peredaran usaha minimal Rp50 miliar", "UU PT Pasal 68"),
                ("PT yang menghimpun dana masyarakat, perusahaan terbuka", "UU PT Pasal 68"),
                ("Yayasan dengan bantuan atau kekayaan di atas batas", "UU Yayasan Pasal 52"),
                ("Kontraktor SBU Menengah atau Besar", "Permen PU 6/2025"),
                ("Kredit plafon besar, investor, calon pembeli", "permintaan pihak terkait")],
    "nums": [("60+", "klien audit KAP DHN & Rekan sepanjang 2026"), ("18", "BPR, antara lain di Bali dan Papua"),
             ("14", "jenis usaha, dari rumah sakit sampai dana pensiun"), ("1", "pintu kontak di sisi perusahaan")],
    "terima_ic": ["list", "doc", "file", "users", "shield"],
})
MANAJEMEN.update({
    "bg": "/img/p16/manajemen.jpg",
    "sektor_t": [("hospital", "Rumah Sakit dan Klinik", "Tarif INA-CBG tidak menutup biaya layanan tertentu", "Unit cost per layanan (ABC), obat ABC-VEN", "Tarif, layanan unggulan, efisiensi obat"),
                 ("factory", "Manufaktur", "Harga pokok dirata-rata, produk laris belum tentu untung", "Biaya per produk dan per lini, kapasitas menganggur", "Harga jual, lini yang dipertahankan"),
                 ("crane", "Kontraktor dan Developer", "Laba proyek baru ketahuan setelah selesai", "Anggaran dan realisasi biaya per proyek, arus kas proyek", "Ikut tender atau tidak, harga penawaran"),
                 ("truck", "Dagang dan Distribusi", "Kas terkunci di piutang dan persediaan", "Siklus kas, margin per pelanggan dan produk", "Syarat kredit pelanggan, tingkat stok")],
    "ilus_h": "Contoh: Tarif Sama, Biaya Tidak Sama",
    "ilus": [("Layanan A", 72, 100), ("Layanan B", 118, 100), ("Layanan C", 91, 100), ("Layanan D", 134, 100)],
    "ilus_note": "Ilustrasi dengan angka contoh, bukan data klien. Batang putih = biaya per kasus, garis = tarif. Di atas garis berarti rugi per kasus.",
    "nums": [("7 tahun", "pendampingan berkelanjutan, laboratorium swasta di Jakarta"), ("Mandiri", "fungsi keuangan akhirnya berjalan sendiri, perusahaan swasta nasional"),
             ("Per proyek", "biaya dan pendapatan dipisah, perusahaan jasa konstruksi")],
})
APPS.update({"bg": "/img/p16/apps.jpg"})
BERANDA.update({
    "kartu": [("/img/p16/pendanaan.jpg", "Pendampingan Pendanaan", "/pendampingan-pendanaan/", "Kredit bank, sindikasi, investor"),
              ("/img/kegiatan/rapat-klien.jpg", "Pendampingan Audit", "/jasa-pendampingan-audit/", "Siap diperiksa KAP terdaftar OJK"),
              ("/img/p16/manajemen.jpg", "Konsultan Manajemen", "/konsultan-manajemen/", "Unit cost RS, manufaktur, kontraktor"),
              ("/img/p16/apps.jpg", "FA Apps", "/apps/", "Jupiter, Saturn, Venus, Galaxy")],
    "prinsip_ic": ["search", "shield", "chart"],
})

# 16 Des 19.37 Bos: pendanaan perlu foto bersama bank/pejabat; audit perlu foto Ananta, Farhani, Dwi.
PENDANAAN["galeri"] = [
    ("rekomendasi-pra-pendanaan", "Pembahasan rekomendasi pra-pendanaan bersama manajemen klien kontraktor"),
    ("pendanaan-bank-syariah", "Pertemuan dengan manajemen bank syariah untuk fasilitas pembiayaan klien"),
    ("commercial-banking-center", "Kunjungan ke Commercial Banking Center bank BUMN"),
    ("kunjungan-tim-bank", "Kunjungan tim bank ke kantor pusat grup rumah sakit klien"),
    ("penutupan-due-diligence", "Bersama tim bank seusai sesi due diligence di grup rumah sakit klien"),
    ("bank-mandiri", "Kunjungan due diligence bank di fasilitas rumah sakit klien"),
    ("mandiri-capital", "Pertemuan dengan manajemen perusahaan modal ventura BUMN"),
    ("audiensi-bupati", "Audiensi dengan pemerintah daerah terkait rencana ekspansi rumah sakit klien"),
    ("bpjs", "Audiensi dengan pimpinan lembaga jaminan kesehatan nasional"),
    ("biofarma", "Jamuan bersama mitra industri farmasi BUMN"),
    ("bersama-tim-bank-mitra-1", "Bersama tim bank seusai pertemuan"),
    ("bersama-tim-bank-mitra-2", "Diskusi bersama tim bank"),
]
AUDIT["tim"] = [
    ("/img/ananta-w-sasongko-cpa.jpg", "Dr. (C) Ananta W. Sasongko, CPA", "FA Indonesia · Konsultasi, Business Wrapping, dan Valuasi", "/ananta-w-sasongko/"),
    ("/img/farhani-k-nugraha-fa-indonesia.jpg", "Farhani Kautsar Nugraha, S.E., M.S.A., Ak., CA", "KJA Farhani · Pembukuan dan Penyusunan Laporan Keuangan", "/kja-farhani/"),
    ("/img/dwi-haryadi-nugraha-kap-dhn-v2.jpg", "Dr. (C) Dwi Haryadi Nugraha, SST, MSi, Ak, CA, BKP, ASEAN CPA, CPA, CFI", "KAP DHN & Rekan · Pemimpin Rekan, Audit Laporan Keuangan", "/kap-dhn/"),
]
