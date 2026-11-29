#!/usr/bin/env python3
"""Halaman jual PSAK 118 Studio (/psak-118-studio/) + tautan internal.

Idempoten. Mengedit sumber v58 dan out/ sekaligus:
- membuat /psak-118-studio/index.html dari template /jasa-implementasi-psak-118/ (header, footer, skrip situs tetap)
- gambar di img/psak118-studio/ (disalin dari tools/psak118-studio/img/)
- kartu /buku/, artikel panduan PSAK 118, /jasa-implementasi-psak-118/, /cek-psak-118/ menaut ke halaman baru
- sitemap.xml dan llms.txt
Jalankan: python3 fa_psak118_studio_page_20261129.py [--dry]
"""
import json, os, re, shutil, sys

DRY = "--dry" in sys.argv
ROOT = os.path.dirname(os.path.abspath(__file__))
TREES = [os.path.join(ROOT, "out/faindonesia"), os.path.join(ROOT, "FA-Indonesia_Website_SIAP-UPLOAD-v58")]
SLUG = "psak-118-studio"
URL = "https://faindonesia.co.id/psak-118-studio/"
BUY = "/bayar/?produk=psak118-kit"
PRICE = "49000"
PRICE_TXT = "Rp49.000"
IMG_SRC = os.path.join(ROOT, "tools/psak118-studio/img")
TODAY = "2026-11-29"

TITLE = "PSAK 118 Studio: Aplikasi Implementasi PSAK 118 (IFRS 18) | FA Indonesia"
DESC = ("Aplikasi PSAK 118 untuk tim keuangan: klasifikasi akun otomatis, laba rugi format baru, "
        "rekonsiliasi transisi 2026, MPM, dan draf CALK. Rp49.000.")
WA = ("https://wa.me/6282245260121?text=Halo%20Pak%20Ananta%2C%20saya%20ingin%20bertanya%20tentang%20"
      "PSAK%20118%20Studio.")

SHOTS = [
    ("ringkas", "Ringkasan dampak", "Laba operasi baru, selisih terhadap laba usaha lama, jembatan per akun, dan temuan yang perlu ditindaklanjuti."),
    ("akun", "Klasifikasi akun dengan alasan", "Setiap akun diberi kategori, sifat beban, dan fungsi, lengkap dengan alasan dan rujukan paragraf PSAK 118."),
    ("lr", "Laba rugi format PSAK 118", "Kategori operasi, investasi, pendanaan, dan pajak, dengan subtotal wajib dan komparatif yang disajikan kembali."),
    ("rekon", "Rekonsiliasi transisi", "Tiap pos PSAK 201 komparatif dipecah ke kategori baru, lengkap dengan cek selisih nol."),
    ("mpm", "Uji dan rekonsiliasi MPM", "EBITDA disesuaikan atau laba normalisasi diuji, direkonsiliasi ke subtotal terdekat, dengan efek pajak dan KNP."),
    ("siap", "Kesiapan dan roadmap", "20 butir gap assessment berbobot dampak dan roadmap 12 aktivitas sampai laporan keuangan pertama terbit."),
    ("calk", "Draf catatan atas laporan keuangan", "Teks dan tabel catatan penerapan PSAK 118 tersusun dari data Anda, siap disalin ke Word."),
    ("sifat", "Beban berdasarkan sifat", "Penyusutan, amortisasi, imbalan kerja, dan penurunan nilai per pos fungsi, untuk pengungkapan paragraf 83."),
]

FAQ = [
    ("Apa bedanya PSAK 118 Studio dengan template Excel PSAK 118?",
     "Template Excel memberi kolom kosong yang harus Anda isi dan putuskan sendiri. PSAK 118 Studio membaca daftar akun Anda, mengusulkan kategori tiap akun beserta alasannya, lalu menyusun laba rugi, rekonsiliasi transisi, MPM, beban per sifat, dan draf CALK secara otomatis. Template Excel tetap disertakan dalam paket."),
    ("Apakah perlu install atau koneksi internet?",
     "Tidak perlu install. Aplikasi berupa satu file yang dibuka di browser (Chrome, Edge, Safari, atau Firefox) dan tetap jalan tanpa internet setelah diunduh."),
    ("Apakah data laporan keuangan saya dikirim ke server?",
     "Tidak. Seluruh perhitungan berjalan di browser Anda. Data tersimpan di perangkat Anda dan bisa disimpan sebagai file proyek untuk dilanjutkan atau dikirim ke rekan kerja."),
    ("Data apa yang perlu disiapkan?",
     "Laba rugi atau neraca saldo akun laba rugi dua tahun (tahun berjalan dan komparatif) dari Excel atau sistem akuntansi. Cukup salin kolom kode, nama akun, dan saldo, lalu tempel ke aplikasi. CSV juga bisa."),
    ("Apakah hasil klasifikasinya pasti benar?",
     "Klasifikasi adalah usulan berbasis aturan PSAK 118, dengan alasan dan rujukan paragraf di setiap akun. Akun yang butuh pertimbangan, misalnya pajak final, selisih kurs gabungan, atau derivatif, diberi tanda. Keputusan akhir tetap pada penyusun laporan keuangan, dan setiap kolom bisa Anda ubah."),
    ("Bisa dipakai untuk perusahaan pembiayaan atau investasi?",
     "Bisa. Di tab Profil Anda memilih aktivitas bisnis utama: umum, pemberian pembiayaan kepada pelanggan, investasi pada aset, atau keduanya. Klasifikasi bunga, dividen, dan imbal hasil investasi menyesuaikan pilihan tersebut. Contoh multifinance tersedia di dalam aplikasi."),
    ("Bagaimana cara membeli dan menerima file?",
     "Bayar online lewat halaman pembayaran FA Indonesia (QRIS, e-wallet, virtual account). Setelah pembayaran lunas, tombol unduh untuk aplikasi, toolkit Excel, dan panduan PDF langsung muncul. Konsultasi WhatsApp dengan Ananta, CPA termasuk dalam pembelian."),
    ("Kalau butuh dikerjakan penuh oleh konsultan?",
     "FA Indonesia juga menyediakan jasa implementasi PSAK 118: gap assessment, mapping akun, kebijakan akuntansi, laporan proforma, sampai paket diskusi dengan auditor. Hasil PSAK 118 Studio bisa langsung jadi titik awal pendampingan."),
]

CSS = """<style id="s118-css">
.s118{--s1:#1E1E1E;--s2:#242424;--ln:#2F2F2F;--mu:#A8A8A8}
.s118 .hero118{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(28px,4vw,56px);align-items:center}
@media(max-width:920px){.s118 .hero118{grid-template-columns:1fr}}
.s118 h1{font-size:clamp(34px,4.6vw,58px);line-height:1.08;margin:.25em 0 .45em;letter-spacing:-.02em}
.s118 .lede118{font-size:18px;line-height:1.65;color:#D6D6D6;max-width:34em;margin:0 0 22px}
.s118 .price118{display:flex;align-items:baseline;gap:12px;margin:0 0 18px}
.s118 .price118 b{font-size:clamp(30px,3vw,38px);font-weight:600;letter-spacing:-.01em}
.s118 .price118 span{color:var(--mu);font-size:14px}
.s118 .cta118{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 22px}
.s118 .trust118{list-style:none;padding:0;margin:0;display:grid;gap:8px;color:#CFCFCF;font-size:14.5px}
.s118 .trust118 li{padding-left:26px;position:relative}
.s118 .trust118 li:before{content:"";position:absolute;left:0;top:.45em;width:14px;height:8px;border-left:2px solid #fff;border-bottom:2px solid #fff;transform:rotate(-45deg)}
.s118 .frame118{border:1px solid #3A3A3A;border-radius:14px;overflow:hidden;background:#0f0f0f;box-shadow:0 30px 80px rgba(0,0,0,.55)}
.s118 .frame118 .bar{display:flex;gap:6px;padding:10px 12px;border-bottom:1px solid #2a2a2a;background:#141414}
.s118 .frame118 .bar i{width:10px;height:10px;border-radius:50%;background:#3a3a3a;display:block}
.s118 .frame118 img{display:block;width:100%;height:auto}
.s118 .sec118{margin-top:clamp(64px,8vw,104px)}
.s118 .sec118>h2{font-size:clamp(26px,3vw,38px);line-height:1.15;margin:0 0 12px;letter-spacing:-.01em}
.s118 .sec118>p.sub{color:var(--mu);max-width:46em;margin:0 0 26px;font-size:16px;line-height:1.65}
.s118 .vs118{display:grid;grid-template-columns:1fr 1fr;border:1px solid var(--ln);border-radius:14px;overflow:hidden}
.s118 .vs118>div{padding:22px 24px}.s118 .vs118>div+div{background:var(--s1);border-left:1px solid var(--ln)}
.s118 .vs118 h3{font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:var(--mu);margin:0 0 14px;font-weight:500}
.s118 .vs118>div+div h3{color:#fff}
.s118 .vs118 ul{margin:0;padding-left:18px;display:grid;gap:9px;line-height:1.55;font-size:15px}
.s118 .vs118>div:first-child li{color:#9a9a9a}
@media(max-width:760px){.s118 .vs118{grid-template-columns:1fr}.s118 .vs118>div+div{border-left:0;border-top:1px solid var(--ln)}}
.s118 .gal118{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
@media(max-width:760px){.s118 .gal118{grid-template-columns:1fr}}
.s118 .gal118 figure{margin:0;background:var(--s1);border:1px solid var(--ln);border-radius:14px;overflow:hidden}
.s118 .gal118 a{display:block;border-bottom:1px solid var(--ln)}
.s118 .gal118 img{display:block;width:100%;height:auto;transition:transform .4s cubic-bezier(.2,.7,.2,1)}
.s118 .gal118 a:hover img{transform:scale(1.02)}
.s118 .gal118 figcaption{padding:16px 18px 18px;font-size:14.5px;line-height:1.55;color:#CFCFCF}
.s118 .gal118 figcaption b{display:block;color:#fff;font-size:16px;font-weight:600;margin-bottom:4px}
.s118 .feat118{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--ln);border:1px solid var(--ln);border-radius:14px;overflow:hidden}
@media(max-width:900px){.s118 .feat118{grid-template-columns:1fr 1fr}}@media(max-width:600px){.s118 .feat118{grid-template-columns:1fr}}
.s118 .feat118>div{background:#171717;padding:20px 20px 22px}
.s118 .feat118 b{display:block;font-size:15.5px;font-weight:600;margin-bottom:6px}
.s118 .feat118 p{margin:0;color:var(--mu);font-size:14px;line-height:1.6}
.s118 .feat118 .k{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#8C8C8C;margin-bottom:10px;display:block}
.s118 .ind118{display:flex;flex-wrap:wrap;gap:10px;margin:0;padding:0;list-style:none}
.s118 .ind118 li{border:1px solid #3a3a3a;border-radius:999px;padding:9px 16px;font-size:14.5px;background:var(--s1)}
.s118 .pack118{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:22px;align-items:start}
@media(max-width:860px){.s118 .pack118{grid-template-columns:1fr}}
.s118 .pack118 ol{margin:0;padding:0;list-style:none;display:grid;gap:12px;counter-reset:p}
.s118 .pack118 ol li{border:1px solid var(--ln);border-radius:12px;padding:16px 18px 16px 58px;position:relative;background:var(--s1);line-height:1.55;font-size:15px;color:#D0D0D0}
.s118 .pack118 ol li b{color:#fff;display:block;font-weight:600}
.s118 .pack118 ol li:before{counter-increment:p;content:counter(p);position:absolute;left:18px;top:16px;width:26px;height:26px;border-radius:50%;background:#fff;color:#171717;font-weight:600;font-size:13px;display:grid;place-items:center}
.s118 .buy118{border:1px solid #fff;border-radius:16px;padding:26px 24px;background:linear-gradient(180deg,#222 0%,#171717 100%);position:sticky;top:90px}
.s118 .buy118 .t1{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--mu)}
.s118 .buy118 .p{font-size:44px;font-weight:600;letter-spacing:-.02em;margin:6px 0 2px}
.s118 .buy118 .n{color:var(--mu);font-size:13.5px;margin:0 0 18px;line-height:1.55}
.s118 .buy118 .btn{width:100%;justify-content:center}
.s118 .buy118 ul{list-style:none;padding:0;margin:18px 0 0;display:grid;gap:7px;font-size:13.5px;color:#CFCFCF}
.s118 .buy118 ul li:before{content:"\\2713";margin-right:8px;color:#fff}
.s118 .steps118{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;counter-reset:s}
@media(max-width:900px){.s118 .steps118{grid-template-columns:1fr 1fr}}@media(max-width:560px){.s118 .steps118{grid-template-columns:1fr}}
.s118 .steps118 li{border-top:2px solid #fff;padding-top:16px;font-size:14.5px;line-height:1.6;color:#CFCFCF}
.s118 .steps118 li:before{counter-increment:s;content:"0" counter(s);display:block;font-size:13px;letter-spacing:.12em;color:var(--mu);margin-bottom:8px}
.s118 .steps118 b{display:block;color:#fff;font-size:16px;font-weight:600;margin-bottom:4px}
.s118 .rules118{columns:2;column-gap:36px;padding-left:18px;margin:0}
.s118 .rules118 li{break-inside:avoid;margin:0 0 12px;line-height:1.6;font-size:15px;color:#D0D0D0}
.s118 .rules118 li b{color:#fff}
@media(max-width:760px){.s118 .rules118{columns:1}}
.s118 .faq118 details{border-bottom:1px solid var(--ln)}
.s118 .faq118 summary{list-style:none;cursor:pointer;padding:18px 40px 18px 0;position:relative;font-weight:600;font-size:16px;line-height:1.45}
.s118 .faq118 summary::-webkit-details-marker{display:none}
.s118 .faq118 summary:after{content:"+";position:absolute;right:6px;top:14px;font-size:24px;font-weight:300;transition:transform .25s}
.s118 .faq118 details[open] summary:after{transform:rotate(45deg)}
.s118 .faq118 details p{margin:0 0 18px;color:#CFCFCF;line-height:1.7;font-size:15px;max-width:52em}
.s118 .end118{border:1px solid var(--ln);border-radius:16px;padding:clamp(26px,4vw,44px);background:var(--s1);display:grid;grid-template-columns:minmax(0,1.4fr) auto;gap:22px;align-items:center}
@media(max-width:760px){.s118 .end118{grid-template-columns:1fr}}
.s118 .end118 h2{font-size:clamp(24px,2.6vw,32px);margin:0 0 8px;line-height:1.2}
.s118 .end118 p{margin:0;color:var(--mu);line-height:1.6}
.s118 .rel118{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
@media(max-width:760px){.s118 .rel118{grid-template-columns:1fr}}
.s118 .rel118 a{display:block;border:1px solid var(--ln);border-radius:12px;padding:16px 18px;text-decoration:none;color:#fff;height:100%}
.s118 .rel118 a:hover{border-color:#fff}
.s118 .rel118 span{display:block;color:var(--mu);font-size:13.5px;margin-top:4px;line-height:1.5}
.s118 .crumb118{font-size:13px;color:var(--mu);margin:0 0 6px}.s118 .crumb118 a{color:var(--mu);text-decoration:none}.s118 .crumb118 a:hover{color:#fff}
.s118 .disc118{color:#8C8C8C;font-size:13px;line-height:1.6;margin-top:28px;max-width:60em}
</style>"""


def esc(t):
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def main_html():
    gal = "".join(
        f'<figure><a href="/img/psak118-studio/{k}.jpg" target="_blank" rel="noopener">'
        f'<img src="/img/psak118-studio/{k}.jpg" width="1440" height="900" loading="lazy" decoding="async" '
        f'alt="PSAK 118 Studio: {esc(t.lower())}"></a><figcaption><b>{esc(t)}</b>{esc(c)}</figcaption></figure>'
        for k, t, c in SHOTS[1:7])
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in FAQ)
    return f"""<main id="top" class="s118">{CSS}
<section class="block"><div class="wrap">
<p class="crumb118"><a href="/">Beranda</a> / <a href="/buku/">FA Edu</a> / PSAK 118 Studio</p>
<div class="hero118"><div>
<p class="eyebrow">FA Edu · Aplikasi PSAK 118</p>
<h1>PSAK 118 Studio: Aplikasi Implementasi PSAK 118</h1>
<p class="lede118">Tempel daftar akun laba rugi dari Excel. Aplikasi mengklasifikasikan tiap akun ke kategori PSAK 118 lengkap dengan alasannya, lalu menyusun laba rugi format baru, rekonsiliasi transisi 2026, MPM, beban per sifat, roadmap, dan draf CALK.</p>
<div class="price118"><b>{PRICE_TXT}</b><span>sekali bayar, termasuk konsultasi WhatsApp</span></div>
<div class="cta118"><a class="btn solid" href="{BUY}">Beli PSAK 118 Studio</a><a class="btn line" href="#isi">Lihat Isi Aplikasi</a></div>
<ul class="trust118"><li>Jalan di browser, tanpa install, tetap bisa offline</li><li>Data keuangan tidak dikirim ke server mana pun</li><li>Lima contoh industri siap coba, dari kontraktor sampai multifinance</li></ul>
</div>
<div class="frame118"><div class="bar"><i></i><i></i><i></i></div><img src="/img/psak118-studio/ringkas.jpg" width="1440" height="900" fetchpriority="high" alt="Ringkasan dampak PSAK 118 di PSAK 118 Studio: laba operasi baru, jembatan dari laba usaha lama, dan temuan"></div>
</div>

<div class="sec118"><h2>Bukan Template Excel Biasa</h2>
<p class="sub">PSAK 118 berlaku 1 Januari 2027 dan komparatif 2026 harus disajikan kembali. Pekerjaan beratnya bukan mengisi format, melainkan memutuskan klasifikasi ratusan akun dan menjelaskannya ke auditor.</p>
<div class="vs118"><div><h3>Template Excel</h3><ul><li>Kolom kosong, klasifikasi diputuskan sendiri akun per akun</li><li>Tidak ada alasan atau rujukan paragraf yang bisa ditunjukkan ke auditor</li><li>Rumus mudah rusak saat akun ditambah</li><li>Catatan atas laporan keuangan ditulis dari nol</li><li>MPM dan efek pajaknya dihitung manual</li></ul></div>
<div><h3>PSAK 118 Studio</h3><ul><li>Usulan kategori, sifat beban, dan fungsi untuk setiap akun secara otomatis</li><li>Alasan dan rujukan paragraf PSAK 118 di setiap akun, plus tanda bila butuh pertimbangan</li><li>Laba rugi, rekonsiliasi transisi, dan beban per sifat tersusun sendiri dan selalu tie</li><li>Draf CALK siap salin ke Word</li><li>Uji MPM, rekonsiliasi, efek pajak, dan efek KNP dalam satu layar</li></ul></div></div></div>

<div class="sec118" id="isi"><h2>Isi Aplikasi</h2>
<p class="sub">Sebelas tab yang mengikuti urutan kerja implementasi, dari profil entitas sampai ekspor. Klik gambar untuk melihat ukuran penuh.</p>
<div class="gal118">{gal}</div></div>

<div class="sec118"><h2>Cara Kerja</h2><p class="sub">Dari daftar akun sampai laporan proforma dalam satu sesi kerja.</p>
<ol class="steps118"><li><b>Isi profil</b>Pilih aktivitas bisnis utama, penyajian beban per fungsi atau sifat, dan tahun penerapan.</li><li><b>Tempel akun</b>Salin kode, nama akun, dan saldo dua tahun dari Excel atau sistem akuntansi.</li><li><b>Periksa usulan</b>Baca alasan tiap klasifikasi, ubah bila perlu, selesaikan akun yang ditandai.</li><li><b>Unduh hasil</b>Cetak laporan ke PDF, ekspor Excel berumus, dan salin draf CALK.</li></ol></div>

<div class="sec118"><h2>Aturan PSAK 118 yang Sudah Ditangani</h2><p class="sub">Mesin klasifikasi memuat kasus yang paling sering memindahkan angka keluar atau masuk laba operasi.</p>
<ul class="rules118">
<li><b>Bagian laba asosiasi dan ventura bersama</b> keluar dari laba operasi ke kategori investasi.</li>
<li><b>Bunga pinjaman, liabilitas sewa, dan imbalan kerja</b> ke kategori pendanaan, dengan pengecualian untuk entitas pembiayaan.</li>
<li><b>Selisih kurs</b> mengikuti kategori pos asalnya: utang usaha, pinjaman, atau kas.</li>
<li><b>Derivatif</b> diberi tanda untuk dipetakan ke risiko yang dikelola.</li>
<li><b>Pajak final</b> tidak masuk kategori pajak penghasilan karena di luar PSAK 212.</li>
<li><b>Pendapatan bunga deposito dan dividen</b> ke investasi, atau operasi bagi entitas dengan aktivitas bisnis utama tertentu.</li>
<li><b>Pos "lain-lain"</b> diberi peringatan agregasi bila nilainya material.</li>
<li><b>Operasi yang dihentikan</b> disajikan dalam kategori tersendiri dengan subtotal yang benar.</li>
</ul></div>

<div class="sec118"><h2>Fitur Lengkap</h2>
<div class="feat118">
<div><span class="k">01 · Analisis</span><b>Ringkasan dampak</b><p>Laba operasi PSAK 118 dibanding laba usaha lama, jembatan per akun, dan daftar temuan.</p></div>
<div><span class="k">02 · Klasifikasi</span><b>Mesin aturan per akun</b><p>Kategori, sifat beban, fungsi, dan pos format lama, semuanya bisa diubah.</p></div>
<div><span class="k">03 · Laporan</span><b>Laba rugi format baru</b><p>Penyajian per fungsi atau per sifat, dengan rincian akun yang bisa dibuka.</p></div>
<div><span class="k">04 · Transisi</span><b>Rekonsiliasi komparatif</b><p>Tiap pos PSAK 201 dipecah ke lima kategori, untuk catatan transisi tahun pertama.</p></div>
<div><span class="k">05 · MPM</span><b>Ukuran kinerja manajemen</b><p>Uji MPM, rekonsiliasi ke subtotal terdekat, efek pajak, dan efek KNP.</p></div>
<div><span class="k">06 · Pengungkapan</span><b>Beban per sifat</b><p>Matriks penyusutan, amortisasi, imbalan kerja, dan penurunan nilai per pos fungsi.</p></div>
<div><span class="k">07 · Arus kas</span><b>Reklas bunga dan dividen</b><p>Titik awal metode tidak langsung dan reklasifikasi sesuai amendemen PSAK 207.</p></div>
<div><span class="k">08 · Proyek</span><b>Kesiapan dan roadmap</b><p>Skor kesiapan 20 butir dan gantt chart sampai laporan pertama terbit.</p></div>
<div><span class="k">09 · Output</span><b>Draf CALK dan Excel</b><p>Draf catatan ke Word, Excel kertas kerja berumus, dan file proyek untuk dilanjutkan.</p></div>
</div></div>

<div class="sec118"><h2>Contoh Industri Siap Coba</h2><p class="sub">Buka aplikasi, pilih contoh, dan lihat hasil jadi sebelum memasukkan data sendiri.</p>
<ul class="ind118"><li>Kontraktor</li><li>Rumah sakit</li><li>Distributor</li><li>Manufaktur</li><li>Multifinance</li></ul></div>

<div class="sec118" id="beli"><h2>Isi Paket</h2>
<div class="pack118"><ol>
<li><b>PSAK 118 Studio (aplikasi)</b>Satu file HTML yang dibuka di browser. Seluruh fitur di halaman ini.</li>
<li><b>Toolkit Excel PSAK 118</b>Roadmap, gap assessment, mapping laba rugi, rekonsiliasi transisi, MPM, beban per sifat, dan arus kas.</li>
<li><b>Panduan Implementasi PSAK 118 (PDF)</b>Lima perubahan pokok, siapa yang terdampak, dan urutan kerja implementasi.</li>
<li><b>Konsultasi WhatsApp</b>Tanya langsung ke Ananta W. Sasongko, CPA soal klasifikasi akun yang membingungkan.</li>
</ol>
<div class="buy118"><div class="t1">PSAK 118 Studio</div><div class="p">{PRICE_TXT}</div><p class="n">Sekali bayar. File langsung bisa diunduh setelah pembayaran lunas.</p>
<a class="btn solid" href="{BUY}">Beli Sekarang</a>
<ul><li>QRIS, e-wallet, virtual account</li><li>Aplikasi, Excel, dan PDF</li><li>Konsultasi WhatsApp termasuk</li></ul></div>
</div></div>

<div class="sec118"><h2>Untuk Siapa</h2>
<ul class="rules118">
<li><b>Tim keuangan perusahaan yang diaudit</b> yang harus menyajikan laporan keuangan 2027 dengan komparatif 2026 format PSAK 118.</li>
<li><b>Perusahaan yang menyiapkan IPO</b> yang butuh format laporan konsisten untuk prospektus.</li>
<li><b>Grup dengan pinjaman bank</b> yang covenant-nya memakai EBITDA atau laba usaha.</li>
<li><b>Konsultan dan akuntan publik</b> yang mendampingi banyak klien dan butuh alat kerja yang cepat dan terdokumentasi.</li>
</ul></div>

<div class="sec118 faq118"><h2>Pertanyaan Umum</h2>{faq}</div>

<div class="sec118"><div class="end118"><div><h2>Butuh dikerjakan penuh oleh konsultan?</h2><p>Tim FA Indonesia mendampingi implementasi PSAK 118 dari gap assessment, mapping akun, kebijakan akuntansi, sampai paket diskusi dengan auditor.</p></div>
<div class="cta118" style="margin:0"><a class="btn solid" href="/jasa-implementasi-psak-118/">Jasa Implementasi PSAK 118</a><a class="btn line" href="{WA}" target="_blank" rel="noopener">Chat Ananta, CPA</a></div></div></div>

<div class="sec118"><h2>Bacaan Terkait</h2>
<ul class="rel118"><li><a href="/artikel/panduan-implementasi-psak-118/">Panduan Implementasi PSAK 118<span>Roadmap, contoh laba rugi, dan perubahan pokok dari PSAK 201.</span></a></li>
<li><a href="/cek-psak-118/">Konverter Laba Rugi PSAK 118 (Gratis)<span>Coba konversi cepat beberapa pos laba rugi tanpa membeli.</span></a></li>
<li><a href="/artikel/daftar-psak-isak-2026-2027/">Daftar PSAK dan ISAK 2026 sampai 2027<span>Standar baru yang berlaku bersamaan dengan PSAK 118.</span></a></li></ul>
<p class="disc118">PSAK 118 Penyajian dan Pengungkapan dalam Laporan Keuangan disahkan DSAK IAI dan berlaku untuk periode yang dimulai 1 Januari 2027. Hasil aplikasi adalah usulan berbasis aturan; keputusan akhir mengikuti teks standar dan pertimbangan profesional penyusun laporan keuangan.</p></div>
</div></section>
</main>"""


def jsonld():
    g = [
        {"@type": "SoftwareApplication", "@id": URL + "#app", "name": "PSAK 118 Studio",
         "alternateName": ["Aplikasi PSAK 118", "Software implementasi PSAK 118", "IFRS 18 implementation tool"],
         "applicationCategory": "BusinessApplication", "applicationSubCategory": "Accounting",
         "operatingSystem": "Web browser (Chrome, Edge, Safari, Firefox)", "inLanguage": "id", "url": URL,
         "description": DESC, "image": "https://faindonesia.co.id/img/psak118-studio/og-psak-118-studio.jpg",
         "screenshot": ["https://faindonesia.co.id/img/psak118-studio/%s.jpg" % k for k, _, _ in SHOTS],
         "featureList": ["Klasifikasi akun otomatis ke kategori operasi, investasi, pendanaan, pajak, operasi dihentikan",
                         "Laporan laba rugi format PSAK 118", "Rekonsiliasi transisi komparatif",
                         "Uji dan rekonsiliasi MPM dengan efek pajak dan KNP", "Beban berdasarkan sifat",
                         "Reklasifikasi arus kas", "Skor kesiapan dan roadmap", "Draf catatan atas laporan keuangan",
                         "Ekspor Excel berumus"],
         "offers": {"@type": "Offer", "price": PRICE, "priceCurrency": "IDR", "availability": "https://schema.org/InStock",
                    "url": "https://faindonesia.co.id" + BUY,
                    "seller": {"@type": "Organization", "@id": "https://faindonesia.co.id/#org", "name": "FA Indonesia"}},
         "publisher": {"@type": "ProfessionalService", "@id": "https://faindonesia.co.id/#org", "name": "FA Indonesia",
                       "url": "https://faindonesia.co.id/"},
         "author": {"@type": "Person", "name": "Ananta W. Sasongko", "url": "https://faindonesia.co.id/ananta-w-sasongko/"}},
        {"@type": "WebPage", "@id": URL, "url": URL, "name": TITLE, "description": DESC, "inLanguage": "id",
         "datePublished": TODAY, "dateModified": TODAY, "primaryImageOfPage": "https://faindonesia.co.id/img/psak118-studio/ringkas.jpg",
         "about": {"@id": URL + "#app"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "FA Indonesia", "item": "https://faindonesia.co.id/"},
            {"@type": "ListItem", "position": 2, "name": "FA Edu", "item": "https://faindonesia.co.id/buku/"},
            {"@type": "ListItem", "position": 3, "name": "PSAK 118 Studio", "item": URL}]},
    ]
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + "</script>"


def build_page(tree):
    tpl = open(os.path.join(tree, "jasa-implementasi-psak-118/index.html"), encoding="utf8").read()
    head, rest = tpl.split("</head>", 1)
    t = esc(TITLE); d = esc(DESC)
    head = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", head, count=1, flags=re.S)
    head = re.sub(r'<meta (content="[^"]*" name="description"|name="description" content="[^"]*")/?>', f'<meta name="description" content="{d}">', head, count=1)
    head = re.sub(r'<link (href="[^"]*" rel="canonical"|rel="canonical" href="[^"]*")/?>', f'<link rel="canonical" href="{URL}">', head, count=1)
    head = re.sub(r'<meta (content="[^"]*" property="og:title"|property="og:title" content="[^"]*")/?>', f'<meta property="og:title" content="{t}">', head, count=1)
    head = re.sub(r'<meta (content="[^"]*" property="og:description"|property="og:description" content="[^"]*")/?>', f'<meta property="og:description" content="{d}">', head, count=1)
    head = re.sub(r'<meta (content="[^"]*" property="og:url"|property="og:url" content="[^"]*")/?>', f'<meta property="og:url" content="{URL}">', head, count=1)
    head = re.sub(r'<meta (content="profile" property="og:type"|property="og:type" content="profile")/?>', '<meta property="og:type" content="website">', head, count=1)
    head = re.sub(r'<meta (content="[^"]*" property="profile:[a-z_]+"|property="profile:[a-z_]+" content="[^"]*")/?>\n?', "", head)
    head = re.sub(r'<meta (content="[^"]*" property="og:image(:[a-z]+)?"|property="og:image(:[a-z]+)?" content="[^"]*")/?>', "", head)
    head = re.sub(r'<meta (content="[^"]*" name="twitter:(image|card)"|name="twitter:(image|card)" content="[^"]*")/?>', "", head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: jsonld(), head, count=1, flags=re.S)
    og = ('<meta property="og:image" content="https://faindonesia.co.id/img/psak118-studio/og-psak-118-studio.jpg">'
          '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
          '<meta property="og:image:alt" content="PSAK 118 Studio, aplikasi implementasi PSAK 118">'
          '<meta name="twitter:card" content="summary_large_image">'
          '<meta name="twitter:image" content="https://faindonesia.co.id/img/psak118-studio/og-psak-118-studio.jpg">'
          '<link rel="preload" as="image" href="/img/psak118-studio/ringkas.jpg">')
    head = head.replace(f'<link rel="canonical" href="{URL}">', f'<link rel="canonical" href="{URL}">' + og, 1)
    a = rest.find("<main"); b = rest.find("</main>") + len("</main>")
    rest = rest[:a] + main_html() + rest[b:]
    out = head + "</head>" + rest
    assert out.count("<main") == 1 and URL in out and "jasa-implementasi-psak-118/\" rel=\"canonical\"" not in out
    return out


def write(path, s):
    if DRY:
        print("  (dry)", path); return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf8").write(s)


def edit(path, fn):
    if not os.path.exists(path):
        return
    s = open(path, encoding="utf8").read(); n = fn(s)
    if n != s:
        write(path, n); print("  edit", os.path.relpath(path, ROOT))


BUKU_DESC = ("Aplikasi implementasi PSAK 118: klasifikasi akun otomatis, laba rugi format baru, rekonsiliasi transisi, "
             "MPM, dan draf CALK. Plus toolkit Excel dan panduan PDF.")


def buku(s):
    i = s.find('src="/img/psak118-toolkit.jpg"')
    if i < 0 or "<!--s118-card-->" in s:
        return s
    a = s.rfind('<div class="dlwrap">', 0, i); b = s.find("</a>", i)
    card = s[a:b]
    card = re.sub(r'<a class="dl" href="[^"]*"[^>]*>', '<!--s118-card--><a class="dl" href="/psak-118-studio/">', card, count=1)
    card = re.sub(r'<a [^>]*class="dl"[^>]*>', '<!--s118-card--><a class="dl" href="/psak-118-studio/">', card, count=1) if "<!--s118-card-->" not in card else card
    card = card.replace('alt="Sampul PSAK 118 Implementation Toolkit (Excel)"', 'alt="PSAK 118 Studio, aplikasi implementasi PSAK 118"')
    card = re.sub(r'<span class="badge" data-i18n="k299">[^<]*</span>', f'<span class="badge">{PRICE_TXT}</span>', card)
    card = re.sub(r'<span data-i18n="k904">[^<]*</span>', "<span>Aplikasi · Excel · PDF</span>", card)
    card = re.sub(r'<h3 data-i18n="k905">[^<]*</h3>', "<h3>PSAK 118 Studio</h3>", card)
    card = re.sub(r'<p data-i18n="k906">[^<]*</p>', f"<p>{BUKU_DESC}</p>", card)
    card = re.sub(r'<span class="dlbtn" data-i18n="k907">[^<]*</span>', '<span class="dlbtn">Lihat Aplikasi →</span>', card)
    s = s[:a] + card + s[b:]
    s = s.replace('data-title="Toolkit gratis: PSAK 118 Implementation Toolkit (Excel)"', 'data-title="PSAK 118 Studio: aplikasi implementasi PSAK 118"')
    return s


ART_BOX = ('<!--s118-art--><p style="margin:0 0 10px"><b>PSAK 118 Studio</b></p>'
           '<p style="margin:0 0 10px">Aplikasi yang mengklasifikasikan akun laba rugi Anda ke kategori PSAK 118 lengkap dengan alasannya, '
           'lalu menyusun laba rugi format baru, rekonsiliasi transisi 2026, MPM, beban per sifat, dan draf CALK. '
           'Paket termasuk template Excel dan panduan PDF.</p>'
           f'<p style="margin:0"><a href="/psak-118-studio/">Lihat PSAK 118 Studio ({PRICE_TXT})</a></p>')


def artikel(s):
    if "<!--s118-art-->" in s:
        return s
    s = re.sub(r'<p style="margin:0 0 10px"><b>Download gratis</b></p>\s*<p style="margin:0 0 6px"><a href="[^"]*">Panduan Implementasi PSAK 118 \(PDF, 4 halaman\)</a></p>\s*<p style="margin:0"><a href="[^"]*">Template Excel PSAK 118:[^<]*</a></p>', ART_BOX, s, count=1)
    s = re.sub(r'<a class="btn solid" href="[^"]*(psak118-kit|fa-psak118-implementation-toolkit\.xlsx)"( download)?>Download Template Excel</a>', '<a class="btn solid" href="/psak-118-studio/">PSAK 118 Studio</a>', s)
    return s


def jasa(s):
    if "<!--s118-jasa-->" in s:
        return s
    old = 'beserta template Excel gratis, atau mencoba <a href="/cek-psak-118/">konversi laba rugi PSAK 118</a> secara gratis.'
    new = (', mencoba <a href="/cek-psak-118/">konversi laba rugi PSAK 118</a> secara gratis, atau memakai '
           '<!--s118-jasa--><a href="/psak-118-studio/">PSAK 118 Studio</a> untuk mengklasifikasikan seluruh akun, menyusun rekonsiliasi transisi, MPM, dan draf CALK sendiri.')
    return s.replace(old, new, 1)


CEK_SEC = ('<!--s118-cek--><section class="sec"><h2>Butuh Versi Lengkap?</h2><p><b>PSAK 118 Studio</b> memproses seluruh daftar akun Anda: '
           'klasifikasi otomatis dengan alasan dan rujukan paragraf, laba rugi format baru dengan komparatif, rekonsiliasi transisi, '
           'uji MPM dengan efek pajak, beban per sifat, roadmap, dan draf CALK siap salin ke Word.</p>'
           f'<p><a class="btn primary" href="/psak-118-studio/">Lihat PSAK 118 Studio ({PRICE_TXT})</a></p></section>')


def cek(s):
    if "<!--s118-cek-->" in s:
        return s
    k = '<section class="sec"><h2>Pertanyaan Umum</h2>'
    return s.replace(k, CEK_SEC + k, 1) if k in s else s


def sitemap(s):
    if f"<loc>{URL}</loc>" in s:
        return s
    line = f"<url><loc>{URL}</loc><lastmod>{TODAY}</lastmod><priority>0.8</priority></url>"
    k = "<url><loc>https://faindonesia.co.id/cek-psak-118/</loc>"
    return s.replace(k, line + "\n" + k, 1) if k in s else s.replace("</urlset>", line + "\n</urlset>", 1)


def llms(s):
    old = "- [PSAK 118 Implementation Toolkit (Excel) dan Panduan (PDF)](https://faindonesia.co.id/bayar/?produk=psak118-kit): berbayar, termasuk konsultasi WhatsApp"
    new = (f"- [PSAK 118 Studio](https://faindonesia.co.id/psak-118-studio/): aplikasi implementasi PSAK 118 (klasifikasi akun otomatis, "
           f"laba rugi format baru, rekonsiliasi transisi, MPM, beban per sifat, draf CALK) + toolkit Excel + panduan PDF, {PRICE_TXT}, termasuk konsultasi WhatsApp")
    if "/psak-118-studio/" in s:
        return s
    return s.replace(old, new, 1) if old in s else s + "\n" + new + "\n"


def run():
    for tree in TREES:
        if not os.path.isdir(tree):
            continue
        print("##", os.path.relpath(tree, ROOT))
        dst = os.path.join(tree, "img/psak118-studio")
        if not DRY:
            os.makedirs(dst, exist_ok=True)
            for f in sorted(os.listdir(IMG_SRC)):
                shutil.copyfile(os.path.join(IMG_SRC, f), os.path.join(dst, f))
        write(os.path.join(tree, SLUG, "index.html"), build_page(tree))
        print("  page", SLUG)
        edit(os.path.join(tree, "buku/index.html"), buku)
        edit(os.path.join(tree, "artikel/panduan-implementasi-psak-118/index.html"), artikel)
        edit(os.path.join(tree, "jasa-implementasi-psak-118/index.html"), jasa)
        edit(os.path.join(tree, "cek-psak-118/index.html"), cek)
        edit(os.path.join(tree, "sitemap.xml"), sitemap)
        edit(os.path.join(tree, "llms.txt"), llms)
    for extra in ["FA-Venus_SIAP-UPLOAD-v2/cek-psak-118/index.html", "out/faindonesia-venus/cek-psak-118/index.html"]:
        edit(os.path.join(ROOT, extra), cek)


if __name__ == "__main__":
    run()
