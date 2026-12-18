#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn = karya FA Indonesia, bukan KAP DHN (Bos, 18 Des 2026).

Menghapus nama dan logo KAP DHN dari semua yang termasuk produk Saturn dan menggantinya dengan FA:
  1. App /saturn/ (sumber + out/faindonesia + out/faindonesia-saturn): blok logo "Kertas kerja KAP DHN & Rekan"
     di header dibuang, contoh kode lisensi, label "Template KAP DHN & Rekan" di pustaka.
  2. /saturn/metodologi/ di out/faindonesia: strip <!--dhn--> dikosongkan (penanda tetap).
  3. 124 file pustaka kertas kerja (101 xlsx + 23 docx) di sumber dan out/faindonesia/kkx/saturn:
     logo KAP DHN -> logo FA, teks kop dan header cetak -> "Saturn by FA Indonesia",
     nama KAP di isi surat (Z-3, Z-6) -> "[Nama KAP]". ZIP pustaka + .sig dibangun ulang.
  4. img/brand/kap-dhn.png dibuang dari folder Saturn (tidak dipakai lagi).

Idempoten. Dry run: --dry. JALANKAN PALING AKHIR (sesudah fa_peta_apps_20261216.py dan shared/dhn).
Tidak menyentuh konfigurasi pembayaran, fa-gate, worker, toko, bayar.
"""
import os, re, sys, io, zipfile
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)

APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"),
       J("out", "faindonesia", "saturn", "index.html"),
       J("out", "faindonesia-saturn", "saturn", "index.html")]
STRIP = [J("out", "faindonesia", "saturn", "metodologi", "index.html"),
         J("out", "faindonesia", "saturn", "itgc", "index.html"),
         J("out", "faindonesia", "saturn", "template", "index.html"),
         J("out", "faindonesia", "saturn", "index.html"),
         J("out", "faindonesia", "apps", "saturn", "index.html")]
KK = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "kk"), J("out", "faindonesia", "kkx", "saturn")]
ZIPDST = J("out", "faindonesia", "kkx", "zip", "pustaka-kertas-kerja-fa-saturn.zip")
BUANG = [J("FA-Saturn_SIAP-UPLOAD-v4", "img", "brand", "kap-dhn.png"),
         J("out", "faindonesia-saturn", "img", "brand", "kap-dhn.png")]
HERO = J("FA-Indonesia_Website_SIAP-UPLOAD-v58", "img", "brand", "mark-hero.png")

NAMA = "Saturn by FA Indonesia"
DHN_AMP = "KAP Dwi Haryadi Nugraha &amp; Rekan"


def tulis(p, s):
    if not DRY:
        with open(p, "w", encoding="utf-8") as f: f.write(s)


# ---------- 1. app ----------
RE_KAP = re.compile(r'(?:<span class="sep" aria-hidden="true"></span>)?<span class="kap">.*?</em></span></span>', re.S)

def patch_app(p):
    s = open(p, encoding="utf-8").read(); o = s
    s = RE_KAP.sub("", s, count=1)
    s = s.replace("FAS-P271018-10DHN-ABCD", "FAS-P271018-10FAI-ABCD")
    s = s.replace("Template KAP DHN &amp; Rekan · terproteksi", "Template " + NAMA + " · terproteksi")
    if s != o: tulis(p, s)
    return s != o


# ---------- 2. strip ----------
RE_STRIP = re.compile(r"<!--dhn-->.*?<!--/dhn-->", re.S)

def patch_strip(p):
    s = open(p, encoding="utf-8").read()
    n = RE_STRIP.sub("<!--dhn--><!--/dhn-->", s)
    if n != s: tulis(p, n)
    return n != s


# ---------- 3. pustaka kertas kerja ----------
def logo_fa():
    """Logo FA warna gelap untuk kertas putih, dari mark-hero.png (bentuk sama dengan mark-dark.png, resolusi lebih tinggi)."""
    h = Image.open(HERO).convert("RGBA").resize((360, 478), Image.LANCZOS)
    im = Image.new("RGBA", h.size, (0, 0, 0, 0)); im.putalpha(h.split()[3])
    b = io.BytesIO(); im.save(b, "PNG"); return b.getvalue()

def is_dhn_logo(b):
    try: im = Image.open(io.BytesIO(b)).convert("RGBA")
    except Exception: return False
    w, h = im.size
    if not (0.6 < w / float(h) < 0.8): return False
    px = list(im.resize((16, 22)).getdata())
    vis = [p for p in px if p[3] > 128]
    if not vis: return False
    r = sum(p[0] for p in vis) / len(vis); g = sum(p[1] for p in vis) / len(vis); bl = sum(p[2] for p in vis) / len(vis)
    return r > 200 and 90 < g < 200 and bl < 110          # oranye KAP DHN

def patch_kk(path, logo):
    zin = zipfile.ZipFile(path); names = zin.namelist()
    data = {n: zin.read(n) for n in names}; infos = {i.filename: i for i in zin.infolist()}; zin.close()
    ch = 0
    for n in names:
        b = data[n]
        if re.search(r"\.(png|jpe?g)$", n, re.I) and "/media/" in n:
            if is_dhn_logo(b): data[n] = logo; ch += 1
            continue
        if not n.endswith((".xml", ".rels")): continue
        x = b.decode("utf-8"); o = x
        if n == "word/document.xml":
            x = x.replace("Kepada " + DHN_AMP, "Kepada [Nama KAP]").replace(DHN_AMP, "[Nama KAP]")
        x = x.replace(DHN_AMP, NAMA).replace('name="kap-dhn.png"', 'name="fa-indonesia.png"')
        if n.startswith("xl/drawings/drawing"):
            x = x.replace('<ext cx="895350" cy="1219200"/>', '<ext cx="914400" cy="1219200"/>')
        if n.startswith("word/header"):
            x = x.replace('cx="631385" cy="864000"', 'cx="648000" cy="864000"')
        if x != o: data[n] = x.encode("utf-8"); ch += 1
    if ch and not DRY:
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            for n in names:
                ct = zipfile.ZIP_STORED if n == "mimetype" else zipfile.ZIP_DEFLATED
                z.writestr(infos[n], data[n], compress_type=ct)
        open(path, "wb").write(buf.getvalue())
    return ch

def zipdir(src, dst, arc):
    files = sorted(os.path.join(r, f) for r, _, fs in os.walk(src) for f in fs if not f.endswith(".zip"))
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files: z.write(f, os.path.join(arc, os.path.relpath(f, src)))
    sig = "|".join("%s:%d" % (os.path.relpath(f, src), os.path.getsize(f)) for f in files)
    open(dst + ".sig", "w").write(sig)


if __name__ == "__main__":
    print("app   :", [(os.path.relpath(p, ROOT), patch_app(p)) for p in APP if os.path.exists(p)])
    print("strip :", [(os.path.relpath(p, ROOT), patch_strip(p)) for p in STRIP if os.path.exists(p)])
    logo = logo_fa(); tot = 0; nfile = 0
    for D in KK:
        if not os.path.isdir(D): continue
        for r, _, fs in os.walk(D):
            for f in sorted(fs):
                if f.endswith((".xlsx", ".docx")):
                    c = patch_kk(os.path.join(r, f), logo)
                    if c: nfile += 1; tot += c
    print("kk    : %d file berubah, %d bagian" % (nfile, tot))
    if nfile and not DRY:
        zipdir(KK[1], ZIPDST, "Pustaka Kertas Kerja FA Saturn"); print("zip   : dibangun ulang")
    for p in BUANG:
        if os.path.exists(p):
            if not DRY: os.remove(p)
            print("hapus :", os.path.relpath(p, ROOT))
