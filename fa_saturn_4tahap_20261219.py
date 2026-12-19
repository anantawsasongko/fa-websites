#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn dilipat jadi 4 tahap audit (Bos, 19 Des 2026).

Keluhan Bos: "Kalau di scroll jadi tumpuk. Buat simpel tapi lengkap. Lipat jadi 4 Tahap Audit Step
sesuai Atlas dan EY Canvas: pra perikatan, internal control, execution, reporting."

  1. Bug tumpuk: blok SEO <div class="wrap"> adalah anak ketiga grid .shell, jatuh ke kolom menu (230px)
     dan tertimpa menu yang sticky. Dipindah ke kolom isi.
  2. Menu samping: A / B / C-V / Z diganti 4 tahap:
       1 Pra Perikatan (B-1 s.d. B-4), 2 Risiko & Pengendalian Internal (B-5 s.d. B-10, ditutup ASM),
       3 Eksekusi: Uji Akun per Asersi (KK per akun, X, A-1, A-2, ditutup SRM), 4 Pelaporan (Z).
     Kode file (B-1, C, Z-5, ...) dan gerbang ASM/SRM TIDAK berubah, jadi data engagement lama tetap terbaca.

Idempoten (penanda /*4tahap*/). Dry run: --dry. Jalankan sesudah fa_saturn_fa_20261218.py.
"""
import os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"),
       J("out", "faindonesia", "saturn", "index.html"),
       J("out", "faindonesia-saturn", "saturn", "index.html")]
MARK = "/*4tahap*/"

NAV_A = "   g('A','LK & Neraca Saldo')"
NAV_Z = "it('op','Z-5 Kesimpulan & Opini','','sub')+"
NAV_NEW = (
    "   g('1','Pra Perikatan')+it('P1','Task Pra Perikatan','<span class=\"count\">'+c('P1')+'</span>','sub')+it('profile','B-1 Profil & Industri','<span class=\"count\">'+(isCx()?'CX':'NCE')+'</span>','sub')+\n"
    "   g('2','Risiko & Pengendalian Internal')+it('P2','Task Penilaian Risiko','<span class=\"count\">'+c('P2')+'</span>','sub')+it('wt','B-6 Walkthrough SCOT & ToC','','sub')+it('mat','B-7 Materialitas','','sub')+it('cra','B-8 CRA','<span class=\"count\">'+srs().length+' SR</span>','sub')+\n"
    "   g('3','Eksekusi')+it('E','Uji Akun per Asersi',lk('E'),'sub')+it('tb','A-1 TB & Rekap Asersi','','sub')+it('aje','A-2 AJE & Salah Saji','','sub')+\n"
    "   g('4','Pelaporan')+it('C','Task Pelaporan',lk('C'),'sub')+it('op','Z-5 Kesimpulan & Opini','','sub')+")

PLIST = ("var ST1={'B-1':1,'B-2':1,'B-3':1,'B-4':1};" + MARK +
         "function plist(k){return k==='P1'?list('P').filter(function(t){return ST1[t.ref]}):k==='P2'?list('P').filter(function(t){return !ST1[t.ref]}):list(k)}\n")

REPL = [
    # 1. bug tumpuk
    ("\n.nav .count{font-size:11px}\n",
     "\n.nav .count{font-size:11px}\n.shell>.wrap{grid-column:2;min-width:0}@media (max-width:980px){.shell>.wrap{grid-column:1/-1}}@media (min-width:981px){.nav{max-height:calc(100vh - 96px);overflow-y:auto;scrollbar-width:thin}}\n"),
    # 2. hitungan menu per tahap
    ("var c=function(p){var ts=list(p);return", "var c=function(p){var ts=plist(p);return"),
    # 3. judul tampilan tahap
    ("var PH={P:['B','Planning',",
     PLIST +
     "var PH={P1:['Tahap 1','Pra Perikatan','Profil entitas dan kompleksitas, penerimaan dan keberlanjutan perikatan, independensi, dan surat perikatan.'],"
     "P2:['Tahap 2','Penilaian Risiko dan Pengendalian Internal','Pemahaman entitas dan TI, walkthrough SCOT, materialitas, CRA per akun dan asersi, strategi audit. Ditutup dengan ASM.'],"
     "P:['Indeks B','Planning',"),
    ("E:['C–V, X','Akun (PSP) dan prosedur lain','Pembaruan materialitas, ToC, KK per akun",
     "E:['Tahap 3','Eksekusi: Uji Akun per Asersi','Tiap akun diuji per asersi dengan prosedur substantif primer (SA 330). Pembaruan materialitas, ToC, KK per akun"),
    ("C:['A · Z','Completion',", "C:['Tahap 4','Pelaporan',"),
    ("function renderPhase(k){var p=PH[k],ts=list(k),", "function renderPhase(k){var p=PH[k],ts=plist(k),"),
    ("'<div class=\"head\"><div><h2>Indeks '+p[0]+'</h2><h1>'+p[1]+'</h1>", "'<div class=\"head\"><div><h2>'+p[0]+'</h2><h1>'+p[1]+'</h1>"),
    # 4. tampilan lama 'P' diarahkan ke tahap 1
    ("function render(enter){if(!isCli()&&", "function render(enter){if(S.view==='P')S.view='P1';if(!isCli()&&"),
    # 5. label yang terlihat
    ("list('P').length+' planning, '+list('E').length+' akun dan prosedur lain, '+list('C').length+' completion",
     "plist('P1').length+' pra perikatan, '+plist('P2').length+' penilaian risiko, '+list('E').length+' eksekusi, '+list('C').length+' pelaporan"),
    ("<h2>B-1 · Planning</h2>", "<h2>B-1 · Tahap 1 Pra Perikatan</h2>"),
    ("<h2>B-8 · Planning</h2>", "<h2>B-8 · Tahap 2 Penilaian Risiko</h2>"),
    ("E:'C–V, X · Akun (PSP) dan prosedur lain',C:'A dan Z · LK, TB, dan completion'",
     "E:'Tahap 3 · Eksekusi: uji akun per asersi',C:'Tahap 4 · Pelaporan'"),
    ("'Semua task completion selesai'", "'Semua task pelaporan selesai'"),
]


def patch(p):
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        return "sudah"
    for a, b in REPL:
        if s.count(a) != 1:
            raise SystemExit("jangkar tidak unik/tidak ada di %s: %r (%d)" % (p, a[:60], s.count(a)))
        s = s.replace(a, b)
    i = s.find(NAV_A); j = s.find(NAV_Z, i)
    if i < 0 or j < 0:
        raise SystemExit("blok menu tidak ditemukan di " + p)
    s = s[:i] + NAV_NEW + s[j + len(NAV_Z):]
    if not DRY:
        open(p, "w", encoding="utf-8").write(s)
    return "diubah"


for p in APP:
    print(os.path.relpath(p, ROOT), patch(p))
