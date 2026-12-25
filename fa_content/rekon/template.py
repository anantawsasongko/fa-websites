# -*- coding: utf-8 -*-
"""Template dan contoh Excel Rekon EDC dan QRIS (Jupiter). python3 template.py <folder keluaran> <contoh.json>"""
import sys, json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
H = PatternFill("solid", fgColor="171717"); W = PatternFill("solid", fgColor="F2994A"); K = PatternFill("solid", fgColor="FFF4E8")
tipis = Side(style="thin", color="D9D9D9"); F = "Calibri"
def kepala(ws, kol):
    for i, (n, w, wajib, ket) in enumerate(kol, 1):
        c = ws.cell(1, i, n); c.font = Font(name=F, bold=True, size=11, color="111111" if wajib else "FFFFFF"); c.fill = W if wajib else H
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True); c.comment = Comment(ket, "FA Indonesia", width=260, height=90)
        ws.column_dimensions[c.column_letter].width = w
    ws.row_dimensions[1].height = 30; ws.freeze_panes = "A2"
def buat(path, trx=None, cair=None, atur=None):
    wb = Workbook(); p = wb.active; p.title = "Petunjuk"; p.sheet_view.showGridLines = False
    p.column_dimensions["A"].width = 5; p.column_dimensions["B"].width = 26; p.column_dimensions["C"].width = 86
    p["A1"] = "Rekonsiliasi EDC dan QRIS"; p["A1"].font = Font(name="Georgia", size=20)
    p["A2"] = "Jupiter by FA Indonesia" + (" (data contoh, dummy)" if trx else ""); p["A2"].font = Font(name=F, size=11, color="777777")
    isi = [("1", "Sheet Transaksi", "Paste laporan transaksi dari dashboard EDC/QRIS atau POS. Wajib: Tanggal, Kanal, Nominal. Isi Jam supaya jam cut-off bank bisa dideteksi."),
           ("2", "Sheet Pencairan", "Paste uang yang masuk ke rekening dari mutasi bank. Wajib: Tanggal Masuk, Kanal, Nominal Masuk. Beberapa pencairan di hari yang sama ditulis per baris saja."),
           ("3", "Sheet Pengaturan", "Boleh dikosongkan. MDR, jam cut-off, dan jeda cair dicari otomatis. Isi hanya kalau Anda sudah tahu dari perjanjian merchant."),
           ("4", "Upload", "Simpan, lalu upload di faindonesia.co.id/audit-ready/rekonsiliasi-edc-qris/")]
    for r, (a, b, c) in enumerate(isi, 4):
        p.cell(r, 1, int(a)).font = Font(name=F, bold=True, color="C46A1B"); p.cell(r, 2, b).font = Font(name=F, bold=True); p.cell(r, 3, c).font = Font(name=F)
        for i in (1, 2, 3): p.cell(r, i).alignment = Alignment(wrap_text=True, vertical="top")
        p.row_dimensions[r].height = 34
    p["B9"] = "Aturan penulisan"; p["B9"].font = Font(name=F, bold=True, size=12)
    for r, x in enumerate(["Nama Kanal di Transaksi dan Pencairan harus sama, misalnya QRIS, EDC DEBIT, EDC KREDIT.",
                           "Pisahkan kanal yang MDR-nya berbeda. Kartu debit dan kartu kredit sebaiknya dua kanal.",
                           "Refund ditulis dengan nominal minus. Transaksi gagal tidak perlu dimasukkan.",
                           "Minimal 7 hari data, idealnya satu bulan. Makin panjang, makin yakin pola yang ditemukan.",
                           "Kolom oranye wajib diisi, kolom hitam opsional."], 10):
        p.cell(r, 2, x).font = Font(name=F); p.merge_cells(start_row=r, start_column=2, end_row=r, end_column=3)
    p["B16"] = "Contoh isian"; p["B16"].font = Font(name=F, bold=True, size=12)
    p["B17"] = "Transaksi"; p["C17"] = "25/12/2026  |  22:47  |  QRIS  |  85.000  |  QR004512"; p["B18"] = "Pencairan"; p["C18"] = "26/12/2026  |  QRIS  |  4.218.350  |  SETTLEMENT QRIS"
    for c in ("B17", "C17", "B18", "C18"): p[c].fill = K; p[c].font = Font(name=F)
    t = wb.create_sheet("Transaksi"); kepala(t, [("Tanggal", 14, 1, "Tanggal transaksi, contoh 25/12/2026"), ("Jam", 10, 0, "Jam transaksi, contoh 22:47. Penting untuk usaha 24 jam."), ("Kanal", 16, 1, "Contoh: QRIS, EDC DEBIT, EDC KREDIT"), ("Nominal", 16, 1, "Nilai transaksi sebelum potongan MDR. Refund ditulis minus."), ("No Referensi", 20, 0, "RRN atau kode referensi, supaya transaksi yang belum cair bisa ditunjuk"), ("MDR Rp", 13, 0, "Opsional. Isi hanya bila laporan bank mencantumkan potongan per transaksi.")])
    c = wb.create_sheet("Pencairan"); kepala(c, [("Tanggal Masuk", 16, 1, "Tanggal uang masuk ke rekening"), ("Kanal", 16, 1, "Samakan dengan sheet Transaksi"), ("Nominal Masuk", 18, 1, "Nilai yang masuk ke rekening, setelah MDR"), ("Keterangan", 34, 0, "Opsional, dari mutasi bank")])
    a = wb.create_sheet("Pengaturan"); kepala(a, [("Kanal", 16, 0, "Samakan dengan sheet Transaksi"), ("MDR %", 11, 0, "Contoh 0,7 untuk 0,7 persen"), ("Jam Cut-off", 13, 0, "Contoh 23:00. Kosongkan supaya dicari otomatis."), ("Cair H+", 10, 0, "0, 1, 2, atau 3. Kosongkan supaya dicari otomatis."), ("Bebas MDR sampai Rp", 21, 0, "Contoh 100000. Kosongkan supaya dicari otomatis."), ("", 4, 0, "Kolom kosong"), ("Hari Libur Bank", 17, 0, "Opsional, satu tanggal per baris")])
    a["F1"].fill = PatternFill(); a["F1"].comment = None
    for ws, L, n in ((t, {"A": "DD/MM/YYYY", "B": "HH:MM", "D": "#,##0", "F": "#,##0", "E": "@"}, 2000), (c, {"A": "DD/MM/YYYY", "C": "#,##0"}, 300), (a, {"C": "HH:MM", "E": "#,##0", "G": "DD/MM/YYYY"}, 40)):
        for kol, fm in L.items():
            for r in range(2, n + 1): ws[f"{kol}{r}"].number_format = fm
    dv = DataValidation(type="list", formula1='"QRIS,EDC DEBIT,EDC KREDIT"', allow_blank=True, showErrorMessage=False); t.add_data_validation(dv); dv.add("C2:C20000")
    d2 = DataValidation(type="list", formula1='"QRIS,EDC DEBIT,EDC KREDIT"', allow_blank=True, showErrorMessage=False); c.add_data_validation(d2); d2.add("B2:B5000")
    for r, x in enumerate(trx or [], 2):
        for i, v in enumerate(x, 1): t.cell(r, i, v)
    for r, x in enumerate(cair or [], 2):
        for i, v in enumerate(x, 1): c.cell(r, i, v)
    for ws in (t, c, a):
        ws.auto_filter.ref = ws.dimensions if ws is not a else None
        for row in ws.iter_rows(min_row=2, max_row=min(ws.max_row, 2000)):
            for x in row: x.font = Font(name=F, size=11)
    wb.properties.creator = "FA Indonesia"; wb.properties.title = "Rekonsiliasi EDC dan QRIS"
    if not trx: wb.active = 1
    wb.save(path)
if __name__ == "__main__":
    d, j = sys.argv[1], json.load(open(sys.argv[2])); os.makedirs(d, exist_ok=True)
    buat(d + "/template-rekon-edc-qris.xlsx"); buat(d + "/contoh-rekon-edc-qris.xlsx", j["trx"], j["cair"])
