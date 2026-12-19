#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn: beda Non-Complex (NCE) dan Complex (CE) diluruskan sesuai SA (Bos, 19 Des 2026 10.48).

Hasil riset (rinci di /galaxy/prosedur-audit/#nce):
  - ISA for LCE belum berlaku di Indonesia (target IAPI: periode mulai 31 Des 2027 atau sesudahnya), jadi NCE tetap pakai SA penuh
    yang diskalakan.
  - Yang BOLEH dikurangi untuk NCE: uji pengendalian (TOC) dan uji ITGC bila strategi substantif penuh (SA 330 par. 8),
    walkthrough cukup naratif, rencana pakar/auditor lain hanya bila dipakai, dokumentasi lebih ringkas (SA 230).
  - Yang TIDAK boleh hilang: estimasi akuntansi (SA 540), pihak berelasi (SA 550), pemahaman lingkungan TI (SA 315),
    uji jurnal (SA 240), prosedur substantif tiap akun material (SA 330 par. 18).
Perubahan app:
  1. X-1 Estimasi, X-3 Pihak Berelasi, B-5A Pemahaman TI tampil untuk semua entitas (dulu hanya Complex).
  2. TOC (B-6E) dan uji ITGC (B-5E): wajib tampil di Complex; di NCE opsional lewat satu tombol di tahap Perencanaan dan di
     Profil Entitas. Bila diaktifkan, pengandalan kontrol per akun di CRA dan halaman TOC bekerja sama seperti Complex.
Idempoten (penanda /*nce*/). Dry run: --dry. Jalankan sesudah fa_saturn_form5_20261219.py.
"""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"), J("out", "faindonesia", "saturn", "index.html"), J("out", "faindonesia-saturn", "saturn", "index.html")]
BTN = ("'+(isCx()?'':'<button class=\"btn sm\" data-action=\"ntoc\" title=\"NCE boleh substantif penuh tanpa TOC (SA 330 par. 8). Aktifkan bila kontrol akan diandalkan.\">'"
       "+(S.nceToc?'TOC aktif, klik untuk substantif penuh':'Substantif penuh, klik untuk pakai TOC')+'</button>')+'")
REPL = [
    ("['P','B-5A','Pemahaman Lingkungan TI dan ITGC','SA 315','w','cx','','B']", "['P','B-5A','Pemahaman Lingkungan TI dan ITGC','SA 315','w','all','','B']"),
    ("['E','X-1','Estimasi Akuntansi','SA 540','x','cx','','X']", "['E','X-1','Estimasi Akuntansi','SA 540','x','all','','X']"),
    ("['E','X-3','Pihak Berelasi','SA 550','w','cx','','X']", "['E','X-3','Pihak Berelasi','SA 550','w','all','','X']"),
    ("['E','B-5E','Pengujian ITGC','SA 330','x','cx','','B']", "['E','B-5E','Pengujian ITGC','SA 330','x','toc','','B']"),
    ("['E','B-6E','TOC: Uji Pengendalian (Test of Control)','SA 330','x','cx','wt','B']", "['E','B-6E','TOC: Uji Pengendalian (Test of Control)','SA 330','x','toc','wt','B']"),
    ("function inScope(d){return d[5]==='all'||(d[5]==='cx'&&isCx())||(d[5]==='nce'&&!isCx())}",
     "/*nce*/function relyOn(){return isCx()||!!S.nceToc}\nfunction inScope(d){return d[5]==='all'||(d[5]==='cx'&&isCx())||(d[5]==='nce'&&!isCx())||(d[5]==='toc'&&relyOn())}"),
    ("return c.rely&&isCx()&&cycEff(cycOf(k))}", "return c.rely&&relyOn()&&cycEff(cycOf(k))}"),
    ("function renderCRA(){var ed=planEditable(),cx=isCx(),", "function renderCRA(){var ed=planEditable(),cx=relyOn(),"),
    ("function renderWT(){var cx=isCx(),", "function renderWT(){var cx=relyOn(),"),
    (" Entitas NCE: substantif penuh, tanpa mengandalkan kontrol.", " Entitas NCE: substantif penuh, tanpa mengandalkan kontrol. TOC bisa diaktifkan di tahap Perencanaan."),
    ("var adds=TD.filter(function(d){return d[5]==='cx'}),", "var adds=TD.filter(function(d){return d[5]==='cx'||(d[5]==='toc'&&!(S.nceToc&&!isCx()))}),"),
    ("+' Entitas '+(isCx()?'Complex':'Non-Complex')+': '+ts.length+' task.</p></div>'+",
     "+' Entitas '+(isCx()?'Complex':'Non-Complex')+': '+ts.length+' task.</p>'+(k==='P2'?'" + BTN + "':'')+'</div>'+"),
    ("'<p class=\"hint\">Total task: '+list().length+", "'" + BTN + "<p class=\"hint\">Total task: '+list().length+"),
    ("  else if(a==='q'){if(!planEditable())return;",
     "  else if(a==='ntoc'){S.nceToc=!S.nceToc;toast(S.nceToc?'TOC dan uji ITGC ditambahkan. Pilih akun yang mengandalkan kontrol di CRA.':'Kembali ke substantif penuh: TOC dan uji ITGC dilepas.');render()}\n  else if(a==='q'){if(!planEditable())return;"),
    ("'Entitas menjadi Complex: task TI, walkthrough, ToC, estimasi, dan pihak berelasi ditambahkan.':'Entitas menjadi Non-Complex: daftar task diringkas, pendekatan substantif.'",
     "'Entitas menjadi Complex: walkthrough rinci, TOC, uji ITGC, dan rencana pakar ditambahkan.':'Entitas menjadi Non-Complex: TOC dan uji ITGC menjadi opsional, pendekatan substantif.'"),
]
for p in APP:
    s = open(p, encoding="utf-8").read()
    if "/*nce*/" in s: print(os.path.relpath(p, ROOT), "sudah"); continue
    for a, b in REPL:
        if s.count(a) != 1: raise SystemExit("jangkar %r di %s: %d" % (a[:60], p, s.count(a)))
        s = s.replace(a, b)
    if not DRY: open(p, "w", encoding="utf-8").write(s)
    print(os.path.relpath(p, ROOT), "diubah")
