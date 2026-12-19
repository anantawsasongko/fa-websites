#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn: export tanpa lisensi langsung memberi pesan (19 Des 2026).

Sebelumnya tombol Export project di mode coba (tanpa lisensi) tertangkap gerbang QRIS dulu (js/donasi.js, selector
[data-action="c-export"]), baru sesudah itu muncul pesan "butuh lisensi". Orang bisa berdonasi untuk fitur yang tetap tidak jalan.
Perbaikan di app saja: tanpa lisensi tombol memakai aksi c-nolic yang langsung menampilkan pesan. Dengan lisensi tidak berubah.
donasi.js, fa-gate, dan konfigurasi pembayaran TIDAK disentuh. Idempoten (penanda c-nolic). Dry run: --dry.
"""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"), J("out", "faindonesia", "saturn", "index.html"), J("out", "faindonesia-saturn", "saturn", "index.html")]
A = "'+(licOK()?'c-export':'c-nolic')+'"
REPL = [
    ('<button class="btn sm" data-action="c-export">Export project (.json)</button>', '<button class="btn sm" data-action="' + A + '">Export project (.json)</button>'),
    ('<button class="linkbtn" data-action="c-export">Export project</button>', '<button class="linkbtn" data-action="' + A + '">Export project</button>'),
    ("else if(a==='c-export')exportPrj();", "else if(a==='c-export')exportPrj();else if(a==='c-nolic')toast('Export project tersedia setelah lisensi diaktifkan.');"),
]
for p in APP:
    s = open(p, encoding="utf-8").read()
    if "c-nolic" in s: print(os.path.relpath(p, ROOT), "sudah"); continue
    for a, b in REPL:
        if s.count(a) != 1: raise SystemExit("jangkar %r di %s: %d" % (a[:60], p, s.count(a)))
        s = s.replace(a, b)
    if not DRY: open(p, "w", encoding="utf-8").write(s)
    print(os.path.relpath(p, ROOT), "diubah")
