#!/usr/bin/env python3
"""16 Des 2026: CariAkuntan dan UpdateSAK PISAH TOTAL dari FA Indonesia (pilihan Bos: "Pisah total").

Alasan: tiga domain yang bermuara ke satu WhatsApp dan satu situs = pola doorway lintas domain di kebijakan
spam Google. CA dan US jatuh ke nol sejak 9 Nov dan 3 Des. Sekarang:
- CA = direktori cek izin dan pemilihan kantor; US = edukasi PSAK, SA, dan kertas kerja.
- Semua tombol/link WhatsApp dibuang (bukan dilepas: teks tombolnya ajakan chat, tidak berguna tanpa link).
- Blok corong FA dibuang utuh (penanda: pesan konsultan, pita alur, kartu KAP DHN/rekanan, portofolio, checklist,
  kertas kerja berbayar via FA, menu Dibantu Tim dan Toko, section mulai-chat/dibantu/rekanan/pesan-jasa).
- Link ke faindonesia.co.id: maksimal SATU per halaman, yang pertama di dalam paragraf (kontekstual); sisanya
  dilepas (teks tetap). Byline penulis tetap sebagai teks.
Idempoten, --dry. JALANKAN PALING AKHIR untuk CA dan US (sesudah semua generator CA/US dan thin_noindex).
Batal: git revert commit 16 Des.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
DRY = "--dry" in sys.argv

MARKERS = ["rx17b", "rx28s", "rx28", "us-ck27", "fxrel", "dhn", "pag", "pf13", "cl13", "us-kk", "rx13f", "kk-paket", "pb-box"]
IDS = {"cariakuntan": ["pesan-jasa", "mulai-chat", "rekanan", "hasil", "untuk-siapa", "dibantu"],
       "updatesak": ["mulai-chat", "dibantu"]}
WA = re.compile(r'<a\b[^>]*href="(?:https?://)?(?:wa\.me|api\.whatsapp\.com|wa\.link)[^"]*"[^>]*>.*?</a>', re.S)
FAL = re.compile(r'<a\b[^>]*href="https?://(?:www\.)?faindonesia\.co\.id[^"]*"[^>]*>(.*?)</a>', re.S)
NAV_DROP = re.compile(r'<a\b[^>]*href="(?:/#dibantu|https://faindonesia\.co\.id/toko/[^"]*)"[^>]*>[^<]*</a>')


REPL = [
    # CA beranda: hero bukan lagi "pesan jasa lewat WhatsApp"
    ('<p class="label">Pesan Jasa · Kalender Kewajiban 2027</p><h1>Pesan Jasa Audit dan Laporan Keuangan, <em>Sebelum Deadline.</em></h1>',
     '<p class="label">Kalender Kewajiban 2027 · Cek Izin</p><h1>Kewajiban Laporan Keuangan PT, <em>Sebelum Deadline.</em></h1>'),
    ("Pilih jasanya, kirim lewat WhatsApp, kantor berizin yang mengerjakan.",
     "Cek mana yang wajib, kapan batasnya, dan pastikan kantor yang Anda pilih berizin resmi."),
    # US beranda
    ("Pesan jasa audit, penyusunan laporan keuangan, dan penilaian lewat WhatsApp. Plus kalender deadline 2027:",
     "Cek izin KAP, KJA, dan KJPP di registri resmi. Plus kalender deadline 2027:"),
    ("Pesan Jasa Audit dan LK Sebelum Deadline", "Cek Izin KAP, KJA, KJPP dan Deadline Lapor 2027"),
    (", termasuk konsultasi lewat WhatsApp.", "."),
    (" Setiap file sudah termasuk konsultasi lewat WhatsApp untuk kasus perusahaan Anda.", ""),
    ("Template Excel · Termasuk Konsultasi WhatsApp", "Template Excel · Contoh dan Checklist"),
    ('<p class="label">Update SAK · Kertas Kerja · Pesan Konsultan</p>', '<p class="label">Update SAK · Kertas Kerja · Kalkulator</p>'),
    ('<h2>CALK Sudah Jadi, Mau Dicek Tim?</h2>\n<p>Tim akuntan bersertifikat CA dan CPA siap review sebelum diserahkan ke auditor.</p>',
     '<h2>CALK Sudah Jadi?</h2>\n<p>Cocokkan dengan struktur CALK format auditor dan daftar yang biasa diminta KAP.</p><p><a class="btn arrow" href="/menghadapi-auditor/">Menghadapi Auditor</a></p>'),
]


def cut_marker(h, mk):
    n = 0
    while True:
        m = re.search(r"<!--\s*%s(?::start| start)?\s*-->" % re.escape(mk), h)
        if not m:
            return h, n
        e = re.search(r"<!--\s*/?%s(?::end| end|/)\s*-->|<!--\s*/%s\s*-->" % (re.escape(mk), re.escape(mk)), h[m.end():])
        if not e:
            return h, n  # tanpa penanda akhir: jangan tebak batasnya
        h = h[:m.start()] + h[m.end() + e.end():]
        n += 1


def cut_id(h, idv, attr=None):
    m = re.search(attr or (r'<(section|div|aside)\b[^>]*\bid="%s"[^>]*>' % re.escape(idv)), h)
    if not m:
        return h, 0
    tag = m.group(1)
    depth, i = 1, m.end()
    tok = re.compile(r"<(/?)%s\b[^>]*>" % tag)
    while depth:
        t = tok.search(h, i)
        if not t:
            return h, 0
        depth += -1 if t.group(1) else 1
        i = t.end()
    return h[:m.start()] + h[i:], 1


def proses(site, h):
    st = {"blok": 0, "wa": 0, "fa_lepas": 0, "nav": 0}
    for mk in MARKERS:
        h, n = cut_marker(h, mk)
        st["blok"] += n
    for idv in IDS[site]:
        if site == "updatesak" and idv == "hasil":
            continue
        h, n = cut_id(h, idv)
        st["blok"] += n
    for pat in (r'<(section|div|aside)\b[^>]*aria-label="Bantuan Tim"[^>]*>', r'<(section|div|aside)\b[^>]*class="(?:us|ca)-tanya"[^>]*>'):
        while True:
            h, n = cut_id(h, None, pat)
            if not n:
                break
            st["blok"] += 1
    h, st["nav"] = NAV_DROP.subn("", h)
    # tombol ke section corong yang sudah dibuang, dan link "Chat Ananta, CPA" di hero
    h = re.sub(r'<a\b[^>]*href="(?:/)?#(?:pesan-jasa|mulai-chat|dibantu)"[^>]*>.*?</a>', "", h, flags=re.S)
    h = re.sub(r'<a\b[^>]*data-pf="hero-profil"[^>]*>.*?</a>', "", h, flags=re.S)
    h = re.sub(r'<span>ananta@faindonesia\.co\.id<button\b[^>]*>Salin</button></span>', "", h)
    for a, b in REPL:
        h = h.replace(a, b)
    h = re.sub(r'<b class="h">Masih Bingung\? Serahkan ke Tim Kami</b>.*?</ul>',
               '<b class="h">Siap Menghadapi Auditor</b><p>Dokumen, pertanyaan, dan temuan yang biasa muncul saat laporan keuangan diaudit KAP.</p>'
               '<ul><li><a href="/menghadapi-auditor/">Menghadapi Auditor</a></li><li><a href="/standar-audit/">Standar Audit (SA)</a></li></ul>', h, flags=re.S)
    # FAQ yang isinya jualan jasa
    h = re.sub(r'<details\b(?:(?!</details>).)*?<summary\b(?:(?!</summary>).)*?(?:Atau Langsung Pilih Kebutuhan|Cara Kami Mendampingi|Siapa Kami dan Cara Kami Bekerja|Butuh Pendampingan Penerapan Standar)(?:(?!</details>).)*</details>', "", h, flags=re.S)
    h, st["wa"] = WA.subn("", h)
    # tombol/form WA yang dibangun JS: buang elemennya, lalu jaga JS supaya tidak error (elemen pengganti dummy)
    h = re.sub(r'<button\b[^>]*\bid="f_send"[^>]*>.*?</button>', "", h, flags=re.S)
    h = re.sub(r'<form\b[^>]*\bid="askf"[^>]*>.*?</form>', "", h, flags=re.S)
    for i in ("swa", "f_send", "askf"):
        h = re.sub(r'(?<!\()document\.getElementById\((["\'])%s\1\)' % i,
                   lambda m: '(document.getElementById(%s%s%s)||document.createElement("a"))' % (m.group(1), i, m.group(1)), h)
    # profil penulis di CA/US = salinan profil FA: noindex
    if re.search(r'<link rel="canonical" href="[^"]*/ananta-w-sasongko/"', h):
        h = re.sub(r'<meta\b(?=[^>]*\bname="robots")[^>]*>', '<meta name="robots" content="noindex,follow">', h, count=1)
    # tabel Peta Profesi: buang kolom "Rekanan FA Indonesia" (sel terakhir tiap baris) dan kalimat penjelasnya
    def tabel(m):
        t = m.group(0)
        if "Rekanan FA Indonesia" not in t:
            return t
        st["blok"] += 1
        return re.sub(r"(<tr\b[^>]*>.*?)(<t[hd]\b[^>]*>(?:(?!<t[hd]\b).)*?</t[hd]>)(\s*</tr>)",
                      lambda r: r.group(1) + r.group(3), t, flags=re.S)
    h = re.sub(r"<table\b.*?</table>", tabel, h, flags=re.S)
    h = re.sub(r"\s*Kolom terakhir menunjukkan siapa yang mengerjakannya bila Anda memilih rekanan FA Indonesia\.", "", h)
    h = h.replace("<span>Rekanan FA Indonesia</span>", "")
    h, n = re.subn(r'<span data-l="Rekanan">[^<]*</span>', "", h)
    if n:
        st["blok"] += 1
        h = h.replace("grid-template-columns:1.25fr 1.15fr 1fr 1.1fr", "grid-template-columns:1.4fr 1.2fr 1fr")
    # satu link FA kontekstual: yang pertama di dalam <p>
    body = h.find("<body")
    keep = None
    for m in FAL.finditer(h, body if body > 0 else 0):
        p_open = h.rfind("<p", 0, m.start())
        p_close = h.rfind("</p>", 0, m.start())
        if p_open > p_close and re.match(r"<p[\s>]", h[p_open:p_open + 3]):
            keep = m.start()
            break

    def lepas(m):
        if m.start() == keep:
            return m.group(0)
        if "/bayar/" in m.group(0):
            a = m.group(0)
            return a if 'rel="' in a.split(">")[0] else a.replace("<a ", '<a rel="nofollow" ', 1)
        st["fa_lepas"] += 1
        return m.group(1)
    h = FAL.sub(lepas, h)
    # CA <-> US juga tidak saling menautkan
    other = "updatesak" if site == "cariakuntan" else "cariakuntan"
    h, k = proses_fa(h, re.compile(r'<a\b([^>]*)href="https?://(?:www\.)?%s\.com[^"]*"[^>]*>(.*?)</a>' % other, re.S))
    st["fa_lepas"] += k
    # baris Peta Profesi "Penasihat Keuangan" = layanan FA sendiri (link-nya sudah dilepas): buang barisnya
    h = re.sub(r'<span><b>Kredit Bank, Investor, IPO</b>.*?<span data-l="Izin dicek di">NIB badan usaha</span>', "", h, flags=re.S)
    # wadah kosong sisa tombol (tanpa id)
    for _ in range(3):
        h = re.sub(r'<(p|div|li|span)(?![^>]*\bid=)[^>]*>\s*</\1>', "", h)
    return h, st


CAUS = re.compile(r'<a\b([^>]*)href="https?://(?:www\.)?(?:cariakuntan|updatesak)\.com[^"]*"[^>]*>(.*?)</a>', re.S)


def proses_fa(h, pat=None):
    """FA tidak lagi menautkan CA/US: tombol/logo dibuang, link teks dilepas (teks tetap)."""
    n = [0]

    def f(m):
        n[0] += 1
        attrs, txt = m.group(1), m.group(2)
        plain = re.sub(r"<[^>]+>", "", txt).strip()
        if not plain or "class=" in m.group(0).split(">")[0] or "style=" in m.group(0).split(">")[0] or re.search(r"Buka|Gratis|→", plain):
            return ""
        return txt
    h = (pat or CAUS).sub(f, h)
    for _ in range(3):
        h = re.sub(r'<(p|div|li|span)(?![^>]*\bid=)[^>]*>\s*</\1>', "", h)
    return h, n[0]


WIL = [("FA per Kota: FA Jakarta, FA Surabaya, FA Malang dan 90+ Kota", "FA per Kota: Jakarta, Makassar, Denpasar dan Indonesia Timur"),
       ("Konsultan keuangan FA Indonesia di 113 kota dan 91 kawasan bisnis:", "Konsultan keuangan FA Indonesia di 16 kota, fokus Indonesia tengah dan timur:"),
       ("FA per Kota: Financial Advisor di 113 Kota dan 91 Kawasan Bisnis Indonesia", "FA per Kota: Kota yang Kami Layani Langsung")]


def main():
    tot = {}
    wp = os.path.join(OUT, "faindonesia", "wilayah", "index.html")
    w = open(wp, encoding="utf-8").read()
    w2 = w
    for a, b in WIL:
        w2 = w2.replace(a, b)
    if w2 != w and not DRY:
        open(wp, "w", encoding="utf-8").write(w2)
    nf = nl = 0
    for d, _, fs in os.walk(os.path.join(OUT, "faindonesia")):
        for f in fs:
            if f.endswith(".html"):
                p = os.path.join(d, f)
                h = open(p, encoding="utf-8").read()
                h2, k = proses_fa(h)
                if h2 != h:
                    nf += 1; nl += k
                    if not DRY:
                        open(p, "w", encoding="utf-8").write(h2)
    tot["faindonesia"] = {"file": nf, "link_caus": nl}
    for site in ("cariakuntan", "updatesak"):
        agg = {"file": 0, "blok": 0, "wa": 0, "fa_lepas": 0, "nav": 0}
        for d, _, fs in os.walk(os.path.join(OUT, site)):
            for f in fs:
                if not f.endswith(".html"):
                    continue
                p = os.path.join(d, f)
                h = open(p, encoding="utf-8").read()
                h2, st = proses(site, h)
                if h2 != h:
                    agg["file"] += 1
                    for k, v in st.items():
                        agg[k] += v
                    if not DRY:
                        open(p, "w", encoding="utf-8").write(h2)
        sp = os.path.join(OUT, site, "sitemap.xml")
        sm = open(sp, encoding="utf-8").read()
        sm2 = re.sub(r"\s*<url>\s*<loc>[^<]*/ananta-w-sasongko/</loc>.*?</url>", "", sm, flags=re.S)
        if sm2 != sm and not DRY:
            open(sp, "w", encoding="utf-8").write(sm2)
        tot[site] = agg
    print(tot)


if __name__ == "__main__":
    main()
