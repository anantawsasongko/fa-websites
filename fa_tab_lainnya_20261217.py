# -*- coding: utf-8 -*-
"""17 Des 2026: menu atas FA jadi 5 tab terlipat (Bos 12.07):
  Asurans  = semua yang berhubungan dengan audit
  Advisory = konsultan manajemen, penyusunan LK (dan sustainability report bila halamannya sudah ada)
  Pendanaan = pendampingan bank, seller side, IPO, investor, dll.
  Digital  = semua apps
  Lainnya  = CariAkuntan, UpdateSAK, Jurnal Accurance, Penerbit FA, artikel, layanan, RFP, keluarga FA
Isi nav utama (nav.links / nav.main) DIGANTI seluruhnya; Kontak (WA) tidak di menu (Bos 12.05), WA tetap lewat tombol di halaman.
<details> per tab (tanpa JS tetap bisa dibuka), satu terbuka sekaligus, klik di luar / Escape menutup, label tab ikut tombol bahasa.
Bekerja di out/faindonesia. Idempoten, --dry. JALANKAN PALING AKHIR (sesudah caus_subdomain_20261217.py).
Folder pembayaran (toko, bayar, kkx, api) dilewati.
"""
import os, re, sys, json
ROOT = os.path.dirname(os.path.abspath(__file__))
FA = os.path.join(ROOT, "out", "faindonesia")
DRY = "--dry" in sys.argv
SKIP = {"toko", "bayar", "kkx", "api"}

TABS = [
    ("asurans", {"id": "Asurans", "en": "Assurance", "zh": "鉴证", "ja": "保証"}, [
        ("/jasa-audit-laporan-keuangan/", "Jasa Audit Laporan Keuangan", "KAP terdaftar OJK, seluruh Indonesia"),
        ("/jasa-pendampingan-audit/", "Pendampingan Audit", "Data rapi sampai siap diperiksa KAP"),
        ("/audit-laporan-keuangan-per-industri/", "Audit per Industri", "RS, kontraktor, PMA, koperasi, dll."),
        ("/jasa-audit-laporan-keuangan-bpr/", "Audit BPR dan BPRS", "Laporan audit untuk OJK"),
        ("/akuntan-forensik/", "Akuntan Forensik", "Hitung kerugian untuk penyidik"),
        ("/audit-dana-kampanye/", "Audit Dana Kampanye", "LADK, LPSDK, LPPDK"),
        ("/audit-koperasi-desa-merah-putih/", "Audit Koperasi Desa Merah Putih", "Laporan keuangan dan audit KDMP"),
        ("/laporan-keuangan-audit-sppg/", "Audit SPPG dan Mitra MBG", "Yayasan mitra Makan Bergizi Gratis"),
        ("/komite-audit-komisaris-independen/", "Komite Audit", "Komite audit dan komisaris independen"),
        ("/audit-back-office-kap/", "Back-Office untuk KAP", "Tim kertas kerja dan Saturn"),
    ]),
    ("advisory", {"id": "Advisory", "en": "Advisory", "zh": "咨询", "ja": "アドバイザリー"}, [
        ("/konsultan-manajemen/", "Konsultan Manajemen", "Unit cost, efisiensi, keputusan biaya"),
        ("/jasa-penyusunan-laporan-keuangan/", "Penyusunan Laporan Keuangan", "Perusahaan PT dan CV, seluruh Indonesia"),
        ("/jasa-laporan-keuangan-bulanan/", "Laporan Keuangan Bulanan", "Terima beres tiap bulan"),
        ("/jasa-buku-besar/", "Jasa Buku Besar", "General ledger rapi dan siap audit"),
        ("/jasa-penyusunan-laporan-keuangan-bpr/", "Laporan Keuangan BPR", "Penyusunan oleh KJA berizin"),
        ("/laporan-tahunan-pt/", "Laporan Tahunan PT (SABH)", "Sesuai Permenkum 49/2025"),
        ("/jasa-implementasi-psak/", "Implementasi PSAK Baru", "PSAK 118, 109, 115, 116, 219"),
        ("/jasa-konsolidasi-laporan-keuangan-psak-110/", "Konsolidasi PSAK 110", "Laporan keuangan grup usaha"),
        ("/jasa-transisi-sak-ep-ke-psak/", "Transisi SAK EP ke PSAK", "Pindah ke SAK Indonesia"),
        ("/fractional-cfo/", "Fractional CFO", "CFO paruh waktu untuk PMA dan UKM"),
        ("/pendampingan-gcg/", "Pendampingan GCG", "Tata kelola perusahaan"),
        ("/konsultan-rumah-sakit/", "Konsultan Rumah Sakit", "Unit cost, BPJS, akreditasi, SIMRS"),
        ("/konsultan-klinik/", "Konsultan Klinik", "Studi kelayakan, BPJS, tarif"),
        ("/direktur-rumah-sakit/", "Direktur Rumah Sakit", "Interim dan pendampingan"),
    ]),
    ("pendanaan", {"id": "Pendanaan", "en": "Funding", "zh": "融资", "ja": "資金調達"}, [
        ("/pendampingan-pendanaan/", "Pendampingan Pendanaan", "Kredit bank dan investor"),
        ("/konsultan-kredit-bank/", "Konsultan Kredit Bank", "Dari pengajuan sampai cair"),
        ("/konsultan-kredit-distributor-importir/", "Kredit Distributor dan Importir", "Modal kerja, LC"),
        ("/pendanaan-rumah-sakit/", "Pendanaan Rumah Sakit", "Kredit bank dan investor RS"),
        ("/konsultan-persiapan-ipo/", "Konsultan IPO", "Persiapan IPO di BEI"),
        ("/jasa-valuasi-usaha/", "Valuasi Usaha", "Nilai usaha untuk investor"),
        ("/jasa-penilaian-kjpp/", "Penilaian KJPP", "Agunan, tanah, bangunan, merek"),
        ("/menjual-rumah-sakit/", "Seller Side: Menjual Rumah Sakit", "Valuasi dan pendampingan penjual"),
        ("/mitra-investor/", "Peluang Investasi dan Akuisisi", "Target akuisisi perusahaan swasta"),
        ("/rumah-sakit-dijual/", "Rumah Sakit Dijual", "Akuisisi RS swasta"),
        ("/bpr-dijual/", "BPR Dijual", "Akuisisi BPR dan BPRS"),
        ("/mitra-rm-bank/", "Untuk RM Bank", "Prospek kredit siap cair"),
        ("/mitra-sekuritas/", "Untuk Sekuritas", "Calon emiten siap diproses"),
    ]),
    ("digital", {"id": "Digital", "en": "Digital", "zh": "数字化", "ja": "デジタル"}, [
        ("/apps/", "Semua Apps", "Peta Jupiter, Saturn, Venus, Galaxy"),
        ("/audit-ready/", "Jupiter", "Laporan keuangan audit ready dari GL"),
        ("/saturn/", "Saturn", "Kertas kerja audit untuk KAP"),
        ("/cek-kapasitas-kredit/", "Venus: Cek Kredit dan Pendanaan", "DSCR, plafon, kelayakan IPO"),
        ("/fa-venus-rumah-sakit/", "Venus Rumah Sakit", "Unit cost, obat, koding BPJS"),
        ("/galaxy/", "Galaxy", "Panduan dan metodologi"),
        ("/psak-118-studio/", "PSAK 118 Studio", "Implementasi PSAK 118"),
        ("/kalkulator-keuangan/", "Kalkulator Keuangan", "DSCR, cicilan, rasio, valuasi"),
        ("/kalkulator-pajak/", "Kalkulator Pajak", "PPh 21, PPh Badan, PPN"),
        ("/bankability-index/", "Bankability Index", "Cek kesiapan kredit bank"),
        ("/aplikasi-akuntansi-gratis/", "Aplikasi Akuntansi Gratis", "Laporan keuangan sesuai SAK"),
        ("/analis-ai-rumah-sakit/", "AI Analis Rumah Sakit", "Analisis keuangan RS"),
    ]),
    ("lainnya", {"id": "Lainnya", "en": "More", "zh": "更多", "ja": "その他"}, [
        ("https://ca.faindonesia.co.id/", "CariAkuntan", "Direktori KAP, KJA, KJPP berizin"),
        ("https://us.faindonesia.co.id/", "UpdateSAK", "Standar akuntansi dan audit terbaru"),
        ("/frontiers-in-accounting-and-assurance/", "Jurnal Accurance", "Jurnal akuntansi, audit, dan asurans"),
        ("/penerbit-fa/", "Penerbit FA", "Buku dan e-book"),
        ("/artikel/", "Artikel", "Wawasan laporan keuangan, kredit, IPO"),
        ("/layanan/", "Layanan dan Rekam Jejak", "Semua layanan FA Indonesia"),
        ("/rfp/", "Ajukan RFP", "Request for proposal"),
        ("/cariakuntan-dan-updatesak/", "Keluarga FA Indonesia", "Kenali semua situs kami"),
    ]),
]

CSS = ('<style id="fx17-css">nav.fx5{display:flex!important;gap:clamp(18px,2.6vw,34px);align-items:center;position:relative}'
       'nav.fx5 .fx17{position:static!important;display:inline-block}.fx17>summary{list-style:none;cursor:pointer;color:var(--muted,#9aa0a6);white-space:nowrap;font-size:14px}'
       '.fx17>summary:hover,.fx17>summary.on{color:#fff}.fx17>summary::-webkit-details-marker{display:none}'
       '.fx17>summary::after{content:"";display:inline-block;width:6px;height:6px;margin-left:6px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:translateY(-3px) rotate(45deg);transition:transform .2s}'
       '.fx17[open]>summary{color:#fff}.fx17[open]>summary::after{transform:translateY(0) rotate(-135deg)}'
       '.fx17p{position:absolute;left:auto;right:0;top:calc(100% + 14px);width:560px;max-height:min(72vh,620px);overflow:auto;background:#111316;border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:6px;z-index:80;box-shadow:0 18px 40px rgba(0,0,0,.5);display:grid;grid-template-columns:1fr 1fr;gap:2px}'
       '.fx17.n .fx17p{width:300px;grid-template-columns:1fr}'
       'nav.fx5 .fx17p a{display:block!important;padding:9px 12px!important;border-radius:8px;color:#eee!important;text-decoration:none;white-space:normal!important;text-align:left!important;font-size:14px!important;letter-spacing:0!important;line-height:1.3}'
       'nav.fx5 .fx17p a::after{display:none!important}nav.fx5 .fx17p a:hover,nav.fx5 .fx17p a.on{background:rgba(255,255,255,.07)}.fx17p b{display:block;font-weight:500}.fx17p small{display:block;color:#9aa0a6;font-size:12px;margin-top:2px;line-height:1.35}'
       '@media(max-width:820px){nav.fx5{display:grid!important;grid-template-columns:repeat(5,1fr)!important;gap:0!important;position:relative}.fx17,.fx17.r{position:static;display:block;text-align:center}'
       '.fx17>summary{padding:9px 0;font-size:12.5px}.fx17>summary::after{width:5px;height:5px;margin-left:4px}'
       '.fx17p,.fx17.r .fx17p,.fx17.n .fx17p{left:8px;right:8px;width:auto;top:100%;grid-template-columns:1fr;max-height:70vh}}'
       '@media(max-width:440px){.fx17>summary{font-size:12px}.fx17>summary::after{display:none}}@media(max-width:360px){.fx17>summary{font-size:11px}}</style>')
_L = {l: [t[1][l] for t in TABS] for l in ("id", "en", "zh", "ja")}
JS = ('<script id="fx17-js">(function(){var L=' + json.dumps(_L, ensure_ascii=False) + ';var D=document.querySelectorAll("details.fx17");'
      'function ap(){var t=L[(document.documentElement.lang||"id").slice(0,2)];if(!t)return;D.forEach(function(d,i){var s=d.querySelector("summary");if(s&&t[i])s.textContent=t[i]})}'
      'ap();new MutationObserver(ap).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]});'
      'D.forEach(function(d){d.addEventListener("toggle",function(){if(d.open)D.forEach(function(o){if(o!==d)o.removeAttribute("open")})})});'
      'document.addEventListener("click",function(e){D.forEach(function(d){if(d.open&&!d.contains(e.target))d.removeAttribute("open")})});'
      'document.addEventListener("keydown",function(e){if(e.key==="Escape")D.forEach(function(d){d.removeAttribute("open")})})})();</script>')
NAV = re.compile(r'(<nav\b[^>]*(?:aria-label="(?:Navigasi utama|Menu utama|Main navigation)"|class="(?:links|main)")[^>]*>)(.*?)(</nav>)', re.S)


def lang_of(h, rel):
    m = re.search(r'<html[^>]*\blang="([a-zA-Z-]+)"', h)
    l = (m.group(1) if m else "id").lower()[:2]
    if rel.startswith("en/"):
        l = "en"
    return l if l in _L else "id"


def path_of(rel):
    return "/" + rel[:-len("index.html")] if rel.endswith("index.html") else "/" + rel


def block(l, cur):
    out = []
    for i, (key, lbl, items) in enumerate(TABS):
        on = any(u.startswith("/") and u != "/" and cur.startswith(u) for u, _, _ in items)
        cls = "fx17" + (" r" if i >= 3 else "") + (" n" if len(items) <= 8 else "")
        a = "".join('<a href="%s"%s><b>%s</b><small>%s</small></a>' % (u, ' class="on"' if u.startswith("/") and cur.startswith(u) else "", n, d)
                    for u, n, d in items)
        out.append('<details class="%s" data-k="%s"><summary%s>%s</summary><div class="fx17p">%s</div></details>'
                   % (cls, key, ' class="on"' if on else "", lbl[l], a))
    return " ".join(out)


def nav_open(tag):
    tag = re.sub(r'\s*\bfx5\b', "", tag)
    if 'class="' in tag:
        return re.sub(r'class="([^"]*)"', lambda m: 'class="%s fx5"' % m.group(1).strip(), tag, count=1)
    return tag[:-1] + ' class="fx5">'


def main():
    n = 0
    for d, dirs, fs in os.walk(FA):
        rel_d = os.path.relpath(d, FA).replace(os.sep, "/")
        if rel_d.split("/")[0] in SKIP:
            dirs[:] = []
            continue
        for f in fs:
            if not f.endswith(".html"):
                continue
            p = os.path.join(d, f)
            rel = os.path.relpath(p, FA).replace(os.sep, "/")
            h = open(p, encoding="utf-8").read()
            m = NAV.search(h)
            if not m:
                continue
            new_nav = nav_open(m.group(1)) + " " + block(lang_of(h, rel), path_of(rel)) + " " + m.group(3)
            o = h[:m.start()] + new_nav + h[m.end():]
            o = re.sub(r'<style id="fx17-css">.*?</style>', "", o, flags=re.S)
            o = re.sub(r'<script id="fx17-js">.*?</script>', "", o, flags=re.S)
            o = o.replace("</head>", CSS + "</head>", 1)
            i = o.rfind("</body>")
            o = o[:i] + JS + o[i:] if i > 0 else o + JS
            if o != h:
                n += 1
                if not DRY:
                    open(p, "w", encoding="utf-8").write(o)
    print("file berubah:", n, "| dry" if DRY else "")


if __name__ == "__main__":
    for _, _, items in TABS:
        for u, _, _ in items:
            if u.startswith("/"):
                assert os.path.exists(os.path.join(FA, u.strip("/"), "index.html")), u
    main()
