#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn: judul di kop form Excel tidak lagi terpotong (Bos, 19 Des 2026 10.31: "Bereskan sekarang").

Di 101 form xlsx (639 sheet) judul ada di C2 dan label "Indeks KK" di kolom sebelah kanannya, sehingga judul panjang
terpotong (contoh: "Materialitas Per"). Perbaikan per sheet: judul digabung sampai kolom sebelum "Indeks KK", dibungkus
(wrap), dan tinggi baris 2 disesuaikan jumlah barisnya. Isi sel, rumus, proteksi, validasi, dan logo tidak diubah
(dicek otomatis sebelum file ditulis; kalau ada beda, file itu dilewati dan dilaporkan).
Lalu: salin ke out/faindonesia/kkx/saturn, bangun ulang ZIP pustaka + .sig (cara sama dengan fa_saturn_fa_20261218.py).
Sesudah ini jalankan fa_saturn_buka_20261219.py supaya PDF pratinjau ikut baru. Idempoten. Dry run: --dry.
"""
import os, sys, glob, math, shutil, zipfile, io, warnings
import openpyxl
from openpyxl.styles import Alignment
from openpyxl.utils import get_column_letter as L
warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
SRC = J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "kk"); OUT = J("out", "faindonesia", "kkx", "saturn")
ZIPDST = J("out", "faindonesia", "kkx", "zip", "pustaka-kertas-kerja-fa-saturn.zip")


def snap(wb):
    o = []
    for ws in wb.worksheets:
        o.append((ws.title, ws.protection.sheet, ws.protection.password, len(ws._images), len(ws.data_validations.dataValidation),
                  len(ws.conditional_formatting), tuple((c.coordinate, c.value) for r in ws.iter_rows() for c in r if c.value is not None)))
    return o


def fix(ws):
    idx = None
    for r in ws.iter_rows(min_row=1, max_row=4):
        for c in r:
            if c.value == "Indeks KK": idx = c
    if idx is None: return 0
    row = idx.row; t = None
    for col in range(idx.column - 1, 0, -1):
        if ws.cell(row, col).value: t = ws.cell(row, col); break
    if t is None or t.column >= idx.column - 0: return 0
    last = idx.column - 1
    if any(ws.cell(row, k).value for k in range(t.column + 1, last + 1)): return 0
    w = sum((ws.column_dimensions[L(k)].width or 8.43) for k in range(t.column, last + 1))
    need = len(str(t.value)) * (t.font.sz or 11) / 10 * 1.25
    lines = max(1, min(3, math.ceil(need / max(w, 1))))
    rng = "%s%d:%s%d" % (L(t.column), row, L(last), row)
    merged = [str(m) for m in ws.merged_cells.ranges]
    ch = 0
    if last > t.column and rng not in merged and not any(m.min_row <= row <= m.max_row and m.min_col <= last and m.max_col >= t.column for m in ws.merged_cells.ranges):
        ws.merge_cells(rng); ch = 1
    al = t.alignment
    if not al.wrap_text or al.vertical != "center":
        t.alignment = Alignment(horizontal=al.horizontal, vertical="center", wrap_text=True, indent=al.indent); ch = 1
    h = round((t.font.sz or 11) * 1.35 * lines + 4, 1)
    if (ws.row_dimensions[row].height or 0) < h:
        ws.row_dimensions[row].height = h; ch = 1
    return ch


n = bad = 0
for p in sorted(glob.glob(os.path.join(SRC, "*", "*.xlsx"))):
    wb = openpyxl.load_workbook(p); before = snap(wb)
    ch = sum(fix(ws) for ws in wb.worksheets)
    if not ch: continue
    buf = io.BytesIO(); wb.save(buf)
    after = snap(openpyxl.load_workbook(io.BytesIO(buf.getvalue())))
    if before != after:
        bad += 1; print("DILEWATI (isi berubah saat disimpan):", os.path.relpath(p, SRC)); continue
    n += 1
    if not DRY:
        open(p, "wb").write(buf.getvalue())
        q = os.path.join(OUT, os.path.relpath(p, SRC)); os.makedirs(os.path.dirname(q), exist_ok=True); shutil.copyfile(p, q)
print("form diperbaiki:", n, "| dilewati:", bad)
if n and not DRY:
    files = sorted(os.path.join(r, f) for r, _, fs in os.walk(OUT) for f in fs if not f.endswith(".zip"))
    with zipfile.ZipFile(ZIPDST, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files: z.write(f, os.path.join("Pustaka Kertas Kerja FA Saturn", os.path.relpath(f, OUT)))
    open(ZIPDST + ".sig", "w").write("|".join("%s:%d" % (os.path.relpath(f, OUT), os.path.getsize(f)) for f in files))
    print("zip + sig dibangun ulang:", len(files), "file")
