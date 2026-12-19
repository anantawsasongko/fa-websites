#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn dilipat dan bertingkat (Bos, 19 Des 2026 09.37).

"Di Saturn semuanya dilipat dan tidak muncul semuanya di 1 halaman. Buat bertingkat halamannya."
  Tingkat 1: menu hanya menampilkan 4 tahap + Lainnya (tertutup). Klik tahap = buka halaman tahap, sub-menunya terbuka.
  Tingkat 2: halaman tahap berisi daftar task. Tingkat 3: task / kertas kerja akun (drawer dan halaman akun, sudah ada).
  Pustaka Asersi & PSP: tiap akun terlipat, dibuka satu per satu.
  Tahap 2 menampilkan UTB (understanding the business = B-5 Pemahaman Entitas) dan Walkthrough (B-6) dengan namanya.
Tidak mengubah data, kode file, atau gerbang ASM/SRM. Satu file HTML tetap mandiri (bekal versi offline nanti).
Idempoten (penanda /*lipat*/). Dry run: --dry. Jalankan sesudah fa_saturn_4tahap dan fa_saturn_psp_program.
"""
import os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"),
       J("out", "faindonesia", "saturn", "index.html"),
       J("out", "faindonesia-saturn", "saturn", "index.html")]
MARK = "/*lipat*/"

GDEF = "var g=function(i,t){return '<div class=\"grp sec-l\"><span class=\"idx\">'+i+'</span>'+t+'</div>'};"
GNEW = (GDEF + MARK +
        "var G=function(i,t,v,vs,right,sub){var on=vs.indexOf(S.view)>=0;return '<button class=\"grpb\" data-action=\"view\" data-v=\"'+v+'\" aria-expanded=\"'+on+'\" aria-current=\"false\"><span><span class=\"idx\">'+i+'</span>'+t+'</span>'+(right||'')+'</button>'+(on?sub:'')};"
        "var cn=function(p){return '<span class=\"count\">'+c(p)+'</span>'};")
NAV_A = "   g('1','Pra Perikatan')"
NAV_Z = "it('lib','Template KK','<span class=\"count\">'+list().length+'</span>','sub');"
NAV_NEW = (
    "   G('1','Pra Perikatan','P1',['P1','profile'],cn('P1'),it('P1','Daftar Task',cn('P1'),'sub')+it('profile','B-1 Profil & Industri','<span class=\"count\">'+(isCx()?'CX':'NCE')+'</span>','sub'))+\n"
    "   G('2','Risiko & Pengendalian','P2',['P2','wt','mat','cra'],cn('P2'),it('P2','Daftar Task',cn('P2'),'sub')+'<button class=\"sub\" data-action=\"open\" data-ref=\"B-5\" aria-current=\"false\"><span>UTB · Pemahaman Bisnis</span><span class=\"count\">B-5</span></button>'+it('wt','Walkthrough & ToC','<span class=\"count\">B-6</span>','sub')+it('mat','B-7 Materialitas','','sub')+it('cra','B-8 CRA','<span class=\"count\">'+srs().length+' SR</span>','sub'))+\n"
    "   G('3','Eksekusi','E',['E','tb','aje','acct'],lk('E'),it('E','Uji Akun per Asersi',lk('E'),'sub')+it('tb','A-1 TB & Rekap Asersi','','sub')+it('aje','A-2 AJE & Salah Saji','','sub'))+\n"
    "   G('4','Pelaporan','C',['C','op'],lk('C'),it('C','Daftar Task',lk('C'),'sub')+it('op','Z-5 Kesimpulan & Opini','','sub'))+\n"
    "   G('+','Lainnya','met',['met','psp','lib'],'',it('met','Metodologi & Petunjuk','','sub')+it('psp','Pustaka Asersi & PSP','<span class=\"count\">'+PSPD.order.length+'</span>','sub')+it('lib','Template KK','<span class=\"count\">'+list().length+'</span>','sub'));")
REPL = [
    (GDEF, GNEW),
    ("\n.nav .count{font-size:11px}\n",
     "\n.nav .count{font-size:11px}\n.nav button.grpb{color:var(--ink);font-weight:500;margin-top:4px}.nav button.grpb .idx{margin-right:10px}.nav button.grpb[aria-expanded=\"true\"]{box-shadow:inset 2px 0 0 var(--ink)}\n"),
    # pustaka PSP: tiap akun terlipat
    ("'<div class=\"tbwrap\" style=\"border:0;border-radius:0\"><table class=\"tb\" style=\"min-width:560px\"><thead><tr><th>Ref</th><th>Prosedur</th>'",
     "'<details><summary style=\"cursor:pointer;padding:10px 14px;font-size:13px\">'+L[2].length+' prosedur</summary><div class=\"tbwrap\" style=\"border:0;border-radius:0\"><table class=\"tb\" style=\"min-width:560px\"><thead><tr><th>Ref</th><th>Prosedur</th>'"),
    ("extra.map(function(e){return row(e[0],e[1],e[2],'Tambahan · '+e[3])}).join('')+'</tbody></table></div></section>'",
     "extra.map(function(e){return row(e[0],e[1],e[2],'Tambahan · '+e[3])}).join('')+'</tbody></table></div></details></section>'"),
]

for p in APP:
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        print(os.path.relpath(p, ROOT), "sudah"); continue
    for a, b in REPL:
        if s.count(a) != 1:
            raise SystemExit("jangkar tidak unik di %s: %r (%d)" % (p, a[:60], s.count(a)))
        s = s.replace(a, b)
    i = s.find(NAV_A); j = s.find(NAV_Z, i)
    if i < 0 or j < 0:
        raise SystemExit("blok menu tidak ditemukan di " + p)
    s = s[:i] + NAV_NEW + s[j + len(NAV_Z):]
    if not DRY:
        open(p, "w", encoding="utf-8").write(s)
    print(os.path.relpath(p, ROOT), "diubah")
