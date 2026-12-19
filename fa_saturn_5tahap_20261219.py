#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn: 5 tahap sesuai buku Bos, tanpa kunci, menu terlipat penuh (Bos, 19 Des 2026 10.08-10.11).

Arahan: "Tahapannya ada 5." "TOC itu di Planning." "Jangan ada yang terkunci." "Sidebarnya gak terlipat sempurna,
malah pengulangan task yang di kanan." "Baca buku saya."
Sumber tahap: buku Prosedur Audit Substantif Primer bab 1.2 (Pra Audit & Perencanaan, Audit Interim, Eksekusi,
Kesimpulan, Pelaporan), dengan nama dan letak dari Bos (Pra Perikatan, Perencanaan berisi UTB, WT, TOC, ASM).
  1 Pra Perikatan (Pre Engagement) : B-1, B-2, B-3, B-4
  2 Perencanaan (Planning)         : B-5 UTB, B-5A, B-6/B-6N Walkthrough, B-6E TOC, B-5E, B-7, B-8, B-9, B-9A, B-10 ASM
  3 Eksekusi (Execution)           : B-7E, KK per akun (PSP), X-1 s.d. X-4, A-1, A-2, Z-1
  4 Kesimpulan (Conclusion)        : SRM, Z-2, Z-5
  5 Pelaporan (Reporting)          : Z-3, Z-4, Z-6
- Menu samping hanya 5 tahap + Lainnya. Tidak ada sub-menu yang mengulang task di kanan; halaman khusus (profil, walkthrough,
  materialitas, CRA, TB, AJE, opini) dibuka dari task-nya.
- Kunci fase (menunggu ASM/SRM) dan kunci edit planning setelah ASM dilepas. Yang tetap: syarat tanda tangan ASM/SRM
  (semua task tahapnya selesai) dan pembekuan arsip setelah LAI ditandatangani (SA 230).
Kode file dan data engagement tidak berubah. Idempoten (penanda /*5tahap*/). Dry run: --dry.
Jalankan sesudah fa_saturn_utb_20261219.py, sebelum fa_saturn_lipat_seo_20261219.py (urutan keduanya bebas).
"""
import os, sys, re
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"), J("out", "faindonesia", "saturn", "index.html"), J("out", "faindonesia-saturn", "saturn", "index.html")]
MARK = "/*5tahap*/"
OLD_PLIST = "function plist(k){return k==='P1'?list('P').filter(function(t){return ST1[t.ref]}):k==='P2'?list('P').filter(function(t){return !ST1[t.ref]}):list(k)}"
NEW_PLIST = (MARK + "var STG={'B-1':'P1','B-2':'P1','B-3':'P1','B-4':'P1','B-6E':'P2','B-5E':'P2','A-1':'E','A-2':'E','Z-1':'E','SRM':'K','Z-2':'K','Z-5':'K'},PH2={P:'P2',E:'E',C:'C'};"
             "function stg(t){return STG[t.ref]||PH2[t['phase']]}"
             "function plist(k){if(k==='P')return list('P');var a=list().filter(function(t){return stg(t)===k});if(k!=='P2')return a;"
             "var x=a.filter(function(t){return t.ref==='B-6E'||t.ref==='B-5E'}).sort(function(p,q){return p.ref<q.ref?1:-1}),b=a.filter(function(t){return x.indexOf(t)<0}),i=0;"
             "b.forEach(function(t,j){if(t.ref==='B-5'||t.ref==='B-5A'||t.ref==='B-6'||t.ref==='B-6N')i=Math.max(i,j+1)});return b.slice(0,i).concat(x,b.slice(i))}")
NAV_A = "   G('1','Pra Perikatan'"; NAV_Z = "   G('+','Lainnya'"
NAV_NEW = ("   G('1','Pra Perikatan','P1',['P1','profile'],cn('P1'),'')+\n"
           "   G('2','Perencanaan','P2',['P2','wt','mat','cra'],cn('P2'),'')+\n"
           "   G('3','Eksekusi','E',['E','tb','aje','acct'],cn('E'),'')+\n"
           "   G('4','Kesimpulan','K',['K','op'],cn('K'),'')+\n"
           "   G('5','Pelaporan','C',['C'],cn('C'),'')+\n")
REPL = [
    (OLD_PLIST, NEW_PLIST),
    ("function phaseLocked(p){return (p==='E'&&!asmOK())||(p==='C'&&!srmOK())}", "function phaseLocked(p){return false}"),
    ("if(k==='E'&&!asmOK())gm=", "if(0)gm="),
    ("if(k==='C'&&!srmOK())gm=", "if(0)gm="),
    ("function planEditable(){return !locked()&&!asmOK()}", "function planEditable(){return !locked()}"),
    ("'+list('E').length+' eksekusi, '+list('C').length+' pelaporan", "'+plist('E').length+' eksekusi, '+plist('K').length+' kesimpulan, '+plist('C').length+' pelaporan"),
    ("E:'Tahap 3 · Eksekusi (Execution)',C:'Tahap 4 · Pelaporan (Reporting)'", "E:'Tahap 3 · Eksekusi (Execution)',C:'Tahap 4 dan 5 · Kesimpulan dan Pelaporan'"),
]
RX = [
    (r"P2:\['Tahap 2','Perencanaan \(Planning\)','[^']*'\]",
     "P2:['Tahap 2','Perencanaan (Planning)','Pemahaman bisnis (UTB), walkthrough per SCOT, uji pengendalian (TOC), materialitas, CRA per akun dan asersi, strategi. Ditutup dengan ASM.']"),
    (r"E:\['Tahap 3','Eksekusi \(Execution\)','[^']*'\]",
     "E:['Tahap 3','Eksekusi (Execution)','Pembaruan materialitas, uji akun per asersi (PSP), estimasi, jurnal, pihak berelasi, konfirmasi, neraca saldo dan AJE, peristiwa kemudian.']"),
    (r"C:\['Tahap 4','Pelaporan \(Reporting\)','[^']*'\]",
     "K:['Tahap 4','Kesimpulan (Conclusion)','Ringkasan reviu (SRM), kelangsungan usaha, kesimpulan audit dan perumusan opini.'],"
     "C:['Tahap 5','Pelaporan (Reporting)','Surat representasi manajemen, komunikasi dengan pihak tata kelola, dan laporan auditor independen.']"),
]
for p in APP:
    s = open(p, encoding="utf-8").read()
    if MARK in s: print(os.path.relpath(p, ROOT), "sudah"); continue
    for a, b in REPL:
        if s.count(a) != 1: raise SystemExit("jangkar %r di %s: %d" % (a[:50], p, s.count(a)))
        s = s.replace(a, b)
    for a, b in RX:
        s, n = re.subn(a, lambda m: b, s)
        if n != 1: raise SystemExit("regex %r di %s: %d" % (a[:40], p, n))
    i = s.find(NAV_A); j = s.find(NAV_Z, i)
    if i < 0 or j < 0: raise SystemExit("blok menu tidak ditemukan di " + p)
    s = s[:i] + NAV_NEW + s[j:]
    if not DRY: open(p, "w", encoding="utf-8").write(s)
    print(os.path.relpath(p, ROOT), "diubah")
