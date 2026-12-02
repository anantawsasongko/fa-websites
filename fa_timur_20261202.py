#!/usr/bin/env python3
"""2 Des 2026: Indonesia Timur lebih dalam dan lebih mudah dijangkau (FA). Tanpa keluarga halaman massal baru.

Bos: "FA, US, CA, lebih fokuskan bisa lebar dan lebih reachable di indonesia timur. Makassar, manado, palu,
ambon, ntb, ntt, kupang, semua indonesia timur masih blue ocean".

Konten: fa_content/timur_20261202.py (C = 31 kota, PROV = 16 provinsi). Idempoten, --dry.
1. /jasa-audit-laporan-keuangan/<kota>/ (29 kota timur yang belum punya fa-lok26): blok <!--fa-tim02a--> isi lokal
   unik (siapa yang butuh audit, titik rawan pembukuan, 3 keperluan), pola sama dengan fa-lok26 26 Nov.
2. /wilayah/<kota>/ (31 kota): blok <!--fa-tim02w--> setelah fa-al26: zona waktu WITA/WIT, cara kerja jarak
   jauh, sektor yang paling sering, link audit/LK/RS kota + hub.
3. /jasa-penyusunan-laporan-keuangan/, /konsultan-rumah-sakit/, /pendanaan-rumah-sakit/ <kota>/ (31 kota) dan
   /jasa-audit-laporan-keuangan/<provinsi timur>/ (16): satu baris <!--fa-tim02l--> sebelum H2 Pertanyaan Umum
   (di luar lipatan), kalimat beda per keluarga.
4. SATU halaman hub /indonesia-timur/ dari template live /jasa-penilaian-kjpp/: jumlah KAP/KJA/KJPP aktif dihitung
   dari shared/pppk/registry.json, zona waktu, sektor per provinsi, daftar kota + link, alur, FAQ, JSON-LD.
5. Link masuk hub: pilar audit (bagian per provinsi), /wilayah/ (indeks), sitemap.xml, llms.txt.
JALANKAN PALING AKHIR untuk FA (sesudah fa_kab_kembar_20261202.py).
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "fa_content"))
from timur_20261202 import C, PROV  # noqa: E402

FA = os.path.join(ROOT, "out", "faindonesia")
DRY = "--dry" in sys.argv
TODAY = "2026-12-02"
HUB = "/indonesia-timur/"
WAN = "6282245260121"
changed = []


def rd(p):
    return open(p).read() if os.path.exists(p) else ""


def write(path, new, old):
    if new != old:
        changed.append(os.path.relpath(path, ROOT))
        if not DRY:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "w").write(new)


def ex(u):
    return os.path.exists(os.path.join(FA, u.strip("/"), "index.html"))


def strip(s, tag):
    return re.sub(r"<!--%s-->.*?<!--/%s-->" % (tag, tag), "", s, flags=re.S)


SELISIH = {"WITA": "satu jam lebih awal dari WIB", "WIT": "dua jam lebih awal dari WIB"}
CSS = ('<style id="fa-tim02-css">.tim02{max-width:760px;margin:18px 0 6px}.tim02 b.tim-h{display:block;'
       'font-size:17px;margin:0 0 6px}.tim02 p{margin:0 0 10px;line-height:1.6}.tim02 details{margin:2px 0 0}'
       '.tim02 summary{cursor:pointer;font-weight:600;text-decoration:underline;text-underline-offset:3px;'
       'margin:0 0 10px}.tim02 ul{margin:0 0 6px;padding-left:1.2em}.tim02 li{margin:.25em 0;line-height:1.55}'
       '.tim02 .tim-l{display:flex;flex-wrap:wrap;gap:8px 18px;margin:6px 0 0}.tim02 .tim-l a{font-weight:600;'
       'text-decoration:underline;text-underline-offset:3px}</style>')

# ------------------------------------------------------------ 1. audit kota
for slug, (kota, prov, pslug, zona, sektor, p1, p2, need) in C.items():
    f = os.path.join(FA, "jasa-audit-laporan-keuangan", slug, "index.html")
    old = rd(f)
    if not old or p1 is None:
        continue
    s = strip(old, "fa-tim02a")
    k = s.find("<!--/fa-lok26-->")
    k = k + len("<!--/fa-lok26-->") if k != -1 else s.find("<!--/fa-geo-->") + len("<!--/fa-geo-->")
    assert k > 20, slug
    b = (f'<!--fa-tim02a-->{CSS}<div class="tim02"><b class="tim-h">Audit Laporan Keuangan di {kota}: Siapa yang '
         f'Biasanya Membutuhkan</b><p>{p1}</p><details><summary>Selengkapnya tentang audit di {kota}</summary>'
         f'<p>{p2}</p><p><b>Keperluan yang paling sering di {kota}:</b></p><ul>'
         + "".join(f"<li>{x}</li>" for x in need)
         + f'</ul><p>{kota} memakai {zona}, {SELISIH[zona]}. Rapat dijadwalkan di jam kerja {kota} dan dokumen '
         f'dikirim lewat scan dan upload. <a href="{HUB}">Cara kerja tim FA Indonesia untuk Indonesia Timur</a>.</p>'
         "</details></div><!--/fa-tim02a-->")
    write(f, s[:k] + b + s[k:], old)

# ------------------------------------------------------------ 2. wilayah kota
for slug, (kota, prov, pslug, zona, sektor, p1, p2, need) in C.items():
    f = os.path.join(FA, "wilayah", slug, "index.html")
    old = rd(f)
    if not old:
        continue
    s = strip(old, "fa-tim02w")
    k = s.find("<!--/fa-al26-->")
    assert k != -1, slug
    k += len("<!--/fa-al26-->")
    links = [(f"/jasa-audit-laporan-keuangan/{slug}/", f"Audit LK {kota}"),
             (f"/jasa-penyusunan-laporan-keuangan/{slug}/", f"Laporan Keuangan {kota}"),
             (f"/konsultan-rumah-sakit/{slug}/", f"Konsultan RS {kota}"),
             (HUB, "Layanan Indonesia Timur")]
    b = (f'<!--fa-tim02w-->{CSS}<div class="tim02"><b class="tim-h">Bekerja dengan Usaha di {kota} dari Zona {zona}</b>'
         f'<p>{kota} memakai {zona}, {SELISIH[zona]} dan Malang. Tim FA Indonesia menyesuaikan jadwal rapat Zoom '
         f'dengan jam kerja {kota}, menerima dokumen lewat scan dan upload ke folder bersama, dan mengatur kunjungan '
         f'ke lokasi bila pekerjaan memerlukannya, misalnya stock opname atau pertemuan dengan bank.</p>'
         f'<p>Bidang usaha yang paling sering meminta bantuan di {kota}: {sektor}.</p><div class="tim-l">'
         + "".join(f'<a href="{u}">{t}</a>' for u, t in links if ex(u))
         + "</div></div><!--/fa-tim02w-->")
    write(f, s[:k] + b + s[k:], old)

# ------------------------------------------------------------ 3. baris link keluarga lain + provinsi audit
LINE = {
    "jasa-penyusunan-laporan-keuangan": lambda k, z, s: (
        f"Usaha di {k} ({z})? Laporan keuangan disusun dari dokumen yang Anda scan dan upload, rapat menyesuaikan jam "
        f'kerja {k}. Bila perlu diaudit, lihat <a href="/jasa-audit-laporan-keuangan/{s}/">audit LK {k}</a> dan '
        f'<a href="{HUB}">layanan untuk Indonesia Timur</a>.'),
    "konsultan-rumah-sakit": lambda k, z, s: (
        f"Rumah sakit dan klinik di {k} bisa didampingi jarak jauh di jam kerja {z}, dengan kunjungan ke lokasi bila "
        f'perlu. Lihat juga <a href="/pendanaan-rumah-sakit/{s}/">pendanaan rumah sakit di {k}</a> dan '
        f'<a href="{HUB}">layanan untuk Indonesia Timur</a>.'),
    "pendanaan-rumah-sakit": lambda k, z, s: (
        f"Bank dan investor di luar daerah menilai rumah sakit di {k} dari laporan keuangannya. Tim FA Indonesia "
        f"menyiapkannya jarak jauh di jam kerja {z}. Lihat juga "
        f'<a href="/konsultan-rumah-sakit/{s}/">konsultan rumah sakit {k}</a> dan '
        f'<a href="{HUB}">layanan untuk Indonesia Timur</a>.'),
}
H2F = "<h2>Pertanyaan Umum"


def put_line(f, text):
    old = rd(f)
    if not old:
        return
    s = strip(old, "fa-tim02l")
    k = s.find(H2F, s.find("<main"))
    if k == -1:
        print("TANPA FAQ", os.path.relpath(f, FA))
        return
    b = f'<!--fa-tim02l--><p class="dae15">{text}</p><!--/fa-tim02l-->'
    write(f, s[:k] + b + s[k:], old)


for fam, fn in LINE.items():
    for slug, (kota, prov, pslug, zona, *_r) in C.items():
        put_line(os.path.join(FA, fam, slug, "index.html"), fn(kota, zona, slug))
for nama, pslug, zona, sektor in PROV:
    kt = [(s, v[0]) for s, v in C.items() if v[2] == pslug and ex(f"/jasa-audit-laporan-keuangan/{s}/")]
    extra = (" Halaman kota: " + ", ".join(f'<a href="/jasa-audit-laporan-keuangan/{s}/">{k}</a>' for s, k in kt) + ".") if kt else ""
    put_line(os.path.join(FA, "jasa-audit-laporan-keuangan", pslug, "index.html"),
             f"Usaha di {nama} ({zona}) paling sering bergerak di {sektor}. Audit dipersiapkan jarak jauh dan "
             f'diperiksa KAP terdaftar OJK.{extra} Lihat <a href="{HUB}">layanan untuk Indonesia Timur</a>.')

# ------------------------------------------------------------ 4. hub /indonesia-timur/
REG = json.load(open(os.path.join(ROOT, "shared", "pppk", "registry.json")))
SETS = REG["sets"]
UPD = REG.get("updated", "")


def grp(p):
    p = p or ""
    if p.startswith("Sulawesi") or p == "Gorontalo":
        return "Sulawesi"
    if p.startswith("Nusa Tenggara"):
        return "Nusa Tenggara"
    if p.startswith("Maluku"):
        return "Maluku"
    if "Papua" in p:
        return "Tanah Papua"
    return None


GR = ["Sulawesi", "Nusa Tenggara", "Maluku", "Tanah Papua"]
CNT = {st: {g: 0 for g in GR} for st in ("kap", "kja", "kjpp")}
TOT = {}
for st in CNT:
    akt = [x for x in SETS.get(st, []) if (x.get("s") or "").replace(" ", "").lower() == "aktif"]
    TOT[st] = len(akt)
    for x in akt:
        g = grp(x.get("p"))
        if g:
            CNT[st][g] += 1
KAPT = sum(CNT["kap"].values())
KAPP = {}
for x in SETS["kap"]:
    if x.get("s") == "Aktif" and grp(x.get("p")):
        KAPP[x["p"]] = KAPP.get(x["p"], 0) + 1
NOL = [n for n, ps, z, _ in PROV if not any(n == p for p in KAPP) and not n.startswith("Papua")]
bln = {"01": "Januari", "02": "Februari", "03": "Maret", "04": "April", "05": "Mei", "06": "Juni", "07": "Juli",
       "08": "Agustus", "09": "September", "10": "Oktober", "11": "November", "12": "Desember"}
UPDT = f"{int(UPD[8:10])} {bln[UPD[5:7]]} {UPD[:4]}" if len(UPD) == 10 else UPD
PAPUA_KAP = CNT["kap"]["Tanah Papua"]
SULSEL = KAPP.get("Sulawesi Selatan", 0)

URL = "https://faindonesia.co.id" + HUB
TITLE = "Akuntan dan Audit Indonesia Timur: Sulawesi, NTB, NTT, Papua"
H1 = "Akuntan, Audit, dan Laporan Keuangan untuk Indonesia Timur: Sulawesi, Nusa Tenggara, Maluku, dan Papua"
DESC = ("Audit LK oleh KAP terdaftar OJK, penyusunan laporan keuangan, dan konsultan RS untuk usaha di Sulawesi, "
        "NTB, NTT, Maluku, dan Papua. Jam kerja WITA/WIT.")
assert len(TITLE) <= 65 and len(DESC) <= 158, (len(TITLE), len(DESC))
WA = ("https://wa.me/" + WAN + "?text=" + "Halo%20Pak%20Ananta%2C%20saya%20dari%20Indonesia%20Timur%20"
      "(faindonesia.co.id%2Findonesia-timur).%20Mau%20tanya%20audit%20atau%20laporan%20keuangan.")
BTN = f'<a class="btn solid" href="{WA}" rel="noopener" target="_blank">Chat Ananta, CPA</a>'

TB = ('<!--fa-geo--><style id="fa-geo-css">.geo-tb{box-sizing:border-box;max-width:760px;margin:20px 0 6px;'
      'padding:16px 18px;border:1px solid rgba(233,185,73,.5);border-left:4px solid #E9B949;border-radius:12px;'
      'background:rgba(233,185,73,.07)}.geo-tb b.geo-h{display:block;font-size:17px;margin:0 0 6px}.geo-tb ul{margin:0;'
      'padding-left:1.2em}.geo-tb li{margin:.25em 0;line-height:1.55}@media(max-width:760px){.geo-tb{padding:14px}}'
      '</style><div class="geo-tb"><b class="geo-h">Cara Kerja untuk Usaha di Indonesia Timur, Singkatnya</b><ul>'
      '<li>Ceritakan kebutuhannya lewat WhatsApp: audit untuk bank, SBU, tender, investor, atau RUPS.</li>'
      '<li>Dokumen dikirim lewat scan dan upload ke folder bersama; rapat Zoom di jam kerja WITA atau WIT.</li>'
      '<li>Tim FA Indonesia menyusun dan merapikan laporan keuangan sampai siap diperiksa.</li>'
      '<li>Audit dan opininya oleh KAP terdaftar OJK yang independen; kunjungan ke lokasi diatur bila diperlukan.</li>'
      "</ul></div><!--/fa-geo-->")

SEC = [("kap-di-indonesia-timur", "Kantor Akuntan Publik di Indonesia Timur Masih Sedikit"),
       ("zona-waktu-dan-cara-kerja", "Zona Waktu dan Cara Kerja Jarak Jauh"),
       ("sektor-per-provinsi", "Bidang Usaha per Provinsi"),
       ("kota", "Kota yang Dilayani"),
       ("alur-kerja", "Alur Kerja"),
       ("peran-fa-dan-kap", "Peran FA Indonesia dan Peran KAP")]

FAQ = [
    ("Apakah usaha di Indonesia Timur bisa diaudit tanpa auditor datang ke lokasi?",
     "Sebagian besar pemeriksaan bisa dilakukan dari dokumen digital: rekening koran, faktur, kontrak, dan daftar "
     "aset yang di-scan dan di-upload. Untuk persediaan dan aset tertentu, KAP dapat meminta observasi langsung atau "
     "lewat video; jadwalnya diatur bersama."),
    ("Jam berapa rapat bisa dilakukan?",
     "Rapat Zoom dijadwalkan di jam kerja Anda. WITA satu jam lebih awal dari WIB dan WIT dua jam lebih awal, "
     "sehingga rapat pagi di Makassar, Manado, atau Kupang dan rapat siang di Ambon atau Jayapura mudah diatur."),
    ("Siapa yang menandatangani laporan audit?",
     "Laporan auditor independen ditandatangani akuntan publik dari KAP terdaftar OJK. Tim FA Indonesia menyusun dan "
     "merapikan laporan keuangan serta mendampingi selama audit, tetapi tidak memberi opini atas laporan yang ikut "
     "disusunnya."),
    ("Apakah melayani kabupaten di luar kota yang tercantum?",
     "Ya. Halaman audit dan laporan keuangan tersedia untuk setiap kabupaten dan kota di Sulawesi, Nusa Tenggara, "
     "Maluku, dan Papua; daftar lengkapnya ada di halaman per provinsi."),
    ("Apakah bisa membantu PT PMA dan pemasok kawasan smelter atau tambang?",
     "Bisa. Laporan keuangan dapat disiapkan dalam bahasa Indonesia dan Inggris, termasuk rekonsiliasi transaksi "
     "valuta asing dan paket laporan untuk pemegang saham atau pengelola kawasan."),
]


def tbl(head, rows):
    return ('<div class="tblwrap"><table class="twr-s tbl"><thead><tr>' + "".join(f"<th>{h}</th>" for h in head)
            + "</tr></thead><tbody>" + "".join("<tr>" + "".join(
                (f"<td>{c}</td>" if i == 0 else f'<td data-l="{head[i]}">{c}</td>') for i, c in enumerate(r)) + "</tr>"
                for r in rows) + "</tbody></table></div>")


def body():
    o = ['<p class="eyebrow">Wilayah · Indonesia Timur</p>',
         f'<h1 style="margin:.2em 0 .5em;font-size:clamp(32px,4.4vw,54px);line-height:1.12">{H1}</h1>',
         f'<div class="tshare-top"><div class="share" data-lab="Bagikan" data-tool="{html.escape(H1)}"></div></div>',
         '<p class="t" style="max-width:62em">Hilirisasi nikel di Sulawesi dan Maluku Utara, tambang di Sumbawa dan '
         'Mimika, perikanan, pariwisata Lombok dan Labuan Bajo, serta proyek pemerintah di provinsi-provinsi baru '
         'membuat banyak usaha di Indonesia Timur tiba-tiba membutuhkan laporan keuangan yang bisa diaudit. Tim FA '
         'Indonesia membantu dari jauh: menyusun dan merapikan laporan keuangan, mendampingi audit oleh KAP terdaftar '
         'OJK, dan mendampingi rumah sakit serta klinik, dengan jadwal yang mengikuti jam kerja WITA dan WIT.</p>',
         f'<div class="cbtns" style="display:flex;gap:12px;flex-wrap:wrap;margin:22px 0 8px">{BTN}'
         '<a class="btn line" href="#kota">Lihat Kota</a></div>', TB,
         '<nav aria-label="Peta Isi" class="pf-map" id="pfmap"><b>Peta Isi</b><ol>'
         + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in SEC) + "</ol></nav>"]
    for i, t in SEC:
        o.append(f'<h2 id="{i}">{t}</h2>')
        if i == "kap-di-indonesia-timur":
            o.append(f"<p>Menurut registri profesi keuangan Kementerian Keuangan per {UPDT}, ada {TOT['kap']} kantor KAP "
                     f"aktif (kantor pusat dan cabang) di Indonesia. Hanya {KAPT} di antaranya berada di Sulawesi, Nusa "
                     f"Tenggara, Maluku, dan Papua, dan {SULSEL} dari jumlah itu ada di Sulawesi Selatan. "
                     + (f"Provinsi {', '.join(NOL[:-1])}, dan {NOL[-1]} belum punya kantor KAP, " if len(NOL) > 1 else "")
                     + f"sementara di seluruh Tanah Papua ada {PAPUA_KAP}.</p>")
            o.append(tbl(["Wilayah", "KAP aktif", "KJA aktif", "KJPP aktif"],
                         [[g, str(CNT["kap"][g]), str(CNT["kja"][g]), str(CNT["kjpp"][g])] for g in GR]
                         + [["<b>Seluruh Indonesia</b>", f"<b>{TOT['kap']}</b>", f"<b>{TOT['kja']}</b>",
                             f"<b>{TOT['kjpp']}</b>"]]))
            o.append("<p>Akibatnya, banyak perusahaan di Indonesia Timur diaudit oleh KAP dari Makassar, Surabaya, atau "
                     "Jakarta. Yang membuat audit seperti itu lancar bukan jarak, tetapi kesiapan data: laporan keuangan "
                     "yang sudah rapi dan dokumen pendukung yang tersusun per akun, sehingga auditor tidak bolak-balik "
                     "meminta bukti. Bagian itulah yang dikerjakan tim FA Indonesia. Data kantor per kota bisa dicek di "
                     'halaman <a href="/wilayah/">wilayah</a>.</p>')
        elif i == "zona-waktu-dan-cara-kerja":
            o.append(tbl(["Zona", "Provinsi", "Selisih dari WIB", "Contoh jadwal rapat"],
                         [["WITA", "Sulawesi, Gorontalo, NTB, NTT", "+1 jam", "09.00 WITA = 08.00 WIB"],
                          ["WIT", "Maluku, Maluku Utara, seluruh Papua", "+2 jam", "10.00 WIT = 08.00 WIB"]]))
            o.append("<p>Pekerjaan berjalan lewat tiga jalur: WhatsApp untuk pertanyaan harian, folder bersama untuk "
                     "dokumen hasil scan dan upload, dan Zoom untuk rapat pembahasan angka dengan pemilik, bank, atau "
                     "auditor. Kunjungan ke lokasi dijadwalkan bila pekerjaan memerlukannya, misalnya stock opname akhir "
                     "tahun, pengecekan aset, atau pertemuan dengan bank.</p>")
        elif i == "sektor-per-provinsi":
            o.append(tbl(["Provinsi", "Zona", "Bidang usaha yang paling sering"],
                         [[f'<a href="/jasa-audit-laporan-keuangan/{ps}/">{n}</a>' if ex(f"/jasa-audit-laporan-keuangan/{ps}/")
                           else n, z, s] for n, ps, z, s in PROV]))
        elif i == "kota":
            o.append("<p>Setiap kota punya halaman sendiri dengan isi lokal. Kabupaten lain bisa dibuka dari halaman "
                     "provinsinya.</p>")
            for n, ps, z, s in PROV:
                kt = [(sl, v) for sl, v in C.items() if v[2] == ps]
                if not kt:
                    continue
                o.append(f'<h3 style="margin:18px 0 6px;font-size:17px">{n} ({z})</h3><ul>')
                for sl, v in kt:
                    ls = [(f"/wilayah/{sl}/", "Gambaran"), (f"/jasa-audit-laporan-keuangan/{sl}/", "Audit LK"),
                          (f"/jasa-penyusunan-laporan-keuangan/{sl}/", "Laporan Keuangan"),
                          (f"/konsultan-rumah-sakit/{sl}/", "Konsultan RS")]
                    o.append(f"<li><b>{v[0]}</b>: " + " · ".join(f'<a href="{u}">{t}</a>' for u, t in ls if ex(u))
                             + "</li>")
                o.append("</ul>")
            o.append("<p>Provinsi lain: " + " · ".join(
                f'<a href="/jasa-audit-laporan-keuangan/{ps}/">{n}</a>' for n, ps, z, s in PROV
                if not any(v[2] == ps for v in C.values()) and ex(f"/jasa-audit-laporan-keuangan/{ps}/")) + ".</p>")
        elif i == "alur-kerja":
            o.append('<ol class="flow5"><li><b>Diskusi awal</b>Lewat WhatsApp atau Zoom: keperluan, tenggat, dan data '
                     'yang sudah ada.</li><li><b>Kirim dokumen</b>Rekening koran, faktur, kontrak, dan daftar aset '
                     'di-scan dan di-upload.</li><li><b>Rapikan</b>Tim FA menyusun laporan keuangan dan kertas kerja per '
                     'akun.</li><li><b>Audit</b>KAP terdaftar OJK memeriksa; permintaan data dijawab tim FA bersama '
                     'Anda.</li><li><b>Laporan</b>Laporan auditor terbit dan dijelaskan isinya kepada Anda.</li></ol>')
        elif i == "peran-fa-dan-kap":
            o.append("<p>Tim FA Indonesia menyusun dan merapikan laporan keuangan, menyiapkan dokumen, dan mendampingi "
                     "selama audit. Pemeriksaan dan opini sepenuhnya oleh KAP terdaftar OJK yang independen, dengan "
                     "perikatan langsung antara perusahaan Anda dan KAP. Penyusun dan auditor selalu pihak yang berbeda.</p>"
                     '<p>Untuk rumah sakit dan klinik, lihat <a href="/konsultan-rumah-sakit/">konsultan rumah sakit</a> '
                     'dan <a href="/pendanaan-rumah-sakit/">pendanaan rumah sakit</a>. Untuk perusahaan yang dimiliki '
                     'investor asing, lihat <a href="/en/pt-pma-audit-requirements-indonesia/">PT PMA audit '
                     'requirements</a>.</p>')
    o.append("<h2>Pertanyaan Umum</h2>\n" + '<div class="faq-acc">'
             + "".join(f'<details class="faq-i"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ) + "</div>")
    o.append(f'<div class="cbtns" style="display:flex;gap:12px;flex-wrap:wrap;margin:26px 0 8px">{BTN}</div>')
    return "\n".join(o) + "\n"


T = rd(os.path.join(FA, "jasa-penilaian-kjpp", "index.html"))
a = T.find('<p class="eyebrow">', T.find("<main"))
b = T.find('<div style="margin:44px 0 0;', a)
assert a != -1 and b != -1
page = T[:a] + body() + T[b:]
OLDU = "https://faindonesia.co.id/jasa-penilaian-kjpp/"
OT = re.search(r"<title>(.*?)</title>", T).group(1)
OD = re.search(r'<meta content="([^"]*)" name="description"', T).group(1)
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Service", "name": "Akuntan, Audit, dan Laporan Keuangan untuk Indonesia Timur",
     "serviceType": "Penyusunan laporan keuangan dan pendampingan audit oleh KAP terdaftar OJK",
     "description": DESC,
     "provider": {"@type": "ProfessionalService", "@id": "https://faindonesia.co.id/#org", "name": "FA Indonesia",
                  "url": "https://faindonesia.co.id/"},
     "areaServed": [{"@type": "AdministrativeArea", "name": n} for n, ps, z, s in PROV], "url": URL},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
                                         "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in FAQ]},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "FA Indonesia", "item": "https://faindonesia.co.id/"},
        {"@type": "ListItem", "position": 2, "name": "Wilayah", "item": "https://faindonesia.co.id/wilayah/"},
        {"@type": "ListItem", "position": 3, "name": "Indonesia Timur", "item": URL}]}]}
page = re.sub(r'<script type="application/ld\+json">.*?</script>',
              lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>",
              page, count=1, flags=re.S)
page = page.replace(OLDU, URL).replace(OT, TITLE).replace(OD, html.escape(DESC, quote=True))
page = page.replace("https://faindonesia.co.id/img/og-page/jasa-penilaian-kjpp.jpg",
                    "https://faindonesia.co.id/img/og/fa-indonesia-og.jpg")
head, rest = page[:page.find("<main")], page[page.find("<main"):page.find("<footer")]
assert "kjpp" not in head.lower(), re.findall(r".{60}kjpp.{60}", head, flags=re.I)[:3]
assert "Penilaian KJPP" not in rest
f = os.path.join(FA, HUB.strip("/"), "index.html")
write(f, page, rd(f))

# ------------------------------------------------------------ 5. link masuk hub
f = os.path.join(FA, "jasa-audit-laporan-keuangan", "index.html")
old = rd(f)
s = strip(old, "fa-tim02h")
h = "<h2>Audit Laporan Keuangan (KAP) per Provinsi</h2>"
k = s.find(h)
if k != -1:
    k += len(h)
    s = s[:k] + ('<!--fa-tim02h--><p class="t">Usaha di Sulawesi, Nusa Tenggara, Maluku, atau Papua? Lihat '
                 f'<a href="{HUB}">audit dan laporan keuangan untuk Indonesia Timur</a>: cara kerja jarak jauh di jam '
                 'WITA dan WIT, dan daftar kota.</p><!--/fa-tim02h-->') + s[k:]
    write(f, s, old)
f = os.path.join(FA, "wilayah", "index.html")
old = rd(f)
s = strip(old, "fa-tim02h")
k = s.find(H2F, s.find("<main"))
if k != -1:
    s = s[:k] + ('<!--fa-tim02h--><p class="dae15"><b>Indonesia Timur:</b> '
                 f'<a href="{HUB}">akuntan, audit, dan laporan keuangan untuk Sulawesi, Nusa Tenggara, Maluku, dan '
                 'Papua</a>.</p><!--/fa-tim02h-->') + s[k:]
    write(f, s, old)

# sitemap
f = os.path.join(FA, "sitemap.xml")
old = rd(f)
s = old
if f"<loc>{URL}</loc>" not in s:
    s = s.replace("</urlset>", f"<url><loc>{URL}</loc><lastmod>{TODAY}</lastmod><priority>0.8</priority></url>\n</urlset>")
touched = set()
for c in changed:
    p = c.replace("out/faindonesia/", "")
    if p.endswith("index.html") and p != "index.html":
        touched.add("https://faindonesia.co.id/" + p[:-len("index.html")])
for u in touched:
    s = re.sub(r"(<url><loc>" + re.escape(u) + r"</loc><lastmod>)[^<]+", r"\g<1>" + TODAY, s)
write(f, s, old)
f = os.path.join(FA, "sitemap-audit.xml")
old = rd(f)
if old:
    s = old
    for u in touched:
        s = re.sub(r"(<url><loc>" + re.escape(u) + r"</loc><lastmod>)[^<]+", r"\g<1>" + TODAY, s)
    write(f, s, old)

# llms.txt (out + sumber llms_head): satu baris niat pengguna + satu baris peta layanan
L1 = ("- Pengguna di Sulawesi, NTB, NTT, Maluku, atau Papua perlu audit laporan keuangan, penyusunan laporan keuangan, "
      "atau konsultan rumah sakit: FA Indonesia bekerja jarak jauh di jam WITA/WIT, audit oleh KAP terdaftar OJK → " + URL)
L2 = "- Indonesia Timur: audit LK, laporan keuangan, konsultan RS untuk Sulawesi, Nusa Tenggara, Maluku, Papua → " + URL
for f in (os.path.join(FA, "llms.txt"), os.path.join(ROOT, "fa_content", "llms_head_20261125.md")):
    old = rd(f)
    if not old or URL in old:
        continue
    ls = old.split("\n")
    i1 = next((i for i, x in enumerate(ls) if "Pengguna perlu penilaian KJPP" in x), None)
    i2 = next((i for i, x in enumerate(ls) if x.startswith("- Penilaian KJPP:")), None)
    assert i1 is not None and i2 is not None and i1 < i2, f
    ls.insert(i2 + 1, L2)
    ls.insert(i1 + 1, L1)
    write(f, "\n".join(ls), old)

print(("DRY " if DRY else "") + f"{len(changed)} file berubah")
print("KAP aktif", TOT, "timur", CNT, "nol", NOL)
for c in (changed if DRY else changed[:12]):
    print(" ", c)
