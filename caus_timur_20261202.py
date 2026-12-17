#!/usr/bin/env python3
"""2 Des 2026: Indonesia Timur di CariAkuntan dan UpdateSAK, SATU artikel per situs (bukan halaman massal; CA/US masih
pemulihan sejak 9 Nov). Pasangan fa_timur_20261202.py. Idempoten, --dry. JALANKAN PALING AKHIR untuk CA dan US
(sesudah caus_pesan_20261130.py, thin_noindex.py, us_ca_jejak_20261130.py).

CA: /artikel/kewajiban-lapor-usaha-indonesia-timur/ dibangun dengan build() + pesan_box() milik caus_pesan_20261130.py
    (kartu deadline, form Pesan Jasa, sumber). Jumlah KAP per wilayah dihitung dari shared/pppk/registry.json.
    Link masuk: kartu di /artikel/ (<!--ca-tim02a-->), satu baris di hub /kota/<kota timur>/ (<!--ca-tim02l-->), sitemap, llms.
US: /artikel/psak-usaha-indonesia-timur-nikel-tambang-perikanan/ dari artikel live /artikel/kovenan-bank-dscr-der-klasifikasi-
    utang-psak-201/ (struktur terkini: Tim UpdateSAK, WA bertanda updatesak.com). Link masuk: grup di /eksplor/ (<!--us-tim02-->),
    baris di /psak/{106,221,237,241,115}/ (<!--us-tim02l-->), sitemap, llms.
    Sekalian: tombol hero rx17b di artikel US yang pesan WA-nya masih menyebut judul template "PSAK 115 Lima Langkah ..."
    diganti judul artikel itu sendiri.
"""
import os, re, sys, json, html
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "fa_content"))
from timur_20261202 import C  # noqa: E402

# ---- definisi CA dari caus_pesan_20261130.py (hanya bagian definisi, sebelum "NEW = []")
_src = open(os.path.join(ROOT, "caus_pesan_20261130.py"), encoding="utf-8").read()
_src = _src[:_src.index("\nNEW = []")]
_g = {"__file__": os.path.join(ROOT, "caus_pesan_20261130.py"), "__name__": "caus_pesan_defs"}
exec(compile(_src, "caus_pesan_defs", "exec"), _g)
build, pesan_box, cards, faq_html, esc, K, rd, wr = (_g[x] for x in ("build", "pesan_box", "cards", "faq_html", "esc", "K", "rd", "wr"))
changed = _g["changed"]
_g["TODAY"] = TODAY = "2026-12-02"
CA, US = _g["CA"], _g["US"]
DRY = _g["DRY"]
E = lambda s: html.escape(s, quote=False)
WAN = "6282245260121"


def wa(t):
    return f"https://wa.me/{WAN}?text=" + quote(t, safe="")


# ---- angka registri
REG = json.load(open(os.path.join(ROOT, "shared", "pppk", "registry.json")))
UPD = REG["updated"]
BUL = K.BULAN
UPDT = "%d %s %s" % (int(UPD[8:10]), BUL[int(UPD[5:7])], UPD[:4])


def grp(p):
    p = p or ""
    if p.startswith("Sulawesi") or p == "Gorontalo": return "Sulawesi dan Gorontalo"
    if p.startswith("Nusa Tenggara"): return "NTB dan NTT"
    if p.startswith("Maluku"): return "Maluku dan Maluku Utara"
    if "Papua" in p: return "Tanah Papua"
    return None


GR = ["Sulawesi dan Gorontalo", "NTB dan NTT", "Maluku dan Maluku Utara", "Tanah Papua"]
CNT = {st: dict.fromkeys(GR, 0) for st in ("kap", "kja", "kjpp")}
TOT = {}
for st in CNT:
    akt = [x for x in REG["sets"][st] if (x.get("s") or "").replace(" ", "").lower() == "aktif"]
    TOT[st] = len(akt)
    for x in akt:
        g = grp(x.get("p"))
        if g: CNT[st][g] += 1
KT = sum(CNT["kap"].values())

# ====================================================================== CA
SLUG = "artikel/kewajiban-lapor-usaha-indonesia-timur"
TITLE = "Kewajiban Lapor Usaha di Indonesia Timur 2027: SABH, LKPM, Audit"
DESC = ("Deadline lapor sama di seluruh Indonesia, tetapi KAP di Indonesia Timur sedikit. Jadwal SABH, LKPM, SPT Badan, "
        "RUPS, RAT, dan kapan harus mulai.")
H1 = "Kewajiban Lapor Usaha di Indonesia Timur 2027: Deadline Sama, Persiapan Harus Lebih Awal"
SUB = ("Batas SABH, LKPM, SPT Badan, RUPS, dan RAT tidak dibedakan antara Jakarta dan Jayapura. Yang berbeda: kantor "
       "akuntan publik di Sulawesi, Nusa Tenggara, Maluku, dan Papua jauh lebih sedikit.")
kota_ca = [(s, v[0]) for s, v in C.items() if os.path.exists(os.path.join(CA, "kota", s, "index.html"))]


def deadline(iso):
    return next(K.tgl(d[0]) for d in K.DEADLINES if d[0] == iso)


rows_kap = "".join(f"<tr><td>{g}</td><td>{CNT['kap'][g]}</td><td>{CNT['kja'][g]}</td><td>{CNT['kjpp'][g]}</td></tr>" for g in GR)
BODY = f"""
<p>Pemilik usaha di Kendari, Kupang, atau Sorong menghadapi kalender kewajiban yang persis sama dengan pemilik usaha di Surabaya. Bedanya ada di langkah sebelum deadline: mencari kantor akuntan publik, menunggu auditor datang, dan mengirim dokumen antarpulau. Karena itu jadwal yang aman di Jawa sering terlambat di Indonesia Timur.</p>
<h2 id="deadline">Deadline yang Sama di Seluruh Indonesia</h2>
<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Kewajiban</th><th>Batas</th><th>Yang Perlu Diwaspadai di Indonesia Timur</th></tr></thead><tbody>
<tr><td><a href="/artikel/akses-sabh-diblokir-cara-membuka-laporan-tahunan-pt/">Blokir akses SABH</a></td><td>{deadline("2027-01-02")}</td><td>PT di daerah yang belum melaporkan laporan tahunan 2025 baru tahu saat hendak mengganti direksi atau menjual saham.</td></tr>
<tr><td><a href="/kewajiban/lkpm/">LKPM triwulan IV dan semester II 2026</a></td><td>{deadline("2027-01-15")}</td><td>PT PMA di kawasan nikel, tambang, dan wisata wajib lapor lewat OSS walau kegiatan masih tahap konstruksi.</td></tr>
<tr><td><a href="/kewajiban/spt-tahunan-badan/">SPT Tahunan PPh Badan 2026</a></td><td>{deadline("2027-04-30")}</td><td>Bila SPT harus dilampiri laporan audit, auditor perlu ditunjuk jauh sebelum April.</td></tr>
<tr><td><a href="/kewajiban/audit-yayasan/">Laporan tahunan yayasan</a></td><td>{deadline("2027-05-31")}</td><td>Yayasan rumah sakit dan pendidikan yang memenuhi syarat Pasal 52 wajib diaudit.</td></tr>
<tr><td><a href="/kewajiban/rups-laporan-tahunan/">RUPS tahunan dan laporan tahunan PT</a></td><td>{deadline("2027-06-30")}</td><td>PT yang wajib audit tidak bisa menutup RUPS tanpa laporan auditor.</td></tr>
<tr><td><a href="/kewajiban/rat-koperasi/">RAT koperasi</a></td><td>{deadline("2027-06-30")}</td><td>Koperasi dan credit union besar di NTT dan Sulawesi biasanya juga diminta laporan audit oleh anggota atau pengawas.</td></tr>
</tbody></table></div>
<p>Kalender lengkap dan hitung mundurnya ada di <a href="/kalender-kewajiban/">Kalender Kewajiban Lapor 2027</a>.</p>
<h2 id="jumlah-kap">Kantor Akuntan Publik di Indonesia Timur Masih Sedikit</h2>
<p>Registri profesi keuangan Kementerian Keuangan per {UPDT} mencatat {TOT['kap']} kantor KAP aktif (kantor pusat dan cabang). Hanya {KT} di antaranya berada di Sulawesi, Nusa Tenggara, Maluku, dan Papua, sebagian besar di Makassar.</p>
<div class="kw-tw"><table class="kw-tb"><thead><tr><th>Wilayah</th><th>KAP aktif</th><th>KJA aktif</th><th>KJPP aktif</th></tr></thead><tbody>{rows_kap}<tr><td><b>Seluruh Indonesia</b></td><td><b>{TOT['kap']}</b></td><td><b>{TOT['kja']}</b></td><td><b>{TOT['kjpp']}</b></td></tr></tbody></table></div>
<p>Artinya, sebagian besar perusahaan di Indonesia Timur diaudit oleh KAP dari kota lain. Itu tidak masalah selama datanya siap: rekening koran, faktur, kontrak, dan daftar aset dikirim dalam bentuk digital yang tersusun, dan stock opname akhir tahun dijadwalkan bersama auditor. Daftar kantor berizin per kota bisa dicek di direktori: {" · ".join(f'<a href="/kota/{s}/">{E(k)}</a>' for s, k in kota_ca[:12])}, dan <a href="/kota/">kota lain</a>.</p>
<h2 id="siapa">Siapa yang Paling Sering Terlewat</h2>
<ul>
<li><b>PT PMA di kawasan smelter, tambang, dan wisata.</b> LKPM jalan terus setiap triwulan sejak NIB terbit, sementara laporan keuangan untuk pemegang saham asing mengikuti jadwal induk.</li>
<li><b>Kontraktor proyek pemerintah.</b> Laporan keuangan audit diminta saat SBU diperpanjang dan saat tender dibuka, sering pada awal tahun anggaran.</li>
<li><b>Koperasi dan credit union.</b> RAT paling lambat enam bulan setelah tutup buku; koperasi simpan pinjam yang besar biasanya diminta laporan audit sebelum RAT.</li>
<li><b>Yayasan rumah sakit dan pendidikan.</b> Wajib audit bila menerima bantuan atau memiliki kekayaan di atas batas Pasal 52 UU Yayasan.</li>
<li><b>PT kecil keluarga.</b> Tidak wajib audit, tetapi tetap wajib RUPS dan laporan tahunan lewat SABH.</li>
</ul>
<h2 id="jadwal-mundur">Jadwal Mundur untuk Usaha di Indonesia Timur</h2>
<ol>
<li><b>Sebelum 31 Desember 2026:</b> pastikan perlu audit atau tidak lewat <a href="/cek-wajib-audit/">Cek Wajib Audit</a>, lalu tunjuk KAP dan sepakati tanggal stock opname. Penjelasannya di <a href="/artikel/tutup-buku-31-desember-kapan-pesan-auditor/">Tutup Buku 31 Desember: Kapan Harus Pesan Auditor</a>.</li>
<li><b>Januari 2027:</b> kirim LKPM, kumpulkan rekening koran semua rekening per 31 Desember, dan siapkan folder digital per akun.</li>
<li><b>Februari sampai Maret:</b> laporan keuangan disusun dan diserahkan ke auditor, sehingga laporan audit siap sebelum SPT Badan dan RUPS.</li>
<li><b>Paling lambat Juni:</b> RUPS tahunan, laporan tahunan PT lewat SABH, dan RAT koperasi.</li>
</ol>
<p>Zona waktu juga perlu diperhitungkan: Sulawesi dan Nusa Tenggara memakai WITA, Maluku dan Papua memakai WIT. Rapat dengan auditor di Jawa paling mudah dijadwalkan pagi WIB, yang berarti siang di Ambon atau Jayapura.</p>
"""
FAQ = [
    ("Apakah deadline lapor di Indonesia Timur berbeda dengan di Jawa?",
     "Tidak. Batas SABH, LKPM, SPT Badan, RUPS, dan RAT berlaku sama di seluruh Indonesia. Yang berbeda hanya waktu persiapan karena kantor akuntan publik lebih sedikit dan dokumen sering dikirim antarpulau."),
    ("Bolehkah perusahaan di Papua atau Maluku diaudit KAP dari Makassar atau Jawa?",
     "Boleh. KAP berizin dapat mengaudit perusahaan di mana pun di Indonesia. Pemeriksaan sebagian besar bisa dilakukan dari dokumen digital, dengan kunjungan untuk stock opname atau aset bila diperlukan."),
    ("PT PMA yang pabriknya belum beroperasi, apakah tetap wajib LKPM?",
     "Ya. LKPM dilaporkan sejak NIB terbit, termasuk pada tahap konstruksi, berisi realisasi investasi dan rencana kegiatan."),
    ("Siapa yang menyusun dan siapa yang mengaudit laporan keuangan?",
     "Penyusun laporan keuangan (tim internal atau kantor jasa akuntansi) dan auditornya selalu pihak berbeda. Audit dilakukan KAP yang independen, dengan perikatan langsung antara perusahaan dan KAP."),
]
SRC = (K.SUMBER.replace(" Ringkasan informatif, bukan nasihat hukum.", "")
       + f" Jumlah kantor: registri profesi keuangan Kementerian Keuangan (find-profkeu.kemenkeu.go.id) per {UPDT}, status aktif. Ringkasan informatif, bukan nasihat hukum.")
up = [d for d in K.DEADLINES if d[0] >= TODAY][:4]
inner = (cards(up) + '<article class="prose">' + BODY + faq_html(FAQ) + '<p class="src">' + esc(SRC) + "</p></article>"
         + pesan_box("Kewajiban Lapor Indonesia Timur", "Belum Tahu, Tolong Arahkan")
         + '<p class="more" style="margin-top:18px"><a href="/kalender-kewajiban/">Lihat semua deadline di Kalender Kewajiban Lapor 2027 →</a></p>')
CA_URL = build(SLUG, TITLE, DESC, H1, "Kewajiban Lapor · Indonesia Timur", SUB, inner, "Article", FAQ,
               crumb2=("Wawasan", "/artikel/"), is_article=True, waq=H1)

# kartu di /artikel/
p = os.path.join(CA, "artikel", "index.html"); t = rd(p)
t = re.sub(r"<!--ca-tim02a-->.*?<!--/ca-tim02a-->", "", t, flags=re.S)
card = (f'<!--ca-tim02a--><a class="card" data-t="Kepatuhan PT" href="/{SLUG}/"><span class="label">Kepatuhan PT · {TODAY}</span>'
        f'<h2 style="font-size:1.2rem">{esc(TITLE)}</h2><p>{esc(DESC)}</p></a><!--/ca-tim02a-->')
k = t.find("<!--kw30a-->")
assert k != -1
t = t[:k] + card + t[k:]
m = list(re.finditer(r'(<button class="tidy-clipbtn" type="button">Lihat Semua \()\d+(\)</button>)', t))
if m:
    m = m[-1]; t = t[:m.start()] + m.group(1) + str(t.count('<a class="card" ')) + m.group(2) + t[m.end():]
wr(p, t)
# baris di hub kota timur
for s, kota in kota_ca:
    p = os.path.join(CA, "kota", s, "index.html"); t = rd(p)
    t2 = re.sub(r"<!--ca-tim02l-->.*?<!--/ca-tim02l-->", "", t, flags=re.S)
    k = t2.find("<!--/ca-seg-->")
    if k == -1:
        print("CA tanpa ca-seg", s); continue
    k += len("<!--/ca-seg-->")
    z = C[s][3]
    blk = (f'<!--ca-tim02l--><p class="kw3">Usaha di {esc(kota)} ({z})? Deadline lapor sama dengan di Jawa, tetapi KAP di '
           f'Indonesia Timur sedikit: <a href="/{SLUG}/">kewajiban lapor usaha di Indonesia Timur 2027</a>.</p><!--/ca-tim02l-->')
    wr(p, t2[:k] + blk + t2[k:])
# sitemap + llms CA
p = os.path.join(CA, "sitemap.xml"); t = re.sub(r"\s*<!--ca-tim02-->.*?<!--/ca-tim02-->", "", rd(p), flags=re.S)
wr(p, t.replace("\n</urlset>", f"\n  <!--ca-tim02--><url><loc>{CA_URL}</loc><lastmod>{TODAY}</lastmod></url><!--/ca-tim02-->\n</urlset>", 1))
p = os.path.join(CA, "llms.txt"); t = rd(p)
if CA_URL not in t:
    wr(p, t.rstrip("\n") + f"\n- [{TITLE}]({CA_URL}): {DESC}\n")

# ====================================================================== US
TPL_SLUG = "kovenan-bank-dscr-der-klasifikasi-utang-psak-201"
TPL = rd(os.path.join(US, "artikel", TPL_SLUG, "index.html"))
TPL_T = "Kovenan Bank dan Klasifikasi Utang: Menghitung DSCR dan DER serta Dampaknya Menurut PSAK 201"
TPL_D = ("Cara menghitung DSCR, DER, dan rasio lancar dalam perjanjian kredit, serta dampak pelanggaran kovenan terhadap "
         "klasifikasi utang menurut amendemen PSAK 201.")
US_SLUG = "psak-usaha-indonesia-timur-nikel-tambang-perikanan"
US_URL = f"https://us.faindonesia.co.id/artikel/{US_SLUG}/"
UT = "PSAK untuk Usaha di Indonesia Timur: Nikel, Tambang, Perikanan, Wisata, dan Proyek"
UST = "PSAK untuk Usaha Indonesia Timur: Nikel, Tambang, Perikanan"
UD = ("PSAK yang paling sering dipakai usaha di Sulawesi, NTB, NTT, Maluku, dan Papua: kurs valas, kontrak, sewa alat, "
      "reklamasi tambang, dan aset biologis.")
assert len(UST) <= 65 and len(UD) <= 158, (len(UST), len(UD))
CAT = "Laporan Keuangan"

USD_ = 50_000; K1, K2 = 15_800, 16_200
SELK = USD_ * (K2 - K1)
REK, R, N = 2_000_000_000, 0.07, 5
PV = REK / (1 + R) ** N
UNW = PV * R


def rp(x):
    return "Rp" + f"{round(x):,}".replace(",", ".")


def tb(head, rows):
    return ('<div class="scroll"><table class="twr-w tbl"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head)
            + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
            + "</tbody></table></div>")


SEC = [("sektor-dan-standar", "Sektor dan Standar yang Paling Sering Dipakai"),
       ("pemasok-smelter-nikel", "Pemasok Smelter Nikel: Kurs, Uang Muka, dan Sewa Alat"),
       ("tambang-eksplorasi-dan-reklamasi", "Tambang: Eksplorasi dan Provisi Reklamasi"),
       ("perikanan-perkebunan-dan-aset-biologis", "Perikanan, Perkebunan, dan Aset Biologis"),
       ("wisata-dan-kontraktor-proyek", "Wisata dan Kontraktor Proyek"),
       ("dibantu-tim-updatesak", "Dibantu Tim UpdateSAK")]
P = lambda n: f'<a href="/psak/{n}/">PSAK {n}</a>'
prose = ['<p>Hilirisasi nikel di Sulawesi dan Halmahera, tambang di Sumbawa dan Mimika, perikanan Bitung dan Maluku, '
         'serta wisata Lombok dan Labuan Bajo membuat banyak usaha di Indonesia Timur tumbuh lebih cepat daripada '
         'pembukuannya. Standar yang dipakai sama dengan di Jawa, tetapi transaksinya punya pola sendiri: valuta asing, '
         'uang muka dari pemberi kerja, alat berat sewaan, kewajiban reklamasi, dan persediaan yang nilainya bergantung '
         'musim. Artikel ini memetakan PSAK yang paling sering muncul per sektor, dengan dua contoh hitung.</p>',
         '<nav aria-label="Peta Isi" class="pf-map" id="pfmap"><b>Peta Isi</b><ol>'
         + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in SEC) + "</ol></nav>"]
for i, t in SEC:
    prose.append(f'<h2 id="{i}">{t}</h2>')
    if i == "sektor-dan-standar":
        prose.append(tb(["Sektor", "Transaksi khas", "Standar utama"], [
            ["Pemasok dan subkontraktor smelter nikel", "Tagihan dalam dolar, uang muka pemberi kerja, sewa alat dan mes", f"{P(221)}, {P(115)}, {P(116)}"],
            ["Tambang dan jasa pertambangan", "Biaya eksplorasi, alat berat, reklamasi dan pascatambang", f"{P(106)}, {P(216)}, {P(237)}"],
            ["Perikanan tangkap dan pengolahan", "Persediaan ikan beku, kapal, ekspor", f"{P(202)}, {P(216)}, {P(221)}"],
            ["Budidaya laut dan perkebunan", "Rumput laut, udang tambak, sawit, kakao, pala", f"{P(241)}, {P(216)}"],
            ["Hotel, resor, dan kapal wisata", "Uang muka pemesanan, sewa lahan, valas", f"{P(115)}, {P(116)}, {P(221)}"],
            ["Kontraktor proyek pemerintah", "Termin, retensi, piutang yang lama cair", f"{P(115)}, {P(109)}"],
        ]))
    elif i == "pemasok-smelter-nikel":
        prose.append(f"<p>Pemasok kawasan smelter sering menagih dalam dolar AS. Menurut {P(221)}, piutang valas adalah pos moneter "
                     "yang dijabarkan ulang dengan kurs penutup pada tanggal pelaporan; selisihnya masuk laba rugi.</p>")
        prose.append("<p>Ilustrasi:</p>" + tb(["Keterangan", "Nilai"], [
            ["Tagihan jasa, belum dibayar", f"USD {USD_:,}".replace(",", ".")],
            ["Kurs saat faktur", rp(K1)], ["Kurs penutup 31 Desember", rp(K2)],
            ["Piutang saat faktur", rp(USD_ * K1)], ["Piutang per 31 Desember", rp(USD_ * K2)],
            ["<b>Laba selisih kurs belum direalisasi</b>", f"<b>{rp(SELK)}</b>"]]))
        prose.append(f"<p>Uang muka yang diterima dari pemberi kerja dicatat sebagai liabilitas kontrak dan baru menjadi pendapatan saat "
                     f"kewajiban pelaksanaannya dipenuhi ({P(115)}). Uang muka valas yang sudah diterima termasuk pos nonmoneter, "
                     f"sehingga tetap memakai kurs tanggal penerimaan. Alat berat dan mes yang disewa lebih dari 12 bulan umumnya "
                     f"diakui sebagai aset hak guna dan liabilitas sewa ({P(116)}).</p>")
    elif i == "tambang-eksplorasi-dan-reklamasi":
        prose.append(f"<p>Biaya eksplorasi dan evaluasi diatur {P(106)}: perusahaan memilih kebijakan apakah biaya itu dikapitalisasi "
                     "atau dibebankan, lalu menerapkannya konsisten dan menguji penurunan nilainya bila ada indikasi. Kewajiban "
                     f"reklamasi dan pascatambang diakui sebagai provisi menurut {P(237)}, diukur dengan nilai kini estimasi biaya.</p>")
        prose.append("<p>Ilustrasi provisi reklamasi:</p>" + tb(["Keterangan", "Nilai"], [
            ["Estimasi biaya reklamasi", rp(REK)], ["Dikeluarkan", f"{N} tahun lagi"], ["Tingkat diskonto", f"{int(R * 100)}%"],
            ["<b>Provisi awal (nilai kini)</b>", f"<b>{rp(PV)}</b>"],
            ["Beban bunga tahun pertama (pembalikan diskonto)", rp(UNW)],
            ["Provisi akhir tahun pertama", rp(PV + UNW)]]))
        prose.append("<p>Bila provisi timbul karena pembukaan lahan tambang, jumlah yang sama biasanya ditambahkan ke biaya aset "
                     f"terkait ({P(216)}) dan disusutkan. Perubahan estimasi biaya atau tingkat diskonto disesuaikan setiap periode.</p>")
    elif i == "perikanan-perkebunan-dan-aset-biologis":
        prose.append(f"<p>Ikan hasil tangkapan di laut bukan aset biologis, karena tidak dikelola transformasi biologisnya. Setelah "
                     f"ditangkap, ikan menjadi persediaan ({P(202)}) yang diukur pada biaya atau nilai realisasi neto, mana yang lebih "
                     "rendah. Untuk ikan beku yang harganya turun di musim panen raya, uji nilai realisasi neto per akhir tahun "
                     "sering menghasilkan penurunan nilai.</p>")
        prose.append(f"<p>Budidaya berbeda. Rumput laut, udang tambak, dan ikan keramba adalah aset biologis menurut {P(241)}, diukur "
                     "pada nilai wajar dikurangi biaya untuk menjual bila nilai wajarnya dapat diukur andal. Pada perkebunan sawit, "
                     f"kakao, dan pala, pohonnya (tanaman produktif) dicatat sebagai aset tetap ({P(216)}), sedangkan buah yang "
                     f"masih tumbuh di pohon termasuk {P(241)}.</p>")
    elif i == "wisata-dan-kontraktor-proyek":
        prose.append(f"<p>Resor dan kapal wisata menerima pembayaran pemesanan berbulan-bulan sebelum tamu datang. Uang itu "
                     f"liabilitas kontrak sampai layanan diberikan ({P(115)}); sewa lahan pantai jangka panjang masuk {P(116)}.</p>")
        prose.append(f"<p>Kontraktor proyek pemerintah mengakui pendapatan sepanjang waktu sesuai kemajuan pekerjaan "
                     f"({P(115)}). Retensi yang baru cair setelah masa pemeliharaan dan termin yang tertunda ke tahun anggaran "
                     f"berikutnya perlu diuji kerugian kredit ekspektasiannya ({P(109)}). Lima langkahnya ada di "
                     '<a href="/artikel/lima-langkah-psak-115-kontraktor/">PSAK 115 untuk kontraktor</a>.</p>')
    elif i == "dibantu-tim-updatesak":
        prose.append("<p>Usaha Anda di Sulawesi, Nusa Tenggara, Maluku, atau Papua dan belum yakin standar mana yang berlaku? "
                     "Perhitungan seperti di artikel ini kami kerjakan jarak jauh, dengan jadwal yang mengikuti jam kerja WITA "
                     f'dan WIT. <a href="{wa("Halo, saya dari updatesak.com. Mau tanya penerapan PSAK untuk usaha kami di Indonesia Timur: ")}" '
                     'target="_blank" rel="noopener" data-us-q="artikel">Tanyakan lewat WhatsApp</a>.</p>')
        prose.append(f'<p>Ringkasan standar ada di {P(221)}, {P(237)}, dan {P(241)}. Kerangka yang dipakai bergantung pada jenis '
                     'entitas; lihat <a href="/artikel/cara-memilih-kerangka-sak/">cara memilih kerangka SAK</a>.</p>')
prose.append('<h2 id="sumber">Sumber</h2><ul><li><a href="https://web.iaiglobal.or.id/SAK-Online" rel="noopener nofollow" '
             'target="_blank">IAI: SAK Online</a></li><li><a href="https://web.iaiglobal.or.id/assets/files/file_publikasi/'
             'Perubahan_Penomoran_PSAK_ISAK_dalam_SAK_Indonesia.pdf" rel="noopener nofollow" target="_blank">IAI: Perubahan '
             'Penomoran PSAK dan ISAK dalam SAK Indonesia</a></li></ul>')
PROSE = "\n".join(prose)
UFAQ = [
    ("Apakah ikan hasil tangkapan termasuk aset biologis PSAK 241?",
     "Tidak. Ikan tangkapan liar tidak melalui aktivitas agrikultur yang dikelola, sehingga setelah ditangkap dicatat sebagai persediaan menurut PSAK 202. Ikan hasil budidaya keramba atau tambak termasuk aset biologis."),
    ("Kurs apa yang dipakai untuk piutang dolar per akhir tahun?",
     "Kurs penutup pada tanggal pelaporan, karena piutang adalah pos moneter. Uang muka valas yang sudah diterima atau dibayar tetap memakai kurs tanggal transaksi."),
    ("Kapan provisi reklamasi tambang diakui?",
     "Saat ada kewajiban kini akibat peristiwa masa lalu, misalnya lahan sudah dibuka, kemungkinan besar arus keluar sumber daya terjadi, dan jumlahnya dapat diestimasi andal. Jumlahnya diukur pada nilai kini."),
]
PS = ["221", "115", "116", "106", "237", "241"]


def us_h(n):
    s = rd(os.path.join(US, "psak", n, "index.html"))
    return re.sub(r"^PSAK \d+\s*", "", re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))).strip()


chips = "".join(f'<a class="pchip" href="/psak/{n}/"><b>PSAK {n}</b><span>{E(us_h(n))}</span></a>' for n in PS)
faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in UFAQ)
reads_l = [("lima-langkah-psak-115-kontraktor", "Laporan Keuangan"), ("contoh-jurnal-psak-116-sewa", "Laporan Keuangan"),
           ("contoh-jurnal-penyusutan-aset-tetap-psak-216", "Laporan Keuangan"), ("cara-memilih-kerangka-sak", "Laporan Keuangan")]


def us_title(s):
    return re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", rd(os.path.join(US, "artikel", s, "index.html")), re.S).group(1)).strip()


reads = "".join(f'<a href="/artikel/{s}/"><b>{E(us_title(s))}</b><small>{c}</small></a>' for s, c in reads_l
                if os.path.exists(os.path.join(US, "artikel", s, "index.html")))

t = TPL
head, rest = t.split("</head>", 1)
head = re.sub(r"<title>.*?</title>", f"<title>{E(UST)}</title>", head, count=1, flags=re.S)
head = head.replace(esc(TPL_D), esc(UD)).replace(TPL_D, esc(UD)).replace(esc(TPL_T), esc(UT)).replace(TPL_T, esc(UT))
head = head.replace(f"https://us.faindonesia.co.id/artikel/{TPL_SLUG}/", US_URL)
head = head.replace(f"https://us.faindonesia.co.id/img/share/art-{TPL_SLUG}-og.jpg", "https://us.faindonesia.co.id/img/og-page/beranda.jpg")
graph = [{"@type": "Article", "headline": UT, "description": UD, "inLanguage": "id", "url": US_URL, "mainEntityOfPage": US_URL,
          "image": "https://us.faindonesia.co.id/img/og-page/beranda.jpg", "datePublished": TODAY, "dateModified": TODAY,
          "keywords": "psak nikel, psak tambang, psak 241 perikanan, psak 221 kurs, provisi reklamasi, indonesia timur",
          "articleSection": CAT, "author": {"@type": "Organization", "name": "Tim UpdateSAK", "url": "https://us.faindonesia.co.id/"},
          "publisher": {"@type": "Organization", "name": "UpdateSAK", "url": "https://us.faindonesia.co.id/"}},
         {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "UpdateSAK", "item": "https://us.faindonesia.co.id/"},
             {"@type": "ListItem", "position": 2, "name": "Eksplor", "item": "https://us.faindonesia.co.id/eksplor/"},
             {"@type": "ListItem", "position": 3, "name": UT, "item": US_URL}]},
         {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in UFAQ]}]
old_ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', head, re.S)
pub = next((g.get("publisher") for g in json.loads(old_ld.group(1))["@graph"] if g.get("@type") == "Article"), None)
if pub: graph[0]["publisher"] = pub
head = head[:old_ld.start()] + '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>" + head[old_ld.end():]
assert TPL_SLUG not in head and "Kovenan" not in head, re.findall(r".{40}(?:kovenan|Kovenan).{40}", head)[:3]
i, j = rest.find("<main"), rest.find("</main>")
m = rest[i:j]
hero_wa = wa(f"Halo Pak Ananta, saya baca {UT} di updatesak.com. Mau tanya: ")
cta_wa = wa("Halo Pak Ananta, saya dari updatesak.com. Saya membaca artikel PSAK untuk usaha di Indonesia Timur. Usaha kami ingin dibantu penerapannya.")
share = (f'<div class="share"><span>Bagikan</span>\n<a href="https://www.linkedin.com/sharing/share-offsite/?url={quote(US_URL, safe="")}" rel="noopener" target="_blank">LinkedIn</a>\n'
         f'<a href="https://wa.me/?text={quote(UT + " " + US_URL, safe=":/")}" rel="noopener" target="_blank">WhatsApp</a>\n'
         f'<button data-copy="{US_URL}" type="button">Salin Link</button></div>')
rx17b = re.search(r"<!--rx17b-->.*?<!--/rx17b-->", m, re.S).group(0)
rx17b = re.sub(r'href="https://wa\.me/[^"]*"', f'href="{hero_wa}"', rx17b, count=1)
rx28s = re.search(r"<!--rx28s-->.*?<!--/rx28s-->", m, re.S).group(0)
cta = re.search(r'<aside class="cta-box dark">.*?</aside>', m, re.S).group(0)
cta = re.sub(r'href="https://wa\.me/[^"]*"', f'href="{cta_wa}"', cta, count=1)
main = (f'<main>\n<article class="art"><div class="wrap">\n<header class="rxh"><nav class="crumb"><a href="/">Beranda</a> / <a href="/eksplor/">Eksplor</a> / <a href="/eksplor/#artikel">{CAT}</a></nav>\n'
        f'<p class="label">{CAT}</p>\n<h1>{E(UT)}</h1>\n<p class="lede">{E(UD)}</p>\n'
        f'<p class="upd">Tim UpdateSAK · Diperbarui 2 Desember 2026 · Ditinjau Dr. (C) Ananta W. Sasongko, CPA</p>\n{share}{rx17b}</header>{rx28s}\n'
        f'<div class="prose">{PROSE}</div>\n'
        f'<h2 id="standar-terkait">Standar Terkait</h2><div class="pchips">{chips}</div>\n<h2>Tanya Jawab</h2>{faq}\n'
        f'<h2>Baca Juga</h2><div class="reads">{reads}</div>\n{cta}\n</div></article>\n')
page = head + "</head>" + rest[:i] + main + rest[j:]
assert page.count("<h1") == 1 and "Cilegon" not in page and "—" not in page[page.find("<main"):], "cek US"
wr(os.path.join(US, "artikel", US_SLUG, "index.html"), page)

# eksplor
p = os.path.join(US, "eksplor", "index.html"); s = re.sub(r"<!--us-tim02-->.*?<!--/us-tim02-->", "", rd(p), flags=re.S)
k = s.find("<!--us-dae15-->")
assert k != -1
grp_html = (f'<!--us-tim02--><h3 class="gh">Indonesia Timur</h3><div class="reads"><a href="/artikel/{US_SLUG}/"><b>{E(UT)}</b>'
            f"<small>{E(UD[:110].rsplit(' ', 1)[0])}…</small></a></div><!--/us-tim02-->")
wr(p, s[:k] + grp_html + s[k:])
# baris di halaman PSAK
for n in ("106", "221", "237", "241", "115"):
    p = os.path.join(US, "psak", n, "index.html"); s = re.sub(r"<!--us-tim02l-->.*?<!--/us-tim02l-->", "", rd(p), flags=re.S)
    k = s.find("<!--/us-ind-->")
    if k == -1:
        print("US tanpa us-ind", n); continue
    k += len("<!--/us-ind-->")
    if "<!--/us-dae15l-->" in s[k:k + 4000]:
        k = s.find("<!--/us-dae15l-->", k) + len("<!--/us-dae15l-->")
    wr(p, s[:k] + f'<!--us-tim02l--><p class="kw3">Penerapan di Indonesia Timur: <a href="/artikel/{US_SLUG}/">{E(UT)}</a></p><!--/us-tim02l-->' + s[k:])
# sitemap + llms US
p = os.path.join(US, "sitemap.xml"); s = re.sub(r"<!--us-tim02-->.*?<!--/us-tim02-->\n?", "", rd(p), flags=re.S)
wr(p, s.replace("</urlset>", f"<!--us-tim02--><url><loc>{US_URL}</loc><lastmod>{TODAY}</lastmod></url><!--/us-tim02-->\n</urlset>", 1))
p = os.path.join(US, "llms.txt"); s = rd(p)
if US_URL not in s:
    wr(p, s.rstrip("\n") + f"\n- [{UT}]({US_URL}): {UD}\n")

# rapikan pesan WA hero rx17b artikel US yang masih memakai judul template
BAD = quote("PSAK 115 Lima Langkah Pengakuan Pendapatan dengan Contoh Kontraktor", safe="")
for d in sorted(os.listdir(os.path.join(US, "artikel"))):
    p = os.path.join(US, "artikel", d, "index.html")
    if d == "lima-langkah-psak-115-kontraktor" or not os.path.exists(p): continue
    s = rd(p)
    mm = re.search(r"<!--rx17b-->.*?<!--/rx17b-->", s, re.S)
    if not mm or BAD not in mm.group(0): continue
    h1 = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))).strip()
    blk = mm.group(0).replace(BAD, quote(h1, safe=""))
    wr(p, s[:mm.start()] + blk + s[mm.end():])

print(("DRY " if DRY else "") + f"{len(changed)} file berubah")
for c in changed:
    print(" ", c)
