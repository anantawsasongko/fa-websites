#!/usr/bin/env python3
"""29 Nov 2026: CA dan US punya latar header sendiri, tidak lagi memakai foto hero FA.

Bos 29 Nov: "Karena dagangnya sama sama FA. Siapa suruh gambar background-nya aja sama hero-nya."
Sejak caus_hero_fa_20261117.py, header halaman dalam CA dan US (.rxh) memakai /img/fa-landscape.jpg, yaitu foto
hero beranda FA, plus bilah menu hitam yang sama dengan FA. Tiga situs jadi tampak satu rupa.

Bekerja di out/cariakuntan dan out/updatesak. Idempoten, --dry. JALANKAN SESUDAH caus_hero_fa_20261117.py.
1. css/rx17.css: rujukan foto FA dibuang dari .rxh:before, lalu blok /*hs29*/ per situs:
   CA = biru tua #0B1F33 + titik-titik (peta direktori) + pendar biru #1F5BFF.
   US = hijau tua #0E2A24 + garis buku besar + pendar hijau toska #12A39A.
   Berlaku untuk bilah menu, header halaman dalam, bilah bawah, dan pola hero beranda.
2. img/fa-landscape.jpg dihapus dari dua situs.
3. Link rx17.css?v= dinaikkan ke 20261129 di semua halaman supaya CSS baru langsung terpakai.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv
BLOCK = {
    "cariakuntan": (
        "header.top,.bar{background:#0B1F33!important}"
        ".rxh{background:#0B1F33}"
        ".rxh:before{background:radial-gradient(900px 420px at 88% -20%,rgba(31,91,255,.55),transparent 62%),"
        "radial-gradient(rgba(255,255,255,.15) 1px,transparent 1.5px) 0 0/22px 22px,"
        "linear-gradient(180deg,#0B1F33,#081726);filter:none}"
    ),
    "updatesak": (
        "header.top,.bar{background:#0E2A24!important}"
        ".rxh{background:#0E2A24}"
        ".rxh:before{background:radial-gradient(900px 420px at 88% -20%,rgba(18,163,154,.5),transparent 62%),"
        "repeating-linear-gradient(180deg,transparent 0 27px,rgba(255,255,255,.09) 27px 28px),"
        "linear-gradient(180deg,#0E2A24,#0A1F1A);filter:none}"
        "main>.hero::before{background-image:repeating-linear-gradient(180deg,transparent 0 27px,rgba(255,255,255,.08) 27px 28px)!important;"
        "background-size:auto!important;-webkit-mask-image:none!important;mask-image:none!important}"
    ),
}
n = 0
for site, css in BLOCK.items():
    p = os.path.join(ROOT, "out", site, "css", "rx17.css")
    old = open(p, encoding="utf-8").read()
    s = re.sub(r"/\*hs29\*/.*?/\*/hs29\*/\n?", "", old, flags=re.S)
    s = s.replace(",url(/img/fa-landscape.jpg) center 30%/cover no-repeat;filter:grayscale(1)}", "}")
    s = s.rstrip("\n") + "\n/*hs29*/" + css + "/*/hs29*/\n"
    if s != old:
        n += 1
        if not DRY:
            open(p, "w", encoding="utf-8").write(s)
    img = os.path.join(ROOT, "out", site, "img", "fa-landscape.jpg")
    if os.path.exists(img):
        n += 1
        if not DRY:
            os.remove(img)
# 3. versi link rx17.css dinaikkan di semua halaman (edge menyimpan URL berversi lama)
for site in BLOCK:
    for d, _, fs in os.walk(os.path.join(ROOT, "out", site)):
        for f in fs:
            if not f.endswith(".html"):
                continue
            p = os.path.join(d, f)
            old = open(p, encoding="utf-8").read()
            s = re.sub(r"(rx17\.css\?v=)[0-9a-z]+", r"\g<1>20261129", old)
            if s != old:
                n += 1
                if not DRY:
                    open(p, "w", encoding="utf-8").write(s)
print("%d perubahan" % n)
