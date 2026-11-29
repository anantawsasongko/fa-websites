#!/usr/bin/env python3
"""29 Nov 2026: tab Toko disembunyikan di FA, dimunculkan di menu UpdateSAK dan CariAkuntan.

Bos 29 Nov: "Toko di FA itu pindah aja ke US dan CA. FA bersih dari toko." lalu "Kalau mindah toko ribet mindah
Midtrans dan Mayar-nya, jadi hide aja tab di FA, dan munculkan sebagai toko di US dan CA, domainnya tetap di FA."

Bekerja di out/. Idempoten, --dry. JALANKAN PALING AKHIR (prep.py dan generator lama masih menulis tab Toko di FA).
1. FA: <a data-i18n="ktoko" href=".../toko/">Toko</a> dibuang dari menu atas semua halaman, termasuk menu halaman apps dan kalkulator (nav class="main"). Halaman /toko/, /bayar/,
   Mayar, dan Midtrans TIDAK diubah; URL toko tetap faindonesia.co.id/toko/.
2. CA dan US (halaman bahasa Indonesia saja): tab kelima "Toko" di nav.tabs + <style id="tk29-css"> supaya lima tab muat satu baris di HP, menuju
   https://faindonesia.co.id/toko/?dari=cariakuntan|updatesak (halaman toko sudah mengenali ?dari= untuk rekomendasi).
   rel="nofollow" supaya link sitewide antardomain tidak mengulang pola corong yang diputus 26 Nov.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
DRY = "--dry" in sys.argv
stat = {}
FA_TAB = re.compile(r'\s*<a data-i18n="ktoko" href="[^"]*toko/">[^<]*</a>')
FA_TAB2 = re.compile(r'\s*<a href="(?:https://faindonesia\.co\.id)?/toko/">Toko</a>')
OLD = re.compile(r'<a data-tk29="1"[^>]*>[^<]*</a>')
CSS = '<style id="tk29-css">@media(max-width:480px){header.top .tabs a{font-size:.8rem;padding:8px 2px}}</style>'
NAV = re.compile(r'(<nav\b[^>]*\bclass="tabs"[^>]*>)(.*?)(</nav>)', re.S)


def pages(site):
    root = os.path.join(OUT, site)
    for d, _, fs in os.walk(root):
        if "index.html" in fs:
            p = os.path.join(d, "index.html")
            yield p, os.path.relpath(p, root).replace(os.sep, "/")


def save(p, old, new, key):
    if new != old:
        stat[key] = stat.get(key, 0) + 1
        if not DRY:
            open(p, "w", encoding="utf-8").write(new)


def fa():
    for p, rel in pages("faindonesia"):
        old = open(p, encoding="utf-8").read()
        if "toko/" not in old:
            continue
        # tab Toko di dalam <nav> mana pun (menu utama class="links" maupun menu halaman apps/kalkulator class="main")
        new = re.sub(r"<nav\b.*?</nav>", lambda m: FA_TAB2.sub("", FA_TAB.sub("", m.group(0))), old, flags=re.S)
        save(p, old, new, "FA tab Toko dibuang")


def caus(site, dari):
    for p, rel in pages(site):
        old = open(p, encoding="utf-8").read()
        if 'class="tabs"' not in old:
            continue
        top = rel.split("/")[0]
        tab = '<a data-tk29="1" href="https://faindonesia.co.id/toko/?dari=%s" rel="nofollow">Toko</a>' % dari
        s = OLD.sub("", old)
        if top not in ("en", "zh", "hokkien"):  # halaman toko berbahasa Indonesia; menu EN/ZH sudah penuh di HP
            s = NAV.sub(lambda m: m.group(1) + m.group(2) + tab + m.group(3), s, count=1)
            if CSS not in s:
                s = s.replace("</head>", CSS + "</head>", 1)
        else:
            s = s.replace(CSS, "")
        save(p, old, s, site + " tab Toko")


fa()
caus("cariakuntan", "cariakuntan")
caus("updatesak", "updatesak")
for k in sorted(stat):
    print("%-26s %d" % (k, stat[k]))
if not stat:
    print("0 perubahan")
