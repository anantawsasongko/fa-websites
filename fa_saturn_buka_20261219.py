#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn dibuka untuk semua orang (Bos, 19 Des 2026 10.21).

"Buka semua. Semua orang bisa nyoba. Yang gak bisa kalau gak bayar itu simpan kerjaan mereka dan edit form
(kalau lihat aja bisa melalui preview browser)."
Gratis  : semua tahap, semua halaman, mode data klien sendiri (upload TB dan GL), dan MELIHAT semua form kertas kerja
          sebagai PDF di browser (tombol "Lihat").
Berbayar: menyimpan pekerjaan (simpan mode klien, export project, Google Drive = lisensi) dan form yang bisa diedit
          (unduh xlsx/docx = produk saturn-kk lewat fa-gate). Konfigurasi pembayaran, fa-gate, dan worker TIDAK diubah.
Langkah:
  1. 124 form di FA-Saturn_SIAP-UPLOAD-v4/saturn/kk dikonversi ke PDF (LibreOffice) ke out/faindonesia/saturn/lihat/<folder>/.
     PDF diberi X-Robots-Tag noindex lewat _headers.
  2. App: tombol "Lihat" di sebelah tiap "Unduh" (drawer task, Template KK, Pustaka PSP).
  3. Masuk mode data klien sendiri tidak lagi dilempar ke halaman lisensi; langsung ke Setup & Import TB.
Idempoten (penanda /*buka*/). Dry run: --dry. --nopdf melewati konversi. Jalankan sesudah fa_saturn_atlas_20261219.py.
"""
import os, sys, subprocess, shutil, glob
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"), J("out", "faindonesia", "saturn", "index.html"), J("out", "faindonesia-saturn", "saturn", "index.html")]
KK = J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "kk"); DST = J("out", "faindonesia", "saturn", "lihat")

if "--nopdf" not in sys.argv and not DRY:
    n = 0
    for d in sorted(os.listdir(KK)):
        src = sorted(glob.glob(os.path.join(KK, d, "*.xlsx")) + glob.glob(os.path.join(KK, d, "*.docx")))
        out = os.path.join(DST, d); os.makedirs(out, exist_ok=True)
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", out] + src, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=900)
        miss = [f for f in src if not os.path.exists(os.path.join(out, os.path.splitext(os.path.basename(f))[0] + ".pdf"))]
        if miss: raise SystemExit("PDF gagal dibuat: " + ", ".join(os.path.basename(m) for m in miss))
        n += len(src)
    print("PDF pratinjau:", n)
    h = J("out", "faindonesia", "_headers"); s = open(h, encoding="utf-8").read()
    if "/saturn/lihat/*" not in s:
        open(h, "w", encoding="utf-8").write(s.rstrip("\n") + "\n\n/saturn/lihat/*\n  X-Robots-Tag: noindex\n")
        print("_headers: noindex /saturn/lihat/*")

PV = ("/*buka*/var PVB=/(^|\\.)faindonesia\\.co\\.id$|^localhost$|^127\\./.test(location.hostname)?'':'https://faindonesia.co.id';"
      "function pvUrl(dir,name){return PVB+'/saturn/lihat/'+dir+'/'+String(name).replace(/\\.(xlsx|docx)$/,'.pdf')}"
      "function pvBtn(dir,name){return name?'<a class=\"btn sm\" href=\"'+pvUrl(dir,name)+'\" target=\"_blank\" rel=\"noopener\" title=\"Lihat form di browser (PDF, tidak bisa diedit)\">Lihat</a>':''}\n")
REPL = [
    ("function dlBtn(t){return '<a class=\"btn sm\" href=\"'+tplUrl(t)+'\" download=\"'+tplName(t)+'\" data-action=\"dlx\" data-ref=\"'+t.ref+'\">Unduh</a>'}",
     PV + "function dlBtn(t){return pvBtn(tplDir(t),tplName(t))+'<a class=\"btn sm\" href=\"'+tplUrl(t)+'\" download=\"'+tplName(t)+'\" data-action=\"dlx\" data-ref=\"'+t.ref+'\">Unduh</a>'}"),
    ("<a class=\"btn sm\" href=\"/saturn/kk/umum/'+psp+'\" download=\"'+psp+'\" data-action=\"dlx\" data-ref=\"PSP\">Unduh pustaka PSP (xlsx)</a>",
     "<span style=\"display:flex;gap:8px;flex-wrap:wrap\">'+pvBtn('umum',psp)+'<a class=\"btn sm\" href=\"/saturn/kk/umum/'+psp+'\" download=\"'+psp+'\" data-action=\"dlx\" data-ref=\"PSP\">Unduh pustaka PSP (xlsx)</a></span>"),
    ("S.view=licOK()?'imp':'lic';if(!licOK())toast('Aktifkan lisensi dulu supaya data yang di-upload tersimpan.')",
     "S.view='imp';if(!licOK())toast('Mode coba: semua fitur terbuka. Menyimpan pekerjaan butuh lisensi.')"),
]
for p in APP:
    s = open(p, encoding="utf-8").read()
    if "/*buka*/" in s: print(os.path.relpath(p, ROOT), "sudah"); continue
    for a, b in REPL:
        if s.count(a) != 1: raise SystemExit("jangkar %r di %s: %d" % (a[:60], p, s.count(a)))
        s = s.replace(a, b)
    if not DRY: open(p, "w", encoding="utf-8").write(s)
    print(os.path.relpath(p, ROOT), "diubah")
