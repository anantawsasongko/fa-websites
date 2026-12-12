#!/usr/bin/env python3
"""KAP DHN bukan "mitra" + pagar penyusun vs auditor + push SEO audit dan pendampingan (12 Des 2026).

Bos 12 Des: "Push lagi SEO untuk jualan jasa Audit sekaligus pendampingannya.
Hilangkan kalau KAP DHN itu KAP Mitra. Kan saya kerja di KAP DHN. Saya juga
lulus CPA AP. Tapi juga jaga saya dari kesan bahwa KAP DHN juga menyusunkan
LK, tapi didampingi FA Indonesia."
Keputusan Bos (12 Des): status Bos di KAP DHN TIDAK ditulis di website.

Yang dikerjakan (out/faindonesia, out/cariakuntan, out/updatesak; idempoten):
1. Kata "mitra"/"rekanan"/"partner" untuk KAP DHN dibuang (FA, CA, EN).
   URL /mitra-kap-kja/ dan /artikel/kap-dan-kja-mitra-fa-indonesia/ TIDAK diubah (SEO).
2. "KJA DHN" dibuang dari daftar penyusun LK (penyusun = KJA Farhani K.N.),
   "Mitra Lain dalam Satu Jaringan" di /kap-dhn/ jadi kantor terpisah.
3. Sebutan EY / Ernst & Young jadi "Big 4" (aturan Bos: jangan pernah tulis EY).
4. Byline dan FAQ profil: "CPA, lulus Ujian Profesi Akuntan Publik IAPI".
5. FAQ baru "Apakah KAP DHN & Rekan juga menyusun laporan keuangan kami? Tidak."
   (tampil + FAQPage JSON-LD) di pilar audit + 568 audit daerah, pilar
   pendampingan + 113 kota, /kap-dhn/, /mitra-kap-kja/. Penanda fa-dhn12.
6. Pilar /jasa-audit-laporan-keuangan/: kalimat hero yang membuat FA terdengar
   menyusun, blok tenggat SABH (fa-sabh12), 3 angka rekam jejak, title +
   description baru, FAQ opini WTP/WTM.
7. Blok tenggat SABH (fa-sabh12) juga di 568 audit daerah + pendampingan.
   BERTANGGAL: cabut atau ganti setelah 2 Jan 2027 (`--cabut-sabh`).
8. Title + description pilar pendampingan dan 113 kota (CTR: posisi 8-10, 0 klik).

Jalankan PALING AKHIR (sesudah fa_dampingi_audit_20261129.py dan profil_ananta_20261130.py).
Pakai: python3 fa_dhn_bukan_mitra_20261212.py [--dry] [--cabut-sabh]
"""
import html
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
DRY = "--dry" in sys.argv
CABUT_SABH = "--cabut-sabh" in sys.argv

# ---------------------------------------------------------------- teks umum
PAIRS = [
    # --- EY jadi Big 4
    ("CFO dan Direktur Keuangan, ex-EY. Certified Public Accountant (IAPI), ",
     "CFO dan Direktur Keuangan, berlatar audit Big 4. CPA, lulus Ujian Profesi Akuntan Publik IAPI. "),
    ("CFO dan Direktur Keuangan, ex-EY.", "CFO dan Direktur Keuangan, berlatar audit Big 4."),
    ("saat berkarier di Ernst &amp; Young:", "saat berkarier di firma Big 4:"),
    ("Pernah berkarir di EY,", "Pernah berkarier di firma audit Big 4,"),
    ("Audit and assurance, Ernst &amp; Young (EY)", "Audit and assurance, Big 4 firm"),
    ("Audit dan assurance di Ernst &amp; Young (EY)", "Audit dan assurance di firma Big 4"),
    ("Audit and assurance at Ernst &amp; Young (EY)", "Audit and assurance at a Big 4 firm"),
    ("曾任职于安永（Ernst &amp; Young）", "曾任职于四大会计师事务所"),
    ("Tim ex EY", "Tim ex Big 4"),
    ("Formerly with Ernst &amp; Young (EY),", "Formerly with a Big 4 firm,"),
    ("; EY; ", "; Big 4; "),
    ("Pengalaman audit eksternal di Ernst &amp; Young (EY)", "Pengalaman audit eksternal di firma Big 4"),
    ("gaya EY / emiten", "gaya Big 4 / emiten"),
    ("mantan auditor Ernst &amp; Young (EY)", "mantan auditor firma Big 4"),
    ("Pengalaman EY,", "Pengalaman Big 4,"),
    ("auditor di Ernst &amp; Young (EY)", "auditor di firma Big 4"),
    ("Latar belakang CPA, EY, dan CFO", "Latar belakang CPA, Big 4, dan CFO"),
    ("pengalaman audit di Ernst &amp; Young (EY)", "pengalaman audit di firma Big 4"),
    # --- CPA lulus ujian profesi (profil)
    ("Ya. Certified Public Accountant (CPA) dari Institut Akuntan Publik Indonesia (IAPI), juga memegang",
     "Ya. Certified Public Accountant (CPA) dari Institut Akuntan Publik Indonesia (IAPI), lulus Ujian Profesi Akuntan Publik, juga memegang"),
    # --- kata mitra untuk KAP/KJA
    ("audit dan pajak bersama KAP, KJA, dan KKP mitra", "audit dan pajak bersama KAP, KJA, dan KKP berizin"),
    ("bersama mitra KAP, KJA, dan konsultan pajak", "bersama KAP, KJA, dan konsultan pajak berizin"),
    ("bersama mitra KJA dan KAP.", "bersama KJA dan KAP berizin."),
    ("mitra KAP, KJA, KKP yang bekerja dengan FA Indonesia", "KAP, KJA, dan KKP yang bekerja dengan FA Indonesia"),
    ("Mitra KAP, KJA, dan KKP FA Indonesia", "KAP, KJA, dan KKP yang Bekerja dengan FA Indonesia"),
    ("tim FA Indonesia bekerja bersama mitra berikut:", "tim FA Indonesia bekerja bersama kantor berizin berikut:"),
    ("Setiap mitra bekerja sesuai", "Setiap kantor bekerja sesuai"),
    (">mitra KAP dan KJA</a>", ">Tim dan Izin</a>"),
    ("Kami bantu arahkan ke mitra yang paling sesuai", "Kami bantu arahkan ke kantor yang paling sesuai"),
    ("dan mitra yang bekerja bersama tim FA Indonesia", "dan kantor berizin yang bekerja bersama tim FA Indonesia"),
    ("Siapa mitra KAP dan KJA FA Indonesia?", "KAP dan KJA mana yang bekerja dengan FA Indonesia?"),
    ("KAP DHN &amp; Rekan untuk audit, KJA DHN dan KJA Farhani Malang untuk pembukuan dan laporan keuangan, serta KKP DHN untuk pajak.",
     "KAP DHN &amp; Rekan (anggota jaringan PA Global) untuk audit, KJA Farhani K.N. untuk pembukuan dan penyusunan laporan keuangan, serta KKP DHN untuk pajak. KAP DHN &amp; Rekan hanya mengaudit, tidak menyusun laporan keuangan perusahaan yang diauditnya."),
    ("Lihat Mitra KAP dan KJA", "Lihat Tim dan Izin"),
    (">Semua Mitra<", ">Tim dan Izin<"),
    ("Bagaimana biaya profesional mitra?", "Bagaimana biaya kantor profesi yang terlibat?"),
    ("Mitra · Kantor Akuntan Publik", "Kantor Akuntan Publik · Anggota PA Global"),
    ("lewat FA Indonesia sebagai mitra:", "lewat FA Indonesia:"),
    ("Halaman ini dikelola FA Indonesia sebagai mitra.", "Halaman ini dikelola FA Indonesia."),
    ("Mitra Lain dalam Satu Jaringan", "Kantor Lain yang Bekerja dengan FA Indonesia"),
    ("Untuk pembukuan dan penyusunan laporan keuangan tersedia KJA DHN dan KJA Farhani, untuk pajak tersedia KKP DHN.",
     "Pembukuan dan penyusunan laporan keuangan dikerjakan KJA Farhani K.N., kantor yang terpisah dari KAP DHN &amp; Rekan; untuk pajak tersedia KKP DHN. KAP DHN &amp; Rekan tidak menyusun laporan keuangan perusahaan yang diauditnya."),
    ("Anda dilayani tim FA Indonesia: laporan keuangan dirapikan dulu, dokumen audit disiapkan, lalu audit berjalan di KAP DHN dengan jadwal yang jelas.",
     "Anda dilayani tim FA Indonesia sebagai pendamping perusahaan, lalu audit berjalan di KAP DHN &amp; Rekan secara independen dengan jadwal yang jelas."),
    ("Dilaksanakan KAP mitra yang terdaftar OJK, terpisah dari tim penyusun", "Dilaksanakan KAP DHN &amp; Rekan yang terdaftar OJK, terpisah dari tim penyusun"),
    ("together with our partner KJA and KAP,", "together with licensed KJA and KAP firms,"),
    ("Partner Public Accounting Firm", "Public Accounting Firm"),
    ("bersama KAP dan KJPP mitra", "bersama KAP dan KJPP berizin"),
    ("kapan cukup dengan KJA, dan mitra KAP, KJA.", "kapan cukup dengan KJA, dan kantor yang bekerja dengan FA Indonesia."),
    ("<li><b>KJA DHN</b> untuk pembukuan dan penyusunan laporan keuangan.</li>", ""),
    ('<th scope="row">KJA Rekanan</th>', '<th scope="row">KJA</th>'),
    ('<th scope="row">KAP Rekanan</th>', '<th scope="row">KAP</th>'),
    ('<th scope="row">Example Audit Partner</th>', '<th scope="row">Audit Firm (KAP)</th>'),
    ('<th scope="row">Example Accounting Partner</th>', '<th scope="row">Accounting Firm (KJA)</th>'),
    ('<th scope="row">合作会计师事务所示例</th>', '<th scope="row">会计师事务所（KAP）</th>'),
    ('<th scope="row">合作记账事务所示例</th>', '<th scope="row">记账事务所（KJA）</th>'),
    # --- CA kartu Pesan Jasa
    ("KAP rekanan, terdaftar OJK", "KAP terdaftar OJK, anggota PA Global"),
    ("KJA rekanan, berizin Menteri Keuangan", "KJA berizin Menteri Keuangan"),
    # --- pilar audit: FA bukan penyusun
    ("Audit untuk laporan tahunan PT di SABH, kredit bank, investor, atau tender. Kami siapkan pembukuan dan dokumennya, lalu audit dilaksanakan KAP DHN &amp; Rekan yang terdaftar OJK.",
     "Audit untuk laporan tahunan PT di SABH, kredit bank, investor, atau tender, oleh KAP DHN &amp; Rekan yang terdaftar OJK dan anggota jaringan PA Global. Tim FA Indonesia mendampingi perusahaan sebelum dan selama audit: data dirapikan, dokumen yang diminta auditor disiapkan, pertanyaan auditor dijawab."),
    ("Laporan keuangan dirapikan dan disiapkan lebih dulu oleh Tim FA Indonesia, lalu diaudit independen oleh KAP DHN &amp; Rekan.",
     "Laporan keuangan disusun KJA Farhani K.N. atau tim keuangan Anda sendiri dengan pendampingan tim FA Indonesia, lalu diaudit secara independen oleh KAP DHN &amp; Rekan."),
    ("Perusahaan cukup menyerahkan data yang ada. Tim FA Indonesia merapikan pembukuan, melengkapi laporan keuangan (penyusunan oleh KJA Farhani K.N. bila laporan belum ada), menyiapkan dokumen yang diminta auditor,",
     "Perusahaan cukup menyerahkan data yang ada. Tim FA Indonesia mendampingi: pembukuan dirapikan, laporan keuangan dilengkapi KJA Farhani K.N. bila belum ada, dokumen yang diminta auditor disiapkan,"),
    ("Apakah bisa dijamin opini Wajar Tanpa Pengecualian?", "Apakah opini WTP/WTM bisa dijamin?"),
    ("Yang bisa kami lakukan adalah menyiapkan laporan keuangan dan bukti agar risiko pengecualian dapat ditekan sejak awal.",
     "Yang bisa dilakukan tim FA Indonesia adalah mendampingi: data dan bukti disiapkan sejak awal agar risiko opini dimodifikasi dapat ditekan. Opini sepenuhnya keputusan auditor."),
]


def both(pairs):
    """Tambah versi '&' mentah (JSON-LD/teks) untuk pasangan yang memakai &amp;."""
    out = []
    for a, b in pairs:
        out.append((a, b))
        if "&amp;" in a or "&amp;" in b:
            out.append((a.replace("&amp;", "&"), b.replace("&amp;", "&")))
    return out


PAIRS = both(PAIRS)

# kartu KJA DHN di /mitra-kap-kja/ dan artikel KAP dan KJA
RE_KJA_DHN_CARD = re.compile(r"<div><b>KJA DHN</b><span>[^<]*</span></div>")

# ---------------------------------------------------------------- FAQ baru
FAQ_Q = "Apakah KAP DHN &amp; Rekan juga menyusun laporan keuangan kami?"
FAQ_A = ("Tidak. KAP DHN &amp; Rekan hanya mengaudit dan memberi opini secara independen. "
         "Laporan keuangan disusun tim keuangan perusahaan Anda sendiri atau KJA Farhani K.N., kantor yang terpisah. "
         "Tim FA Indonesia mendampingi perusahaan: data dirapikan, dokumen yang diminta auditor disiapkan, dan pertanyaan auditor dijawab. "
         "Untuk satu perusahaan, penyusun laporan keuangan dan auditornya selalu pihak yang berbeda.")
FAQ_MARK = "<!--fa-dhn12-->"
FAQ_DETAILS = (f'{FAQ_MARK}<details class="faq-i"><summary>{FAQ_Q}</summary><p>{FAQ_A}</p></details><!--/fa-dhn12-->')
FAQ_P = (f'{FAQ_MARK}<p data-geo-faq="" style="margin:0 0 18px"><b>{FAQ_Q}</b><br/>{FAQ_A}</p><!--/fa-dhn12-->\n')
FAQ_LD = {"@type": "Question", "name": html.unescape(FAQ_Q).replace("&", "&amp;"),
          "acceptedAnswer": {"@type": "Answer", "text": html.unescape(FAQ_A).replace("&", "&amp;")}}
LD_ANCHOR = '"@type": "FAQPage", "mainEntity": ['

# ---------------------------------------------------------------- blok SABH
SABH = (
    '<!--fa-sabh12--><div class="sabh12" role="note" style="box-sizing:border-box;max-width:760px;margin:18px 0 6px;'
    'padding:14px 18px;border:1px solid rgba(214,69,69,.55);border-left:4px solid #D64545;border-radius:12px;'
    'background:rgba(214,69,69,.08);line-height:1.6"><b style="display:block;font-size:16px;margin:0 0 4px">'
    'Desember 2026: masa teguran laporan tahunan PT di SABH</b>'
    'Teguran tertulis Ditjen AHU berjalan 1 sampai 31 Desember 2026, dan akses SABH diblokir mulai 2 Januari 2027 '
    'bagi PT yang belum menyampaikan laporan tahunan 2025 (Permenkum 49/2025). PT yang wajib audit perlu laporan auditor '
    'independen sebelum persetujuan RUPS dibawa ke notaris. Kirim neraca saldo, jadwal audit disepakati tertulis di surat penawaran KAP.'
    '</div><!--/fa-sabh12-->'
)
RE_SABH = re.compile(r"<!--fa-sabh12-->.*?<!--/fa-sabh12-->", re.S)

# ---------------------------------------------------------------- angka pilar
STAT = (
    '<!--fa-st12--><style id="fa-st12-css">.st12{box-sizing:border-box;max-width:760px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));'
    'margin:22px 0 6px;border-top:1px solid rgba(255,255,255,.16);border-bottom:1px solid rgba(255,255,255,.16)}'
    '.st12>div{padding:14px 16px 14px 0}.st12>div+div{padding-left:16px;border-left:1px solid rgba(255,255,255,.16)}'
    '.st12 b{display:block;font-family:var(--serif,Georgia,serif);font-size:28px;line-height:1.1;color:#E9B949}'
    '.st12 span{display:block;font-size:13.5px;line-height:1.45;opacity:.85;margin-top:6px}'
    '@media(max-width:640px){.st12{grid-template-columns:1fr}.st12>div+div{padding-left:0;border-left:0;border-top:1px solid rgba(255,255,255,.16)}}</style>'
    '<div aria-label="Rekam jejak pendampingan audit FA Indonesia" class="st12">'
    '<div><b>57+</b><span>Perusahaan klien FA Indonesia pada 2025</span></div>'
    '<div><b>2 minggu</b><span>Laporan keuangan bisa rilis secepat ini, karena data dirapikan dulu sebelum diaudit</span></div>'
    '<div><b>KAP OJK</b><span>Audit oleh KAP DHN &amp; Rekan, terdaftar OJK dan anggota jaringan PA Global</span></div>'
    '</div><!--/fa-st12-->'
)

# ---------------------------------------------------------------- title/desc
PILAR_AUDIT_TITLE = "Jasa Audit Laporan Keuangan KAP OJK dan Pendampingan Audit"
PILAR_AUDIT_DESC = ("Audit laporan keuangan oleh KAP terdaftar OJK untuk SABH, kredit bank, dan investor. "
                    "Tim FA Indonesia mendampingi sampai data siap diaudit. Seluruh Indonesia.")
PILAR_DAMP_TITLE = "Jasa Pendampingan Audit LK sampai Siap Diaudit KAP OJK"
PILAR_DAMP_DESC = ("Pendampingan audit laporan keuangan: data dirapikan, dokumen auditor disiapkan, "
                   "pertanyaan auditor dijawab. Audit oleh KAP terdaftar OJK yang independen.")


def damp_title(kota):
    for t in (f"Pendampingan Audit {kota}: Siap Diaudit KAP Terdaftar OJK",
              f"Pendampingan Audit {kota}: Siap Diaudit KAP OJK",
              f"Pendampingan Audit {kota}: Siap Diaudit",
              f"Pendampingan Audit {kota}"):
        if len(t) <= 60:
            return t
    return t


def damp_desc(kota):
    for d in (f"Pendampingan audit LK di {kota}: data dirapikan, dokumen auditor disiapkan, pertanyaan auditor dijawab. "
              f"Audit oleh KAP terdaftar OJK yang independen.",
              f"Pendampingan audit LK di {kota}: data dirapikan sampai siap diaudit. Audit oleh KAP terdaftar OJK yang independen.",
              f"Pendampingan audit LK di {kota} sampai siap diaudit KAP terdaftar OJK."):
        if len(d) <= 158:
            return d
    return d


def esc_attr(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")


def set_meta(t, title=None, desc=None):
    if title:
        t = re.sub(r"<title>[^<]*</title>", f"<title>{esc_attr(title)}</title>", t, count=1)
        t = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{esc_attr(title)}" property="og:title"/>', t, count=1)
        t = re.sub(r'<meta content="[^"]*" name="twitter:title"/>', f'<meta content="{esc_attr(title)}" name="twitter:title"/>', t, count=1)
    if desc:
        t = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{esc_attr(desc)}" name="description"/>', t, count=1)
        t = re.sub(r'<meta content="[^"]*" property="og:description"/>', f'<meta content="{esc_attr(desc)}" property="og:description"/>', t, count=1)
        t = re.sub(r'<meta content="[^"]*" name="twitter:description"/>', f'<meta content="{esc_attr(desc)}" name="twitter:description"/>', t, count=1)
    return t


def add_faq(t):
    if FAQ_MARK in t:
        return t
    m = re.search(r'<h2>Pertanyaan Umum</h2>\s*<div class="faq-acc">', t)
    if m:
        t = t[:m.end()] + FAQ_DETAILS + t[m.end():]
    else:
        m = re.search(r"<h2>Pertanyaan Umum</h2>\s*", t)
        if not m:
            return t
        t = t[:m.end()] + FAQ_P + t[m.end():]
    i = t.find(LD_ANCHOR)
    if i >= 0:
        j = i + len(LD_ANCHOR)
        t = t[:j] + json.dumps(FAQ_LD, ensure_ascii=False) + ", " + t[j:]
    return t


def add_sabh(t, anchor_re):
    if CABUT_SABH:
        return RE_SABH.sub("", t)
    if "<!--fa-sabh12-->" in t:
        return t
    m = re.search(anchor_re, t, re.S)
    if not m:
        return t
    return t[:m.end()] + SABH + t[m.end():]


def kota_name(t):
    m = re.search(r"<h1[^>]*>Jasa Pendampingan Audit di ([^:<]+):", t)
    return html.unescape(m.group(1)).strip() if m else None


# ---------------------------------------------------------------- jalankan
def files_with(site, needles):
    pat = "\n".join(needles)
    pf = "/tmp/fa_dhn12_pat.txt"
    with open(pf, "w", encoding="utf-8") as f:
        f.write(pat)
    r = subprocess.run(["rg", "-l", "-F", "-f", pf, "-g", "*.html", os.path.join(OUT, site)],
                       capture_output=True, text=True)
    return [x for x in r.stdout.splitlines() if x]


def process(path, fa=False):
    with open(path, encoding="utf-8") as f:
        t0 = f.read()
    t = t0
    for a, b in PAIRS:
        if a in t:
            t = t.replace(a, b)
    t = RE_KJA_DHN_CARD.sub("", t)
    if fa:
        rel = os.path.relpath(path, os.path.join(OUT, "faindonesia")).replace(os.sep, "/")
        parts = rel.split("/")
        is_audit = parts[0] == "jasa-audit-laporan-keuangan" and rel.endswith("index.html") and len(parts) in (2, 3)
        is_damp = parts[0] == "jasa-pendampingan-audit" and rel.endswith("index.html") and len(parts) in (2, 3)
        if is_audit or is_damp or rel in ("kap-dhn/index.html", "mitra-kap-kja/index.html"):
            t = add_faq(t)
        if rel == "jasa-audit-laporan-keuangan/index.html":
            t = set_meta(t, PILAR_AUDIT_TITLE, PILAR_AUDIT_DESC)
            if "<!--fa-st12-->" not in t:
                m = re.search(r'Seluruh Indonesia\.</p>\s*<div class="cbtns"[^>]*>.*?</div>', t, re.S)
                if m:
                    t = t[:m.end()] + STAT + t[m.end():]
            t = add_sabh(t, r"<!--/fa-st12-->")
        elif is_audit:
            t = add_sabh(t, r"<!--/fa-dv2f-->")
        elif rel == "jasa-pendampingan-audit/index.html":
            t = set_meta(t, PILAR_DAMP_TITLE, PILAR_DAMP_DESC)
            t = add_sabh(t, r'<h1[^>]*>.*?</h1>.*?<div class="cbtns"[^>]*>.*?</div>')
        elif is_damp:
            k = kota_name(t)
            if k:
                t = set_meta(t, damp_title(k), damp_desc(k))
            t = add_sabh(t, r"<!--/fa-dv2f-->")
    if t != t0:
        if not DRY:
            with open(path, "w", encoding="utf-8") as f:
                f.write(t)
        return True
    return False


def main():
    needles = sorted({a for a, _ in PAIRS} | {"KJA DHN"})
    total = {}
    for site in ("faindonesia", "cariakuntan", "updatesak"):
        fl = set(files_with(site, needles))
        if site == "faindonesia":
            base = os.path.join(OUT, site)
            for d in ("jasa-audit-laporan-keuangan", "jasa-pendampingan-audit"):
                for dp, _, fn in os.walk(os.path.join(base, d)):
                    if "index.html" in fn:
                        fl.add(os.path.join(dp, "index.html"))
            for p in ("kap-dhn/index.html", "mitra-kap-kja/index.html"):
                fl.add(os.path.join(base, p))
        n = sum(process(p, fa=(site == "faindonesia")) for p in sorted(fl))
        total[site] = n
    print(("DRY " if DRY else "") + "berubah:", total)


if __name__ == "__main__":
    main()
