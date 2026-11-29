# Halaman utama kw30: kalender, kuis, artikel tutup buku (30 Nov 2026)
KALENDER = dict(
    slug="kalender-kewajiban",
    title="Kalender Kewajiban Lapor 2027: LKPM, SPT Badan, RUPS, RAT",
    desc="Semua deadline lapor perusahaan 2027 di satu halaman: LKPM, SPT Tahunan Badan, RUPS dan laporan tahunan PT, yayasan, RAT koperasi, lengkap dengan sanksinya.",
    h1="Kalender Kewajiban Lapor 2027",
    label="Kalender Kewajiban · Tahun Buku 2026",
    sub="Tahun buku 2026 ditutup 31 Desember. Setelah itu deadline datang berurutan, dan hampir semuanya butuh laporan keuangan yang sudah rapi lebih dulu.",
)
KALENDER_BODY_ATAS = """
<p>Halaman ini merangkum kewajiban lapor yang paling sering dikejar waktu oleh PT, CV, yayasan, dan koperasi. Angka di setiap kartu adalah sisa hari menuju batasnya, dihitung otomatis dari tanggal hari ini. Kartu merah berarti sisa waktunya 45 hari atau kurang.</p>
"""
KALENDER_BODY_BAWAH = """
<h2 id="leher-botol">Yang Paling Sering Terlambat: Laporan Keuangannya</h2>
<p>Hampir setiap kewajiban di atas bersandar pada satu dokumen yang sama. SPT Badan dilampiri laporan keuangan. RUPS tahunan menyetujui laporan tahunan yang memuat laporan keuangan, audited bila PT wajib audit. Notaris baru membuat akta setelah RUPS, dan SABH baru menerima setelah akta. LKPM mengambil angka realisasi investasi dari pembukuan yang sama.</p>
<p>Jadi yang terlambat biasanya bukan pelaporannya, melainkan laporan keuangannya. Satu laporan yang molor di Februari menggeser SPT di April, RUPS di Juni, dan SABH di Juli.</p>
<h2 id="jadwal-mundur">Jadwal Mundur dari 30 Juni 2027</h2>
<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Bulan</th><th>Pekerjaan</th><th>Untuk</th></tr></thead><tbody>
<tr><td>Desember 2026</td><td>Tunjuk auditor bila wajib audit; stock opname dan kas opname 31 Desember</td><td>Bukti saldo akhir tahun</td></tr>
<tr><td>Januari 2027</td><td>Tutup buku Desember; LKPM triwulan IV</td><td>LKPM 15 Januari</td></tr>
<tr><td>Februari 2027</td><td>Laporan keuangan komersial disusun lengkap dengan catatan</td><td>Bahan SPT dan audit</td></tr>
<tr><td>Maret 2027</td><td>Pekerjaan lapangan audit; koreksi fiskal; SPT orang pribadi</td><td>SPT OP 31 Maret</td></tr>
<tr><td>April 2027</td><td>SPT Badan atau perpanjangan; laporan audit terbit</td><td>SPT Badan 30 April</td></tr>
<tr><td>Mei sampai Juni 2027</td><td>Laporan tahunan, RUPS atau keputusan sirkuler, akta notaris; RAT koperasi; laporan tahunan yayasan</td><td>30 Juni 2027</td></tr>
<tr><td>Juli 2027</td><td>Penyampaian ke SABH paling lambat 30 hari sejak akta</td><td>Terhindar dari teguran SABH</td></tr>
</tbody></table></div>
<p>Susunan di atas adalah urutan kerja yang umum dipakai, bukan janji waktu. Lamanya tiap tahap bergantung pada kerapian pembukuan dan jumlah transaksi.</p>
<h2 id="wajib-audit">Apakah Perusahaan Anda Wajib Audit?</h2>
<p>PT wajib diaudit akuntan publik bila menghimpun atau mengelola dana masyarakat, menerbitkan surat pengakuan utang kepada masyarakat, berstatus Tbk atau Persero, punya aset atau peredaran usaha paling sedikit Rp50 miliar, atau diwajibkan peraturan sektor (Pasal 68 UU PT). Yayasan wajib audit bila menerima bantuan Rp500 juta atau lebih setahun atau kekayaan di luar wakafnya Rp20 miliar atau lebih (Pasal 52 UU Yayasan). Cek dalam satu menit lewat <a href="/cek-wajib-audit/">kuis Cek Wajib Audit</a>.</p>
"""
KALENDER_FAQ = [
    ("Bagaimana bila tahun buku perusahaan tidak berakhir 31 Desember?", "Hitung dari tanggal tutup buku Anda: SPT Badan 4 bulan, laporan tahunan yayasan 5 bulan, RUPS tahunan dan RAT 6 bulan setelah tahun buku berakhir. LKPM tetap mengikuti kalender triwulan."),
    ("Apakah CV juga punya kewajiban RUPS dan SABH?", "Tidak. RUPS, laporan tahunan PT, dan SABH berlaku untuk PT. CV tetap wajib SPT Tahunan Badan dan LKPM bila sudah punya NIB."),
    ("Deadline jatuh di hari libur, bagaimana?", "Ikuti ketentuan dan pengumuman instansi yang bersangkutan. Lebih aman menyelesaikan beberapa hari sebelumnya, karena sistem pelaporan biasanya padat menjelang batas."),
    ("Apakah kalender ini berlaku untuk perusahaan terbuka dan sektor keuangan?", "Tidak sepenuhnya. Emiten, bank, asuransi, dan lembaga jasa keuangan lain punya jadwal laporan sendiri dari OJK yang lebih ketat."),
]

KUIS = dict(
    slug="cek-wajib-audit",
    title="Cek Wajib Audit: Kuis 1 Menit untuk PT, Yayasan, dan Koperasi",
    desc="Jawab 3 sampai 7 pertanyaan dan lihat apakah perusahaan atau yayasan Anda wajib diaudit akuntan publik menurut Pasal 68 UU PT dan Pasal 52 UU Yayasan.",
    h1="Cek Wajib Audit dalam 1 Menit",
    label="Alat Gratis · Tanpa Daftar",
    sub="Jawab beberapa pertanyaan ya atau tidak. Hasilnya menunjukkan pasal yang berlaku, deadline tahun buku 2026, dan langkah berikutnya.",
)
def kuis_html():
    def q(id, txt, opts, hidden=True):
        b = ''.join('<button type="button" data-v="%s">%s</button>' % (v, l) for v, l in opts)
        return '<div class="kw-q" data-q="%s"%s><p>%s</p><div class="kw-opt">%s</div></div>' % (id, ' hidden' if hidden else '', txt, b)
    yt = [("ya", "Ya"), ("tidak", "Tidak")]
    return ('<div class="kw-quiz" id="kw-kuis">'
        + q("bentuk", "Bentuk badan usaha Anda?", [("pt", "PT"), ("yayasan", "Yayasan"), ("koperasi", "Koperasi"), ("lain", "CV, Firma, atau Perorangan")], hidden=False)
        + q("p1", "Kegiatan usahanya menghimpun atau mengelola dana masyarakat? (misalnya bank, asuransi, dana pensiun, perusahaan pembiayaan)", yt)
        + q("p2", "Menerbitkan surat pengakuan utang kepada masyarakat? (misalnya obligasi atau surat utang yang ditawarkan ke publik)", yt)
        + q("p3", "Berstatus Perseroan Terbuka (Tbk) atau Persero (BUMN)?", yt)
        + q("p4", "Total aset ATAU omzet setahun mencapai Rp50 miliar atau lebih?", yt)
        + q("p5", "Ada peraturan sektor yang mewajibkan audit? (misalnya diawasi OJK)", yt)
        + q("y1", "Menerima bantuan negara, bantuan luar negeri, atau pihak lain Rp500 juta atau lebih dalam satu tahun buku?", yt)
        + q("y2", "Kekayaan di luar harta wakaf Rp20 miliar atau lebih?", yt)
        + q("x1", "Ada pihak luar yang meminta laporan audited? (bank, panitia tender, investor, pemberi hibah)", yt)
        + '<div class="kw-res" hidden aria-live="polite"></div>'
        + '<noscript><p>Kuis ini memerlukan JavaScript. Kriteria lengkapnya ada di bawah.</p></noscript></div>')
KUIS_BODY = """
<h2 id="pt">Kriteria Wajib Audit PT: Pasal 68 UU PT</h2>
<p>Direksi wajib menyerahkan laporan keuangan perseroan kepada akuntan publik untuk diaudit bila perseroan:</p>
<ol>
<li>kegiatan usahanya menghimpun dan/atau mengelola dana masyarakat;</li>
<li>menerbitkan surat pengakuan utang kepada masyarakat;</li>
<li>merupakan Perseroan Terbuka;</li>
<li>merupakan Persero;</li>
<li>mempunyai aset dan/atau jumlah peredaran usaha paling sedikit Rp50 miliar; atau</li>
<li>diwajibkan oleh peraturan perundang-undangan.</li>
</ol>
<p>Frasa "aset dan/atau peredaran usaha" berarti cukup salah satu yang mencapai Rp50 miliar. Bila kewajiban audit tidak dipenuhi, laporan keuangan tidak disahkan RUPS, dan rantai laporan tahunan, akta notaris, serta SABH ikut tertahan.</p>
<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Contoh (Ilustrasi)</th><th>Total Aset</th><th>Omzet Setahun</th><th>Wajib Audit?</th></tr></thead><tbody>
<tr><td>Distributor</td><td>Rp20 miliar</td><td>Rp60 miliar</td><td>Ya, karena omzet</td></tr>
<tr><td>Pemilik gedung sewa</td><td>Rp55 miliar</td><td>Rp8 miliar</td><td>Ya, karena aset</td></tr>
<tr><td>Kontraktor menengah</td><td>Rp30 miliar</td><td>Rp45 miliar</td><td>Belum, kecuali ada kriteria lain</td></tr>
</tbody></table></div>
<h2 id="yayasan">Kriteria Wajib Audit Yayasan: Pasal 52 UU Yayasan</h2>
<p>Yayasan wajib diaudit akuntan publik dan mengumumkan ikhtisar laporan keuangannya di surat kabar harian bila menerima bantuan negara, bantuan luar negeri, dan/atau pihak lain Rp500 juta atau lebih dalam satu tahun buku, atau mempunyai kekayaan di luar harta wakaf Rp20 miliar atau lebih. Rinciannya di <a href="/kewajiban/audit-yayasan/">Kapan Yayasan Wajib Diaudit</a>.</p>
<h2 id="pihak-luar">Tidak Wajib, tetapi Diminta</h2>
<p>Di lapangan, alasan audit paling sering justru bukan undang-undang, melainkan pihak luar: bank untuk kredit, panitia tender untuk kualifikasi, investor untuk due diligence, dan pemberi hibah untuk pertanggungjawaban dana. Untuk keperluan itu audit tetap dibutuhkan walaupun kriteria Pasal 68 belum terpenuhi, dan KAP-nya sering harus memenuhi syarat tertentu, misalnya kelas rekanan bank.</p>
<h2 id="kapan">Kapan Harus Pesan Auditor</h2>
<p>Sebelum tutup buku 31 Desember 2026. Auditor yang sudah ditunjuk bisa menyaksikan stock opname dan kas opname akhir tahun. Bila ditunjuk belakangan, saldo akhir tahun harus dibuktikan dengan prosedur alternatif yang lebih panjang. Penjelasannya di <a href="/artikel/tutup-buku-31-desember-kapan-pesan-auditor/">Tutup Buku 31 Desember 2026: Kapan Harus Pesan Auditor</a>.</p>
"""
KUIS_FAQ = [
    ("Omzet yang dihitung bruto atau neto?", "Pasal 68 menyebut jumlah peredaran usaha, yaitu penerimaan dari kegiatan usaha dalam satu tahun buku. Pakai angka laporan keuangan tahun buku yang bersangkutan."),
    ("Apakah PT perorangan bisa wajib audit?", "PT perorangan ditujukan untuk usaha mikro dan kecil. Bila usahanya tumbuh melewati kriteria itu, bentuknya perlu diubah menjadi PT persekutuan modal dan ketentuan Pasal 68 berlaku."),
    ("Hasil kuis ini sudah pasti?", "Kuis ini menyederhanakan pasal. Untuk sektor yang diatur khusus, misalnya jasa keuangan, cek juga peraturan sektornya."),
]

ARTIKEL = dict(
    slug="artikel/tutup-buku-31-desember-kapan-pesan-auditor",
    title="Tutup Buku 31 Desember 2026: Kapan Harus Pesan Auditor?",
    desc="Auditor yang ditunjuk setelah 31 Desember tidak bisa menyaksikan stock opname dan kas opname. Ini akibatnya dan checklist Desember untuk direksi.",
    h1="Tutup Buku 31 Desember 2026: Kapan Harus Pesan Auditor?",
    label="Audit dan Asurans",
    sub="Jawabannya: sebelum tutup buku. Auditor yang baru ditunjuk Maret tidak bisa kembali ke 31 Desember untuk menyaksikan penghitungan persediaan dan kas.",
)
ARTIKEL_BODY = """
<p>Setiap Maret ada telepon yang sama ke kantor akuntan publik: laporan audited dibutuhkan bulan depan, untuk bank, tender, atau RUPS. Pertanyaan pertama auditor biasanya juga sama: siapa yang menyaksikan stock opname 31 Desember? Bila jawabannya tidak ada, pekerjaan audit menjadi lebih panjang sebelum dimulai.</p>
<h2 id="mengapa">Mengapa Tanggal 31 Desember Menentukan</h2>
<p>Laporan keuangan tahun buku 2026 melaporkan saldo per 31 Desember 2026. Sebagian saldo itu hanya bisa dibuktikan dengan kuat pada hari itu juga:</p>
<ul>
<li><b>Persediaan.</b> Bila persediaan material, standar audit (SA 501) meminta auditor hadir saat penghitungan fisik untuk menilai prosedur penghitungan dan menguji hasilnya.</li>
<li><b>Kas dan setara kas.</b> Kas opname di kasir dan cabang paling meyakinkan bila dilakukan pada tanggal neraca.</li>
<li><b>Pisah batas (cut-off).</b> Dokumen pengiriman dan penerimaan barang terakhir sebelum dan sesudah 31 Desember menentukan pendapatan dan biaya masuk tahun yang benar.</li>
</ul>
<h2 id="bila-terlambat">Bila Auditor Ditunjuk Setelah Tutup Buku</h2>
<p>Auditor harus menghitung ulang persediaan pada tanggal kunjungan, lalu menelusuri mundur seluruh mutasi masuk dan keluar sampai 31 Desember. Pekerjaannya lebih panjang dan tidak selalu berhasil. Bila auditor tidak memperoleh bukti yang cukup atas saldo yang material, opininya dapat dimodifikasi (SA 705), yaitu wajar dengan pengecualian atau bahkan tidak menyatakan pendapat. Laporan dengan opini seperti itu sering ditolak bank dan panitia tender.</p>
<p>Untuk audit tahun pertama, auditor juga perlu bukti saldo awal (SA 510). Saldo awal 2026 adalah saldo akhir 2025, yang mungkin belum pernah diaudit. Ini satu alasan lagi untuk mulai lebih awal.</p>
<h2 id="jadwal">Jadwal Mundur dari Kebutuhan Anda</h2>
<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Kebutuhan</th><th>Batas</th><th>Auditor Sebaiknya Ditunjuk</th></tr></thead><tbody>
<tr><td>Lampiran SPT Tahunan Badan</td><td>30 April 2027 (bisa diperpanjang 2 bulan)</td><td>Sebelum 31 Desember 2026</td></tr>
<tr><td>RUPS tahunan dan SABH (PT wajib audit)</td><td>30 Juni 2027</td><td>Sebelum 31 Desember 2026</td></tr>
<tr><td>Perpanjangan atau pengajuan kredit bank</td><td>Sesuai jadwal bank</td><td>Sebelum 31 Desember 2026</td></tr>
<tr><td>Tender awal tahun anggaran</td><td>Sesuai jadwal pengumuman</td><td>Sebelum 31 Desember 2026</td></tr>
</tbody></table></div>
<p>Semua baris berujung di kolom yang sama karena alasannya satu: saldo 31 Desember hanya bisa disaksikan pada 31 Desember. Kalender lengkapnya ada di <a href="/kalender-kewajiban/">Kalender Kewajiban Lapor 2027</a>.</p>
<h2 id="checklist">Checklist Desember untuk Direksi</h2>
<ol>
<li>Pastikan perusahaan wajib audit atau diminta audit oleh pihak luar. Cek lewat <a href="/cek-wajib-audit/">kuis Cek Wajib Audit</a>.</li>
<li>Tunjuk KAP dan sepakati tanggal kehadiran stock opname dan kas opname.</li>
<li>Susun instruksi stock opname: lokasi, tim penghitung, kartu hitung bernomor, barang rusak dan barang titipan dipisahkan.</li>
<li>Catat nomor dokumen pengiriman dan penerimaan terakhir tahun 2026.</li>
<li>Minta rekening koran per 31 Desember untuk semua rekening, termasuk rekening yang jarang dipakai.</li>
<li>Kumpulkan kontrak pinjaman, sewa, dan perjanjian penting yang masih berjalan.</li>
</ol>
<p>Satu hal yang tidak berubah: penyusun laporan keuangan dan auditornya selalu pihak yang berbeda. KJA atau tim internal menyusun laporan, KAP mengaudit secara independen.</p>
"""
ARTIKEL_FAQ = [
    ("Apakah stock opname boleh dilakukan sebelum 31 Desember?", "Boleh, misalnya beberapa hari sebelumnya, asalkan mutasi antara tanggal penghitungan dan 31 Desember tercatat lengkap dan bisa ditelusuri auditor. Sepakati tanggalnya dengan auditor lebih dulu."),
    ("Usaha jasa tanpa persediaan, apakah tetap perlu auditor sebelum tutup buku?", "Lebih longgar, tetapi kas opname, konfirmasi bank, dan pisah batas tetap lebih mudah bila auditor sudah ditunjuk lebih awal."),
    ("Bisakah KJA yang menyusun laporan keuangan sekaligus mengaudit?", "Tidak. Audit harus oleh KAP yang independen dari penyusun laporan keuangan."),
]
ARTIKEL_SRC = 'Rujukan: Standar Audit (SA) 501, 505, 510, dan 705 yang ditetapkan IAPI; UU 40/2007 Pasal 66, 68, 78; UU KUP Pasal 3. Ringkasan informatif, bukan nasihat hukum.'
