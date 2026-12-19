#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn: blok penjelasan dan daftar aplikasi di bawah app dilipat (Bos, 19 Des 2026 10.07: "Ini apa. Lipat aja gitu-gitu").
Blok SEO <!--fa-prod--> (penjelasan, untuk siapa, FAQ, Kalkulator dan Aplikasi FA Lainnya) tampil sebagai teks panjang dan
link yang menempel karena CSS grid .fpg tidak ada di app Saturn. Sekarang: satu baris terlipat, isi tetap di HTML (SEO),
dan daftar aplikasi diberi grid rapi. Idempoten (penanda fa-fold). Dry run: --dry. Jalankan paling akhir.
"""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"), J("out", "faindonesia", "saturn", "index.html"), J("out", "faindonesia-saturn", "saturn", "index.html")]
A = '<div class="wrap"><!--fa-prod-->'; Z = '<!--/fa-prod--></div>'
CSS = ('<style>.fa-fold{border-top:1px solid var(--line);margin-top:28px}.fa-fold>summary{cursor:pointer;padding:14px 0;color:var(--muted);font-size:13px}'
       '.fa-fold .fpg{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:8px;margin:10px 0}'
       '.fa-fold .fpg>*{display:block;padding:10px 12px;border:1px solid var(--line);border-radius:8px;text-decoration:none;color:inherit}'
       '.fa-fold .fpg b{display:block;font-size:13px}.fa-fold .fpg span{display:block;font-size:12px;color:var(--muted);margin-top:2px}</style>')
for p in APP:
    s = open(p, encoding="utf-8").read()
    if 'class="fa-fold"' in s: print(os.path.relpath(p, ROOT), "sudah"); continue
    if s.count(A) != 1 or s.count(Z) != 1: print(os.path.relpath(p, ROOT), "DILEWATI: penanda fa-prod", s.count(A), s.count(Z)); continue
    i = s.index(A) + len(A); j = s.index(Z)
    s = s[:i] + CSS + '<details class="fa-fold"><summary>Tentang Saturn, pertanyaan umum, dan aplikasi FA lainnya</summary>' + s[i:j] + '</details>' + s[j:]
    if not DRY: open(p, "w", encoding="utf-8").write(s)
    print(os.path.relpath(p, ROOT), "dilipat")
