#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn: tiap task diberi padanan indeks ATLAS (Bos, 19 Des 2026 10.17: "tetap selaras dengan template Ko Dwi").
Template kertas kerja kantor memakai indeks ATLAS (A110 s.d. E110). Saturn tetap 5 tahap dan kode filenya sendiri,
tetapi di baris task dan di drawer tampil " · ATLAS B160" supaya kertas kerja mudah dicocokkan ke template kantor.
Nama KAP tidak ditampilkan (Saturn = karya FA, lihat fa_saturn_fa_20261218.py). Idempoten (penanda /*atlas*/). Dry run: --dry.
"""
import os, sys, json
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"), J("out", "faindonesia", "saturn", "index.html"), J("out", "faindonesia-saturn", "saturn", "index.html")]
ATL = {"B-1": "A110", "B-2": "A120", "B-3": "A150", "B-4": "A140",
       "B-5": "B140", "B-5A": "B140", "B-6": "B160", "B-6N": "B160", "B-6E": "B160", "B-5E": "B160", "B-7": "B120", "B-8": "B150, B170",
       "B-9": "A130", "B-9A": "C170", "B-10": "A130, A170",
       "B-7E": "D110", "X-1": "C120", "X-2": "C110", "X-3": "C130", "X-4": "C110", "A-1": "C110", "A-2": "C110", "Z-1": "C140",
       "SRM": "D160", "Z-2": "C150", "Z-5": "D140, D150", "Z-3": "C160", "Z-4": "B180", "Z-6": "E110"}
A = "['C','Z-6','Draf Laporan Auditor Independen','SA 700','w','all','','Z']]);\n  return d;"
B = ("['C','Z-6','Draf Laporan Auditor Independen','SA 700','w','all','','Z']]);\n  /*atlas*/var ATL=" + json.dumps(ATL, separators=(",", ":")) +
     ";d.forEach(function(x){var a=ATL[x[1]]||(x[6]==='acct'?'C110':'');if(a)x[3]+=' · ATLAS '+a});\n  return d;")
for p in APP:
    s = open(p, encoding="utf-8").read()
    if "/*atlas*/" in s: print(os.path.relpath(p, ROOT), "sudah"); continue
    if s.count(A) != 1: raise SystemExit("jangkar buildTD tidak ditemukan di " + p)
    s = s.replace(A, B)
    if not DRY: open(p, "w", encoding="utf-8").write(s)
    print(os.path.relpath(p, ROOT), "diubah")
