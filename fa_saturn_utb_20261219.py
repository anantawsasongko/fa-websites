#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn: istilah kerja auditor dimunculkan (Bos, 19 Des 2026).
UTB = understanding the business (B-5 Pemahaman Entitas), Walkthrough (B-6): ada di menu Tahap 2 (lihat fa_saturn_lipat_20261219.py).
SAD = ringkasan salah saji tidak dikoreksi (A-2). CATATAN: UTB BUKAN unadjusted trial balance.
Idempoten. Dry run: --dry. Jalankan sesudah fa_saturn_lipat_20261219.py.
"""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"), J("out", "faindonesia", "saturn", "index.html"), J("out", "faindonesia-saturn", "saturn", "index.html")]
REPL = [
    ("it('aje','A-2 AJE & Salah Saji','','sub')", "it('aje','A-2 AJE & SAD','','sub')"),
    ("<h1>Jurnal Penyesuaian dan Salah Saji Tidak Dikoreksi</h1>", "<h1>Jurnal Penyesuaian (AJE) dan Salah Saji Tidak Dikoreksi (SAD)</h1>"),
    ("['P','B-5','Pemahaman Entitas dan Lingkungannya','SA 315','w','all','','B']", "['P','B-5','Pemahaman Bisnis, Entitas, dan Lingkungannya (UTB)','SA 315','w','all','','B']"),
    ("['E','B-6E','Pengujian Pengendalian (ToC)','SA 330','x','cx','wt','B']", "['E','B-6E','TOC: Uji Pengendalian (Test of Control)','SA 330','x','cx','wt','B']"),
    ("['P','B-6','Walkthrough SCOT (Significant Class of Transactions)','SA 315','x','cx','wt','B']", "['P','B-6','WT: Walkthrough per SCOT (Significant Class of Transactions)','SA 315','x','cx','wt','B']"),
]
for p in APP:
    s = open(p, encoding="utf-8").read(); n = 0; miss = []
    for a, b in REPL:
        if b in s: continue
        if s.count(a) != 1: miss.append("%s (%d)" % (a[:40], s.count(a))); continue
        s = s.replace(a, b); n += 1
    if not DRY: open(p, "w", encoding="utf-8").write(s)
    print(os.path.relpath(p, ROOT), n, "diganti", ("| TIDAK KETEMU: " + "; ".join(miss)) if miss else "")
