"""2 Des 2026: isi lokal unik untuk kabupaten yang namanya sama dengan kota (Kabupaten Malang vs Kota Malang, dst.)
dan Provinsi Papua Pegunungan. Dipakai fa_kab_kembar_20261202.py.

slug -> dict(nama, ibu, kota, audit, lk)
- nama : nama kabupaten tanpa kata "Kabupaten"
- ibu  : pusat pemerintahan (dipakai di title dan teks, supaya pencarian "audit cikarang", "kap cibinong" cocok)
- kota : slug halaman kota kembar (link silang)
- audit: paragraf lokal halaman audit (siapa yang butuh audit LK, untuk bank, SABH, dsb.)
- lk   : paragraf lokal halaman penyusunan LK
"""

K = {
    "kabupaten-bogor": dict(
        nama="Bogor", ibu="Cibinong", kota="bogor",
        audit="Kabupaten Bogor berpusat di Cibinong dan menampung pabrik di Citeureup, Gunung Putri, Cileungsi, dan Klapanunggal, kawasan properti Sentul, serta usaha wisata di jalur Puncak. Audit LK paling sering diminta untuk perpanjangan kredit modal kerja, tender pemasok pabrik, dan perusahaan yang laporan tahunannya harus diaudit sebelum dilaporkan lewat SABH.",
        lk="Usaha di Cibinong, Cileungsi, Parung, dan Sentul banyak yang tumbuh dari pemasok pabrik dan proyek perumahan. Laporan keuangan yang rapi dibutuhkan saat mengajukan kredit bank, memperpanjang kontrak dengan pabrik, dan melaporkan laporan tahunan PT lewat SABH."),
    "kabupaten-sukabumi": dict(
        nama="Sukabumi", ibu="Palabuhanratu", kota="sukabumi",
        audit="Kabupaten Sukabumi beribu kota Palabuhanratu, dengan pabrik garmen, alas kaki, dan air minum dalam kemasan di koridor Cicurug, Cidahu, dan Parungkuda, serta usaha wisata pantai selatan. Pemasok pabrik dan perusahaan padat karya biasanya butuh audit LK untuk kredit bank, syarat vendor, dan laporan tahunan PT.",
        lk="Di koridor Cicurug sampai Cibadak banyak usaha pemasok pabrik, transportasi, dan perdagangan bahan bangunan. Laporan keuangan dibutuhkan untuk kredit bank, kontrak vendor, dan pelaporan SABH; di Palabuhanratu, usaha penginapan dan perikanan juga mulai diminta laporan yang tertib oleh bank."),
    "kabupaten-bandung": dict(
        nama="Bandung", ibu="Soreang", kota="bandung",
        audit="Kabupaten Bandung berpusat di Soreang. Sentra tekstil di Majalaya, Dayeuhkolot, dan Rancaekek, peternakan sapi perah di Pangalengan, serta usaha wisata Ciwidey membuat permintaan audit LK datang dari pabrik tekstil, koperasi susu, dan pengelola wisata, terutama untuk kredit investasi mesin dan laporan tahunan PT.",
        lk="Pabrik tekstil skala menengah di Majalaya dan Banjaran, koperasi, serta usaha wisata di Ciwidey dan Pangalengan sering datang dengan pembukuan yang tercampur antara pribadi dan usaha. Penyusunan laporan keuangan dimulai dari rekening koran dan nota, lalu disiapkan untuk kredit bank dan SABH."),
    "kabupaten-tasikmalaya": dict(
        nama="Tasikmalaya", ibu="Singaparna", kota="tasikmalaya",
        audit="Kabupaten Tasikmalaya berpusat di Singaparna, dengan sentra kerajinan anyaman dan bordir, pertanian, serta banyak yayasan pendidikan dan pesantren. Audit LK paling sering dibutuhkan yayasan untuk pertanggungjawaban dana, koperasi, dan usaha kerajinan yang mengajukan kredit bank.",
        lk="Usaha kerajinan, konveksi bordir, dan perdagangan hasil bumi di Kabupaten Tasikmalaya umumnya dijalankan keluarga. Penyusunan laporan keuangan membantu memisahkan uang usaha dan pribadi, syarat yang hampir selalu diminta bank, serta menyiapkan laporan tahunan untuk SABH."),
    "kabupaten-cirebon": dict(
        nama="Cirebon", ibu="Sumber", kota="cirebon",
        audit="Kabupaten Cirebon beribu kota Sumber. Sentra batik Trusmi, sentra rotan di Weru dan Plered, pabrik baru di sepanjang tol Cipali, serta perdagangan hasil bumi membuat audit LK sering diminta untuk kredit ekspansi, syarat eksportir, dan laporan tahunan PT.",
        lk="Perajin rotan dan batik, eksportir mebel, serta usaha perdagangan di Kabupaten Cirebon sering butuh laporan keuangan yang bisa dibaca bank dan pembeli luar negeri. Penyusunan dimulai dari pembukuan yang ada, lalu disiapkan untuk kredit, audit, dan pelaporan SABH."),
    "kabupaten-bekasi": dict(
        nama="Bekasi", ibu="Cikarang", kota="bekasi",
        audit="Kabupaten Bekasi berpusat di Cikarang dan menjadi rumah kawasan industri seperti Jababeka, EJIP, MM2100, dan Delta Silicon. Banyak PT PMA, pabrik komponen otomotif dan elektronik, serta pemasoknya membutuhkan audit LK tahunan untuk induk perusahaan, kredit bank, tender vendor, dan laporan tahunan PT.",
        lk="Pemasok pabrik, perusahaan jasa logistik, dan kontraktor di Cikarang, Tambun, dan Cibitung sering diminta laporan keuangan yang rapi oleh pabrik pelanggan dan bank. Penyusunan laporan keuangan dikerjakan bulanan atau tahunan, siap untuk audit, kredit, dan SABH."),
    "kabupaten-magelang": dict(
        nama="Magelang", ibu="Mungkid", kota="magelang",
        audit="Kabupaten Magelang berpusat di Kota Mungkid, kawasan Candi Borobudur. Usaha wisata, penginapan, pertanian sayur di lereng Merapi dan Merbabu, serta koperasi dan BUMDes wisata sering membutuhkan audit LK untuk kredit bank, pertanggungjawaban dana, dan laporan tahunan PT.",
        lk="Homestay, restoran, dan agen wisata di sekitar Borobudur, serta pedagang hasil pertanian di Kabupaten Magelang, biasanya mulai dari catatan kas sederhana. Laporan keuangan disusun dari catatan itu supaya bisa dipakai mengajukan kredit dan melapor SABH."),
    "kabupaten-semarang": dict(
        nama="Semarang", ibu="Ungaran", kota="semarang",
        audit="Kabupaten Semarang berpusat di Ungaran, dengan pabrik garmen dan tekstil di Bawen, Bergas, dan Ungaran, kebun kopi, serta usaha wisata Bandungan. Pabrik orientasi ekspor dan pemasoknya biasanya butuh audit LK untuk pembeli luar negeri, kredit bank, dan laporan tahunan PT.",
        lk="Pemasok pabrik garmen, usaha transportasi, dan usaha wisata di Ungaran, Bawen, dan Bandungan sering diminta laporan keuangan oleh bank dan pabrik pelanggan. Penyusunan laporan keuangan dikerjakan sampai siap diaudit dan dilaporkan lewat SABH."),
    "kabupaten-pekalongan": dict(
        nama="Pekalongan", ibu="Kajen", kota="pekalongan",
        audit="Kabupaten Pekalongan beribu kota Kajen, dengan sentra batik dan konveksi di Wiradesa, Buaran, dan Kedungwuni. Pengusaha batik dan konveksi yang mulai memasok jaringan ritel atau mengajukan kredit besar biasanya diminta laporan keuangan yang diaudit KAP.",
        lk="Usaha batik dan konveksi rumahan di Kabupaten Pekalongan sering mencampur kas usaha dan kas keluarga. Laporan keuangan disusun dari mutasi rekening dan nota supaya stok kain, piutang toko, dan utang pemasok terlihat jelas oleh bank, lalu siap untuk SABH."),
    "kabupaten-tegal": dict(
        nama="Tegal", ibu="Slawi", kota="tegal",
        audit="Kabupaten Tegal beribu kota Slawi. Industri logam di Talang dan Adiwerna, industri teh, perdagangan, serta usaha wisata Guci membuat audit LK sering diminta untuk kredit investasi mesin, tender pemasok komponen, dan laporan tahunan PT.",
        lk="Bengkel dan pabrik komponen logam skala kecil sampai menengah di Kabupaten Tegal banyak yang memasok industri besar. Laporan keuangan yang tertib, termasuk persediaan bahan dan barang setengah jadi, dibutuhkan untuk kredit bank, kontrak pemasok, dan SABH."),
    "kabupaten-blitar": dict(
        nama="Blitar", ibu="Kanigoro", kota="blitar",
        audit="Kabupaten Blitar berpusat di Kanigoro dan dikenal sebagai sentra peternakan ayam petelur, perkebunan, dan perdagangan hasil bumi. Peternak skala besar, pabrik pakan, dan koperasi biasanya butuh audit LK untuk kredit modal kerja dan investasi kandang serta laporan tahunan PT.",
        lk="Peternakan ayam petelur dan usaha pakan di Kabupaten Blitar punya perputaran kas harian yang besar. Laporan keuangan disusun dengan pencatatan populasi ternak, pakan, dan penjualan telur supaya bisa dibaca bank, lalu siap untuk SABH."),
    "kabupaten-kediri": dict(
        nama="Kediri", ibu="Ngasem", kota="kediri",
        audit="Pusat pemerintahan Kabupaten Kediri ada di Ngasem. Perkebunan tebu, perdagangan hasil pertanian, lembaga kursus di Pare, dan usaha di sekitar Bandara Dhoho membuat audit LK sering diminta untuk kredit bank, yayasan dan lembaga pendidikan, serta laporan tahunan PT.",
        lk="Lembaga kursus bahasa di Pare, pedagang hasil pertanian, dan kontraktor di Kabupaten Kediri banyak yang mulai mengajukan kredit atau kemitraan. Laporan keuangan disusun dari catatan yang ada sampai siap dipakai bank, auditor, dan pelaporan SABH."),
    "kabupaten-malang": dict(
        nama="Malang", ibu="Kepanjen", kota="malang",
        audit="Kabupaten Malang beribu kota Kepanjen dan merupakan salah satu kabupaten terluas di Jawa Timur. Pabrik rokok, pabrik gula, perkebunan kopi Dampit, peternakan sapi perah, rumah sakit, dan usaha wisata pantai selatan membuat audit LK dibutuhkan untuk kredit bank, laporan tahunan PT, dan yayasan.",
        lk="Usaha di Kepanjen, Singosari, Lawang, Turen, dan Dampit banyak yang berupa toko pertanian, distributor, kontraktor, dan koperasi. Laporan keuangan disusun dari mutasi rekening dan nota sampai siap dipakai mengajukan kredit, diaudit, dan dilaporkan lewat SABH."),
    "kabupaten-probolinggo": dict(
        nama="Probolinggo", ibu="Kraksaan", kota="probolinggo",
        audit="Kabupaten Probolinggo beribu kota Kraksaan. Kawasan PLTU Paiton, pertanian bawang merah dan mangga, serta usaha wisata Bromo membuat audit LK sering diminta oleh kontraktor dan pemasok energi, pedagang hasil bumi, dan usaha penginapan untuk kredit bank dan laporan tahunan PT.",
        lk="Kontraktor dan pemasok jasa di sekitar Paiton, pedagang bawang merah, serta pengelola penginapan di jalur Bromo sering butuh laporan keuangan untuk tender dan kredit. Penyusunan dimulai dari catatan yang ada sampai siap diaudit dan dilaporkan lewat SABH."),
    "kabupaten-pasuruan": dict(
        nama="Pasuruan", ibu="Bangil", kota="pasuruan",
        audit="Pusat pemerintahan Kabupaten Pasuruan berada di wilayah Bangil. Kawasan industri PIER di Rembang, pabrik di koridor Pandaan, Beji, dan Gempol, serta sentra peternakan sapi perah di Nongkojajar membuat banyak PT PMA dan pemasok pabrik butuh audit LK tahunan, kredit bank, dan laporan tahunan PT.",
        lk="Pemasok pabrik di Pandaan, Gempol, dan Beji, perajin bordir Bangil, serta usaha transportasi di jalur Surabaya sampai Malang sering diminta laporan keuangan oleh pabrik pelanggan dan bank. Penyusunan laporan dikerjakan sampai siap diaudit dan dilaporkan lewat SABH."),
    "kabupaten-mojokerto": dict(
        nama="Mojokerto", ibu="Mojosari", kota="mojokerto",
        audit="Kabupaten Mojokerto beribu kota Mojosari. Kawasan Industri Ngoro, sentra alas kaki dan tas, serta perajin cor logam di sekitar Trowulan membuat audit LK sering diminta untuk induk perusahaan, kredit bank, tender pemasok, dan laporan tahunan PT.",
        lk="Produsen sepatu dan tas, perajin cor logam, serta pemasok pabrik di Ngoro dan Mojosari sering perlu laporan keuangan yang menunjukkan persediaan dan pesanan dengan jelas. Laporan disusun sampai siap dipakai bank, auditor, dan pelaporan SABH."),
    "kabupaten-madiun": dict(
        nama="Madiun", ibu="Mejayan", kota="madiun",
        audit="Pusat pemerintahan Kabupaten Madiun berada di Mejayan, Caruban. Pertanian padi, porang, dan perdagangan hasil bumi, serta kontraktor dan koperasi membuat audit LK paling sering diminta untuk kredit modal kerja, pertanggungjawaban dana, dan laporan tahunan PT.",
        lk="Pengepul dan pengolah porang, penggilingan padi, dan pedagang hasil bumi di Kabupaten Madiun umumnya bertransaksi tunai dan musiman. Laporan keuangan disusun dengan memperhitungkan musim panen supaya bank bisa membaca arus kas usaha, lalu siap untuk SABH."),
    "kabupaten-tangerang": dict(
        nama="Tangerang", ibu="Tigaraksa", kota="tangerang",
        audit="Kabupaten Tangerang berpusat di Tigaraksa, dengan kawasan industri di Cikupa, Balaraja, dan Pasar Kemis, serta kawasan properti di Pagedangan, Kelapa Dua, dan pesisir utara. PT PMA, pabrik, pengembang, dan pemasoknya biasanya butuh audit LK untuk kredit bank, induk perusahaan, dan laporan tahunan PT.",
        lk="Pemasok pabrik di Cikupa dan Balaraja, kontraktor perumahan, dan usaha ritel di Kabupaten Tangerang sering diminta laporan keuangan oleh bank dan pelanggan korporasi. Laporan disusun bulanan atau tahunan, siap diaudit dan dilaporkan lewat SABH."),
    "kabupaten-serang": dict(
        nama="Serang", ibu="Ciruas", kota="serang",
        audit="Pusat pemerintahan Kabupaten Serang berada di Ciruas. Kawasan industri Cikande dan sekitarnya menampung pabrik kimia, makanan, logam, dan alas kaki, banyak di antaranya PT PMA. Perusahaan dan pemasoknya biasanya butuh audit LK untuk induk perusahaan, kredit bank, dan laporan tahunan PT.",
        lk="Pemasok bahan dan jasa untuk pabrik di Cikande, Kibin, dan Kragilan, serta pedagang dan kontraktor di Kabupaten Serang, sering diminta laporan keuangan dalam proses vendor dan kredit. Laporan disusun sampai siap diaudit dan dilaporkan lewat SABH."),
    "kabupaten-bima": dict(
        nama="Bima", ibu="Woha", kota="bima",
        audit="Pusat pemerintahan Kabupaten Bima berada di Woha. Pertanian bawang merah dan jagung, tambak garam, peternakan, serta kontraktor dan koperasi membuat audit LK dibutuhkan untuk kredit bank, pertanggungjawaban dana, dan laporan tahunan PT. Pekerjaan berjalan jarak jauh dengan kunjungan terjadwal.",
        lk="Pedagang bawang merah dan jagung, pengusaha garam, dan kontraktor di Kabupaten Bima bertransaksi musiman dan banyak tunai. Laporan keuangan disusun dari catatan dan mutasi rekening supaya bisa dibaca bank, lalu siap untuk SABH. Data dikirim digital."),
    "kabupaten-kupang": dict(
        nama="Kupang", ibu="Oelamasi", kota="kupang",
        audit="Kabupaten Kupang beribu kota Oelamasi. Peternakan sapi, tambak garam, rumput laut, kontraktor, dan koperasi menjadi pengguna audit LK terbanyak, terutama untuk kredit bank, proyek pemerintah, dan laporan tahunan PT. Pekerjaan berjalan jarak jauh dengan kunjungan terjadwal.",
        lk="Usaha peternakan, perdagangan, dan kontraktor di Kabupaten Kupang sering butuh laporan keuangan saat mengikuti tender atau mengajukan kredit. Laporan disusun dari dokumen yang dikirim digital sampai siap diaudit dan dilaporkan lewat SABH."),
    "kabupaten-gorontalo": dict(
        nama="Gorontalo", ibu="Limboto", kota="gorontalo",
        audit="Kabupaten Gorontalo beribu kota Limboto. Pertanian jagung, perkebunan tebu dan pabrik gula, perdagangan hasil bumi, serta kontraktor dan koperasi membutuhkan audit LK untuk kredit bank, proyek pemerintah, dan laporan tahunan PT. Pekerjaan berjalan jarak jauh dengan kunjungan terjadwal.",
        lk="Pedagang jagung, pengusaha penggilingan, dan kontraktor di Kabupaten Gorontalo sering butuh laporan keuangan untuk tender dan kredit. Laporan disusun dari dokumen yang dikirim digital sampai siap diaudit dan dilaporkan lewat SABH."),
    "kabupaten-sorong": dict(
        nama="Sorong", ibu="Aimas", kota="sorong",
        audit="Kabupaten Sorong beribu kota Aimas, kini masuk Provinsi Papua Barat Daya. Kawasan Ekonomi Khusus Sorong, kegiatan migas, logistik, dan kontraktor membuat audit LK dibutuhkan untuk tender, kredit bank, mitra migas, dan laporan tahunan PT. Pekerjaan berjalan jarak jauh dengan kunjungan terjadwal.",
        lk="Kontraktor, pemasok logistik, dan usaha perdagangan di Aimas dan sekitar KEK Sorong sering diminta laporan keuangan oleh pemberi kerja dan bank. Laporan disusun dari dokumen yang dikirim digital sampai siap diaudit dan dilaporkan lewat SABH."),
    "kabupaten-jayapura": dict(
        nama="Jayapura", ibu="Sentani", kota="jayapura",
        audit="Kabupaten Jayapura beribu kota Sentani, lokasi bandara utama Papua. Kontraktor, usaha logistik dan penerbangan perintis, perkebunan, koperasi, dan yayasan membutuhkan audit LK untuk kredit bank, proyek pemerintah, dana otonomi khusus, dan laporan tahunan PT.",
        lk="Kontraktor, pemasok logistik, dan usaha perdagangan di Sentani dan sekitarnya sering butuh laporan keuangan untuk tender dan kredit. Laporan disusun dari dokumen yang dikirim digital sampai siap diaudit dan dilaporkan lewat SABH."),
}

# Provinsi baru (pemekaran 2022) yang belum punya halaman audit dan LK
P = {
    "provinsi-papua-pegunungan": dict(
        nama="Papua Pegunungan", ibu="Wamena", template="provinsi-papua-selatan",
        audit="Provinsi Papua Pegunungan beribu kota Wamena di Kabupaten Jayawijaya, terdiri dari delapan kabupaten di wilayah pegunungan tengah. Hampir semua barang masuk lewat udara, sehingga kontraktor, usaha logistik, koperasi, BUMD, dan yayasan yang mengelola dana pemerintah atau otonomi khusus paling sering membutuhkan audit LK. Pekerjaan berjalan jarak jauh dengan kunjungan terjadwal.",
        lk="Kontraktor, pemasok logistik udara, koperasi kopi Wamena, dan BUMD di Papua Pegunungan sering harus menyerahkan laporan keuangan untuk tender, kredit, dan pertanggungjawaban dana. Laporan disusun dari dokumen yang dikirim digital sampai siap diaudit dan dilaporkan lewat SABH."),
}
