#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn: lima kertas kerja yang belum ada (Bos, 19 Des 2026 10.48).

Butir tahapan audit yang belum punya kertas kerja sendiri: penganggaran audit, penilaian risiko kecurangan,
penyelesaian etik (ethics clearance), pemilihan SCOT, persetujuan pencetakan LAI.
Isi minimal mengikuti indeks ATLAS yang dipakai kantor (A130, B140.8, A150, B160, D150/D170/E110), lalu ditambah
praktik firma besar dan SA (diskusi tim dan wawancara SA 240, risiko anggapan, ancaman dan pengaman, cek cakupan SCOT).
Definisi isi: fa_content/saturn_form5.json (dipakai juga untuk master Excel di luar repo).

Langkah:
  1. Bangun 5 xlsx di FA-Saturn_SIAP-UPLOAD-v4/saturn/kk/umum dari kop form X-4 (logo, proteksi, gaya ikut).
  2. Salin ke out/faindonesia/kkx/saturn/umum, bangun ulang ZIP pustaka + .sig.
  3. App (3 salinan): task baru B-3A, B-4A, B-6A, B-8A, Z-7 + padanan ATLAS + manifest template. Penanda /*form5*/.
PDF pratinjau: jalankan fa_saturn_buka_20261219.py sesudahnya. Idempoten. Dry run: --dry.
"""
import os, sys, re, json, math, shutil, zipfile, warnings, subprocess
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import column_index_from_string as ci, get_column_letter as cl
warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
KK = J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "kk", "umum"); OUT = J("out", "faindonesia", "kkx", "saturn")
ZIPDST = J("out", "faindonesia", "kkx", "zip", "pustaka-kertas-kerja-fa-saturn.zip")
BASE = os.path.join(KK, "X-4_Kontrol-Konfirmasi-Eksternal.xlsx")
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"), J("out", "faindonesia", "saturn", "index.html"), J("out", "faindonesia-saturn", "saturn", "index.html")]
DEF = json.load(open(J("fa_content", "saturn_form5.json"), encoding="utf-8"))

TH = Side(style="thin", color="FFBBBBBB"); BOX = Border(left=TH, right=TH, top=TH, bottom=TH)
F_H = Font(name="Arial", size=9, bold=True, color="FFFFFFFF"); P_H = PatternFill("solid", fgColor="FF1F2A30")
F_B = Font(name="Arial", size=10); F_S = Font(name="Arial", size=11, bold=True); F_N = Font(name="Arial", size=9, color="FF666666")
P_IN = PatternFill("solid", fgColor="FFFFF7E0"); P_F = PatternFill("solid", fgColor="FFF2F2F2")
WID = {"A": 6, "B": 14, "C": 22, "D": 18, "E": 18, "F": 14, "G": 14, "H": 14, "I": 16, "J": 16, "K": 24}


def lines(text, width):
    return max(1, sum(math.ceil(len(x) / max(1.0, width * 1.05)) for x in str(text).split("\n")))


def build(ref, d, path):
    wb = openpyxl.load_workbook(BASE); ws = wb.active; ws.title = ref
    for m in list(ws.merged_cells.ranges):
        if m.min_row >= 6: ws.unmerge_cells(str(m))
    for row in ws.iter_rows(min_row=6, max_row=ws.max_row):
        for c in row:
            c.value = None; c.style = "Normal"
    for r in range(6, ws.max_row + 1): ws.row_dimensions[r].height = None
    for k, v in WID.items(): ws.column_dimensions[k].width = v
    ws["C2"] = d["title"]; ws["K2"] = ref; ws["D4"] = None
    ws.freeze_panes = "A6"
    R = [6]; pos = {}; dvs = {}

    def span(a, b): return sum(WID[cl(i)] for i in range(ci(a), ci(b) + 1))

    def put(a, b, r, val, font=F_B, fill=None, inp=False, fmt=None, al="left", bold=False):
        if a != b: ws.merge_cells("%s%d:%s%d" % (a, r, b, r))
        for i in range(ci(a), ci(b) + 1):
            x = ws.cell(r, i); x.border = BOX
            if fill: x.fill = fill
            x.protection = Protection(locked=not inp)
        c = ws["%s%d" % (a, r)]; c.value = val; c.font = Font(name=font.name, size=font.size, bold=font.b or bold, color=font.color)
        c.alignment = Alignment(wrap_text=True, vertical="top" if al == "left" else "center", horizontal=al)
        if fmt: c.number_format = fmt
        return c

    def fx(v, r, blk=None, k=0):
        if not (isinstance(v, str) and v.startswith("=")): return v
        def sub(m):
            t = m.group(1)
            if t == "r": return str(r)
            i, w = t.split(":")
            p = pos[i]
            if w == "f": return str(p["f"])
            if w == "l": return str(p["l"])
            if w == "t": return str(p["t"])
            if w == "f+": return str(p["f"] + k)
            if w.startswith("k"): return str(p["f"] + int(w[1:]) - 1)
        return re.sub(r"\{([a-z0-9:+]+)\}", sub, v)

    # baris catatan
    r = R[0]; ws.merge_cells("A%d:K%d" % (r, r)); c = ws["A%d" % r]; c.value = d["note"]; c.font = F_N; c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[r].height = 13 * lines(d["note"], span("A", "K")) + 4; r += 2
    todo = []  # rumus ditulis sesudah semua posisi diketahui
    for b in d["blocks"]:
        if "h" in b:
            ws.merge_cells("A%d:K%d" % (r, r)); c = ws["A%d" % r]; c.value = b["h"]; c.font = F_S; ws.row_dimensions[r].height = 20; r += 1
        elif "p" in b:
            ws.merge_cells("A%d:K%d" % (r, r)); c = ws["A%d" % r]; c.value = b["p"]; c.font = F_N; c.alignment = Alignment(wrap_text=True, vertical="top")
            ws.row_dimensions[r].height = 13 * lines(b["p"], span("A", "K")) + 4; r += 2
        elif "kv" in b:
            p = pos.setdefault(b.get("id", "kv%d" % r), {}); p["f"] = r
            for it in b["kv"]:
                lab, val = it[0], it[1]
                put("A", "E", r, lab, fill=P_F)
                isf = isinstance(val, str) and val.startswith("=")
                c = put("F", "K", r, None, fill=None if isf else P_IN, inp=not isf, bold=isf, fmt="#,##0" if b.get("num") else None)
                if isf: todo.append((c, val, r, 0))
                if len(it) > 2: dvs.setdefault(it[2], []).append("F%d" % r)
                big = lab.startswith("Simpulan") or lab.startswith("Kesimpulan") or lab.startswith("Cara ") or lab.startswith("Area ")
                ws.row_dimensions[r].height = max(34 if big else 18, 13 * lines(lab, span("A", "E")) + 5); r += 1
            p["l"] = r - 1; r += 1
        else:
            cols = b["cols"]; p = pos.setdefault(b["id"], {})
            h = 1
            for a, z, t in cols:
                put(a, z, r, t, font=F_H, fill=P_H, al="center"); h = max(h, lines(t, span(a, z) * 1.15))
            ws.row_dimensions[r].height = 12 * h + 8; r += 1
            rows = list(b.get("rows", [])) + [list(b["blankrow"]) for _ in range(b.get("blank", 0))]
            p["f"] = r
            for k, row in enumerate(rows):
                h = 1
                for (a, z, t), v in zip(cols, row):
                    if v == "#": v = str(k + 1)
                    isf = isinstance(v, str) and v.startswith("=")
                    fmt = "dd/mm/yyyy" if a in b.get("date", []) else "#,##0" if a in b.get("num", []) else "0%" if a in b.get("pct", []) else None
                    c = put(a, z, r, None if isf else v, fill=P_IN if v is None else None, inp=v is None, fmt=fmt, al="center" if a == "A" else "left")
                    if isf: todo.append((c, v, r, k))
                    if v is None and a in b.get("dv", {}): dvs.setdefault(b["dv"][a], []).append("%s%d" % (a, r))
                    if isinstance(v, str) and not isf: h = max(h, lines(v, span(a, z)))
                ws.row_dimensions[r].height = max(18, 13 * h + 5); r += 1
            p["l"] = r - 1
            if "total" in b:
                p["t"] = r
                for (a, z, t), v in zip(cols, b["total"]):
                    isf = isinstance(v, str) and v.startswith("=")
                    fmt = "#,##0" if a in b.get("num", []) else "0%" if a in b.get("pct", []) else None
                    c = put(a, z, r, None if isf else v, fill=P_F, bold=True, fmt=fmt)
                    if isf: todo.append((c, v, r, 0))
                ws.row_dimensions[r].height = 18; r += 1
            r += 1
    for c, v, rr, k in todo: c.value = fx(v, rr, k=k)
    ws.data_validations.dataValidation = []
    for lst, cells in dvs.items():
        dv = DataValidation(type="list", formula1='"%s"' % lst, allow_blank=True); dv.sqref = " ".join(cells); ws.add_data_validation(dv)
    ws.print_area = "A1:K%d" % (r - 1)
    wb.save(path)
    return r - 1


log = []
for ref, d in DEF.items():
    path = os.path.join(KK, d["file"])
    if DRY: log.append("akan dibuat " + d["file"]); continue
    n = build(ref, d, path); log.append("%s (%d baris)" % (d["file"], n))
    rc = "/mnt/skills/public/xlsx/scripts/recalc.py"  # isi nilai rumus supaya tampil di pratinjau; dilewati bila alat tidak ada
    if os.path.exists(rc): subprocess.run([sys.executable, rc, path, "60"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.makedirs(os.path.join(OUT, "umum"), exist_ok=True); shutil.copy2(path, os.path.join(OUT, "umum", d["file"]))
if not DRY:
    files = sorted(os.path.join(r, f) for r, _, fs in os.walk(OUT) for f in fs if not f.endswith(".zip"))
    with zipfile.ZipFile(ZIPDST, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files: z.write(f, os.path.relpath(f, OUT))
    open(ZIPDST + ".sig", "w").write("|".join("%s:%d" % (os.path.relpath(f, OUT), os.path.getsize(f)) for f in files))
    log.append("zip + sig: %d file" % len(files))

# ---------- app ----------
T = lambda ph, ref, title, sa: "['%s','%s','%s','%s','x','all','','%s']" % (ph, ref, title, sa, ref[0])
REPL = [
    ("   ['P','B-4','Surat Perikatan Audit','SA 210','w','all','','B'],\n",
     "   ['P','B-4','Surat Perikatan Audit','SA 210','w','all','','B'],\n   /*form5*/" + T("P", "B-4A", "Anggaran Jam dan Jadwal Audit", "SA 300, SA 220") + ",\n   "
     + T("P", "B-3A", "Penyelesaian Etik (Ethics Clearance)", "Kode Etik Profesi AP, SA 220") + ",\n"),
    ("   ['P','B-6','Walkthrough per SCOT", "   " + T("P", "B-6A", "Pemilihan SCOT (SCOT Pick)", "SA 315") + ",\n   ['P','B-6','Walkthrough per SCOT"),
    ("   ['P','B-9','Strategi dan Rencana Audit Menyeluruh'", "   " + T("P", "B-8A", "Penilaian Risiko Kecurangan (Fraud Risk Assessment)", "SA 240") + ",\n   ['P','B-9','Strategi dan Rencana Audit Menyeluruh'"),
    ("   ['C','Z-4','Komunikasi dengan Pihak yang Bertanggung Jawab atas Tata Kelola'", "   " + T("C", "Z-7", "Persetujuan Pencetakan Laporan Auditor Independen", "SA 700, SA 220") + ",\n   ['C','Z-4','Komunikasi dengan Pihak yang Bertanggung Jawab atas Tata Kelola'"),
    ('var ATL={"B-1":"A110",', 'var ATL={' + "".join('"%s":"%s",' % (k, v["atlas"]) for k, v in DEF.items()) + '"B-1":"A110",'),
    ('var MAN={"umum": {', 'var MAN={"umum": {' + "".join('"%s": "%s",' % (k, v["file"]) for k, v in DEF.items())),
    ("var STG={'B-1':'P1',", "var STG={'B-4A':'P1','B-1':'P1',"),
]
for p in APP:
    s = open(p, encoding="utf-8").read()
    if "/*form5*/" in s: log.append(os.path.relpath(p, ROOT) + " sudah"); continue
    for a, b in REPL:
        if s.count(a) != 1: raise SystemExit("jangkar %r di %s: %d" % (a[:50], p, s.count(a)))
        s = s.replace(a, b)
    if not DRY: open(p, "w", encoding="utf-8").write(s)
    log.append(os.path.relpath(p, ROOT) + " diubah")
print("\n".join(log))
