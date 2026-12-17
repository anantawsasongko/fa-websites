# -*- coding: utf-8 -*-
"""CariAkuntan /magang/ jadi halaman Kirim Proposal Ide (Bos 2 Des 2026).

Bos: masih banyak orang melamar magang, padahal tidak menerima magang.
Program magang dihentikan, tapi supaya tidak terkesan menolak, halaman
hanya menerima proposal ide (format 4 jalur + proposal 1 halaman yang
sudah dibahas 5 Nov). Tanpa WA. Form membuka email dengan isian siap kirim.

Bekerja di out/cariakuntan/magang/index.html. URL tetap /magang/ supaya
link footer dan backlink lama tidak putus. Idempoten, aman diulang.
Jalankan PALING AKHIR untuk CA (setelah build.py, prep.py, caus_*).
"""
import html, json, os, re, sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(ROOT, "out", "cariakuntan", "magang", "index.html")
LLMS = os.path.join(ROOT, "out", "cariakuntan", "llms.txt")
EMAIL = "ananta@faindonesia.co.id"

TITLE = "Kirim Proposal Ide Akuntansi | cariakuntan.com"
DESC = ("Punya ide riset, data, jejaring usaha, atau perangkat kerja akuntansi? "
        "Kirim proposal ide satu halaman ke tim kami. Ide yang relevan kami review dan kabari lewat email.")

TRACKS = [
    ("Riset dan Review", "Menelaah standar, regulasi, atau perangkat kerja kami, lalu menulis ringkasan dan usulan perbaikan yang siap dipakai."),
    ("Data dan Analisis", "Mengolah data keuangan publik atau data riset yang Anda miliki menjadi benchmark dan analisis rasio."),
    ("Jejaring Usaha", "Menghubungkan UMKM, koperasi, BUMDes, atau yayasan di daerah Anda yang ingin merapikan laporan keuangannya dengan tim kami."),
    ("Perangkat Kerja", "Mengusulkan template Excel, checklist, atau ide fitur untuk aplikasi FA dan UpdateSAK."),
]
ISI = [
    ("Jalur Ide", "Pilih satu dari empat jalur di atas."),
    ("Masalah", "Apa yang ingin dijawab, dan siapa yang terbantu."),
    ("Ide dan Cara Kerja", "Gagasan Anda dan langkah menjalankannya."),
    ("Hasil Awal", "Contoh review singkat atas artikel atau perangkat kerja kami, sampel data, atau draf template."),
    ("Data atau Jejaring", "Yang bisa Anda akses, jika ada."),
]
FAQ = [
    ("Apakah ini lowongan magang?", "Bukan. Saat ini kami belum membuka program magang. Halaman ini khusus untuk menerima proposal ide."),
    ("Apakah bisa untuk MBKM, konversi SKS, atau surat keterangan magang?", "Belum bisa, karena tidak ada program magang yang sedang berjalan. Kami juga tidak menerbitkan surat penerimaan atau sertifikat magang."),
    ("Siapa yang boleh mengirim ide?", "Siapa saja: mahasiswa, dosen, praktisi akuntansi, atau pemilik usaha."),
    ("Apakah setiap ide akan dibalas?", "Semua ide kami baca. Ide yang relevan kami kabari lewat email untuk dibahas lebih lanjut; ide lain kami simpan sebagai bahan."),
    ("Saya punya kenalan UMKM atau organisasi yang butuh pembenahan laporan keuangan. Apakah relevan?", "Sangat relevan untuk jalur Jejaring Usaha. Ceritakan kebutuhannya di proposal, nanti tim kami yang menindaklanjuti."),
    ("Boleh memakai AI untuk menyusun proposal?", "Boleh sebagai alat bantu, tetapi proposal yang hanya berisi hasil mentah AI tidak kami proses."),
]

SUBJ = "Proposal Ide – Nama – Kampus/Instansi"
BODY = ("Nama:\nKampus/Instansi:\nJalur ide (Riset dan Review / Data dan Analisis / Jejaring Usaha / Perangkat Kerja):\n"
        "Judul ide:\nRingkasan ide:\n\nTerlampir proposal ide 1 halaman.")
MAILTO = "mailto:%s?subject=%s&body=%s" % (EMAIL, quote(SUBJ), quote(BODY))
MAILTO_ATTR = html.escape(MAILTO, quote=True)

e = html.escape
trk = "".join(f'<div class="mg-box"><h3>{e(t)}</h3><p class="mg-trk">{e(d)}</p></div>' for t, d in TRACKS)
isi = "".join(f'<div style="--i:{i}"><small>{i+1:02d}</small><b>{e(t)}</b><span>{e(d)}</span></div>' for i, (t, d) in enumerate(ISI))
faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)
opts = "".join(f'<option>{e(t)}</option>' for t, _ in TRACKS)

MAIN = f'''<main><!--ide02-->
<section class="mg-hero"><div class="wrap">
<p class="label">Kirim Ide</p>
<h1>Punya Ide untuk Dunia Akuntansi? Kirim ke Kami</h1><div class="tshare-top"><div class="share" data-tool="Kirim Proposal Ide Akuntansi" data-lab="Bagikan"></div></div>
<p class="sub">Saat ini kami belum membuka program magang. Tapi pintu untuk ide selalu terbuka: gagasan riset, data, jejaring usaha, atau perangkat kerja yang berguna bagi pemilik usaha dan praktisi akuntansi.</p>
<div class="mg-pills"><span>Proposal 1 Halaman</span><span>Empat Jalur Ide</span><span>Dikirim Lewat Email</span><span>Mahasiswa, Dosen, Praktisi</span></div>
<div class="mg-cta"><a class="btn btn-wa" href="#kirim">Isi Form Proposal</a><a class="btn btn-o" href="#jalur">Lihat Jalur Ide</a></div>
</div></section>
<section id="jalur"><div class="wrap">
<div class="head"><p class="label">Jalur</p><h2>Pilih Satu Jalur Ide</h2><p>Satu proposal cukup satu fokus. Jalur ini membantu kami membaca ide Anda dengan tepat.</p></div>
<div class="mg-trkg">{trk}</div>
</div></section>
<section id="isi"><div class="wrap">
<div class="head"><p class="label">Proposal</p><h2>Isi Proposal Ide, Cukup 1 Halaman</h2></div>
<div class="mg-flow">{isi}</div>
</div></section>
<section id="kirim"><div class="wrap">
<div class="mg-two">
<div class="mg-box"><h3>Form Proposal Ide</h3>
<form class="ide-f" id="ide-form" novalidate>
<label>Nama<input name="nama" required autocomplete="name"></label>
<label>Kampus / Instansi<input name="inst" required autocomplete="organization"></label>
<label>Jalur Ide<select name="jalur" required><option value="">Pilih jalur</option>{opts}</select></label>
<label>Judul Ide<input name="judul" required maxlength="120"></label>
<label>Ringkasan Ide<textarea name="ringkas" required rows="6" maxlength="2000" placeholder="Masalah, ide, cara kerja, dan hasil awal secara singkat"></textarea></label>
<label>Link File Proposal (Opsional)<input name="link" type="url" placeholder="Link Google Drive atau sejenisnya"></label>
<p class="ide-err" id="ide-err" hidden>Lengkapi nama, kampus/instansi, jalur, judul, dan ringkasan dulu.</p>
<button class="btn btn-wa" type="submit">Kirim Proposal via Email</button>
</form>
<p class="mg-mail">Tombol ini membuka aplikasi email Anda dengan isian siap kirim. Lampirkan proposal PDF bila ada.</p></div>
<div class="mg-box"><h3>Setelah Ide Masuk</h3><ul>
<li>Setiap Proposal Kami Baca dan Review</li>
<li>Ide yang Relevan Kami Kabari Lewat Email</li>
<li>Ide Lain Kami Simpan sebagai Bahan</li>
<li>Bukan Lowongan Magang: Tanpa Surat Penerimaan, Konversi SKS, atau Sertifikat</li>
<li>Proposal Berisi Hasil Mentah AI Tidak Diproses</li>
</ul></div>
</div>
</div></section>
<section id="tanya"><div class="wrap">
<div class="head"><p class="label">Tanya Jawab</p><h2>Pertanyaan yang Sering Masuk</h2></div>
{faq}
</div></section>
</main>'''

CSS = '''<style id="ide02-css">
.ide-f{display:grid;gap:12px;margin-top:12px}
.ide-f label{display:grid;gap:4px;font-size:.88rem;font-weight:600;color:var(--ink)}
.ide-f input,.ide-f select,.ide-f textarea{font:inherit;font-weight:400;font-size:.95rem;padding:10px 12px;border:1px solid var(--line);background:#fff;color:var(--ink);width:100%;border-radius:0}
.ide-f textarea{resize:vertical}
.ide-f input:focus,.ide-f select:focus,.ide-f textarea:focus{outline:2px solid var(--accent);outline-offset:1px}
.ide-f button{justify-self:start;cursor:pointer}
.ide-err{color:#B4232C;font-size:.88rem}
#isi .mg-flow div:not(:last-child)::after{content:none}
</style>'''

JS = '''<script id="ide02-js">(function(){var f=document.getElementById("ide-form");if(!f)return;f.addEventListener("submit",function(ev){ev.preventDefault();var g=function(n){return (f.elements[n].value||"").trim()};var need=["nama","inst","jalur","judul","ringkas"];var err=document.getElementById("ide-err");for(var i=0;i<need.length;i++){if(!g(need[i])){err.hidden=false;f.elements[need[i]].focus();return}}err.hidden=true;var s="Proposal Ide \\u2013 "+g("nama")+" \\u2013 "+g("inst");var b="Nama: "+g("nama")+"\\nKampus/Instansi: "+g("inst")+"\\nJalur ide: "+g("jalur")+"\\nJudul ide: "+g("judul")+"\\n\\nRingkasan ide:\\n"+g("ringkas")+(g("link")?"\\n\\nLink proposal: "+g("link"):"")+"\\n";try{if(window.gtag)gtag("event","generate_lead",{method:"email_ide"})}catch(e){}location.href="mailto:%s?subject="+encodeURIComponent(s)+"&body="+encodeURIComponent(b);});})();</script>''' % EMAIL


def ld():
    return json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": TITLE.split(" | ")[0], "url": "https://ca.faindonesia.co.id/magang/", "description": DESC, "inLanguage": "id"},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]},
        ensure_ascii=False)


def main():
    s = open(F, encoding="utf-8").read()
    o = s
    T, D = e(TITLE), e(DESC)
    s = re.sub(r"<title>.*?</title>", f"<title>{T}</title>", s, count=1, flags=re.S)
    for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        s = re.sub(r'<meta content="[^"]*" %s/?>' % re.escape(attr), f'<meta content="{D}" {attr}/>', s)
    for attr in ('property="og:title"', 'name="twitter:title"'):
        s = re.sub(r'<meta content="[^"]*" %s/?>' % re.escape(attr), f'<meta content="{T}" {attr}/>', s)
    # JSON-LD halaman (FAQ program magang lama) diganti
    s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@graph": \[\{"@type": "(?:FAQPage|WebPage)".*?</script>',
               lambda m: f'<script type="application/ld+json">{ld()}</script>', s, count=1, flags=re.S)
    # isi utama
    i, j = s.find("<main>"), s.find("</main>")
    assert i > 0 and j > i, "main tidak ditemukan"
    s = s[:i] + MAIN + s[j + len("</main>"):]
    # tombol header dan bar bawah: dari lamaran email ke form ide
    s = re.sub(r'<a class="btn btn-wa btn-sm" href="mailto:[^"]*">[^<]*</a>', '<a class="btn btn-wa btn-sm" href="#kirim">Kirim Ide</a>', s)
    s = re.sub(r'<div class="bar"><a class="btn btn-wa" href="(?:mailto:[^"]*|#kirim)">[^<]*</a></div>',
               '<div class="bar"><a class="btn btn-wa" href="#kirim">Kirim Proposal Ide</a></div>', s)
    if 'id="ide02-css"' not in s:
        s = s.replace("</head>", CSS + "\n</head>", 1)
    s = re.sub(r'<script id="ide02-js">.*?</script>\n?', "", s, flags=re.S)
    s = s.replace("</body>", JS + "\n</body>", 1)
    assert "Kirim Lamaran" not in s and "wa.me" not in s.split("<footer")[0].split("</header>")[-1]
    if s != o:
        open(F, "w", encoding="utf-8").write(s)
    # llms.txt
    if os.path.exists(LLMS):
        t = open(LLMS, encoding="utf-8").read()
        t2 = t.replace("- [Program magang akuntansi remote](https://ca.faindonesia.co.id/magang/)",
                       "- [Kirim proposal ide akuntansi](https://ca.faindonesia.co.id/magang/)")
        if t2 != t:
            open(LLMS, "w", encoding="utf-8").write(t2)
    print("magang -> kirim ide:", "berubah" if s != o else "sudah")


if __name__ == "__main__":
    main()
