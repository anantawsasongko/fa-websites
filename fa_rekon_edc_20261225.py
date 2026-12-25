# -*- coding: utf-8 -*-
"""25 Des 2026 (Bos): Jupiter, fitur Rekonsiliasi EDC dan QRIS. Satu URL baru atas izin Bos: /audit-ready/rekonsiliasi-edc-qris/.
Sumber: fa_content/rekon/ (mesin.js = hitungan, ui.js = antarmuka, main.html = isi, template.py + contoh.json = Excel, uji.js = uji mesin).
Produk rekon-edc Rp24.900 (kind unlock) di worker dan /bayar/. Template, ringkasan, data contoh gratis; rincian + Excel setelah lunas.
Idempoten. --dry tanpa menulis. Jalankan sesudah fa_semua_berbayar dan sebelum fa_bahasa_20261224.py."""
import os, re, sys, json, html, hashlib, subprocess
R = os.path.dirname(os.path.abspath(__file__)); O = R + "/out/faindonesia"; S = R + "/fa_content/rekon"; DRY = "--dry" in sys.argv
U = "/audit-ready/rekonsiliasi-edc-qris/"; URL = "https://faindonesia.co.id" + U; TGL = "2026-12-25"
T = "Rekonsiliasi EDC dan QRIS Otomatis dari Excel"
D = "Pencairan QRIS atau EDC tidak sesuai settlement? Upload Excel, jam cut-off bank, MDR, dan transaksi yang belum cair ditemukan otomatis. Template tersedia."
assert len(D) <= 158, len(D)
baca = lambda p: open(p, encoding="utf-8").read(); n = [0]
def tulis(p, t):
    if os.path.exists(p) and baca(p) == t: return
    n[0] += 1; print("tulis", os.path.relpath(p, R))
    if not DRY: os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(t)
def ganti(p, a, b, tanda):
    t = baca(p)
    if tanda in t: return
    assert t.count(a) == 1, (p, a[:80], t.count(a)); tulis(p, t.replace(a, b))

FAQ = [
 ("Bagaimana cara rekonsiliasi EDC dan QRIS di Excel?", "<p>Siapkan dua data: transaksi dari dashboard EDC, QRIS, atau POS (tanggal, jam, kanal, nominal) dan uang masuk dari mutasi bank. Kelompokkan transaksi menurut jam cut-off bank, bukan menurut shift kasir. Kurangi MDR, lalu bandingkan dengan uang masuk di hari pencairannya. Transaksi yang tidak punya pasangan adalah transaksi yang belum cair.</p><p>Di halaman ini langkah itu dikerjakan otomatis dari dua sheet Excel.</p>"),
 ("Kenapa pencairan QRIS tidak sesuai settlement padahal MDR sudah dipotong?", "<p>Empat penyebab paling umum: jam cut-off bank berbeda dengan tutup kasir, transaksi sampai Rp100.000 bebas MDR sehingga potongannya tidak rata, transaksi akhir pekan digabung ke hari kerja berikutnya, dan ada transaksi tertunda atau refund. Keempatnya bisa terjadi di hari yang sama, sehingga selisihnya terlihat tidak berpola.</p>"),
 ("Apakah harus dicek per transaksi setiap hari?", "<p>Tidak. Jurnalnya cukup total per hari. Rincian transaksi hanya dipakai untuk mencocokkan, dan yang perlu diperiksa manual hanya transaksi yang sudah lewat jadwal cair.</p>"),
 ("Bagaimana jurnal pencairan EDC dan QRIS?", "<p>Pakai satu akun penampung, misalnya Piutang EDC/QRIS. Penjualan masuk ke situ, lalu berkurang saat uang masuk ke bank.</p><div class=\"t\"><table><thead><tr><th>Saat</th><th>Debit</th><th>Kredit</th></tr></thead><tbody><tr><td>Penjualan</td><td>Piutang EDC/QRIS</td><td>Pendapatan (dan PPN atau pajak restoran bila ada)</td></tr><tr><td>Uang masuk</td><td>Bank dan Beban MDR</td><td>Piutang EDC/QRIS</td></tr></tbody></table></div><p style=\"margin-top:10px\">Sisa saldo akun ini seharusnya hanya transaksi setelah jam cut-off terakhir dan transaksi yang belum jatuh tempo.</p>"),
 ("Berapa MDR QRIS yang berlaku sekarang?", "<p>Sejak 1 Oktober 2026, sesuai kebijakan Bank Indonesia:</p><div class=\"t\"><table><thead><tr><th>Merchant</th><th>Bebas MDR</th><th>Di atasnya</th></tr></thead><tbody><tr><td>Usaha mikro</td><td>Sampai Rp500.000</td><td>0,3%</td></tr><tr><td>Usaha kecil, menengah, besar</td><td>Sampai Rp100.000</td><td>0,7%</td></tr><tr><td>Pendidikan</td><td>Sampai Rp100.000</td><td>0,6%</td></tr><tr><td>SPBU</td><td>Sampai Rp100.000</td><td>0,4%</td></tr></tbody></table></div><p style=\"margin-top:10px\">Tarif dikenakan atas seluruh nilai transaksi, bukan hanya kelebihannya. MDR kartu debit dan kredit mengikuti perjanjian merchant dengan bank.</p>"),
 ("Usaha saya buka 24 jam, jam cut-off mana yang dipakai?", "<p>Jam cut-off bank atau penyedia QRIS, bukan jam ganti shift. Kalau tidak tertulis di perjanjian merchant, isi kolom Jam di template. Semua kemungkinan jam cut-off dicoba, lalu dipilih yang paling cocok dengan uang masuk Anda.</p>"),
 ("QRIS saya cair beberapa kali sehari, apakah bisa?", "<p>Bisa. Tulis setiap uang masuk sebagai baris terpisah di sheet Pencairan. Pencairan di tanggal yang sama dijumlahkan dulu sebelum dicocokkan.</p>"),
 ("Apakah bisa untuk GoFood, GrabFood, atau marketplace?", "<p>Belum. Potongan platform itu terdiri dari komisi, promo, dan ongkos kirim yang berbeda per pesanan. Halaman ini khusus EDC dan QRIS dengan potongan persentase.</p>"),
 ("Apakah data transaksi saya aman?", "<p>File dibaca dan dihitung di browser Anda, tidak dikirim ke server kami. Saat Anda pindah ke halaman pembayaran, file disimpan sementara di browser yang sama supaya tidak perlu upload ulang, dan bisa dihapus kapan saja lewat tombol Hapus data.</p>"),
]
def hero():
    import random; random.seed(7); W = 540; o = ['<svg viewBox="0 0 540 380" role="img" aria-label="Transaksi 24 jam terbagi oleh jam cut-off bank menjadi dua pencairan"><defs><linearGradient id="rka" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b6472"/><stop offset="1" stop-color="#2d333d"/></linearGradient><linearGradient id="rkb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb066"/><stop offset="1" stop-color="#b8601a"/></linearGradient></defs>']
    o.append('<text x="10" y="20" fill="#cdd0d6" font-size="14">Transaksi QRIS, 25 Des</text><path d="M10 176H530" stroke="rgba(255,255,255,.35)"/>')
    for i in range(24):
        x = 12 + i * 21.7; h = [3, 2, 2, 1, 1, 2, 3, 4, 4, 3, 4, 6, 7, 5, 4, 4, 5, 7, 8, 8, 7, 6, 5, 4][i]; o.append("".join(f'<rect class="dt" style="--i:{i}" x="{x:.1f}" y="{162-j*14}" width="17" height="11" rx="2.5" fill="{"#f2994a" if i==23 else "#737d8c"}"/>' for j in range(h)))
    for j, x in (("00.00", 12), ("06.00", 142), ("12.00", 272), ("18.00", 403)): o.append(f'<text x="{x}" y="194" fill="#9aa0ab" font-size="12">{j}</text>')
    o.append('<path class="ct" d="M508 40V188" stroke="#fff" stroke-width="2"/><text x="500" y="38" fill="#fff" font-size="13" font-weight="600" text-anchor="end">cut-off bank 23.00</text>')
    o.append('<path d="M250 202C250 236 150 226 150 256" stroke="#737d8c" stroke-width="2" fill="none"/><path d="M519 202C519 236 420 226 420 256" stroke="#f2994a" stroke-width="2" fill="none"/>')
    o.append('<g><rect x="12" y="258" width="276" height="104" rx="12" fill="url(#rka)"/><text x="32" y="286" fill="#fff" font-size="14">Cair 26 Des</text><text x="32" y="318" fill="#fff" font-size="25" font-weight="500">Rp8.214.650</text><text x="32" y="344" fill="#dfe3ea" font-size="13">101 transaksi, cocok</text></g>')
    o.append('<g><rect x="308" y="258" width="222" height="104" rx="12" fill="url(#rkb)"/><text x="328" y="286" fill="#1a1006" font-size="14">Cair 27 Des</text><text x="328" y="318" fill="#1a1006" font-size="25" font-weight="500">Rp342.500</text><text x="328" y="344" fill="#1a1006" font-size="13">setelah 23.00, menyusul</text></g></svg>')
    return "".join(o)
teks = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()

if __name__ == "__main__":
    js = "/* DIBUAT OLEH fa_rekon_edc_20261225.py dari fa_content/rekon/mesin.js + ui.js. Jangan diedit manual. */\n" + baca(S + "/mesin.js") + baca(S + "/ui.js"); v = hashlib.md5(js.encode()).hexdigest()[:8]
    tulis(O + "/js/jupiter-rekon.js", js)
    for f in ("template", "contoh"):
        if not DRY and not os.path.exists(f"{O}/unduh/{f}-rekon-edc-qris.xlsx") or "--excel" in sys.argv: subprocess.check_call([sys.executable, S + "/template.py", O + "/unduh", S + "/contoh.json"]); break
    # halaman: kerangka (head, menu, footer) dari halaman Generator SOP
    b = baca(O + "/audit-ready/sop/index.html"); L = b.replace("https://faindonesia.co.id/audit-ready/sop/", URL)
    judul = re.search(r"<title>(.*?)</title>", L).group(1); desk = re.search(r'<meta content="([^"]*)" name="description"/>', L).group(1)
    L = L.replace(judul + " | Jupiter by FA Indonesia", T + " | Jupiter by FA Indonesia").replace(judul, T).replace(desk, D)
    L = re.sub(r"<!--b24-->.*?<!--/b24-->", "", L, flags=re.S).replace("https://faindonesia.co.id/img/og-page/metode-ma.jpg", "https://faindonesia.co.id/img/og-page/rekon-edc-qris.jpg")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "@id": URL + "#app", "name": "Rekonsiliasi EDC dan QRIS, Jupiter by FA Indonesia", "url": URL, "description": D, "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "inLanguage": "id", "isPartOf": {"@type": "WebApplication", "name": "Jupiter by FA Indonesia", "url": "https://faindonesia.co.id/audit-ready/"}, "featureList": ["Deteksi jam cut-off bank", "Hitung MDR per transaksi termasuk batas bebas MDR QRIS", "Daftar transaksi belum cair", "Buku piutang EDC dan QRIS", "Jurnal harian"], "publisher": {"@type": "Organization", "name": "FA Indonesia", "url": "https://faindonesia.co.id/"}},
        {"@type": "FAQPage", "@id": URL + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": teks(a)}} for q, a in FAQ]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": x, "item": "https://faindonesia.co.id" + y} for i, (x, y) in enumerate([("Home", "/"), ("Apps", "/apps/"), ("Jupiter by FA Indonesia", "/apps/jupiter/"), ("Rekonsiliasi EDC dan QRIS", U)], 1)]}]}
    lds = re.findall(r'<script type="application/ld\+json">.*?</script>', L, re.S); assert len(lds) == 1, len(lds)
    L = L.replace(lds[0], '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>")
    m = baca(S + "/main.html").strip().replace("@@SVG@@", hero()).replace("@@V@@", v).replace("@@FAQ@@", "\n".join(f"<details><summary>{q}</summary><div>{a}</div></details>" for q, a in FAQ))
    i, j = L.index("<main"), L.index("</main>") + 7; L = L[:i] + m + L[j:]; assert "/sop/" not in L[:i], "sisa sop"
    assert "\u2014" not in m; tulis(O + U + "index.html", L)
    # pembayaran
    prod = '  "rekon-edc": { name: "Jupiter Rekonsiliasi EDC dan QRIS", price: 24900, kind: "unlock", back: "%s" }, /* fa_rekon_edc_20261225.py */\n' % U
    for w in (R + "/shared/pay/_worker.js", O + "/_worker.js"): ganti(w, '  "custom":     {', prod + '  "custom":     {', '"rekon-edc"')
    ganti(O + "/bayar/index.html", '<option data-price="" value="custom">', '<option data-ppn="1" data-price="24900" value="rekon-edc">Jupiter Rekonsiliasi EDC dan QRIS (hasil lengkap)</option>\n<option data-price="" value="custom">', 'value="rekon-edc"')
    ganti(O + "/bayar/selesai/index.html", "'Tombol Download Template Excel di aplikasi sudah terbuka di perangkat ini.'", "a.prod==='rekon-edc'?'Hasil lengkap rekonsiliasi sudah terbuka di perangkat ini. Simpan nomor order untuk membukanya di perangkat lain.':'Tombol Download Template Excel di aplikasi sudah terbuka di perangkat ini.'", "a.prod==='rekon-edc'")
    # link masuk
    A = f'<a href="{U}" style="color:#fff;font-weight:600">Rekonsiliasi EDC dan QRIS</a>'
    ganti(O + "/audit-ready/index.html", 'Baru di Jupiter: <a href="/audit-ready/sop/"', "Baru di Jupiter: " + A + ' dan <a href="/audit-ready/sop/"', U)
    c = '<a href="%s" style="transition-delay:0.00s">Rekonsiliasi EDC dan QRIS<u>FA</u></a>' % U; sop = '<a href="/audit-ready/sop/" style="transition-delay:0.00s">Generator SOP dan Sistem Informasi<u>FA</u></a>'
    for p in ("/apps/index.html", "/apps/jupiter/index.html"): ganti(O + p, sop, c + sop, U)
    ganti(O + "/artikel/menyusun-laporan-keuangan-dari-rekening-koran/index.html", "Termasuk pembayaran QRIS, EDC, dan transfer pelanggan.", f'Termasuk pembayaran QRIS, EDC, dan transfer pelanggan. Kalau uang masuknya tidak sama dengan settlement, pakai <a href="{U}">rekonsiliasi EDC dan QRIS</a>.', U)
    ganti(O + "/llms.txt", "- Generator SOP dan Sistem Informasi (Jupiter):", f"- Rekonsiliasi EDC dan QRIS dari Excel (Jupiter), deteksi jam cut-off bank, MDR, dan transaksi belum cair: {URL}\n- Generator SOP dan Sistem Informasi (Jupiter):", URL)
    x = "<url><loc>https://faindonesia.co.id/audit-ready/sop/</loc>"; ganti(O + "/sitemap.xml", x, f"<url><loc>{URL}</loc><lastmod>{TGL}</lastmod></url>\n" + x, URL)
    print("selesai,", n[0], "file", "(dry)" if DRY else "")
