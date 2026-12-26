# -*- coding: utf-8 -*-
"""26 Des 2026 sore (Bos: "Cek lagi dan update, simpelkan, lipat"). Beranda FA, CA, US diringkas; teks tetap di HTML, hanya dilipat.
Idempoten, --dry. Jalankan sesudah beranda_mingguan_20261226.py, sebelum fa_bahasa_20261224.py."""
import re, os, sys
R = os.path.dirname(os.path.abspath(__file__)) + "/out/"; DRY = "--dry" in sys.argv; kena = 0; TANDA = "<!--lp26-->"


def olah(p, f):
    global kena
    a = open(R + p, encoding="utf-8").read()
    b = a if TANDA in a else f(a)
    if a != b:
        kena += 1; print("ubah", p)
        if not DRY: open(R + p, "w", encoding="utf-8").write(b)


def g(t, x, y):
    assert t.count(x) == 1, (t.count(x), x[:80]); return t.replace(x, y)


def seksi(t, buka):
    """ambil <section ...>...</section> utuh, kembalikan (teks tanpa seksi, seksi)"""
    i = t.index(buka); j = t.index("</section>", i) + 10; assert t.count("<section", i, j) == 1; return t[:i] + t[j:], t[i:j]


def lipat_apps(t):
    i = t.index('<div class="pa16-4">'); j = t.index('<details class="pa16-d"><summary>Sistem lengkap', i)
    return t[:i] + '<details class="pa16-d" id="app-semua"><summary>Lihat video dan alat tiap aplikasi</summary>' + t[i:j] + "</details>" + t[j:]


def fa(t):
    i = t.index('<div class="p16-ics k3">'); j = t.index('<div style="margin-top:40px"><div class="p16-nums">')
    it = re.findall(r"<b>(.*?)</b><span>(.*?)</span>", t[i:j]); assert len(it) == 3
    lp = '<div class="lp26">' + "".join("<details><summary>%s</summary><p>%s</p></details>" % x for x in it) + "</div>"
    num = t[j:t.index('<p class="note">', j)]
    t = t[:i] + num.replace(' style="margin-top:40px"', "") + lp + t[j + len(num):]
    css = """<style>.lp26{margin-top:34px;border-bottom:1px solid var(--line)}.lp26 details{border:0;border-top:1px solid var(--line);margin:0;padding:0;background:none;max-width:none}.lp26 summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;align-items:center;padding:17px 2px;font:400 20px/1.3 var(--fa-serif);color:#fff}.lp26 summary::-webkit-details-marker{display:none}.lp26 summary:before{display:none!important}.lp26 summary:after{content:"+"!important;font:300 24px/1 Poppins,sans-serif;color:#E9B949;transition:transform .25s}.lp26 details[open] summary:after{transform:rotate(45deg)}.lp26 p{margin:0;padding:0 40px 20px 2px;color:#c9c9c9;line-height:1.6;max-width:68ch}
@media(max-width:700px){.a26-m li{padding-block:9px!important}.a26-m li span{font-size:13px!important;line-height:1.35!important}}</style>"""
    return g(t, '<section class="s" id="cara-kerja">', TANDA + css + '<section class="s" id="cara-kerja">')


def ca(t):
    t, s = seksi(t, '<section class="rx-s" id="peta">')
    isi = s[s.index('<div class="rx-mx">'):s.index("</div></section>")]
    t = g(t, '<div class="rx-acc"><details><summary><h2>Salah Langkah', TANDA + '<div class="rx-acc"><details id="peta"><summary><h2>Siapa Mengerjakan Apa</h2><small>Satu kebutuhan, satu jenis kantor berizin</small></summary><div class="bd">' + isi + "</div></details><details><summary><h2>Salah Langkah")
    t = g(t, '<p class="rx-h">Yang Sering Ditanyakan Sebelum Memilih</p>', '<p class="rx-h">Sebelum Memilih Kantor</p>')
    t = g(t, '<p class="rx-note">Mulai dari screening, bukan dari tagihan.</p><p style="margin-top:8px;font-size:.84rem">Ilustrasi alur nilai pekerjaan akuntan dan konsultan sebelum sampai ke bank, investor, atau tim internal.</p>', "")
    i = t.index('<div class="help"><span>Mau Dicekkan'); j = t.index('<div class="srcs">', i); k = t.index("</div>", j) + 6
    t = t[:i] + '<details class="fold rg26"><summary>Buka registri lain</summary>' + t[j:k] + "</details>" + t[k:]
    t = g(t, "Cari semua KAP, KJA, KJPP, dan konsultan pajak berizin di Indonesia</a>", "Daftar Kantor Berizin</a>")
    return lipat_apps(t)


def us(t):
    t = g(t, "Tiga tahap, makin ke kanan makin sedikit yang perlu Anda kerjakan sendiri.", "Pilih sesuai seberapa banyak yang ingin Anda kerjakan sendiri.")
    t = g(t, "Ringkasan PSAK, SAK EP, SAK EMKM, dan Standar Audit, lengkap dengan contoh kalimat CALK.", "Ringkasan standar dan contoh kalimat CALK.")
    t = g(t, "Template Excel berumus dan kalkulator yang menyusun laporan keuangan serta CALK langsung di browser.", "Template Excel berumus dan kalkulator di browser.")
    t = g(t, "Dokumen, pertanyaan, dan temuan yang biasa muncul saat laporan keuangan diaudit KAP.", "Dokumen, pertanyaan, dan temuan yang biasa muncul.")
    t = g(t, "Satu kali isi angka, tiga hasil: kerangka SAK, empat laporan keuangan termasuk arus kas dan perubahan ekuitas, serta CALK. Klik Isi Contoh untuk mencoba.", "Sekali isi angka, langsung jadi kerangka SAK, laporan keuangan, dan CALK. Klik Isi Contoh untuk mencoba.")
    i = t.index('<p class="sub-h">Karakteristik Transaksi</p>'); j = t.index("</div>", t.index('id="flags">', i)) + 6
    t = t[:i] + '<details class="kt26"><summary>Karakteristik Transaksi <small>opsional</small></summary>' + t[i:j].replace('<p class="sub-h">Karakteristik Transaksi</p>\n', "") + "</details>" + t[j:]
    # peta dan linimasa masuk accordion
    t, s = seksi(t, '<section class="rx-s alt" id="peta">')
    m = re.search(r'<div class="rx-two"><div><h2 class="rx-sub">Peta Memilih Kerangka SAK</h2>(.*)</div><div><h2 class="rx-sub">Linimasa Perubahan SAK</h2>(.*)</div></div></div></section>$', s, re.S)
    t = g(t, '<div class="rx-acc"><details id="standar-audit">', '<div class="rx-acc"><details id="peta"><summary><h2>Peta Memilih Kerangka SAK</h2><small>3 pertanyaan</small></summary><div class="bd">' + m.group(1) + '</div></details><details id="linimasa"><summary><h2>Linimasa Perubahan SAK</h2><small>2025 sampai 2029</small></summary><div class="bd">' + m.group(2) + '</div></details><details id="standar-audit">')
    t = g(t, '<section class="rx-s"><div class="wrap"><div class="rx-hd"><p class="rx-h">Untuk Auditor, Peserta Ujian, dan Penyusun CALK</p>', '<section class="rx-s alt"><div class="wrap"><div class="rx-hd"><p class="rx-h">Peta dan Referensi</p>')
    css = """<style>.kt26{margin:14px 0 0;border:1px solid var(--line,#d5e2dc);padding:0 14px}.kt26 summary{cursor:pointer;padding:13px 0;font-weight:600;font-size:.95rem}.kt26 summary small{font-weight:400;opacity:.7}.kt26 .chips{padding-bottom:14px}.rx-acc #tree{max-width:640px}
@media(max-width:900px){.right:not(.ready) .live{display:none}.right:not(.ready) .lockbox{position:static}}</style>"""
    return lipat_apps(g(t, '<section class="alt" id="kalkulator">', TANDA + css + '<section class="alt" id="kalkulator">'))


olah("faindonesia/index.html", fa); olah("cariakuntan/index.html", ca); olah("updatesak/index.html", us)

# jadwal ujian: periode yang sudah lewat jangan lagi "Berjalan" / "Dibuka"
for p in ("updatesak/index.html", "updatesak/jadwal-ujian/index.html"):
    a = t = open(R + p, encoding="utf-8").read()
    for x, y in [("Diperbarui 28 Oktober 2026", "Diperbarui 26 Desember 2026"),
                 ('<span class="n">Dibuka</span><b>CPA</b>', '<span class="n">Berjalan</span><b>CPA</b>'), ("<b>CPA</b><small>", "<b>CPA</b><small>"),
                 ('<span class="n">Berjalan</span><b>CA</b>', '<span class="n">Selesai</span><b>CA</b>'),
                 ("Mulai 29 Oktober 2026, berlanjut sampai 18 Desember 2026", "Ujian akhir 2026 selesai 18 Desember. Jadwal 2027 mengikuti pengumuman IAI"),
                 ("Periode November 2026, tanggal pasti mengikuti pengumuman IAMI", "Periode November 2026 selesai. Jadwal 2027 mengikuti pengumuman IAMI")]: t = t.replace(x, y)
    t = re.sub(r'(Periode IV</td><td data-l="Waktu">November sampai Desember 2026</td><td[^>]*>)Berikutnya', r'\1Berjalan', t)
    t = re.sub(r'(<span[^>]*>)Dibuka(</span><b[^>]*>CPA</b>)', r"\1Berjalan\2", t); t = re.sub(r'(<span[^>]*>)Berjalan(</span><b[^>]*>CA</b>)', r"\1Selesai\2", t)
    if t != a:
        kena += 1; print("ubah", p)
        if not DRY: open(R + p, "w", encoding="utf-8").write(t)
p = "updatesak/sitemap.xml"; a = open(R + p, encoding="utf-8").read(); b = re.sub(r"(/jadwal-ujian/</loc>\s*<lastmod>)[^<]*", r"\g<1>2026-12-26", a)
if a != b:
    kena += 1; print("ubah", p)
    if not DRY: open(R + p, "w", encoding="utf-8").write(b)
print("berubah", kena)
