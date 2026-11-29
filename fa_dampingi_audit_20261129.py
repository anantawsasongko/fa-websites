#!/usr/bin/env python3
"""Penyapu kalimat promosi audit (29 Nov 2026).

Bos 29 Nov: promosi audit pernah dibilang opinion shopping / "wajar tanpa
pemeriksaan" karena tertulis seolah laporan disusun dan diaudit oleh FA,
padahal kantornya berbeda. Fokus FA = MENDAMPINGI sampai data siap diaudit.

Yang diganti (teks saja; title, H1, URL, canonical, struktur tidak disentuh):
- label "Audit LK Terima Beres" / "Pendampingan Audit Terima Beres" /
  "Audit laporan keuangan terima beres" (isi, meta description, JSON-LD)
- meta description halaman audit daerah yang memakai "terima beres"
- butir yang menulis tim FA Indonesia menyusun laporan sebelum diaudit
  (penyusun = KJA Farhani K.N., FA mendampingi)
- baris di bawah "Tim Kami": tiap kantor disebut dengan perannya
- "lolos audit" (janji hasil) jadi "siap diaudit" di FA dan UpdateSAK
- beranda UpdateSAK: audit tidak lagi "dikerjakan tim"

Idempoten. Jalankan PALING AKHIR di setiap build (generator lama, mis.
fa_ai_search_20261125.py dan fa_audit_lead_20261126.py, masih menulis
kalimat lama).  Pakai:  python3 fa_dampingi_audit_20261129.py [--dry]
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv

# ---------- FA ----------
FA_STR = [
    # label blok dan JSON-LD
    ("Pendampingan Audit Terima Beres", "Pendampingan Audit"),
    ("Pendampingan audit terima beres", "Pendampingan audit"),
    ("Audit LK Terima Beres", "Pendampingan Audit"),
    ("Audit LK terima beres", "Pendampingan audit"),
    ("jasa audit laporan keuangan terima beres</a> dari tim FA Indonesia: data dirapikan dulu sampai siap audit, lalu diaudit KAP terdaftar OJK.",
     "pendampingan audit laporan keuangan</a> dari tim FA Indonesia: data dirapikan dulu sampai siap diaudit, lalu diaudit KAP terdaftar OJK yang independen."),
    (": data seadanya dirapikan tim FA Indonesia sampai siap audit, laporan keuangan dilengkapi, audit oleh KAP terdaftar OJK,",
     ": tim FA Indonesia mendampingi dari data seadanya sampai siap diaudit, audit oleh KAP terdaftar OJK yang independen,"),
    ("Audit laporan keuangan terima beres", "Pendampingan audit laporan keuangan"),
    ("audit laporan keuangan terima beres", "pendampingan audit laporan keuangan"),
    # butir blok ringkas: penyusun = KJA Farhani K.N., FA mendampingi
    ("Tim FA Indonesia menyusun ulang dan melengkapi laporan keuangan sampai siap diperiksa.",
     "Laporan keuangan disusun ulang dan dilengkapi KJA Farhani K.N. sampai siap diperiksa, didampingi tim FA Indonesia."),
    ("Pembukuan dirapikan dan laporan keuangan dilengkapi tim FA Indonesia sebelum auditor mulai bekerja.",
     "Pembukuan dirapikan dan laporan keuangan dilengkapi KJA Farhani K.N. sebelum auditor mulai bekerja, didampingi tim FA Indonesia."),
    ("Tim FA Indonesia merapikan pembukuan dan melengkapi bagian laporan keuangan yang belum ada sampai siap audit.",
     "KJA Farhani K.N. merapikan pembukuan dan melengkapi bagian laporan keuangan yang belum ada sampai siap diaudit, didampingi tim FA Indonesia."),
    ("Kirim data seadanya, tim FA Indonesia yang merapikan sampai siap audit, lalu pemeriksaannya oleh KAP terdaftar OJK.",
     "Tim FA Indonesia mendampingi dari data seadanya sampai laporan siap diaudit. Pemeriksaan dan opininya sepenuhnya oleh KAP terdaftar OJK yang independen."),
    ("Serahkan data yang ada, tim FA Indonesia melengkapi laporan keuangannya, lalu diaudit KAP terdaftar OJK.",
     "Laporan keuangannya dilengkapi KJA Farhani K.N. dengan pendampingan tim FA Indonesia, lalu diaudit KAP terdaftar OJK yang independen."),
    ("Data dirapikan tim FA Indonesia sampai siap audit, auditnya oleh KAP terdaftar OJK, dan kami dampingi sampai laporan diterima pihak yang meminta.",
     "Tim FA Indonesia mendampingi sampai data siap diaudit, auditnya oleh KAP terdaftar OJK yang independen, dan kami dampingi sampai laporan diterima pihak yang meminta."),
    # baris di bawah judul "Tim Kami"
    ("Konsultasi, business wrapping, valuasi, penyusunan laporan keuangan, sampai audit.",
     "Tiga kantor, tiga peran: FA Indonesia mendampingi, KJA Farhani menyusun laporan keuangan, KAP DHN &amp; Rekan mengaudit secara independen."),
    # janji hasil
    ("laporan keuangan historis lolos audit KAP terdaftar OJK", "laporan keuangan historis siap diaudit KAP terdaftar OJK"),
]

FA_RE = [
    (re.compile(r"Butuh audit LK ([^\"?]{1,80})\? Terima beres: tim FA Indonesia merapikan data dan melengkapi laporan, audit oleh KAP terdaftar OJK\."),
     lambda m: "Butuh audit LK %s? Didampingi tim FA Indonesia sampai data siap diaudit. Audit oleh KAP terdaftar OJK yang independen." % m.group(1)),
    (re.compile(r"Jasa audit (LK [^\"]{1,80}?|laporan keuangan) terima beres: data (?:seadanya )?dirapikan tim FA Indonesia, audit oleh KAP terdaftar OJK( untuk bank, SBU, tender, dan SABH)?\.( Untuk bank, SBU, tender, RUPS, dan SABH\.)?"),
     lambda m: _desc(m)),
]


def _desc(m):
    what, tail, tail2 = m.group(1), m.group(2) or "", m.group(3) or ""
    s = "Jasa audit %s oleh KAP terdaftar OJK yang independen%s. Tim FA Indonesia mendampingi sampai data siap diaudit.%s" % (what, tail, tail2)
    if len(s) > 158:
        s = "Jasa audit %s oleh KAP terdaftar OJK%s. Tim FA Indonesia mendampingi sampai data siap diaudit.%s" % (what, tail, tail2)
    return s


# ---------- UpdateSAK ----------
US_STR = [
    ("Penerapan PSAK, laporan keuangan, sampai audit.", "Penerapan PSAK dan laporan keuangan, siap diaudit."),
    ("menerapkannya di laporan keuangan sampai lolos audit itu lain", "menerapkannya di laporan keuangan sampai siap diaudit itu lain"),
    ("Penerapan PSAK, penyusunan laporan keuangan, sampai audit dikerjakan tim CA dan CPA.",
     "Penerapan PSAK dan penyusunan laporan keuangan dibantu tim CA dan CPA. Audit tetap oleh KAP yang independen."),
]

FA_KEYS = ("erima beres", "erima Beres", "sampai audit.", "lolos audit", "melengkapi", "dilengkapi tim FA", "Data dirapikan tim FA")
US_KEYS = ("lolos audit", "sampai audit dikerjakan", "sampai audit.")


def run(site, strs, regs, keys):
    base = os.path.join(ROOT, "out", site)
    changed = 0
    for d, _, fs in os.walk(base):
        for f in fs:
            if not f.endswith(".html"):
                continue
            p = os.path.join(d, f)
            with open(p, encoding="utf-8") as fh:
                t = fh.read()
            if not any(k in t for k in keys):
                continue
            n = t
            for rx, fn in regs:
                n = rx.sub(fn, n)
            for a, b in strs:
                if a in n:
                    n = n.replace(a, b)
            if n != t:
                changed += 1
                if not DRY:
                    with open(p, "w", encoding="utf-8") as fh:
                        fh.write(n)
    print("%s: %d file %s" % (site, changed, "akan berubah" if DRY else "diubah"))
    return changed


if __name__ == "__main__":
    run("faindonesia", FA_STR, FA_RE, FA_KEYS)
    run("updatesak", US_STR, [], US_KEYS)
