# Konten kw30 (30 Nov 2026): CA = Pesan Jasa + edukasi kewajiban lapor dan deadline.
# Semua tanggal untuk tahun buku Januari sampai Desember 2026. Dicek 30 Nov 2026 ke sumber yang dicantumkan.
# Aturan tulis: tanpa harga, tanpa janji waktu kerja, tanpa janji opini, sanksi ditulis sesuai pasal, tanpa em dash.

# (tanggal ISO, judul pendek, siapa, slug detail atau None, sanksi singkat)
DEADLINES = [
    ("2026-12-31", "Tutup Buku Tahun 2026", "Semua badan usaha", "/artikel/tutup-buku-31-desember-kapan-pesan-auditor/", "Stock opname dan kas opname yang tidak disaksikan auditor harus diganti prosedur alternatif."),
    ("2027-01-02", "Blokir Akses SABH Dimulai", "PT yang belum melaporkan laporan tahunan tahun buku 2025", "/artikel/akses-sabh-diblokir-cara-membuka-laporan-tahunan-pt/", "Perubahan direksi, pemegang saham, dan data perseroan tertahan."),
    ("2027-01-15", "LKPM Triwulan IV dan Semester II 2026", "Pelaku usaha ber-NIB", "/kewajiban/lkpm/", "Peringatan tertulis bertahap, penghentian sementara kegiatan usaha, sampai pencabutan perizinan berusaha."),
    ("2027-03-31", "SPT Tahunan Orang Pribadi 2026", "Pemilik dan pengurus", "/kewajiban/spt-tahunan-badan/", "Denda Rp100.000."),
    ("2027-04-15", "LKPM Triwulan I 2027", "Usaha menengah dan besar", "/kewajiban/lkpm/", "Sama dengan LKPM triwulan lain."),
    ("2027-04-30", "SPT Tahunan PPh Badan 2026", "PT, CV, yayasan, koperasi", "/kewajiban/spt-tahunan-badan/", "Denda Rp1.000.000, ditambah bunga bila ada kurang bayar PPh Pasal 29."),
    ("2027-05-31", "Laporan Tahunan Yayasan 2026", "Pengurus yayasan", "/kewajiban/audit-yayasan/", "Yayasan yang wajib audit juga wajib mengumumkan ikhtisar laporan keuangan di surat kabar."),
    ("2027-06-30", "RUPS Tahunan dan Laporan Tahunan PT", "Semua PT", "/kewajiban/rups-laporan-tahunan/", "Teguran tertulis lewat SABH, lalu blokir akses SABH bila 30 hari setelah teguran belum dipenuhi."),
    ("2027-06-30", "RAT Koperasi Tahun Buku 2026", "Semua koperasi", "/kewajiban/rat-koperasi/", "Sanksi administratif sampai rencana pembubaran bila RAT tidak dilaksanakan berturut-turut."),
    ("2027-07-15", "LKPM Triwulan II dan Semester I 2027", "Pelaku usaha ber-NIB", "/kewajiban/lkpm/", "Sama dengan LKPM triwulan lain."),
    ("2027-10-15", "LKPM Triwulan III 2027", "Usaha menengah dan besar", "/kewajiban/lkpm/", "Sama dengan LKPM triwulan lain."),
]
BULAN = ["", "Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
def tgl(iso):
    y, m, d = iso.split("-")
    return "%d %s %s" % (int(d), BULAN[int(m)], y)

JASA = ["Audit Laporan Keuangan (KAP)", "Penyusunan Laporan Keuangan (KJA)", "Laporan Tahunan PT untuk SABH", "Pendampingan sampai Siap Diaudit", "Penilaian Aset atau Usaha (KJPP)", "Belum Tahu, Tolong Arahkan"]
KEP = ["Laporan tahunan dan RUPS", "SPT Tahunan Badan", "LKPM", "Kredit bank", "Tender", "Investor atau IPO", "Yayasan atau koperasi", "Lainnya"]

SUMBER = ('Dasar: UU 40/2007 tentang Perseroan Terbatas Pasal 66, 68, dan 78; Permenkum 49/2025; UU KUP Pasal 3 dan 7; '
          'Peraturan BKPM 5/2025; UU 16/2001 jo. UU 28/2004 tentang Yayasan Pasal 50 dan 52; UU 25/1992 tentang Perkoperasian dan Permenkop 19/2015. '
          'Tanggal berlaku untuk tahun buku Januari sampai Desember 2026. Bila instansi mengumumkan perubahan jadwal, ikuti pengumuman resminya. Ringkasan informatif, bukan nasihat hukum.')

# ---------- halaman detail kewajiban ----------
# tiap entri: slug, title (<=65), desc (<=158), h1, label, sub, body html (isi <article class="prose">), faq [(q,a)], jasa default, sumber
PAGES = {}

PAGES["kewajiban/lkpm"] = dict(
    title="LKPM Triwulan IV 2026: Deadline 15 Januari 2027 dan Sanksinya",
    desc="LKPM triwulan IV dan semester II 2026 paling lambat 15 Januari 2027. Siapa wajib lapor, data apa yang disiapkan, dan sanksi bertahap sampai pencabutan izin.",
    h1="LKPM Triwulan IV 2026: Deadline 15 Januari 2027",
    label="Kewajiban Lapor · LKPM",
    sub="Laporan Kegiatan Penanaman Modal wajib disampaikan lewat OSS oleh setiap pelaku usaha yang sudah punya NIB. Sejak Peraturan BKPM 5/2025, batasnya tanggal 15, bukan lagi tanggal 10.",
    deadline="2027-01-15",
    body="""
<p>Banyak pemilik usaha menganggap LKPM hanya urusan perusahaan PMA. Kenyataannya, kewajiban ini melekat sejak perusahaan memperoleh NIB, untuk setiap kegiatan usaha dan setiap lokasi usaha. Perusahaan yang tidak pernah melapor biasanya baru sadar ketika menerima peringatan di OSS.</p>
<h2 id="jadwal">Jadwal LKPM 2027</h2>
<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Periode</th><th>Usaha Menengah dan Besar</th><th>Usaha Kecil</th></tr></thead><tbody>
<tr><td>Triwulan IV 2026 / Semester II 2026</td><td>15 Januari 2027</td><td>15 Januari 2027</td></tr>
<tr><td>Triwulan I 2027</td><td>15 April 2027</td><td>Tidak ada</td></tr>
<tr><td>Triwulan II 2027 / Semester I 2027</td><td>15 Juli 2027</td><td>15 Juli 2027</td></tr>
<tr><td>Triwulan III 2027</td><td>15 Oktober 2027</td><td>Tidak ada</td></tr>
</tbody></table></div>
<p>Usaha menengah dan besar melapor setiap triwulan. Usaha kecil melapor setiap semester. Cek kewajiban skala usaha Anda di akun OSS, karena status skala usaha tercatat di NIB.</p>
<h2 id="sanksi">Sanksi Bila Tidak Lapor</h2>
<p>Sanksinya administratif dan berjenjang. Pelaku usaha yang tidak menyampaikan LKPM menerima peringatan tertulis pertama, kedua, dan ketiga. Bila tetap tidak melapor, kegiatan usaha dapat dihentikan sementara, dan penghentian sementara bisa disertai denda administratif. Bila setelah itu kewajiban tetap tidak dipenuhi, perizinan berusaha dapat dicabut.</p>
<p>Penghentian sementara berarti perusahaan tidak dapat menjalankan kegiatan usaha dan/atau aksi korporasinya di OSS dibatasi. Peringatan masih bisa gugur bila LKPM disampaikan pada periode berikutnya, tetapi pencabutan yang sudah dikenakan tidak gugur. Nilai kepatuhan LKPM juga dipakai pemerintah untuk menilai profil pelaku usaha.</p>
<h2 id="data">Data yang Disiapkan</h2>
<ul>
<li>Realisasi investasi pada periode laporan: pembelian tanah, bangunan, mesin, peralatan, dan modal kerja.</li>
<li>Sumber pembiayaan: modal sendiri dan pinjaman.</li>
<li>Jumlah tenaga kerja Indonesia dan asing.</li>
<li>Produksi, penjualan, dan nilai ekspor bila ada.</li>
<li>Kendala yang dihadapi pada periode itu.</li>
</ul>
<p>Hampir semua angka di atas berasal dari pembukuan. Bila buku besar triwulan IV belum ditutup, angka realisasi investasi biasanya dikira-kira, lalu berbeda dengan laporan keuangan tahunan dan SPT Badan. Selisih seperti ini yang kemudian ditanyakan.</p>
<h2 id="langkah">Langkah Sebelum 15 Januari</h2>
<ol>
<li>Tutup pembukuan Desember 2026 dan cocokkan saldo bank.</li>
<li>Pisahkan pembelian aset tetap dari biaya operasional, per lokasi usaha.</li>
<li>Rekap tenaga kerja per 31 Desember.</li>
<li>Isi LKPM di OSS per kegiatan dan per lokasi usaha, lalu simpan bukti kirimnya.</li>
</ol>
""",
    faq=[("Apakah perusahaan yang belum beroperasi tetap wajib LKPM?", "Ya. Kewajiban melekat sejak NIB terbit. Perusahaan yang masih tahap konstruksi atau belum berproduksi melaporkan realisasi investasi dan kendalanya."),
         ("Apakah PT PMDN juga wajib LKPM?", "Ya. LKPM berlaku untuk pelaku usaha penanaman modal dalam negeri maupun asing sesuai skala usahanya."),
         ("Bagaimana kalau sudah terlambat?", "Sampaikan secepatnya di periode berikutnya. Menurut ketentuan yang berlaku, peringatan dapat gugur bila LKPM disampaikan pada periode pelaporan berikutnya, sedangkan pencabutan yang sudah dikenakan tidak gugur.")],
    jasa="Penyusunan Laporan Keuangan (KJA)", kep="LKPM",
    src='Sumber: Peraturan BKPM 5/2025; pengumuman BKPM tentang periode penyampaian LKPM 2026 (bkpm.go.id); Hukumonline, Kewajiban Lapor LKPM bagi Pelaku Usaha. Dicek 30 November 2026. Ringkasan informatif, bukan nasihat hukum.')

PAGES["kewajiban/spt-tahunan-badan"] = dict(
    title="SPT Tahunan Badan 2026: Deadline 30 April 2027, Denda, dan LK",
    desc="SPT Tahunan PPh Badan tahun pajak 2026 paling lambat 30 April 2027 lewat Coretax. Denda Rp1 juta, lampiran laporan keuangan, dan cara perpanjangan 2 bulan.",
    h1="SPT Tahunan Badan 2026: Deadline 30 April 2027",
    label="Kewajiban Lapor · Pajak",
    sub="SPT Tahunan PPh Badan disampaikan paling lama 4 bulan setelah akhir tahun pajak. Untuk tahun pajak 2026, batasnya Jumat, 30 April 2027.",
    deadline="2027-04-30",
    body="""
<p>SPT Badan bukan sekadar formulir. Isinya bertumpu pada laporan keuangan: laba rugi komersial, koreksi fiskal, dan posisi keuangan akhir tahun. Karena itu, SPT Badan yang tepat waktu hampir selalu berarti laporan keuangan yang sudah selesai pada Maret atau awal April.</p>
<h2 id="jadwal">Tanggal Penting 2027</h2>
<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Tanggal</th><th>Kewajiban</th><th>Bila Terlambat</th></tr></thead><tbody>
<tr><td>31 Maret 2027</td><td>SPT Tahunan Orang Pribadi 2026 (pemilik, direksi, pengurus)</td><td>Denda Rp100.000</td></tr>
<tr><td>30 April 2027</td><td>SPT Tahunan PPh Badan 2026 dan pelunasan PPh Pasal 29</td><td>Denda Rp1.000.000, bunga atas kurang bayar</td></tr>
<tr><td>30 Juni 2027</td><td>Batas bila SPT Badan diperpanjang 2 bulan</td><td>Perpanjangan tidak menunda pelunasan pajak yang terutang</td></tr>
</tbody></table></div>
<h2 id="denda">Denda dan Risikonya</h2>
<p>UU KUP Pasal 7 mengenakan denda Rp1.000.000 untuk SPT Tahunan PPh Badan yang terlambat. Kekurangan pembayaran PPh Pasal 29 yang terlambat dilunasi dikenai bunga. Risiko yang lebih besar justru datang belakangan: SPT yang disusun terburu-buru dari laporan keuangan yang belum rapi sering harus dibetulkan, dan pembetulan membuka pertanyaan dari kantor pajak.</p>
<p>Tahun lalu Ditjen Pajak memberi penghapusan sanksi untuk SPT Badan tahun pajak 2025 yang disampaikan sampai 31 Mei 2026 (KEP-71/PJ/2026), karena masa transisi ke Coretax. Itu kebijakan untuk satu tahun pajak. Jangan menganggap kelonggaran yang sama pasti berulang untuk tahun pajak 2026.</p>
<h2 id="lampiran">Laporan Keuangan sebagai Lampiran</h2>
<p>SPT Badan dilampiri laporan keuangan. Bagi perusahaan yang laporan keuangannya diaudit akuntan publik, yang dilampirkan adalah laporan keuangan audited beserta laporan auditornya. Bila audit belum selesai sebelum 30 April, perusahaan dapat memperpanjang penyampaian SPT paling lama 2 bulan dengan pemberitahuan ke Ditjen Pajak (UU KUP Pasal 3), disertai perhitungan sementara dan pelunasan pajak yang terutang.</p>
<h2 id="jadwal-mundur">Jadwal Mundur yang Aman</h2>
<ol>
<li>Desember 2026: tutup buku, stock opname, rekonsiliasi bank.</li>
<li>Januari sampai Februari 2027: laporan keuangan komersial selesai disusun.</li>
<li>Maret 2027: koreksi fiskal dan draf SPT; bila wajib audit, pekerjaan lapangan auditor berjalan.</li>
<li>April 2027: SPT dikirim lewat Coretax, atau perpanjangan diajukan bila audit belum terbit.</li>
</ol>
""",
    faq=[("Apakah CV dan yayasan juga wajib SPT Tahunan Badan?", "Ya. SPT Tahunan PPh Badan disampaikan oleh wajib pajak badan, termasuk PT, CV, yayasan, dan koperasi."),
         ("Apakah perpanjangan SPT Badan menghapus kewajiban bayar?", "Tidak. Perpanjangan hanya memberi tambahan waktu menyampaikan SPT. Pajak yang terutang menurut perhitungan sementara tetap dilunasi."),
         ("Laporan keuangan SPT harus diaudit?", "Tidak semua. Audit wajib bila perusahaan memenuhi kriteria Pasal 68 UU PT atau diwajibkan aturan sektor. Bila perusahaan diaudit, laporan audited yang dilampirkan.")],
    jasa="Penyusunan Laporan Keuangan (KJA)", kep="SPT Tahunan Badan",
    src='Sumber: UU KUP Pasal 3 dan 7; KEP-71/PJ/2026 (DDTCNews, Mei 2026); Bisnis.com, Cara Melaporkan SPT Tahunan Badan di Coretax (Januari 2026). Dicek 30 November 2026. Ringkasan informatif, bukan nasihat pajak.')

PAGES["kewajiban/rups-laporan-tahunan"] = dict(
    title="RUPS Tahunan dan Laporan Tahunan PT 2027: Deadline 30 Juni",
    desc="RUPS tahunan dan laporan tahunan PT tahun buku 2026 paling lambat 30 Juni 2027, lalu akta notaris dan SABH. Sanksi teguran dan blokir akses SABH.",
    h1="RUPS Tahunan dan Laporan Tahunan PT: Deadline 30 Juni 2027",
    label="Kewajiban Lapor · PT",
    sub="Direksi menyampaikan laporan tahunan ke RUPS paling lambat 6 bulan setelah tahun buku berakhir. Sejak Permenkum 49/2025, persetujuannya dituangkan dalam akta notaris dan disampaikan lewat SABH.",
    deadline="2027-06-30",
    body="""
<p>Selama bertahun-tahun laporan tahunan PT tertutup cukup disimpan. Sekarang tidak lagi. Persetujuan RUPS atas laporan tahunan dituangkan dalam akta notaris dan disampaikan secara elektronik lewat Sistem Administrasi Badan Hukum (SABH). Status laporan tahunan ikut diperiksa ketika perusahaan mengubah direksi, menjual saham, atau mengubah data.</p>
<h2 id="alur">Alur dan Tanggalnya</h2>
<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Tahap</th><th>Batas</th><th>Dasar</th></tr></thead><tbody>
<tr><td>Laporan keuangan 2026 selesai</td><td>Sebelum RUPS; bila wajib audit, sudah audited</td><td>UU PT Pasal 66, 67, 68</td></tr>
<tr><td>RUPS tahunan menyetujui laporan tahunan</td><td>Paling lambat 30 Juni 2027</td><td>UU PT Pasal 66 dan 78</td></tr>
<tr><td>Akta notaris persetujuan RUPS</td><td>Setelah RUPS</td><td>Permenkum 49/2025</td></tr>
<tr><td>Penyampaian lewat SABH</td><td>30 hari sejak akta</td><td>Permenkum 49/2025</td></tr>
</tbody></table></div>
<h2 id="sanksi">Sanksinya Nyata</h2>
<p>Perseroan yang tidak melapor atau terlambat dapat menerima teguran tertulis lewat notifikasi SABH. Bila 30 hari setelah teguran kewajiban belum dipenuhi, akses perseroan di SABH diblokir. Selama diblokir, perubahan direksi, komisaris, pemegang saham, dan data perseroan tertahan.</p>
<p>Ini sudah berjalan: Ditjen AHU menjadwalkan teguran sepanjang Desember 2026 dan blokir mulai 2 Januari 2027 bagi PT yang belum melaporkan tahun buku 2025. Bila PT Anda termasuk, selesaikan dulu laporan tahun buku 2025, baru tahun buku 2026. Panduannya ada di artikel <a href="/artikel/akses-sabh-diblokir-cara-membuka-laporan-tahunan-pt/">Akses SABH Diblokir karena Laporan Tahunan PT</a>.</p>
<h2 id="audit">Bila PT Wajib Audit</h2>
<p>PT yang memenuhi kriteria Pasal 68 UU PT, misalnya aset atau peredaran usaha paling sedikit Rp50 miliar, wajib menyerahkan laporan keuangannya untuk diaudit akuntan publik. Bila tidak, laporan keuangan tidak disahkan RUPS. Artinya rantai RUPS, akta, dan SABH ikut tertahan. Cek posisi PT Anda di <a href="/cek-wajib-audit/">kuis Cek Wajib Audit</a>.</p>
<h2 id="isi">Isi Minimal Laporan Tahunan</h2>
<ul>
<li>Laporan keuangan: posisi keuangan dengan pembanding tahun lalu, laba rugi, arus kas, perubahan ekuitas, dan catatan atas laporan keuangan.</li>
<li>Laporan kegiatan perseroan dan pelaksanaan tanggung jawab sosial dan lingkungan.</li>
<li>Rincian masalah yang memengaruhi kegiatan usaha selama tahun buku.</li>
<li>Laporan tugas pengawasan Dewan Komisaris.</li>
<li>Nama anggota Direksi dan Dewan Komisaris, serta gaji, honorarium, dan tunjangannya.</li>
</ul>
""",
    faq=[("Apakah PT perorangan juga lewat akta notaris?", "Tidak. Kewajiban akta notaris atas persetujuan RUPS berlaku untuk PT persekutuan modal. PT perorangan memakai mekanisme pelaporan yang berbeda."),
         ("Pemegang saham tersebar, RUPS sulit diatur. Bagaimana?", "Keputusan pemegang saham secara sirkuler dapat menjadi jalan keluar, sepanjang memenuhi syarat UU PT dan anggaran dasar."),
         ("Bagian mana yang paling sering membuat telat?", "Laporan keuangan dan audit. Notaris baru bisa bekerja setelah laporan keuangan dan laporan tahunan siap ditandatangani.")],
    jasa="Laporan Tahunan PT untuk SABH", kep="Laporan tahunan dan RUPS",
    src='Sumber: UU 40/2007 Pasal 66, 67, 68, 78; Permenkum 49/2025 Pasal 16; IZIN.co.id, 28 Oktober 2026, jadwal sanksi laporan tahunan PT. Dicek 30 November 2026. Ringkasan informatif, bukan nasihat hukum.')

PAGES["kewajiban/audit-yayasan"] = dict(
    title="Kapan Yayasan Wajib Diaudit? Pasal 52 UU Yayasan dan Deadline",
    desc="Yayasan wajib diaudit akuntan publik bila bantuan setahun Rp500 juta atau kekayaan di luar wakaf Rp20 miliar. Laporan tahunan paling lambat 31 Mei 2027.",
    h1="Kapan Yayasan Wajib Diaudit? Pasal 52 UU Yayasan",
    label="Kewajiban Lapor · Yayasan",
    sub="Laporan tahunan yayasan disusun paling lambat 5 bulan setelah tahun buku ditutup. Yayasan yang melewati ambang Pasal 52 juga wajib diaudit akuntan publik dan mengumumkan ikhtisar laporan keuangannya di surat kabar.",
    deadline="2027-05-31",
    body="""
<p>Yayasan pendidikan, kesehatan, dan keagamaan sering tumbuh pelan-pelan sampai suatu tahun bantuan yang diterima melewati Rp500 juta. Sejak tahun itu kewajibannya berubah, tetapi tidak ada yang mengingatkan. Masalah biasanya baru muncul ketika pemberi hibah berikutnya, bank, atau Kementerian Hukum meminta laporan audited.</p>
<h2 id="kriteria">Kriteria Wajib Audit</h2>
<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Kriteria (Pasal 52 ayat 2)</th><th>Akibatnya</th></tr></thead><tbody>
<tr><td>Bantuan negara, bantuan luar negeri, dan/atau pihak lain Rp500 juta atau lebih dalam satu tahun buku</td><td rowspan="2">Laporan keuangan wajib diaudit akuntan publik dan ikhtisarnya wajib diumumkan di surat kabar harian berbahasa Indonesia</td></tr>
<tr><td>Kekayaan di luar harta wakaf Rp20 miliar atau lebih</td></tr>
</tbody></table></div>
<p>Yayasan di bawah ambang itu tetap wajib menyusun laporan tahunan dan mengumumkan ikhtisarnya di papan pengumuman kantor yayasan. Hasil audit disampaikan kepada Pembina, dengan tembusan kepada Menteri dan instansi terkait.</p>
<h2 id="jadwal">Jadwal Tahun Buku 2026</h2>
<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Tanggal</th><th>Kewajiban</th></tr></thead><tbody>
<tr><td>31 Desember 2026</td><td>Tutup buku, hitung total bantuan setahun dan kekayaan di luar wakaf</td></tr>
<tr><td>30 April 2027</td><td>SPT Tahunan PPh Badan yayasan</td></tr>
<tr><td>31 Mei 2027</td><td>Laporan tahunan disusun pengurus (5 bulan setelah tutup buku, Pasal 50)</td></tr>
<tr><td>Setelah audit terbit</td><td>Ikhtisar laporan keuangan diumumkan di surat kabar (bila wajib audit)</td></tr>
</tbody></table></div>
<h2 id="risiko">Risiko Bila Diabaikan</h2>
<p>Peraturan pelaksanaan UU Yayasan (PP 2/2013) meminta pengumuman surat kabar dan tembusan hasil audit dilampirkan dalam pengurusan tertentu di Kementerian Hukum, bagi yayasan yang memenuhi ambang Pasal 52. Pemberi hibah pemerintah dan donor juga lazim mensyaratkan laporan audited. Laporan yang tidak diaudit padahal wajib membuat pengurus sulit mempertanggungjawabkan penggunaan dana.</p>
<p>Yang sering terlewat: bantuan dihitung per tahun buku dan dari semua sumber. Tiga hibah masing-masing Rp200 juta dalam satu tahun sudah melewati ambang Rp500 juta.</p>
<p>Untuk dana hibah dan bantuan pemerintah, baca juga <a href="/artikel/audit-dana-hibah-bantuan-pemerintah-yayasan-ormas/">Audit Dana Hibah dan Bantuan Pemerintah untuk Yayasan dan Ormas</a>.</p>
""",
    faq=[("Apakah yayasan sekolah yang hanya menerima SPP wajib diaudit?", "SPP adalah pendapatan dari kegiatan, bukan bantuan. Ukurannya tetap dua kriteria Pasal 52: bantuan Rp500 juta atau lebih setahun, atau kekayaan di luar wakaf Rp20 miliar atau lebih."),
         ("Siapa yang boleh mengaudit yayasan?", "Akuntan publik yang berpraktik di Kantor Akuntan Publik berizin. Penyusun laporan keuangan dan auditornya harus pihak yang berbeda."),
         ("Kapan laporan tahunan yayasan harus selesai?", "Paling lambat 5 bulan setelah tahun buku ditutup. Untuk tahun buku Januari sampai Desember 2026, batasnya 31 Mei 2027.")],
    jasa="Audit Laporan Keuangan (KAP)", kep="Yayasan atau koperasi",
    src='Sumber: UU 16/2001 jo. UU 28/2004 tentang Yayasan Pasal 50 dan 52; PP 2/2013; Hukumonline, Ketentuan Audit Yayasan. Dicek 30 November 2026. Ringkasan informatif, bukan nasihat hukum.')

PAGES["kewajiban/rat-koperasi"] = dict(
    title="RAT Koperasi 2027: Paling Lambat 30 Juni dan Sanksinya",
    desc="RAT koperasi tahun buku 2026 paling lambat 30 Juni 2027. Laporan pengurus, laporan keuangan, undangan 7 hari sebelumnya, dan sanksi bila RAT tidak digelar.",
    h1="RAT Koperasi Tahun Buku 2026: Paling Lambat 30 Juni 2027",
    label="Kewajiban Lapor · Koperasi",
    sub="Rapat Anggota Tahunan wajib digelar paling sedikit sekali setahun, paling lambat 6 bulan setelah tutup buku. Bahan utamanya laporan pertanggungjawaban pengurus, termasuk laporan keuangan.",
    deadline="2027-06-30",
    body="""
<p>RAT adalah forum tertinggi koperasi untuk meminta pertanggungjawaban pengurus dan pengawas. Tanpa laporan keuangan yang selesai dan bisa dijelaskan, RAT berubah jadi forum debat angka, atau ditunda dari bulan ke bulan sampai lewat batas.</p>
<h2 id="jadwal">Jadwal RAT Tahun Buku 2026</h2>
<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Tahap</th><th>Batas</th></tr></thead><tbody>
<tr><td>Tutup buku</td><td>31 Desember 2026</td></tr>
<tr><td>Laporan keuangan dan laporan pertanggungjawaban pengurus selesai</td><td>Sebelum undangan RAT dikirim</td></tr>
<tr><td>Undangan dan materi RAT diterima anggota</td><td>Paling lambat 7 hari sebelum RAT</td></tr>
<tr><td>Pelaksanaan RAT</td><td>Paling lambat 30 Juni 2027</td></tr>
</tbody></table></div>
<h2 id="sanksi">Sanksi Bila RAT Tidak Digelar</h2>
<p>Koperasi yang tidak melaksanakan rapat anggota dikenakan sanksi administratif, mulai dari teguran dan peringatan tertulis sampai rencana pembubaran oleh pejabat berwenang. Panduan dinas koperasi menyebut koperasi yang tidak RAT dua kali atau lebih berturut-turut menerima peringatan lanjutan dan surat rencana pembubaran, dan Menteri berwenang membubarkan koperasi yang tidak RAT tiga tahun berturut-turut. Kementerian Koperasi juga sedang menyusun aturan baru RAT beserta sanksinya (2026).</p>
<h2 id="ksp">Koperasi Simpan Pinjam</h2>
<p>Untuk koperasi simpan pinjam dan pembiayaan syariah kelompok tertentu, peraturan menteri koperasi (antara lain Permenkop 2/2024) juga mengatur laporan keuangan berkala dan audit laporan keuangan. Kewajibannya bergantung pada jenis dan skala koperasi, jadi cek kelompok koperasi Anda sebelum tutup buku.</p>
<h2 id="siapkan">Yang Disiapkan Pengurus</h2>
<ul>
<li>Laporan keuangan tahun buku 2026: posisi keuangan, perhitungan hasil usaha, arus kas, dan catatan.</li>
<li>Rincian simpanan pokok, wajib, dan sukarela per anggota yang cocok dengan buku besar.</li>
<li>Rencana pembagian SHU dan rencana kerja serta anggaran tahun berikutnya.</li>
<li>Laporan pengawas.</li>
</ul>
<p>Untuk Koperasi Desa Merah Putih, baca juga <a href="/artikel/laporan-keuangan-kdmp-pakai-sak-apa-panduan-pengurus/">Laporan Keuangan KDMP Pakai SAK Apa</a>.</p>
""",
    faq=[("Apakah RAT boleh digelar daring?", "Panduan dinas koperasi di sejumlah daerah menerima RAT daring dengan bukti kehadiran dan dokumentasi. Ikuti ketentuan anggaran dasar dan dinas koperasi setempat."),
         ("Apakah laporan keuangan koperasi harus diaudit sebelum RAT?", "Bergantung pada jenis dan skala koperasi serta permintaan anggota atau pihak luar. Koperasi simpan pinjam kelompok tertentu punya kewajiban audit tersendiri."),
         ("Apa yang terjadi bila RAT lewat 30 Juni?", "Koperasi dapat dikenai sanksi administratif. Semakin lama tertunda, semakin berat eskalasinya, sampai rencana pembubaran bila RAT tidak dilaksanakan berturut-turut.")],
    jasa="Penyusunan Laporan Keuangan (KJA)", kep="Yayasan atau koperasi",
    src='Sumber: UU 25/1992 tentang Perkoperasian sebagaimana diubah UU Cipta Kerja; Permenkop 19/2015; Panduan Pelaporan RAT Dinas PPKUKM DKI Jakarta; Bisnis.com, 7 Mei 2026. Dicek 30 November 2026. Ringkasan informatif, bukan nasihat hukum.')
