#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn Tahap 3 Eksekusi: program kerja sistematis per PSP (Bos, 19 Des 2026).

Sumber isi: buku "Prosedur Audit Substantif Primer" (Sasongko dkk., 2024), per bab akun.
Tiap prosedur PSP mendapat: tujuan, dokumen yang diminta, langkah kerja, kolom kertas kerja, dan tindak lanjut pengecualian.
Data: fa_content/saturn_psp_program.json (kunci = ref PSP, mis. "E.1"). Menambah akun = tambah entri di JSON, jalankan ulang.
Arahan Bos (19 Des 09.34): Saturn jangan banyak tulisan. Di Saturn hanya link "Cara kerja" per prosedur;
isi lengkapnya di FA Galaxy /galaxy/prosedur-audit/ (fa_galaxy_prosedur_audit_20261219.py), bisa dicari.

Idempoten: blok data diganti penuh tiap jalan (penanda /*pspx*/ ... /*/pspx*/). Dry run: --dry.
Jalankan sesudah fa_saturn_4tahap_20261219.py.
"""
import os, sys, json, re

ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"),
       J("out", "faindonesia", "saturn", "index.html"),
       J("out", "faindonesia-saturn", "saturn", "index.html")]
DATA = json.load(open(J("fa_content", "saturn_psp_program.json"), encoding="utf-8"))

JS = ("/*pspx*/function pxHTML(r){return ' <a href=\"https://faindonesia.co.id/galaxy/prosedur-audit/#'+String(r).replace(/^([A-Z]+)[0-9]*\\./,'$1.')+'\" target=\"_blank\" rel=\"noopener\" style=\"font-size:12px;white-space:nowrap\">Cara kerja</a>'}/*/pspx*/\n")

ANCHOR = "function procsOf(k){"
REPL = [
    # panduan task akun
    ("(p[3]==='PSP'?' · PSP':' · tambahan')+'</span><br>'+esc(p[4])+'</li>'",
     "(p[3]==='PSP'?' · PSP':' · tambahan')+'</span><br>'+esc(p[4])+(p[3]==='PSP'?pxHTML(p[0]):'')+'</li>'"),
    # pustaka PSP
    ("var row=function(ref,t,a,tag){return '<tr><td><span class=\"idx\">'+ref+'</span></td><td style=\"white-space:normal;min-width:240px\">'+esc(t)+(tag?' <span class=\"chip\" style=\"font-size:10px\">'+tag+'</span>':'')+'</td>'",
     "var row=function(ref,t,a,tag){return '<tr><td><span class=\"idx\">'+ref+'</span></td><td style=\"white-space:normal;min-width:240px\">'+esc(t)+(tag?' <span class=\"chip\" style=\"font-size:10px\">'+tag+'</span>':pxHTML(ref))+'</td>'"),
]

for p in APP:
    s = open(p, encoding="utf-8").read()
    had = "/*pspx*/" in s
    s = re.sub(r"/\*pspx\*/.*?/\*/pspx\*/\n", "", s, flags=re.S)
    if s.count(ANCHOR) != 1:
        raise SystemExit("jangkar procsOf tidak ditemukan di " + p)
    s = s.replace(ANCHOR, JS + ANCHOR)
    for a, b in REPL:
        if b in s:
            continue
        if s.count(a) != 1:
            raise SystemExit("jangkar tidak unik di %s: %r" % (p, a[:50]))
        s = s.replace(a, b)
    if not DRY:
        open(p, "w", encoding="utf-8").write(s)
    print(os.path.relpath(p, ROOT), "diperbarui" if had else "dipasang")
