# -*- coding: utf-8 -*-
"""26 Des 2026 siang: POJK 25/2026 mencabut VIII.G.7 (berlaku 2 Des 2026). Artikel, studi kasus, dan kalkulator US diperbarui;
bagian POJK 25 di dua halaman PSAK 118 FA; janji "template gratis" yang tidak benar dibetulkan; judul audit yang terpotong diperpendek.
Tanpa URL baru. Idempoten, --dry. Jalankan sesudah fa_rapi3_20261226.py, sebelum fa_bahasa_20261224.py.
Sumber: naskah POJK 25/2026 (peraturan.go.id) dan siaran pers OJK 21 Des 2026. Pedoman pelaksana (PADK) belum terbit per 26 Des 2026."""
import re, os, sys
R = os.path.dirname(os.path.abspath(__file__)) + "/out/"; DRY = "--dry" in sys.argv; kena = 0
rd = lambda p: open(R + p, encoding="utf-8").read()


def tulis(p, a, b):
    global kena
    if a != b:
        kena += 1; print("ubah", p)
        if not DRY: open(R + p, "w", encoding="utf-8").write(b)


def g(t, a, b, semua=True):
    if a not in t:
        assert b in t or (b == "" ), ("tidak ketemu", a[:90]); return t
    return t.replace(a, b) if semua else t.replace(a, b, 1)


def blok(t, nama, isi, sebelum):
    a, z = "<!--%s-->" % nama, "<!--/%s-->" % nama
    if a in t: return t[:t.index(a)] + a + isi + z + t[t.index(z) + len(z):]
    assert sebelum in t, sebelum; return t.replace(sebelum, a + isi + z + sebelum, 1)


# garis waktu; warna mengikuti situs
def garis(ac, bg, ln, tx, mu):
    return """<style>.pj25{border:1px solid %(ln)s;border-radius:14px;background:%(bg)s;color:%(tx)s;padding:20px 18px;margin:20px 0}.pj25 figcaption{font-weight:600;font-size:17px;margin-bottom:18px}.pj25 ol{list-style:none!important;margin:0!important;padding:0!important;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 18px}.pj25 li{position:relative;margin:0!important;padding:26px 0 0!important;font-size:15px;line-height:1.5}.pj25 li:before{content:"";position:absolute;left:0;top:4px;width:12px;height:12px;border-radius:50%%;background:%(ac)s;z-index:1}.pj25 li:after{content:"";position:absolute;left:12px;right:-18px;top:9px;height:2px;background:linear-gradient(90deg,transparent,%(ac)s,transparent) 0 0/40%% 100%% no-repeat,%(ln)s;animation:pj25 3s linear infinite}.pj25 li:last-child:after{display:none}@keyframes pj25{from{background-position:-70%% 0,0 0}to{background-position:170%% 0,0 0}}.pj25 b{display:block;font-weight:600}.pj25 li span{color:%(mu)s}@media(max-width:640px){.pj25 ol{grid-template-columns:minmax(0,1fr)}.pj25 li{padding:0 0 18px 26px!important}.pj25 li:last-child{padding-bottom:0!important}.pj25 li:after{left:5px;right:auto;top:16px;bottom:-4px;width:2px;height:auto;background:%(ln)s;animation:none}}@media(prefers-reduced-motion:reduce){.pj25 li:after{animation:none}}</style>""" % dict(ac=ac, bg=bg, ln=ln, tx=tx, mu=mu) + \
        '<figure class="pj25"><figcaption>Laporan Keuangan Emiten: Aturan Mana yang Dipakai</figcaption><ol><li><b>2 Desember 2026</b><span>POJK 25/2026 berlaku dan mencabut VIII.G.7.</span></li><li><b>Tahun buku mulai sebelum 1 Januari 2027</b><span>Masih disusun menurut VIII.G.7, termasuk laporan tahun buku 2026.</span></li><li><b>Tahun buku mulai 1 Januari 2027</b><span>Mengikuti pedoman baru dari OJK. Per 26 Desember 2026 pedomannya belum terbit.</span></li></ol></figure>'


US = garis("#0F7B63", "#f3f9f6", "#cfe0d9", "#10261f", "#3f5650"); FA = garis("#E9B949", "#141414", "#4a4a4a", "#fff", "#cfcfcf")

# 1. artikel VIII.G.7 di US
p = "updatesak/artikel/peraturan-viii-g7-penyajian-laporan-keuangan-emiten/index.html"; a = t = rd(p)
H0, H1 = "Peraturan VIII.G.7: Ringkasan Kewajiban Penyajian dan Pengungkapan Laporan Keuangan Emiten", "Peraturan VIII.G.7 Dicabut POJK 25/2026: Isi, Batas Materialitas, dan Masa Transisinya"
L0 = "Ringkasan Peraturan Bapepam-LK Nomor VIII.G.7 (KEP-347/BL/2012) untuk emiten dan calon emiten: batas materialitas 5% dan 10%, pihak berelasi 0,5% modal disetor dan Rp1 miliar, isi Catatan 1, dan hubungannya dengan PSAK terkini."
L1 = "VIII.G.7 dicabut POJK 25/2026 sejak 2 Desember 2026, tetapi masih dipakai untuk tahun buku yang dimulai sebelum 1 Januari 2027. Ini masa transisinya, batas materialitas 5% dan 10%, dan batas pihak berelasi."
D0 = "Ringkasan Peraturan Bapepam-LK Nomor VIII.G.7 (KEP-347/BL/2012) untuk emiten dan calon emiten: batas materialitas 5% dan 10%."
D1 = "VIII.G.7 dicabut POJK 25/2026, tetapi tetap dipakai untuk tahun buku sebelum 2027. Masa transisi, batas materialitas 5% dan 10%, dan pihak berelasi."
Q0 = "Peraturan VIII.G.7 dalam Keputusan Ketua Bapepam-LK KEP-347/BL/2012 masih menjadi pedoman penyajian laporan keuangan emiten. Ketentuan A.4 mengatur bahwa bila SAK berubah, emiten mengikuti SAK terkini sepanjang tidak dinyatakan lain oleh regulator."
Q1 = "Sudah dicabut oleh POJK 25 Tahun 2026 yang berlaku 2 Desember 2026. Namun laporan keuangan emiten untuk tahun buku yang dimulai sebelum 1 Januari 2027, termasuk tahun buku 2026, tetap mengacu ke VIII.G.7. Tahun buku yang dimulai 1 Januari 2027 mengikuti pedoman baru dari OJK."
for x, y in [("<title>Peraturan VIII.G.7: Penyajian Laporan Keuangan Emiten</title>", "<title>Peraturan VIII.G.7 Dicabut POJK 25/2026: Masa Transisi Emiten</title>"), (H0, H1), (L0, L1), (D0, D1), (Q0, Q1),
             ("Diperbarui 27 Oktober 2026", "Diperbarui 26 Desember 2026"), ('"dateModified": "2026-11-09"', '"dateModified": "2026-12-26"'),
             ("adalah pedoman penyajian dan pengungkapan laporan keuangan emiten dan perusahaan publik.</p>", "sudah dicabut POJK 25 Tahun 2026 per 2 Desember 2026. Untuk tahun buku yang dimulai sebelum 1 Januari 2027, emiten dan perusahaan publik tetap memakainya.</p>"),
             ("Peraturan ini berlaku untuk laporan keuangan yang berakhir pada atau setelah 31 Desember 2012. Isinya", "Peraturan ini mulai dipakai untuk laporan keuangan yang berakhir pada atau setelah 31 Desember 2012. Isinya"),
             ("tetapi calon emiten sebaiknya menerapkannya sejak laporan keuangan yang akan dipakai untuk pernyataan pendaftaran.", "tetapi calon emiten sebaiknya menerapkannya untuk laporan tahun buku 2026 yang akan dipakai dalam pernyataan pendaftaran, lalu menyiapkan format baru untuk 2027.")]: t = g(t, x, y)
t = blok(t, "pj25", US + '<details class="lp24"><summary>Apa lagi yang diatur POJK 25/2026</summary><div class="isi"><ul><li>Menyatukan ketentuan akuntansi bagi emiten atau perusahaan publik, perusahaan efek, produk Kontrak Investasi Kolektif, dan entitas lain di pasar modal, keuangan derivatif, dan bursa karbon.</li><li>Ikut dicabut: Peraturan IX.L.1 tentang kuasi reorganisasi, POJK 33/POJK.04/2020, dan POJK 20/POJK.04/2021.</li><li>Pedoman perlakuan akuntansinya akan ditetapkan OJK lewat Peraturan Anggota Dewan Komisioner (PADK).</li></ul><p>Pada tanggal yang sama, 1 Januari 2027, <a href="/psak/118/">PSAK 118</a> juga mulai berlaku. Sumber: naskah POJK 25/2026 dan siaran pers OJK 21 Desember 2026.</p></div></details>', '<details class="lp24"><summary>Daftar isi</summary>')
tulis(p, a, t)
# 2. studi kasus
p = "updatesak/materi/calon-emiten-viii-g7-materialitas-pihak-berelasi/index.html"; a = t = rd(p)
t = blok(t, "pj25", '<p style="border:1px solid #cfe0d9;border-radius:12px;background:#f3f9f6;padding:14px 16px;margin:18px 0"><b>Pembaruan 26 Desember 2026.</b> VIII.G.7 sudah dicabut POJK 25/2026, tetapi kasus ini tetap berlaku karena memakai laporan 31 Desember 2026. Tahun buku 2027 memakai <a href="/artikel/peraturan-viii-g7-penyajian-laporan-keuangan-emiten/">pedoman baru OJK</a>.</p>', "<h2>Fakta Kasus</h2>")
t = g(t, "Ingat ketentuan A.4: bila SAK berubah, ikuti SAK terkini, termasuk PSAK 118 mulai 2027.", "Mulai tahun buku 2027, siapkan dua perubahan sekaligus: PSAK 118 dan pedoman baru OJK pengganti VIII.G.7.")
tulis(p, a, t)
# 3. eksplor, materi, llms
for p in ("updatesak/eksplor/index.html", "updatesak/llms.txt"):
    a = t = rd(p); t = g(t, H0, H1); t = re.sub(re.escape(L0[:60]) + r'[^<\n]*', L1 if p.endswith("txt") else "VIII.G.7 dicabut POJK 25/2026, tetapi masih dipakai untuk tahun buku yang dimulai sebelum 1 Januari 2027…", t); tulis(p, a, t)
p = "updatesak/materi/index.html"; a = t = rd(p)
t = g(t, "Daftar periksa Peraturan Bapepam-LK VIII.G.7: ketentuan umum,", "Daftar periksa Peraturan Bapepam-LK VIII.G.7, dipakai sampai laporan tahun buku 2026: ketentuan umum,"); tulis(p, a, t)
# 4. kalkulator
p = "updatesak/js/app.js"; a = t = rd(p)
t = g(t, "emiten mengikuti SAK terkini, termasuk PSAK 118 mulai 2027. Pelajari", "emiten mengikuti SAK terkini. VIII.G.7 sudah dicabut POJK 25/2026 dan hanya dipakai untuk tahun buku yang dimulai sebelum 1 Januari 2027; sesudahnya mengikuti pedoman baru OJK. Pelajari"); tulis(p, a, t)
import glob
for f in glob.glob(R + "updatesak/**/*.html", recursive=True):
    a = open(f, encoding="utf-8").read(); tulis(f[len(R):], a, a.replace("/js/app.js?v=20261226\"", "/js/app.js?v=20261226b\""))
# 5. dua halaman PSAK 118 di FA
ISI = FA + '<details class="lp24"><summary>Lihat rinciannya</summary><div class="isi"><p>POJK 25 Tahun 2026 menyatukan ketentuan akuntansi di pasar modal. Bagi emiten dan perusahaan publik, tanggalnya bertemu dengan PSAK 118: tahun buku yang dimulai 1 Januari 2027 memakai PSAK 118 dan pedoman baru OJK sekaligus.</p><ul><li><b>Laporan 2026:</b> tetap VIII.G.7, sambil menyiapkan angka pembanding menurut PSAK 118.</li><li><b>Calon emiten:</b> cek tahun buku mana yang masuk prospektus, karena aturannya bisa berbeda antar tahun.</li><li><b>Anak usaha emiten:</b> format pelaporan ke induk perlu disesuaikan sebelum tutup buku pertama 2027.</li></ul><p>Pedoman pelaksananya belum terbit per 26 Desember 2026, jadi format rinci khusus emiten belum bisa dipastikan. Sumber: naskah POJK 25/2026 dan siaran pers OJK 21 Desember 2026.</p></div></details>'
J = "POJK 25/2026: Emiten Berganti Aturan di Tanggal yang Sama"
p = "faindonesia/artikel/panduan-implementasi-psak-118/index.html"; a = t = rd(p)
t = blok(t, "pj25", '<h2 id="pojk-25-2026-emiten">%s</h2>' % J + ISI, '<h2 id="standar-lain-yang-ikut-berubah-di-2027">')
li = '<li><a href="#pojk-25-2026-emiten">%s</a></li>' % J
if li not in t: t = g(t, '<li><a href="#standar-lain-yang-ikut-berubah-di-2027">', li + '<li><a href="#standar-lain-yang-ikut-berubah-di-2027">'); t = t.replace("Lihat Semua (9)", "Lihat Semua (10)")
for x, y in [("lengkap dengan <b>panduan PDF dan template Excel PSAK 118</b> yang bisa di-download gratis.", "dilanjutkan dengan <b>PSAK 118 Studio</b> untuk panduan PDF dan template Excel."), ("Lihat PSAK 118 Studio (Rp49.000)", "Lihat PSAK 118 Studio"),
             ("Gratis. Ganti sel kuning dengan data perusahaan Anda, angka lain berupa formula.", "Template Excel ada di dalam paket PSAK 118 Studio. Ganti sel kuning dengan data perusahaan Anda, angka lain berupa formula. Konversi laba rugi di browser bisa dicoba gratis."), ('"dateModified": "2026-10-15T09:00:00+07:00"', '"dateModified": "2026-12-26T13:30:00+07:00"'), ("15 Oktober 2026 · 7 menit baca", "Diperbarui 26 Desember 2026 · 7 menit baca")]: t = g(t, x, y)
tulis(p, a, t)
p = "faindonesia/jasa-implementasi-psak-118/index.html"; a = t = rd(p)
t = blok(t, "pj25", '<h2 id="pojk-25-2026-emiten">%s</h2>' % J + ISI, '<h2 id="ruang-lingkup-pendampingan">')
li2 = '<li><a href="#ruang-lingkup-pendampingan">'
if li not in t: t = g(t, li2, li + li2); t = t.replace("Lihat Semua (7)", "Lihat Semua (8)")
tulis(p, a, t)
# 6. judul audit yang terpotong di hasil Google (hanya <title>)
JD = {"cariakuntan/artikel/audit-laporan-keuangan-cv-dan-pt-kecil": "Audit untuk CV dan PT Kecil: Kapan Perlu, Kapan Cukup Kompilasi",
      "cariakuntan/artikel/jasa-audit-laporan-keuangan-cara-memilih-kap": "Jasa Audit Laporan Keuangan: Cara Memilih KAP dan Alurnya",
      "cariakuntan/artikel/audit-dengan-kap-luar-kota-daring-dan-lapangan": "Audit dengan KAP Luar Kota: Yang Bisa Daring, yang Harus Hadir",
      "cariakuntan/artikel/kap-terdaftar-ojk-kapan-wajib": "KAP Terdaftar OJK: Kapan Wajib Dipakai untuk IPO dan Bank",
      "cariakuntan/artikel/apakah-perusahaan-pma-wajib-audit-kewajiban-pelaporan": "Apakah Perusahaan PMA Wajib Diaudit? Ini Kewajiban Laporannya",
      "cariakuntan/artikel/agreed-upon-procedures-aup-beda-dengan-audit": "Agreed-Upon Procedures (AUP): Beda dengan Audit, Kapan Dipakai",
      "cariakuntan/artikel/pembukuan-tertinggal-menyusun-ulang-dan-siap-audit": "Pembukuan Tertinggal 2-3 Tahun: Cara Menyusun Ulang, Siap Audit",
      "cariakuntan/artikel/kap-big-4-vs-kap-lokal-mana-yang-dibutuhkan": "KAP Big 4 vs KAP Lokal: Mana yang Dibutuhkan Perusahaan Anda",
      "cariakuntan/artikel/laporan-keuangan-kontraktor-sbu-tender-kredit-kontrak": "Laporan Keuangan Kontraktor untuk SBU, Tender, dan Kredit",
      "cariakuntan/cek-izin": "Cek Izin KAP, KJA, KJPP, Konsultan Pajak, dan Penilai Publik", "cariakuntan/layanan/kap": "Kantor Akuntan Publik (KAP) dan Jasa Audit di 113 Kota", "cariakuntan/layanan/kja": "Kantor Jasa Akuntansi (KJA) dan Jasa Pembukuan di 113 Kota",
      "faindonesia/laporan-tahunan-pt": "Jasa Laporan Tahunan PT: Akta Notaris dan SABH, Permenkum 49/2025", "faindonesia/artikel/biaya-jasa-penyusunan-laporan-keuangan": "Biaya Jasa Penyusunan Laporan Keuangan 2026 dan Cara Hitungnya",
      "faindonesia/en/statutory-audit-indonesia": "Statutory Audit for PT PMA in Indonesia: Audit and Annual Report"}
for k, v in JD.items():
    assert len(v) <= 67; p = k + "/index.html"; a = rd(p); tulis(p, a, re.sub(r"<title>[^<]*</title>", lambda m: "<title>%s</title>" % v, a, count=1))
# 7. lastmod
for s, h, U in (("faindonesia", "faindonesia.co.id", ["/artikel/panduan-implementasi-psak-118/", "/jasa-implementasi-psak-118/"]), ("updatesak", "us.faindonesia.co.id", ["/artikel/peraturan-viii-g7-penyajian-laporan-keuangan-emiten/", "/materi/calon-emiten-viii-g7-materialitas-pihak-berelasi/"])):
    p = s + "/sitemap.xml"; a = t = rd(p)
    for u in U: t = re.sub(r"(<loc>https://%s%s</loc>\s*<lastmod>)[^<]*" % (re.escape(h), re.escape(u)), r"\g<1>2026-12-26", t)
    tulis(p, a, t)
print("berubah", kena)
