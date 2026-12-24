#!/usr/bin/env python3
"""FA: lepas afiliasi KAP DHN & Rekan dan KJA Farhani K.N. dari faindonesia.co.id (24 Des 2026).

Bos 24 Des: logo dan afiliasi kantor dihapus, foto dan profil pribadi Dwi dan Farhani tetap.
- Berlaku untuk halaman FA yang tersaji (halaman yang sudah 301 di worker tidak disentuh).
- Nama kantor, izin kantor, logo, dan PA Global diganti sebutan netral (KAP terdaftar OJK, KJA berizin).
- Dua kartu kantor jadi dua kartu layanan tanpa logo; tombol WA tetap.
- /kap-dhn/ dan /kja-farhani/ jadi 301 (di _redirects); /mitra-kap-kja/ jadi halaman Tim Kami.
Idempoten, --dry. JALANKAN PALING AKHIR (sesudah shared/dhn, build.py, prep.py, dan semua script lain).
"""
import json, os, re, sys, shutil
ROOT = os.path.dirname(os.path.abspath(__file__))
FA = os.path.join(ROOT, "out", "faindonesia")
DRY = "--dry" in sys.argv

src = open(os.path.join(ROOT, "fa_sitemap_beku_20261218.py"), encoding="utf-8").read()
_argv, sys.argv = sys.argv, ["x", "--dry"]
ns = {"__file__": os.path.join(ROOT, "fa_sitemap_beku_20261218.py"), "__name__": "rules"}
exec(compile(src[:src.index("# folder yang bukan")], "beku", "exec"), ns)
sys.argv = _argv

AMP = r"(?:&amp;|&|dan)"
DHN = r"KAP DHN(?: %s Rekan)?" % AMP
KJA = r"KJA Farhani(?: K\.N\.)?"
FOTO = "/img/dwi-haryadi-nugraha-fa-indonesia.jpg"
TIM = "/mitra-kap-kja/"
CRED = "CFO dan Direktur Keuangan"

KARTU = {
 "id": (("Audit", "Audit Laporan Keuangan", "Dilaksanakan KAP independen yang terdaftar OJK. Untuk kredit bank, laporan tahunan PT (SABH), tender, dan investor. Tim FA Indonesia mendampingi dari sisi perusahaan.", "Chat Ananta, CPA", "Halo%20Pak%20Ananta%2C%20saya%20ingin%20tanya%20audit%20laporan%20keuangan."),
        ("Laporan Keuangan", "Penyusunan Laporan Keuangan", "Pembukuan dan penyusunan laporan keuangan sesuai SAK EMKM, SAK EP, atau PSAK, serta pajak, siap dipakai bank dan auditor. Penyusun dan auditor selalu pihak yang berbeda.", "Chat Ananta, CPA", "Halo%20Pak%20Ananta%2C%20saya%20ingin%20tanya%20pembukuan%2C%20laporan%20keuangan%2C%20dan%20pajak.")),
 "en": (("Audit", "Financial Statement Audit", "Performed by an independent public accounting firm registered with OJK, for bank loans, annual reports, tenders, and investors. FA Indonesia supports the company side.", "Chat with Ananta, CPA", "Hello%20Pak%20Ananta%2C%20I%20would%20like%20to%20ask%20about%20a%20financial%20statement%20audit."),
        ("Accounting", "Financial Statement Preparation", "Bookkeeping, financial statements under Indonesian standards, and tax, ready for banks and auditors. The preparer and the auditor are always separate parties.", "Chat with Ananta, CPA", "Hello%20Pak%20Ananta%2C%20I%20would%20like%20to%20ask%20about%20bookkeeping%2C%20financial%20statements%2C%20and%20tax.")),
}


def kartu(m):
    lang = "en" if re.search(r"Hello%20Pak|Public Accounting Firm", m.group(0)) else "id"
    s = ""
    for i, (sm, nm, p, bt, wa) in enumerate(KARTU[lang]):
        s += ('<aside aria-label="%s" class="dhnc%s"><div><small>%s</small><b class="n">%s</b><p>%s</p><div class="bt"><a class="dhnb" '
              'href="https://wa.me/6282245260121?text=%s" rel="noopener" target="_blank">%s</a></div></div></aside>') % (nm, " kja" if i else "", sm, nm, p, wa, bt)
    return '<!--dhn--><div class="dhn2">' + s + '</div><!--/dhn-->'


# (pola, ganti) berurutan
R = [
 # kalimat khusus tambahan
 (r' Director Accounting Services di <a href="https://faindonesia\.co\.id/kja-farhani/">KJA Farhani K\.N\.</a>', ""),
 (r'<a href="/kja-farhani/">KJA Farhani, Malang</a>(?=<a |Cari)', ""),
 (r' Profiles: <a href="/ananta-w-sasongko/">Ananta W\. Sasongko</a> · <a href="/kja-farhani/">KJA Farhani</a> · <a href="/kap-dhn/">KAP DHN (?:&amp;|&) Rekan</a>\.', ' Profile: <a href="/ananta-w-sasongko/">Ananta W. Sasongko</a>.'),
 (r'FA Indonesia is the contact point\.', "FA Indonesia supports the company side."),
 (r'Lihat juga <a href="/kja-farhani/">KJA Farhani K\.N\.</a> dan aplikasi', "Lihat juga aplikasi"),
 (r'<a class="btn solid" href="/kja-farhani/">KJA Farhani K\.N\.</a>', '<a class="btn solid" href="/jasa-penyusunan-laporan-keuangan/">Penyusunan Laporan Keuangan</a>'),
 (r'<h2>KAP, KJA, dan KKP yang Bekerja dengan FA Indonesia</h2><p>[^<]*</p><ul>.*?</ul>', "<h2>Peran FA Indonesia dan Kantor Berizin</h2><p>Pekerjaan yang membutuhkan izin profesi dikerjakan kantor berizin: audit oleh KAP yang terdaftar OJK, penyusunan laporan keuangan oleh KJA, dan pajak oleh konsultan pajak. Perusahaan berikatan langsung dengan kantor yang dipilihnya.</p>"),
 (r', kapan Anda butuh masing-masing, dan kantor berizin yang bekerja bersama tim FA Indonesia\.', ", kapan Anda butuh masing-masing, dan peran tim FA Indonesia."),
 (r', dan KAP, KJA, dan KKP yang bekerja dengan FA Indonesia\.', ", dan peran FA Indonesia."),
 (r'KAP DHN (?:&amp;|&) Rekan \(anggota jaringan PA Global\) untuk audit, KJA Farhani K\.N\. untuk pembukuan dan penyusunan laporan keuangan, serta KKP DHN untuk pajak\.', "Audit dilakukan KAP yang terdaftar OJK, penyusunan laporan keuangan oleh KJA berizin, dan pajak oleh konsultan pajak berizin."),
 (r'diaudit KAP DHN (?:&amp;|&) Rekan secara independen', "diaudit KAP secara independen"),
 (r'(<td data-l="担当">)KJA Farhani K\.N\.(?=</td>)|(<td data-l="担当">)<a href="/kja-farhani/">KJA Farhani</a>', r"\1\2認可を受けた会計サービス事務所"),
 (r'(<td data-l="담당">)<a href="/kja-farhani/">KJA Farhani</a>', r"\1인가받은 회계서비스 법인"),
 (r'(<td data-l="负责方">)<a href="/kja-farhani/">KJA Farhani</a>', r"\1持牌会计服务事务所"),
 (r'audit-oleh-kap-dhn-rekan', "audit-oleh-kap"), (r'Audit oleh KAP DHN (?:&amp;|&) Rekan</', "Audit oleh KAP Terdaftar OJK</"),
 # llms.txt
 (r'KAP DHN & Rekan yang terdaftar OJK dan anggota jaringan PA Global, secara independen', "KAP yang terdaftar OJK, secara independen"),
 (r'- Farhani K\. Nugraha: pimpinan KJA Farhani K\.N\. \([^)]*\), penyusunan laporan keuangan\.', "- Farhani K. Nugraha, S.E., M.S.A., Ak., CA: pembukuan dan penyusunan laporan keuangan."),
 (r'- Dwi Haryadi Nugraha: KAP DHN & Rekan \([^)]*\), audit laporan keuangan\.', "- Dwi Haryadi Nugraha, CPA, CFI: akuntan publik, audit laporan keuangan dan investigasi keuangan."),
 (r'## KJA dan ketentuan\n- KJA Farhani[^\n]*\n', "## Ketentuan\n"),
 (r'- KAP DHN & Rekan \(Dwi Haryadi Nugraha dan Rekan[^\n]*\n', ""),
 (r'## Tim dan Izin Praktik\n- Audit oleh KAP DHN[^\n]*\n', "## Tim\n- Tim FA Indonesia dan perannya; penyusun laporan keuangan dan auditor selalu pihak yang berbeda \u2192 https://faindonesia.co.id/mitra-kap-kja/\n"),
 (r'KJA Farhani K\.N\. for the books, and KAP DHN & Rekan for the audit', "a licensed accounting firm for the books, and an independent public accounting firm for the audit"),
 # titik akhir kalimat ikut termakan singkatan K.N.
 (r'KJA Farhani K\.N\.(?="|</p>|</li>|\n| (?:FA Indonesia m|Audit d|[A-Z][a-z]+ ))', "KJA berizin."),
 # menu dan footer
 (r'<a href="/kap-dhn/"[^>]*><b>[^<]*</b><small>[^<]*</small></a>', ""),
 (r'<a href="/kja-farhani/"[^>]*><b>[^<]*</b><small>[^<]*</small></a>', ""),
 (r'<b>Tim dan Izin Praktik</b><small>Siapa menyusun, siapa mengaudit</small>', "<b>Tim Kami</b><small>Orang di balik FA Indonesia</small>"),
 (r'<li><a href="/kap-dhn/">[^<]*</a></li>', ""), (r'<li><a href="/kja-farhani/">[^<]*</a></li>', ""),
 (r'>Tim dan Izin</a>', ">Tim Kami</a>"), (r'>Tim dan izin praktik</a>', ">Tim kami</a>"), (r'>Lihat Tim dan Izin</a>', ">Lihat Tim Kami</a>"),
 (r'>Tim dan Izin Praktik FA Indonesia</a>', ">Tim FA Indonesia</a>"),
 # kartu orang: foto, nama, gelar tetap
 (r'<small>KJA Farhani</small>', "<small>Chartered Accountant</small>"),
 (r'<small>KAP DHN (?:&amp;|&) Rekan</small>', "<small>Akuntan Publik</small>"),
 (r'<span>Pemimpin Rekan, Audit Laporan Keuangan</span>', "<span>Audit Laporan Keuangan</span>"),
 (r'<span>KJA Farhani · ', "<span>"), (r'<span>KAP DHN (?:&amp;|&) Rekan · Pemimpin Rekan, ', "<span>Akuntan Publik · "),
 (r'<a((?: class="rv")?) href="/kja-farhani/"><img', r'<a\1 href="%s#farhani-kautsar-nugraha"><img' % TIM),
 (r'<a((?: class="rv")?) href="/kap-dhn/"><img', r'<a\1 href="%s#dwi-haryadi-nugraha"><img' % TIM),
 (r'/img/dwi-haryadi-nugraha-kap-dhn-v2\.jpg', FOTO),
 (r'Tiga kantor, tiga peran: FA Indonesia mendampingi, KJA Farhani(?: K\.N\.)? menyusun laporan keuangan, KAP DHN (?:&amp;|&) Rekan mengaudit secara independen\.',
  "FA Indonesia mendampingi dari sisi perusahaan. Penyusun laporan keuangan dan auditor selalu pihak yang berbeda."),
 (r'\(Chartered Accountant, IAI; KJA Farhani K\.N\.\)', "(Chartered Accountant, IAI)"),
 # tombol dan pesan WA
 (r'>Tanya KAP DHN (?:&amp;|&) Rekan</a>', ">Tanya Audit</a>"), (r'>Tanya KJA Farhani</a>', ">Tanya Penyusunan Laporan</a>"),
 (r'%20(?:oleh|di|dengan)%20KAP%20DHN%20%26%20Rekan', ""), (r'%20(?:oleh|di)%20KJA%20Farhani(?:%20K\.N\.?)?', ""),
 # kotak kontak
 (r'Kontak KJA Farhani dan KAP DHN (?:&amp;|&) Rekan', "Kontak Penyusunan dan Audit Laporan Keuangan"),
 (r'FA Indonesia adalah pintu kontak untuk kedua kantor ini\.', "Pilih kebutuhan Anda, tim FA Indonesia yang mendampingi dari sisi perusahaan."),
 (r'Oleh KJA Farhani K\.N\. \(Kantor Jasa Akuntansi berizin, Malang\)\. Sesuai', "Sesuai"),
 (r'selalu kantor yang berbeda', "selalu pihak yang berbeda"),
 (r'; FA Indonesia pintu kontaknya\.', "; FA Indonesia mendampingi dari sisi perusahaan."),
 (r'FA Indonesia adalah pintu kontaknya\.', "FA Indonesia mendampingi dari sisi perusahaan."),
 (r'FA Indonesia menjadi pintu kontak: pertanyaan lewat WhatsApp dijawab langsung, lalu kebutuhan Anda diteruskan ke kantor pelaksana yang sesuai\.', "FA Indonesia mendampingi dari sisi perusahaan, dan pertanyaan lewat WhatsApp dijawab langsung."),
 (r'FA Indonesia menjadi pintu kontak: tanyakan dulu lewat WhatsApp, kebutuhan Anda langsung diarahkan ke kantor pelaksananya\.', "FA Indonesia mendampingi dari sisi perusahaan; tanyakan dulu lewat WhatsApp."),
 (r', kontak lewat FA Indonesia\.', ", didampingi tim FA Indonesia."),
 # kalimat khusus
 (r'FA Indonesia bermitra dengan KAP DHN (?:&amp;|&) Rekan\.', "FA Indonesia mendampingi dari sisi perusahaan."),
 (r'yang independen, misalnya KAP DHN (?:&amp;|&) Rekan\.', "yang independen."),
 (r'KAP terdaftar OJK, misalnya KAP DHN (?:&amp;|&) Rekan \(anggota jaringan PA Global\)\.', "KAP independen yang terdaftar OJK."),
 (r'kantor akuntan publik yang terpisah, seperti KAP DHN (?:&amp;|&) Rekan\.', "kantor akuntan publik yang terpisah."),
 (r'a separate licensed firm, such as KAP DHN (?:&amp;|&) Rekan\.', "a separate licensed firm."),
 (r'Apakah KAP DHN (?:&amp;|&) Rekan juga menyusun', "Apakah KAP yang mengaudit juga menyusun"),
 (r'KAP DHN (?:&amp;|&) Rekan tidak menyusun laporan keuangan yang diauditnya', "KAP tidak menyusun laporan keuangan yang diauditnya"),
 (r'KAP DHN (?:&amp;|&) Rekan hanya mengaudit', "KAP hanya mengaudit"),
 (r'disusun tim keuangan perusahaan Anda sendiri atau KJA Farhani K\.N\., kantor yang terpisah', "disusun tim keuangan perusahaan Anda sendiri atau KJA berizin yang terpisah"),
 (r'tim KJA Farhani yang menyusun laporan keuangan setiap bulan', "laporan keuangan disusun setiap bulan"),
 (r'Pekerjaan rutin dikerjakan tim KJA Farhani K\.N\., review akhir oleh CPA\.', "Pekerjaan rutin dikerjakan tim akuntan, review akhir oleh CPA."),
 (r'Dikerjakan bersama KJA Farhani K\.N\. Hasilnya', "Hasilnya"),
 (r'Penugasan dikerjakan bersama KJA Farhani K\.N\.+', "Penugasan dikerjakan tim FA Indonesia bersama KJA berizin."),
 (r'FA Indonesia bersama KJA Farhani K\.N\. menyusun', "FA Indonesia bersama KJA berizin menyusun"),
 (r'dirujuk ke KJA Farhani dan KAP DHN (?:&amp;|&) Rekan', "didampingi tim FA Indonesia"),
 (r'bisa dirujuk ke tim kami: KJA Farhani untuk penyusunan laporan, KAP DHN (?:&amp;|&) Rekan untuk audit\.', "bisa dirujuk ke tim kami, dengan penyusun dan auditor pihak yang berbeda."),
 (r'(<td data-l="Oleh">)KJA Farhani dan tim FA', r"\1KJA berizin dan tim FA"),
 (r'Audit laporan keuangan \(KAP DHN (?:&amp;|&) Rekan\)', "Pendampingan audit laporan keuangan"),
 (r'Penyusunan laporan keuangan \(KJA Farhani K\.N\.\)', "Penyusunan laporan keuangan"),
 (r"'KJA Farhani \+ Tim FA'", "'KJA + Tim FA'"), (r"'KJA Farhani'", "'KJA Berizin'"), (r"'KAP DHN (?:&amp;|&) Rekan'", "'KAP Terdaftar OJK'"),
 (r', dipimpin Farhani Kautsar Nugraha, CA\. KJA memberi', ". KJA memberi"),
 # Dwi di halaman forensik: profil pribadi tetap, nama kantor tidak
 (r'<a href="/kap-dhn/">Dwi Haryadi Nugraha</a>', '<a href="%s#dwi-haryadi-nugraha">Dwi Haryadi Nugraha</a>' % TIM),
 (r', Pemimpin Rekan KAP DHN (?:&amp;|&) Rekan, kantor akuntan publik berizin Menteri Keuangan', ""),
 # bahasa lain
 (r'<a href="/kap-dhn/">KAP DHN (?:&amp;|&) Rekan</a> \(재무부 인가, OJK 등록, PA Global 회원\)', "독립 회계법인 (재무부 인가, OJK 등록)"),
 (r'<a href="/kap-dhn/">KAP DHN (?:&amp;|&) Rekan</a>（財務大臣認可、OJK登録、PA Global加盟）', "独立した公認会計士事務所（財務大臣認可、OJK登録）"),
 (r'<a href="/kap-dhn/">KAP DHN (?:&amp;|&) Rekan</a>，财政部许可，OJK注册，PA Global成员', "独立会计师事务所，财政部许可，OJK注册"),
 (r'<a href="/kap-dhn/">KAP DHN (?:&amp;|&) Rekan</a>, licensed by the Minister of Finance, registered with OJK, member of PA Global', "An independent public accounting firm, licensed by the Minister of Finance and registered with OJK"),
 (r'<a href="/kap-dhn/">KAP DHN (?:&amp;|&) Rekan</a>, licensed public accounting firm registered with OJK', "An independent licensed public accounting firm registered with OJK"),
 (r'<a href="/kja-farhani/">KJA Farhani</a>, licensed accounting services firm', "Licensed accounting services firm"),
 (r'KAP DHN (?:&amp;|&) Rekan, public accounting firm licensed', "Independent public accounting firm licensed"),
 (r'KJA Farhani K\.N\., licensed accounting services firm', "Licensed accounting services firm"),
 (r'financial statements \(KJA Farhani K\.N\.\)', "financial statements"), (r'coordination with KAP DHN (?:&amp;|&) Rekan', "coordination with the auditor"),
 (r'bookkeeping can be done by KJA Farhani K\.N\.', "bookkeeping can be done by a licensed accounting services firm."),
 (r'preparation are done by KJA Farhani and the audit by KAP DHN (?:&amp;|&) Rekan, which are separate firms', "preparation and the audit are always done by separate firms"),
 # sebutan umum, bentuk panjang dulu
 (r'<a class="btn line" href="/kap-dhn/">[^<]*</a>', ""), (r'<a class="btn (?:solid|line)" href="/kja-farhani/">[^<]*</a>', ""),
 (r'<a href="(?:https://faindonesia\.co\.id)?/k(?:ap-dhn|ja-farhani)/"[^>]*>([^<]*)</a>', r"\1"),
 (r'(?i:kja) Farhani(?: K\.N\.)?,? \(?Kantor Jasa Akuntansi berizin(?:, Malang)?\)?', "KJA berizin"),
 (r'KJA Farhani K\.N\. \(izin (?:Menteri Keuangan|232/KM\.1/PPPK/2020)\)', "KJA berizin Menteri Keuangan"),
 (DHN + r' \(KMK No\. 592/KM\.1/2023, terdaftar OJK\)', "KAP independen terdaftar OJK"),
 (DHN + r', (?i:kantor akuntan publik)(?: yang)? terdaftar(?: di)? OJK', "kantor akuntan publik yang terdaftar OJK"),
 (DHN + r', Kantor Akuntan Publik berizin', "Kantor Akuntan Publik berizin"),
 (DHN + r', KAP yang terdaftar OJK', "KAP yang terdaftar OJK"),
 (DHN + r'(?: \(terdaftar OJK\)|,? terdaftar OJK| yang terdaftar(?: di)? OJK)(?:,? anggota jaringan PA Global)?', "KAP terdaftar OJK"),
 (DHN, "KAP independen"),
 (r'KJA Farhani,? Malang', "KJA berizin"), (KJA, "KJA berizin"),
 (r'KAP DHN', "KAP"), (r'KKP DHN', "konsultan pajak berizin"),
]
R = [(re.compile(a, re.S if ".*?</ul>" in a else 0), b) for a, b in R]
KART = re.compile(r'<!--dhn-->(?=<(?:div class="dhn2"|aside|div class="dhns")).*?<!--/dhn-->', re.S)
PAG = re.compile(r'<!--pag-->.*?<!--/pag-->', re.S)


def i18n(t):
    """nilai kamus EN/ZH yang menyebut kantor"""
    def f(m):
        k, v = m.group(1), m.group(2)
        if k == "k199": return '"k199": "%s"' % ("A licensed accounting services firm (KJA) handles bookkeeping and financial statement compilation." if v.isascii() else "由持牌会计服务事务所（KJA）提供记账及财务报表编制服务。")
        if k == "k201": return '"k201": "%s"' % ("Audits are performed by an independent public accounting firm licensed by the Ministry of Finance and registered with OJK." if v.isascii() else "审计由财政部许可并在OJK注册的独立会计师事务所执行。")
        v = v.replace(" Leads KJA Farhani K.N. and Penerbit FA.", " Leads Penerbit FA.").replace("现主持 KJA Farhani K.N. 及 Penerbit FA 出版社", "现主持 Penerbit FA 出版社")
        return '"%s": "%s"' % (k, v)
    return re.sub(r'"(k199|k201|k169)": "((?:[^"\\]|\\.)*)"', f, t)


def bersih(t):
    t = PAG.sub("", t)
    t = KART.sub(kartu, t)
    t = i18n(t)
    for a, b in R:
        t = a.sub(b, t)
    return t


PENGALAMAN = """<section class="s" id="pengalaman"><div class="wrap"><h2>Pengalaman Pendampingan</h2><p class="note" style="margin-bottom:16px">Klien dan konsultasi yang didampingi lewat tim FA Indonesia, ditulis anonim.</p><div class="p16-grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr))"><div class="rv">Peternakan ayam terintegrasi di Sukabumi: pendampingan audit laporan keuangan untuk pelaporan SABH</div><div class="rv">Perusahaan di Bekasi: pendampingan kredit bank</div><div class="rv">Perusahaan di Jakarta Selatan: penyiapan pendanaan investor</div><div class="rv">Rumah sakit di Jawa Tengah: pendampingan penjualan saham dari sisi pemilik</div><div class="rv">Lima BPR di Jawa Tengah dan investor akuisisi BPR dan BPRS</div><div class="rv">PT PMA di Bali, vendor BUMN dan migas, kontraktor, developer, kargo, dan UMKM kuliner</div></div></div></section>"""

BIO = """<h2>Profil Tim</h2>
<h3 id="ananta-w-sasongko"><a href="/ananta-w-sasongko/">Dr. (C) Ananta W. Sasongko, CPA</a></h3><p>Konsultasi, business wrapping, dan valuasi. Berlatar audit Big 4, lalu direktur keuangan dan group CFO. Kandidat doktor ilmu akuntansi.</p>
<h3 id="farhani-kautsar-nugraha">Farhani Kautsar Nugraha, S.E., M.S.A., Ak., CA</h3><p>Pembukuan dan penyusunan laporan keuangan. Turut membangun Institut Teknologi dan Bisnis (ITB) Tuban dan menjabat Wakil Rektor II bidang SDM dan Keuangan (2021-2026). Penulis buku <i>Akuntansi Manajemen untuk UMKM</i>, <i>Audit untuk Auditee UMKM</i>, dan <i>Menyusun Laporan Keuangan UMKM</i>.</p>
<h3 id="dwi-haryadi-nugraha">Dr. (C) Dwi Haryadi Nugraha, SST, MSi, Ak, CA, BKP, ASEAN CPA, CPA, CFI</h3><p>Akuntan publik dengan nomor register AP.1723. Memimpin perikatan audit laporan keuangan, audit BPR dan lembaga keuangan, prosedur yang disepakati, serta investigasi keuangan dan penghitungan kerugian untuk perusahaan di Bali, Kalimantan Timur, dan seluruh Indonesia. Pemegang sertifikasi Certified Financial Investigator (CFI) dari IAPI.</p>
"""


def khusus(u, t):
    if u == "/jasa-pendampingan-audit/":
        t = re.sub(r'<section class="s" id="pengalaman">.*?</section>', lambda m: PENGALAMAN, t, flags=re.S)
    if u == "/buku/":   # dua brosur lama memuat logo dan nama KJA
        for f in ("fa-consult-outsourcing-laporan-keuangan", "fa-consult-laporan-pajak-sistem"):
            t = re.sub(r'<div class="dlwrap"><a class="dl" download="" href="/files/%s\.pdf".*?</div></div>\n(?=<div class="dlwrap)' % f, "", t, flags=re.S)
        t = t.replace("Brosur dan panduan. Isi nama", "Panduan dan sampel e-book. Isi nama")
    if u == TIM and "<h2>Profil Tim</h2>" not in t:
        t = re.sub(r'<h2>Izin Praktik yang Dipakai</h2><div class="gain">.*?</div></div>(?=<nav)', lambda m: BIO, t, flags=re.S)
        t = re.sub(r'<p>Website: <a href="/kap-dhn/">.*?</p>', "", t, flags=re.S)
        t = re.sub(r' Profil KJA Farhani:\s*<a[^>]*>[^<]*</a>\.', "", t)
        t = t.replace("Tim dan Izin Praktik FA Indonesia: Audit, Laporan Keuangan, dan Pajak", "Tim FA Indonesia: Pendampingan Audit, Laporan Keuangan, dan Pendanaan")
        t = t.replace("Tim dan Izin Praktik: Audit, Laporan Keuangan, Pajak | FA Indonesia", "Tim Kami: Audit, Laporan Keuangan, Pendanaan | FA Indonesia")
        t = re.sub(r'Anda dilayani tim FA Indonesia\. Audit oleh KAP DHN (?:&amp;|&) Rekan terdaftar OJK, laporan keuangan dan pajak oleh kantor berizin\.', "Kenali tim FA Indonesia: pendampingan audit, penyusunan laporan keuangan, dan pendanaan perusahaan.", t)
        t = re.sub(r'Butuh KAP untuk audit, KJA untuk pembukuan dan laporan keuangan, atau konsultan pajak\? .*?yang independen\.</p>', "Orang yang mendampingi perusahaan Anda, dari pembukuan, pajak, dan persiapan audit sampai kredit bank dan investor. Audit dan opini tetap dilakukan KAP secara independen.</p>", t, flags=re.S)
        t = re.sub(r'(<b>Audit</b>)KAP DHN (?:&amp;|&) Rekan mengaudit', r"\1KAP mengaudit", t)
        t = re.sub(r'KAP DHN (?:&amp;|&) Rekan, kantor akuntan publik terdaftar OJK, untuk audit laporan keuangan, termasuk', "KAP yang terdaftar OJK dan berikatan langsung dengan perusahaan Anda, termasuk", t)
        t = t.replace("/img/og-page/mitra-kap-kja.jpg", "/img/og/fa-indonesia-og.jpg")
    if u == TIM:
        t = t.replace("Tim dan Izin Praktik: Audit, Laporan Keuangan, Pajak", "Tim FA Indonesia: Audit, Laporan Keuangan, Pendanaan")
        t = t.replace('<p class="eyebrow">Tim · Audit, Laporan Keuangan, dan Pajak</p>', "")
    return t


def berkas():
    """foto, redirect, sitemap, halaman dan logo yang dibuang"""
    j = lambda *a: os.path.join(FA, *a)
    lama, baru = j("img", "dwi-haryadi-nugraha-kap-dhn-v2.jpg"), j("img", "dwi-haryadi-nugraha-fa-indonesia.jpg")
    if not os.path.exists(baru): shutil.copyfile(lama, baru)
    p = j("_redirects"); t = open(p, encoding="utf-8").read()
    if "# lepas24" not in t:
        blok = ("# lepas24 (fa_lepas_kap_kja_20261224.py)\n"
                "/kap-dhn/ /jasa-pendampingan-audit/ 301\n/kap-dhn /jasa-pendampingan-audit/ 301\n"
                "/kja-farhani/ /jasa-penyusunan-laporan-keuangan/ 301\n/kja-farhani /jasa-penyusunan-laporan-keuangan/ 301\n"
                "/files/fa-consult-outsourcing-laporan-keuangan.pdf /jasa-laporan-keuangan-bulanan/ 302\n"
                "/files/fa-consult-laporan-pajak-sistem.pdf /jasa-penyusunan-laporan-keuangan/ 302\n# /lepas24\n")
        open(p, "w", encoding="utf-8").write(t.replace("/files/fa-psak118-*", blok + "/files/fa-psak118-*", 1))
    p = j("sitemap.xml"); t = open(p, encoding="utf-8").read()
    b = re.sub(r"<url><loc>https://faindonesia\.co\.id/(?:kap-dhn|kja-farhani)/</loc>.*?</url>\n?", "", t, flags=re.S)
    b = b.replace("kap-dhn-v2.jpg", "fa-indonesia.jpg")
    if b != t: open(p, "w", encoding="utf-8").write(b)
    for x in ("kap-dhn", "kja-farhani"):
        if os.path.isdir(j(x)): shutil.rmtree(j(x))
    for x in ("img/kap-dhn-mark.png", "img/kja-farhani-mark.png", "img/pa-global.svg", "img/brand/kap-dhn.png", "img/brand/kja.png",
              "img/og-page/kap-dhn.jpg", "img/og-page/kja-farhani.jpg", "img/og-page/mitra-kap-kja.jpg", "img/dwi-haryadi-nugraha-kap-dhn-v2.jpg",
              "img/brosur-cover.jpg", "img/brosur-outsourcing.jpg", "img/story/story-brosur-lk-pajak.jpg", "img/story/story-brosur-outsourcing.jpg"):
        if os.path.exists(j(x)): os.remove(j(x))


if __name__ == "__main__":
    n = tot = 0
    for d, _, fs in os.walk(FA):
        for f in fs:
            p = os.path.join(d, f); r = os.path.relpath(p, FA)
            if not (f.endswith(".html") or r == "llms.txt"): continue
            u = "/" + (r[:-10] if r.endswith("index.html") else r)
            if u in ("/kap-dhn/", "/kja-farhani/"): continue
            if u in ns["PAGES"] and (ns["prod16"](u) or ns["lebur"](u)): continue
            tot += 1
            a = open(p, encoding="utf-8").read(); b = bersih(khusus(u, a))
            if a != b:
                n += 1
                if not DRY: open(p, "w", encoding="utf-8").write(b)
    if not DRY: berkas()
    print("diperiksa", tot, "berubah", n)
