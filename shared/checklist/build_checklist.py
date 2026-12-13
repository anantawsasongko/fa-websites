#!/usr/bin/env python3
"""13 Des 2026: PDF Checklist Dokumen Audit Laporan Keuangan PT (SABH) untuk lead magnet FA.
Output: shared/checklist/checklist-dokumen-audit-sabh.pdf (disalin ke out/faindonesia/unduh/ oleh fa_checklist_20261213.py).
Tanpa nomor HP, tanpa harga, atas nama Tim FA Indonesia."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "checklist-dokumen-audit-sabh.pdf")
NAVY, GOLD, INK, MUTE, LINE = HexColor("#0B2545"), HexColor("#E9B949"), HexColor("#1F2933"), HexColor("#5B6770"), HexColor("#D5DCE3")
URL = "https://faindonesia.co.id/jasa-pendampingan-audit/?utm_source=checklist&utm_medium=pdf"

SEKSI = [
    ("A. Legal dan Umum", [
        "Akta pendirian dan seluruh akta perubahan, beserta SK/persetujuan Kemenkum",
        "NIB, izin usaha, NPWP badan",
        "Susunan direksi, komisaris, dan pemegang saham per akhir tahun",
        "Notulen RUPS dan rapat direksi selama tahun buku",
        "Struktur grup dan daftar pihak berelasi (bila ada)"]),
    ("B. Pembukuan", [
        "Neraca saldo (trial balance) per 31 Desember, final",
        "Buku besar per akun dan jurnal penyesuaian akhir tahun",
        "Laporan keuangan tahun lalu (audited bila ada)",
        "Ringkasan kebijakan akuntansi yang dipakai"]),
    ("C. Kas dan Bank", [
        "Rekening koran Januari sampai Desember untuk semua rekening",
        "Rekonsiliasi bank per 31 Desember",
        "Berita acara hitung kas (cash opname) akhir tahun",
        "Daftar rekening bank, termasuk deposito dan rekening yang sudah ditutup"]),
    ("D. Piutang", [
        "Daftar umur piutang per pelanggan per 31 Desember",
        "Alamat atau email pelanggan untuk konfirmasi auditor",
        "Rincian piutang lain-lain dan uang muka",
        "Dasar penyisihan piutang tak tertagih"]),
    ("E. Persediaan", [
        "Hasil stock opname akhir tahun yang ditandatangani",
        "Kartu persediaan atau laporan mutasi persediaan",
        "Metode penentuan biaya persediaan"]),
    ("F. Aset Tetap", [
        "Daftar aset tetap dan perhitungan penyusutan",
        "Bukti penambahan dan pelepasan aset (faktur, sertifikat, BPKB)",
        "Polis asuransi aset"]),
    ("G. Utang dan Pinjaman", [
        "Daftar umur utang usaha per pemasok",
        "Perjanjian kredit, jadwal angsuran, dan surat keterangan saldo dari bank",
        "Syarat atau covenant pinjaman yang perlu dipenuhi",
        "Utang kepada pemegang saham atau pihak berelasi"]),
    ("H. Pendapatan dan Beban", [
        "Rincian penjualan per bulan dan kontrak penjualan yang besar",
        "Rincian beban per akun",
        "Daftar gaji, BPJS, dan data karyawan untuk perhitungan imbalan kerja"]),
    ("I. Perpajakan", [
        "SPT Tahunan PPh Badan",
        "SPT Masa PPN, PPh 21, PPh 23, dan PPh Final selama tahun buku",
        "Bukti potong dan bukti setor pajak",
        "Surat ketetapan atau surat tagihan pajak (bila ada)"]),
    ("J. Ekuitas dan Lain-lain", [
        "Bukti setoran modal dan keputusan pembagian dividen",
        "Perkara hukum, jaminan, dan komitmen yang masih berjalan",
        "Kejadian penting setelah 31 Desember (misalnya pinjaman baru, penjualan aset)"]),
]

W, H = A4
M = 46

def header(c, judul, sub):
    c.setFillColor(NAVY); c.rect(0, H - 110, W, 110, stroke=0, fill=1)
    c.setFillColor(GOLD); c.rect(0, H - 114, W, 4, stroke=0, fill=1)
    c.setFillColor(HexColor("#FFFFFF")); c.setFont("Helvetica-Bold", 20); c.drawString(M, H - 52, judul)
    c.setFont("Helvetica", 10.5); y = H - 72
    for ln in simpleSplit(sub, "Helvetica", 10.5, W - 2 * M):
        c.drawString(M, y, ln); y -= 14

def footer(c, n):
    c.setStrokeColor(LINE); c.line(M, 44, W - M, 44)
    c.setFillColor(MUTE); c.setFont("Helvetica", 8.5)
    c.drawString(M, 30, "Tim FA Indonesia  |  faindonesia.co.id/jasa-pendampingan-audit")
    c.drawRightString(W - M, 30, "Halaman %d dari 2" % n)
    c.linkURL(URL, (M, 24, M + 300, 40), relative=0)

def para(c, x, y, teks, font="Helvetica", size=9.5, color=INK, width=None, lead=13):
    c.setFillColor(color); c.setFont(font, size)
    for ln in simpleSplit(teks, font, size, width or (W - 2 * M)):
        c.drawString(x, y, ln); y -= lead
    return y

def seksi(c, x, y, judul, items, width):
    c.setFillColor(NAVY); c.setFont("Helvetica-Bold", 10.5); c.drawString(x, y, judul); y -= 15
    for it in items:
        c.setStrokeColor(NAVY); c.setLineWidth(0.8); c.rect(x, y - 2, 8.5, 8.5, stroke=1, fill=0)
        y = para(c, x + 15, y, it, size=9, width=width - 15, lead=11.5) - 3.5
    return y - 7

c = canvas.Canvas(OUT, pagesize=A4)
c.setTitle("Checklist Dokumen Audit Laporan Keuangan PT"); c.setAuthor("Tim FA Indonesia")
c.setSubject("Daftar dokumen yang biasa diminta auditor KAP, untuk persiapan audit dan pelaporan SABH")

# Halaman 1
header(c, "Checklist Dokumen Audit Laporan Keuangan PT",
       "Daftar dokumen yang biasa diminta auditor KAP. Centang yang sudah ada, lalu kirim daftarnya ke tim kami untuk dicek bersama.")
y = H - 140
c.setFillColor(HexColor("#FBF4E2")); c.setStrokeColor(GOLD); c.roundRect(M, y - 78, W - 2 * M, 84, 8, stroke=1, fill=1)
c.setFillColor(NAVY); c.setFont("Helvetica-Bold", 10.5); c.drawString(M + 12, y - 12, "Mengapa sekarang")
para(c, M + 12, y - 27,
     "Teguran tertulis Ditjen AHU untuk laporan tahunan PT berjalan 1 sampai 31 Desember 2026, dan akses SABH "
     "diblokir mulai 2 Januari 2027 bagi PT yang belum menyampaikan laporan tahunan 2025 (Permenkum 49/2025). "
     "PT yang wajib audit perlu laporan auditor independen sebelum persetujuan RUPS dibawa ke notaris.",
     size=9.2, width=W - 2 * M - 24, lead=12)
y -= 100
c.setFillColor(NAVY); c.setFont("Helvetica-Bold", 11); c.drawString(M, y, "Apakah PT Anda wajib diaudit?"); y -= 15
y = para(c, M, y, "Menurut Pasal 68 UU 40/2007 tentang Perseroan Terbatas, laporan keuangan wajib diaudit akuntan publik bila PT:", size=9.2)
for t in ["menghimpun atau mengelola dana masyarakat, atau menerbitkan surat pengakuan utang kepada masyarakat;",
          "merupakan perseroan terbuka atau persero;",
          "memiliki aset atau peredaran usaha paling sedikit Rp50 miliar; atau",
          "diwajibkan peraturan perundang-undangan."]:
    c.setFillColor(GOLD); c.circle(M + 4, y + 3, 2, stroke=0, fill=1)
    y = para(c, M + 13, y, t, size=9.2, width=W - 2 * M - 13) - 1
y = para(c, M, y - 2, "Di luar itu, audit juga sering diminta bank, pemberi kerja tender, BUMN, dan asosiasi untuk SBU.", size=9.2, color=MUTE) - 12

colw = (W - 2 * M - 20) / 2
yl = yr = y
for i, (j, it) in enumerate(SEKSI[:6]):
    if i % 2 == 0: yl = seksi(c, M, yl, j, it, colw)
    else: yr = seksi(c, M + colw + 20, yr, j, it, colw)
footer(c, 1); c.showPage()

# Halaman 2
header(c, "Checklist Dokumen Audit (lanjutan)", "Bagian G sampai J, lalu cara memakai daftar ini.")
y = H - 140
yl = yr = y
for i, (j, it) in enumerate(SEKSI[6:]):
    if i % 2 == 0: yl = seksi(c, M, yl, j, it, colw)
    else: yr = seksi(c, M + colw + 20, yr, j, it, colw)
y = min(yl, yr) - 6
c.setFillColor(HexColor("#EEF2F7")); c.roundRect(M, y - 150, W - 2 * M, 156, 8, stroke=0, fill=1)
c.setFillColor(NAVY); c.setFont("Helvetica-Bold", 11); c.drawString(M + 12, y - 14, "Belum lengkap? Itu wajar.")
yy = para(c, M + 12, y - 30,
          "Banyak perusahaan baru sadar dokumennya belum siap saat auditor datang. Tim FA Indonesia mendampingi dari sisi "
          "perusahaan: data dari rekening koran dan nota dirapikan sampai siap diperiksa. Laporan keuangan disusun kantor jasa "
          "akuntansi berizin, dan auditnya dilakukan kantor akuntan publik terdaftar OJK secara independen. Penyusun dan auditor "
          "selalu pihak yang berbeda, dan kami tidak menjanjikan opini.", size=9.2, width=W - 2 * M - 24, lead=12)
yy -= 6
for t in ["1. Centang dokumen yang sudah ada di daftar ini.",
          "2. Buka faindonesia.co.id/jasa-pendampingan-audit dan tekan tombol WhatsApp di halaman itu.",
          "3. Sebutkan bagian yang belum lengkap dan tujuan auditnya (SABH, bank, tender, SBU, atau RUPS)."]:
    yy = para(c, M + 12, yy, t, font="Helvetica-Bold", size=9.2, width=W - 2 * M - 24, lead=12)
c.setFillColor(NAVY); c.roundRect(M + 12, y - 140, 250, 24, 6, stroke=0, fill=1)
c.setFillColor(HexColor("#FFFFFF")); c.setFont("Helvetica-Bold", 10); c.drawCentredString(M + 137, y - 132, "Buka halaman pendampingan audit")
c.linkURL(URL, (M + 12, y - 140, M + 262, y - 116), relative=0)
para(c, M, 62, "Daftar ini bersifat umum. Auditor dapat meminta dokumen tambahan sesuai jenis usaha dan risiko yang ditemukan.",
     size=8, color=MUTE)
footer(c, 2); c.save()
print(OUT)
