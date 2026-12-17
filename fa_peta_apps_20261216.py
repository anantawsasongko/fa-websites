# -*- coding: utf-8 -*-
"""Peta Apps by FA Indonesia (16 Des 2026 malam): 4 app (Saturn, Jupiter, Venus, Galaxy), SIM lengkap vs eceran,
visual + animasi + video di FA, CA, US; modul baru ITGC Saturn dan Generator SOP Jupiter; branding "<App> by FA Indonesia".

Bekerja LANGSUNG di out/ (lihat PERINGATAN BUILD di README-DEPLOY). Idempoten, --dry.
JALANKAN PALING AKHIR, sesudah fa_produk_20261216.py (yang menulis ulang /apps/).

TIDAK menyentuh payment gateway: _worker.js, shared/pay, midtrans/, /js/fa-gate.js, /bayar/, /toko/ dan isi <script> non JSON-LD
(konfigurasi Mayar/Midtrans di dalam app) dilewati oleh penyapu nama.
"""
import os, re, sys, json, shutil, html as H

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
FA = os.path.join(OUT, "faindonesia")
CA = os.path.join(OUT, "cariakuntan")
US = os.path.join(OUT, "updatesak")
SRC = os.path.join(ROOT, "fa_content", "pa16")
DRY = "--dry" in sys.argv
SITE = "https://faindonesia.co.id"
CAU, USU = "https://ca.faindonesia.co.id", "https://us.faindonesia.co.id"
E = H.escape
CHANGED = []


def rd(p):
    return open(p, encoding="utf-8").read()


def wr(p, s):
    old = rd(p) if os.path.exists(p) else None
    if old == s:
        return
    CHANGED.append(os.path.relpath(p, OUT))
    if not DRY:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(s)


def cp(src, dst):
    if os.path.exists(dst) and open(src, "rb").read() == open(dst, "rb").read():
        return
    CHANGED.append(os.path.relpath(dst, OUT))
    if not DRY:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)


def put(h, mark, block, anchor_fn):
    """Sisipkan/ganti blok <!--mark-->...<!--/mark-->. anchor_fn(h) -> index sisip bila blok belum ada."""
    blk = "<!--%s-->%s<!--/%s-->" % (mark, block, mark)
    rx = re.compile(r"<!--%s-->.*?<!--/%s-->" % (re.escape(mark), re.escape(mark)), re.S)
    if rx.search(h):
        return rx.sub(lambda m: blk, h, count=1)
    i = anchor_fn(h)
    assert i is not None and i >= 0, mark
    return h[:i] + blk + h[i:]


# ---------------------------------------------------------------- data 4 app
WAU = "https://wa.me/6282245260121?text="
APPS = [
 dict(k="saturn", n="Saturn", c="#4f8cff", hub="/apps/saturn/", app="/saturn/",
      peran="Audit dan KAP", tag="Audit dari penerimaan perikatan sampai opini, dalam satu jejak.",
      sim=["Penerimaan perikatan", "Materialitas", "Walkthrough SCOT", "ITGC (baru)", "Penilaian risiko berwarna", "Uji pengendalian",
           "Prosedur substantif per akun", "Uji jurnal X-2", "Review note", "Sign-off 5 tingkat", "Opini dan LAI", "Pustaka kertas kerja Excel",
           "PMPJ (baru)", "Jam audit Pelita (baru)", "Budget audit (baru)", "Template opini WTM, WDP, TW, TMP (baru)"],
      ecer=[("Modul ITGC", "/saturn/itgc/", "FA"), ("Template KAP: PMPJ, Jam, Budget, Opini", "/saturn/template/", "FA"), ("Aplikasi Audit untuk KAP", "/aplikasi-audit-kap/", "FA"),
            ("Cek Wajib Audit", CAU + "/cek-wajib-audit/", "CA"), ("Kertas Kerja PSAK", USU + "/kertas-kerja/", "US")]),
 dict(k="jupiter", n="Jupiter", c="#f2994a", hub="/apps/jupiter/", app="/audit-ready/",
      peran="Penyusunan LK dan Sistem Informasi", tag="Dari buku besar ke laporan keuangan siap audit, SOP, dan sistem informasi.",
      sim=["Import buku besar atau Excel", "Mapping COA", "Neraca saldo tied-up", "LK PSAK, SAK EP, SAK EMKM", "CALK", "Lead schedule",
           "Checklist PBC", "Generator SOP (baru)", "Bagan alir dan RACI", "Struktur akun (COA)", "Penyusutan dan pajak tangguhan", "PPh 21, PPh Badan, PPN"],
      ecer=[("Generator SOP dan Sistem Informasi", "/audit-ready/sop/", "FA"), ("Penyusutan Fiskal", "/kalkulator-penyusutan-fiskal/", "FA"),
            ("PPh 21 TER", "/kalkulator-pph-21/", "FA"), ("PPh Badan dan UMKM", "/kalkulator-pph-badan/", "FA"), ("Potput dan PPN", "/kalkulator-potput-ppn/", "FA"),
            ("TP Doc", "/kalkulator-tp-doc/", "FA"), ("LK Siap Bank dari Mutasi Rekening", CAU + "/lk-siap-bank/", "CA"),
            ("Kalender Kewajiban Lapor", CAU + "/kalender-kewajiban/", "CA"), ("Contoh Buku Besar dan Neraca Saldo", USU + "/buku-besar/", "US")]),
 dict(k="venus", n="Venus", c="#e86fb0", hub="/apps/venus/", app="/kalkulator-valuasi-dcf/",
      peran="Alat Bantu Keputusan", tag="Kumpulan alat bantu: valuasi, kredit, kesehatan keuangan, dan biaya.",
      sim=["Valuasi DCF dan WACC", "Valuasi rumah sakit", "Kapasitas kredit", "DSCR", "Cicilan dan biaya kredit", "Simulasi plafon",
           "Rasio dan Altman Z", "Bankability index", "Kesiapan pendanaan", "Kelayakan IPO", "Unit cost ABC RS", "ABC-VEN obat", "Koding INA-CBG", "AI analis RS"],
      ecer=[("Valuasi DCF", "/kalkulator-valuasi-dcf/", "FA"), ("Valuasi Rumah Sakit", "/kalkulator-valuasi-rumah-sakit/", "FA"),
            ("Kapasitas Kredit", "/cek-kapasitas-kredit/", "FA"), ("DSCR", "/kalkulator-dscr/", "FA"), ("Cicilan Pinjaman", "/kalkulator-cicilan-pinjaman/", "FA"),
            ("Plafon Kredit Usaha", "/simulasi-plafon-kredit-usaha/", "FA"), ("Rasio dan Altman Z", "/kalkulator-rasio-keuangan/", "FA"),
            ("Bankability Index", "/bankability-index/", "FA"), ("Kesiapan Pendanaan", "/cek-kesiapan-pendanaan/", "FA"), ("Kelayakan IPO", "/cek-kelayakan-ipo/", "FA"),
            ("Toolkit Rumah Sakit", "/fa-venus-rumah-sakit/", "FA"), ("Screening Siap Kredit", CAU + "/screening/", "CA")]),
 dict(k="galaxy", n="Galaxy", c="#19b5a5", hub="/galaxy/", app="/galaxy/",
      peran="Tutorial dan Metodologi", tag="Tutorial tiap aplikasi dan metodologi di balik setiap angka.",
      sim=["Tutorial Saturn", "Tutorial ITGC", "Tutorial Jupiter", "Tutorial Generator SOP", "Tutorial Venus", "Metodologi audit berbasis risiko",
           "Metodologi ITGC", "Pengendalian internal COSO", "Penyajian PSAK 118", "Legenda warna risiko", "Kamus istilah", "Linimasa SAK"],
      ecer=[("Metodologi Audit Saturn", "/saturn/metodologi/", "FA"), ("Cek PSAK 118", "/cek-psak-118/", "FA"),
            ("Standar Audit Ringkas", USU + "/standar-audit/", "US"), ("Update PSAK Terbaru", USU + "/update-psak-terbaru/", "US"),
            ("Linimasa SAK", USU + "/eksplor/", "US"), ("Penerapan PSAK", USU + "/penerapan-psak/", "US"), ("Menghadapi Auditor", USU + "/menghadapi-auditor/", "US"),
            ("Materi dan Studi Kasus", USU + "/materi/", "US"), ("Jadwal Ujian Profesi", USU + "/jadwal-ujian/", "US"),
            ("Cek Izin Praktik", CAU + "/cek-izin/", "CA"), ("Cek Kebutuhan Jasa", CAU + "/cek-kebutuhan/", "CA")]),
]
AP = {a["k"]: a for a in APPS}


def nm(a):
    return "%s by FA Indonesia" % a["n"]


def vid(a, base=""):
    return base + "/media/%s-by-fa-indonesia.mp4" % a["k"], base + "/media/%s-by-fa-indonesia.jpg" % a["k"]


# ---------------------------------------------------------------- CSS + JS blok peta
CSS = """<style id="pa16-css">
.pa16{--bg:#0c0d10;--ln:rgba(255,255,255,.14);--mu:#a9adb6;color:#f2f2f2;background:var(--bg);font-family:Poppins,system-ui,sans-serif}
.pa16 .pw{width:min(1180px,calc(100% - 32px));margin:0 auto;padding:clamp(40px,6vw,72px) 0}
.pa16 .ey{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--mu);margin:0 0 8px}
.pa16 h2{font-family:var(--fa-serif,Georgia,serif);font-weight:400;font-size:clamp(28px,3.4vw,44px);line-height:1.1;margin:0 0 12px;color:#fff}
.pa16 h2::before,.pa16 h3::before{content:none;display:none}
.pa16 .ld{color:var(--mu);max-width:60ch;margin:0 0 26px;font-size:16px;line-height:1.6}
.pa16 a{color:inherit}
.pa16-orb{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(18px,4vw,48px);align-items:center}
.pa16-orb svg{width:100%;height:auto;display:block}
.pa16-orb .rot{transform-origin:300px 300px;animation:pa16r var(--d) linear infinite}
.pa16-orb .rot .pl{animation:pa16r var(--d) linear infinite reverse;transform-box:fill-box;transform-origin:center}
@keyframes pa16r{to{transform:rotate(360deg)}}
.pa16-leg{display:grid;gap:10px}
.pa16-leg a{display:grid;grid-template-columns:14px minmax(0,1fr) auto;gap:14px;align-items:center;padding:14px 16px;border:1px solid var(--ln);border-radius:12px;text-decoration:none;transition:border-color .2s,transform .2s}
.pa16-leg a:hover{border-color:var(--c);transform:translateX(4px)}
.pa16-leg i{width:14px;height:14px;border-radius:50%;background:var(--c);box-shadow:0 0 14px var(--c)}
.pa16-leg b{display:block;font-weight:500;font-size:17px}.pa16-leg span{display:block;color:var(--mu);font-size:13px}.pa16-leg em{font-style:normal;font-size:12px;color:var(--c)}
.pa16-app{display:grid;grid-template-columns:minmax(0,260px) minmax(0,1fr);gap:clamp(18px,3.5vw,44px);padding:36px 0;border-top:1px solid var(--ln);align-items:start}
.pa16-v{position:relative;aspect-ratio:9/16;border-radius:16px;overflow:hidden;background:#000;border:1px solid var(--ln);box-shadow:0 24px 60px rgba(0,0,0,.5)}
.pa16-v video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.pa16-app h3{font-family:var(--fa-serif,Georgia,serif);font-weight:400;font-size:clamp(26px,3vw,36px);margin:4px 0 6px;color:#fff;letter-spacing:0;text-transform:none}
.pa16-app h3 small{font-family:Poppins,system-ui,sans-serif;font-size:.45em;letter-spacing:.14em;text-transform:uppercase;color:var(--c);margin-left:8px;vertical-align:middle}
.pa16-app .tg{color:var(--mu);margin:0 0 18px;font-size:15px;line-height:1.55}
.pa16-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.pa16-box{border:1px solid var(--ln);border-radius:12px;padding:16px;background:rgba(255,255,255,.025)}
.pa16-box.sim{border-top:3px solid var(--c)}
.pa16-box h4{margin:0 0 4px;font-size:13px;letter-spacing:.14em;text-transform:uppercase;font-weight:600;color:#fff}
.pa16-box p{margin:0 0 12px;color:var(--mu);font-size:13px;line-height:1.5}
.pa16-ch{display:flex;flex-wrap:wrap;gap:6px}
.pa16-ch span,.pa16-ch a{font-size:12.5px;line-height:1.2;padding:6px 10px;border-radius:999px;border:1px solid var(--ln);text-decoration:none;background:rgba(255,255,255,.04);opacity:0;transform:translateY(6px);transition:opacity .45s,transform .45s,border-color .2s}
.pa16 .on .pa16-ch span,.pa16 .on .pa16-ch a{opacity:1;transform:none}
.pa16-ch a:hover{border-color:var(--c)}.pa16-ch a u{text-decoration:none;font-size:10px;letter-spacing:.08em;color:var(--c);margin-left:6px}
.pa16-act{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.pa16-act a{display:inline-flex;align-items:center;height:42px;padding:0 18px;border-radius:999px;text-decoration:none;font-weight:500;font-size:14px;border:1px solid var(--ln)}
.pa16-act a.p{background:var(--c);border-color:var(--c);color:#0b0b0b}
.pa16-tb{width:100%;border-collapse:collapse;font-size:14.5px}.pa16-tw{overflow-x:auto}
.pa16-tb th{text-align:left;font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--mu);font-weight:600;padding:12px 12px 12px 0;border-bottom:1px solid rgba(255,255,255,.4)}
.pa16-tb td{padding:13px 12px 13px 0;border-bottom:1px solid var(--ln);vertical-align:top;line-height:1.45}
.pa16-tb td:first-child{color:var(--mu)}
.pa16-rail{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:8px;position:relative;margin:10px 0 8px}
.pa16-rail:before{content:"";position:absolute;left:4%;right:4%;top:27px;height:2px;background:linear-gradient(90deg,#4f8cff,#b07cf5,#19b5a5,#ef7fb5);transform:scaleX(0);transform-origin:left;transition:transform 1.6s cubic-bezier(.2,.7,.2,1)}
.pa16-rail.on:before{transform:scaleX(1)}
.pa16-rail>div{position:relative;text-align:center;padding:0 2px}
.pa16-rail i{display:flex;align-items:center;justify-content:center;width:54px;height:54px;margin:0 auto 10px;border-radius:50%;border:1.5px solid var(--pc,#fff);background:#0c0d10;font-style:normal;font-size:15px;font-weight:600}
.pa16-rail b{display:block;font-size:13px;font-weight:500;line-height:1.3}.pa16-rail small{display:block;color:var(--mu);font-size:11px;margin-top:4px}
.pa16-rail .nw i{box-shadow:0 0 0 4px rgba(79,140,255,.25),0 0 22px #4f8cff}.pa16-rail .nw b:after{content:"BARU";display:block;margin:5px auto 0;width:max-content;font-size:9.5px;letter-spacing:.1em;padding:2px 6px;border-radius:4px;background:#4f8cff;color:#08111f}
.pa16-risk{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}.pa16-risk span{display:inline-flex;align-items:center;gap:8px;font-size:13px;color:var(--mu)}.pa16-risk i{width:14px;height:14px;border-radius:3px}
.pa16-tiles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.pa16-tiles a,.pa16-tiles div{display:block;padding:18px;border:1px solid var(--ln);border-radius:12px;text-decoration:none;background:linear-gradient(160deg,rgba(255,255,255,.05),rgba(255,255,255,.01));transition:border-color .2s,transform .2s}
.pa16-tiles a:hover{border-color:var(--c);transform:translateY(-3px)}
.pa16-tiles svg{width:30px;height:30px;fill:none;stroke:var(--c);stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.pa16-tiles b{display:block;margin:10px 0 4px;font-weight:500;font-size:15.5px}.pa16-tiles span{display:block;color:var(--mu);font-size:13px;line-height:1.45}
.pa16-chain{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;counter-reset:q}
.pa16-chain>div{position:relative;padding:18px 14px;border:1px solid var(--ln);border-radius:12px;counter-increment:q;opacity:.25;transition:opacity .6s,border-color .6s}
.pa16 .on .pa16-chain>div{opacity:1}.pa16-chain>div:nth-child(2){transition-delay:.2s}.pa16-chain>div:nth-child(3){transition-delay:.4s}.pa16-chain>div:nth-child(4){transition-delay:.6s}.pa16-chain>div:nth-child(5){transition-delay:.8s}
.pa16-chain>div:before{content:counter(q,decimal-leading-zero);display:block;font-size:12px;color:var(--c);letter-spacing:.1em;margin-bottom:8px}
.pa16-chain>div.nw{border-color:var(--c)}.pa16-chain b{display:block;font-weight:500;font-size:15px}.pa16-chain span{display:block;color:var(--mu);font-size:12.5px;margin-top:4px;line-height:1.45}
.pa16-rv{opacity:0;transform:translateY(16px);transition:opacity .7s,transform .7s}.pa16-rv.on{opacity:1;transform:none}
.pa16 .nt{font-size:12.5px;color:var(--mu);margin-top:12px}
@media(prefers-reduced-motion:reduce){.pa16-orb .rot,.pa16-orb .rot .pl{animation:none}.pa16-rv,.pa16-ch span,.pa16-ch a{opacity:1;transform:none;transition:none}.pa16-rail:before{transform:none}.pa16-chain>div{opacity:1}}
@media(max-width:900px){.pa16-orb{grid-template-columns:minmax(0,1fr)}.pa16-app{grid-template-columns:minmax(0,1fr)}.pa16-v{max-width:280px}
.pa16-two{grid-template-columns:minmax(0,1fr)}.pa16-tiles{grid-template-columns:repeat(2,minmax(0,1fr))}.pa16-chain{grid-template-columns:minmax(0,1fr)}
.pa16-rail{grid-template-columns:repeat(4,minmax(0,1fr));row-gap:22px}.pa16-rail:before{display:none}}
@media(max-width:480px){.pa16-tiles{grid-template-columns:minmax(0,1fr)}.pa16-rail{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>"""
JS = """<script id="pa16-js">(function(){var io='IntersectionObserver'in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.15}):null;
document.querySelectorAll('.pa16-rv,.pa16-rail').forEach(function(el){if(io)io.observe(el);else el.classList.add('on')});
var vs=document.querySelectorAll('.pa16-v video');if('IntersectionObserver'in window)vs.forEach(function(v){new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting&&!v.paused)v.pause()})},{threshold:0}).observe(v)});})();</script>"""


def orbit_svg():
    rs = [(118, "jupiter", 38), (176, "saturn", 52), (234, "venus", 30), (286, "galaxy", 70)]
    o = ['<svg viewBox="-40 -20 690 640" role="img" aria-label="Peta empat aplikasi FA Indonesia: Jupiter, Saturn, Venus, Galaxy">',
         '<defs><radialGradient id="pa16g"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".35" stop-color="#E9B949" stop-opacity=".35"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>',
         '<circle cx="300" cy="300" r="78" fill="url(#pa16g)"/><circle cx="300" cy="300" r="34" fill="#111" stroke="#E9B949"/>',
         '<text x="300" y="296" fill="#fff" font-size="13" text-anchor="middle" font-family="Poppins,sans-serif">FA</text><text x="300" y="312" fill="#E9B949" font-size="9" text-anchor="middle" letter-spacing="1.5" font-family="Poppins,sans-serif">INDONESIA</text>']
    for i, (r, k, d) in enumerate(rs):
        a = AP[k]
        o.append('<circle cx="300" cy="300" r="%d" fill="none" stroke="rgba(255,255,255,.16)" stroke-dasharray="2 5"/>' % r)
        ang = [20, 140, 250, 330][i]
        import math
        x, y = 300 + r * math.cos(math.radians(ang)), 300 + r * math.sin(math.radians(ang))
        pl = '<circle cx="%.1f" cy="%.1f" r="%d" fill="%s"/>' % (x, y, [13, 11, 9, 7][i], a["c"])
        if k == "saturn":
            pl = '<g class="pl"><ellipse cx="%.1f" cy="%.1f" rx="22" ry="6" fill="none" stroke="%s" stroke-width="2"/><circle cx="%.1f" cy="%.1f" r="11" fill="%s"/></g>' % (x, y, a["c"], x, y, a["c"])
        elif k == "galaxy":
            pl = '<g class="pl">%s</g>' % "".join('<circle cx="%.1f" cy="%.1f" r="1.8" fill="%s"/>' % (x + 3 * j * math.cos(j * .9), y + 3 * j * math.sin(j * .9) * .7, a["c"] if j % 3 else "#fff") for j in range(1, 9))
        else:
            pl = '<g class="pl">%s</g>' % pl
        o.append('<a href="#app-%s"><g class="rot" style="--d:%ds">%s<text x="%.1f" y="%.1f" fill="#ddd" font-size="13" font-family="Poppins,sans-serif">%s</text></g></a>'
                 % (k, d, pl, x + 16, y - 14, a["n"]))
    o.append("</svg>")
    return "".join(o)


def chips(lst, links=False):
    if links:
        return '<div class="pa16-ch">%s</div>' % "".join(
            '<a href="%s"%s style="transition-delay:%.2fs">%s<u>%s</u></a>' % (E(u), ' rel="noopener"' if u.startswith("http") else "", i * .04, E(n), s)
            for i, (n, u, s) in enumerate(lst))
    return '<div class="pa16-ch">%s</div>' % "".join('<span style="transition-delay:%.2fs">%s</span>' % (i * .04, E(x)) for i, x in enumerate(lst))


def video(a, base="", lazy=True):
    v, p = vid(a, base)
    return ('<div class="pa16-v"><video controls playsinline muted preload="none" poster="%s" aria-label="Video %s"><source src="%s" type="video/mp4"/></video></div>'
            % (p, E(nm(a)), v))


def app_panel(a, base="", ext=False):
    href = lambda u: (SITE + u) if ext and u.startswith("/") else u
    ecer = [(n, href(u), s) for n, u, s in a["ecer"]]
    return ('<div class="pa16-app pa16-rv" id="app-%s" style="--c:%s">%s<div><p class="ey">%s</p><h3>%s<small>by FA Indonesia</small></h3><p class="tg">%s</p>'
            '<div class="pa16-two"><div class="pa16-box sim"><h4>SIM Lengkap</h4><p>Semua modul tersambung dalam satu perusahaan atau engagement, data mengalir dari modul ke modul.</p>%s</div>'
            '<div class="pa16-box"><h4>Eceran</h4><p>Satu alat untuk satu kebutuhan. Langsung dipakai, hasil ringkas gratis.</p>%s</div></div>'
            '<div class="pa16-act"><a class="p" href="%s">Buka %s</a><a href="%s">Peta %s</a></div></div></div>'
            % (a["k"], a["c"], video(a, base), E(a["peran"]), E(a["n"]), E(a["tag"]), chips(a["sim"]), chips(ecer, True),
               href(a["app"]), E(a["n"]), href(a["hub"]), E(a["n"])))


def compare_table():
    rows = [("Cocok untuk", "KAP, perusahaan, rumah sakit yang ingin satu sistem rapi", "Kebutuhan sekali jalan: satu hitungan, satu cek, satu dokumen"),
            ("Data", "Satu engagement atau perusahaan, mengalir antar modul", "Per alat, tersimpan di browser Anda"),
            ("Hasil", "Laporan lengkap, kertas kerja, SOP, jejak sign-off", "Hasil ringkas langsung tampil"),
            ("Pendampingan", "Bisa didampingi tim FA Indonesia", "Tanya lewat WhatsApp bila perlu")]
    return ('<div class="pa16-tw pa16-rv"><table class="pa16-tb"><thead><tr><th></th><th>SIM Lengkap</th><th>Eceran</th></tr></thead><tbody>%s</tbody></table></div>'
            % "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (E(a), E(b), E(c)) for a, b, c in rows))


def peta_full(base="", ext=False, title="Peta Apps by FA Indonesia"):
    leg = '<div class="pa16-leg">%s</div>' % "".join(
        '<a href="#app-%s" style="--c:%s"><i></i><div><b>%s</b><span>%s</span></div><em>%d alat</em></a>'
        % (a["k"], a["c"], E(nm(a)), E(a["peran"]), len(a["sim"])) for a in APPS)
    return ('<section class="pa16" id="peta-apps">%s<div class="pw"><p class="ey">Empat aplikasi, satu ekosistem</p><h2>%s</h2>'
            '<p class="ld">Pakai sebagai SIM lengkap yang saling tersambung, atau ambil eceran satu alat sesuai kebutuhan.</p>'
            '<div class="pa16-orb pa16-rv">%s%s</div>%s<div style="margin-top:36px">%s</div></div>%s</section>'
            % (CSS, E(title), orbit_svg(), leg, "".join(app_panel(a, base, ext) for a in APPS), compare_table(), JS))


# ---------------------------------------------------------------- hub per app
ICO = {
 "val": '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>', "bank": '<path d="M3 10h18M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18M12 3l9 5H3z"/>',
 "pulse": '<path d="M3 12h4l3-7 4 14 3-7h4"/>', "rocket": '<path d="M5 19c0-4 2-9 7-14 5 5 7 10 7 14"/><path d="M9 19h6M12 11h.01"/>',
 "hosp": '<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>', "book": '<path d="M4 4h7a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H4zM20 4h-7"/><path d="M20 4v14h-6"/>',
 "flow": '<path d="M4 6h6v4H4zM14 14h6v4h-6zM7 10v4a2 2 0 0 0 2 2h5"/>', "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "grid": '<path d="M4 4h16v16H4zM4 10h16M10 4v16"/>', "play": '<circle cx="12" cy="12" r="9"/><path d="M10 8l6 4-6 4z"/>',
}


def ico(k):
    return '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % ICO[k]


def tiles(lst):
    return '<div class="pa16-tiles">%s</div>' % "".join(
        '<a class="pa16-rv" href="%s"%s>%s<b>%s</b><span>%s</span></a>' % (E(u), ' rel="noopener"' if u.startswith("http") else "", ico(i), E(t), E(s)) for i, t, s, u in lst)


def hub_block(a, inner):
    return ('<section class="pa16" id="peta-%s" style="--c:%s">%s<div class="pw"><div class="pa16-orb" style="grid-template-columns:minmax(0,1.2fr) minmax(0,260px)"><div>'
            '<p class="ey">%s</p><h2>%s</h2><p class="ld">%s</p><div class="pa16-act"><a class="p" href="%s">Buka %s</a><a href="/apps/#peta-apps">Peta 4 Apps</a></div></div>%s</div>'
            '%s</div>%s</section>' % (a["k"], a["c"], CSS, E(a["peran"]), E(nm(a)), E(a["tag"]), a["app"], E(a["n"]), video(a), inner, JS))


def hub_saturn():
    a = AP["saturn"]
    ph = [("01", "Penerimaan Perikatan", "A · Independensi", "#4f8cff", 0), ("02", "Perencanaan", "B-1 · B-7 Materialitas", "#4f8cff", 0),
          ("03", "Pemahaman Proses", "B-6 Walkthrough SCOT", "#b07cf5", 0), ("04", "Lingkungan TI dan ITGC", "B-6I", "#4f8cff", 1),
          ("05", "Penilaian Risiko", "B-8 CRA per asersi", "#b07cf5", 0), ("06", "Uji Pengendalian", "B-6E · B-7E", "#19b5a5", 0),
          ("07", "Prosedur Substantif", "PSP per akun · X-2", "#19b5a5", 0), ("08", "Penyelesaian dan Opini", "Z-5 · LAI", "#ef7fb5", 0)]
    rail = '<div class="pa16-rail">%s</div>' % "".join(
        '<div%s style="--pc:%s"><i>%s</i><b>%s</b><small>%s</small></div>' % (' class="nw"' if n else "", c, E(x), E(t), E(r)) for x, t, r, c, n in ph)
    risk = '<div class="pa16-risk"><span><i style="background:#e5484d"></i>Risiko Tinggi</span><span><i style="background:#f5c542"></i>Sedang</span><span><i style="background:#30a46c"></i>Rendah</span></div>'
    it = tiles([("shield", "Akses ke Program dan Data", "User baru, user keluar, review hak akses, super user, segregasi tugas.", "/saturn/itgc/#itg-k2"),
                ("flow", "Perubahan Program", "Permintaan, UAT, migrasi ke produksi, perubahan darurat, parameter.", "/saturn/itgc/#itg-k2"),
                ("grid", "Pengembangan Sistem", "Implementasi, migrasi data saldo awal, go-live, vendor dan SOC.", "/saturn/itgc/#itg-k2"),
                ("pulse", "Operasi Komputer", "Job terjadwal, backup dan restore, DRP, insiden, patch.", "/saturn/itgc/#itg-k2")])
    inner = ('<div style="margin-top:44px" class="pa16-rv"><p class="ey">Siklus audit lengkap, delapan fase</p><h2>Satu Jejak dari Perikatan sampai Opini</h2>%s%s</div>'
             '<div style="margin-top:44px"><p class="ey">Modul baru · B-6I</p><h2>ITGC: Empat Domain Pengendalian TI</h2>%s'
             '<p class="nt">Hasil ITGC langsung menentukan risiko pengendalian di B-8: Tinggi berarti pendekatan substantif penuh dan uji langsung laporan sistem (IPE).</p>'
             '<div class="pa16-act"><a class="p" href="/saturn/itgc/">Buka Modul ITGC</a><a href="/galaxy/#metodologi">Metodologi ITGC</a></div></div>'
             '<div style="margin-top:44px"><p class="ey">Template KAP · baru</p><h2>PMPJ, Jam Audit, Budget, Opini</h2>%s'
             '<div class="pa16-act"><a class="p" href="/saturn/template/">Buka Template KAP</a></div></div>'
             '<div style="margin-top:44px" class="pa16-rv"><h2>SIM Lengkap atau Eceran</h2>%s</div>' % (rail, risk, it, tpl_tiles(), app_panel_short(a)))
    return hub_block(a, inner)


def tpl_tiles():
    return tiles([("shield", "PMPJ", "Pemetaan risiko pengguna jasa, PMPJ standar atau mendalam, formulir dan surat pernyataan.", "/saturn/template/#pmpj"),
                  ("grid", "Jam Audit (Pelita)", "Jam per penugasan dari kategori klien, progres syarat izin Akuntan Publik.", "/saturn/template/#jam"),
                  ("pulse", "Budget Audit", "Anggaran jam per fase dan peran, realisasi, biaya tim, jadwal 3 minggu.", "/saturn/template/#bud"),
                  ("book", "Opini (LAI)", "Naskah WTM, WDP, TW, TMP, penekanan suatu hal, kelangsungan usaha, hal lain.", "/saturn/template/#op")])


def app_panel_short(a):
    return ('<div class="pa16-two"><div class="pa16-box sim" style="--c:%s"><h4>SIM Lengkap</h4>%s</div><div class="pa16-box"><h4>Eceran</h4>%s</div></div>'
            % (a["c"], chips(a["sim"]), chips(a["ecer"], True)))


def hub_jupiter():
    a = AP["jupiter"]
    ch = [("Data Masuk", "Buku besar, mutasi bank, atau Excel, termasuk pencatatan tunggal.", 0), ("Mapping dan Tie-out", "COA dipetakan, neraca saldo cocok ke buku besar.", 0),
          ("Laporan Keuangan", "PSAK, SAK EP, atau SAK EMKM beserta CALK.", 0), ("SOP dan Sistem Informasi", "SOP, bagan alir, RACI, struktur akun, titik kontrol.", 1),
          ("Paket Siap Audit", "Lead schedule dan checklist PBC yang diminta auditor.", 0)]
    chain = '<div class="pa16-chain">%s</div>' % "".join('<div%s><b>%s</b><span>%s</span></div>' % (' class="nw"' if n else "", E(t), E(s)) for t, s, n in ch)
    sop = tiles([("book", "11 SOP Siap Pakai", "Penjualan, pembelian, kas, persediaan, aset, gaji, tutup buku, pajak, proyek, pasien, dana.", "/audit-ready/sop/"),
                 ("flow", "Bagan Alir Otomatis", "Swimlane per peran, titik kontrol ditandai.", "/audit-ready/sop/#sop-doc"),
                 ("grid", "Matriks RACI", "Siapa pelaksana, penyetuju, dan yang diinformasikan.", "/audit-ready/sop/#sop-doc"),
                 ("shield", "Peta Sistem Informasi", "Dari siklus transaksi ke buku besar, neraca saldo, sampai LK.", "/audit-ready/sop/#sop-map")])
    inner = ('<div style="margin-top:44px" class="pa16-rv"><p class="ey">Bukan hanya laporan keuangan</p><h2>Dari Buku Besar sampai Sistem yang Berjalan</h2>%s</div>'
             '<div style="margin-top:44px"><p class="ey">Modul baru</p><h2>Generator SOP dan Sistem Informasi</h2>%s'
             '<div class="pa16-act"><a class="p" href="/audit-ready/sop/">Buka Generator SOP</a><a href="/galaxy/#tutorial">Tutorial</a></div></div>'
             '<div style="margin-top:44px" class="pa16-rv"><h2>SIM Lengkap atau Eceran</h2>%s</div>' % (chain, sop, app_panel_short(a)))
    return hub_block(a, inner)


def hub_venus():
    a = AP["venus"]
    t = tiles([("val", "Valuasi", "DCF dan WACC, harga jual rumah sakit.", "/kalkulator-valuasi-dcf/"),
               ("bank", "Kredit", "Kapasitas kredit, DSCR, cicilan, plafon.", "/cek-kapasitas-kredit/"),
               ("pulse", "Kesehatan Keuangan", "Rasio, Altman Z, bankability index.", "/kalkulator-rasio-keuangan/"),
               ("rocket", "Pendanaan", "Kesiapan pendanaan dan kelayakan IPO.", "/cek-kesiapan-pendanaan/"),
               ("hosp", "Rumah Sakit", "Unit cost ABC, ABC-VEN obat, koding INA-CBG, AI analis.", "/fa-venus-rumah-sakit/"),
               ("grid", "Screening Siap Kredit", "Saringan cepat sebelum ke bank.", CAU + "/screening/"),
               ("val", "Plafon Kredit Usaha", "KI, KMK, top up, take over.", "/simulasi-plafon-kredit-usaha/"),
               ("bank", "Cicilan dan Biaya Kredit", "Bunga efektif dan total biaya.", "/kalkulator-cicilan-pinjaman/")])
    inner = ('<div style="margin-top:44px"><p class="ey">Kumpulan alat bantu</p><h2>Pilih Pertanyaannya, Alatnya Siap</h2>%s</div>'
             '<div style="margin-top:44px" class="pa16-rv"><h2>SIM Lengkap atau Eceran</h2>%s</div>' % (t, app_panel_short(a)))
    return hub_block(a, inner)


def hub_galaxy():
    a = AP["galaxy"]
    tut = [("saturn", "Tutorial Saturn", ["Buat engagement", "Upload neraca saldo", "Materialitas dan risiko", "Sign-off dan opini"], "/saturn/"),
           ("saturn", "Tutorial ITGC", ["Daftar sistem", "Nilai 4 domain", "Uji laporan sistem", "Baca kesimpulan"], "/saturn/itgc/"),
           ("saturn", "Tutorial Template KAP", ["Isi kop KAP dan klien", "PMPJ", "Jam dan budget", "Pilih opini"], "/saturn/template/"),
           ("jupiter", "Tutorial Jupiter", ["Upload buku besar", "Mapping akun", "Cek tie-out", "Unduh paket"], "/audit-ready/"),
           ("jupiter", "Tutorial Generator SOP", ["Pilih industri", "Pilih proses", "Baca SOP dan bagan alir", "Minta file Word"], "/audit-ready/sop/"),
           ("venus", "Tutorial Venus", ["Pilih pertanyaan", "Isi angka", "Baca hasil", "Diskusikan"], "/apps/venus/")]
    tt = '<div class="pa16-tiles" id="tutorial">%s</div>' % "".join(
        '<a class="pa16-rv" href="%s" style="--c:%s">%s<b>%s</b><span>%s</span></a>' % (u, AP[k]["c"], ico("play"), E(t), " → ".join(E(s) for s in st)) for k, t, st, u in tut)
    met = tiles([("shield", "Audit Berbasis Risiko", "SA 315 dan SA 330: risiko per akun dan asersi menentukan prosedur.", "/saturn/metodologi/"),
                 ("grid", "ITGC", "ISA 315 (Revisi 2019): empat domain pengendalian umum TI dan dampaknya ke risiko pengendalian.", "/saturn/itgc/"),
                 ("flow", "Pengendalian Internal", "COSO 2013 sebagai dasar SOP, titik kontrol, dan segregasi tugas.", "/audit-ready/sop/"),
                 ("book", "Penyajian PSAK 118", "Kategori laba rugi, subtotal baru, ukuran kinerja manajemen.", "/cek-psak-118/"),
                 ("val", "Valuasi", "DCF, WACC, dan multiple pasar.", "/kalkulator-valuasi-dcf/"),
                 ("bank", "Analisis Kredit", "DSCR dan kapasitas pembayaran dari arus kas.", "/kalkulator-dscr/"),
                 ("book", "Standar Akuntansi", "SAK, SAK EP, SAK EMKM, dan linimasa berlakunya.", USU + "/eksplor/"),
                 ("pulse", "Standar Audit", "Ringkasan SA, SPR, SJT dari Update SAK.", USU + "/standar-audit/")])
    inner = ('<div style="margin-top:44px"><p class="ey">Langkah demi langkah</p><h2>Tutorial Tiap Aplikasi</h2>%s</div>'
             '<div style="margin-top:44px" id="metodologi"><p class="ey">Logika di balik angka</p><h2>Metodologi</h2>%s</div>'
             '<div style="margin-top:44px" class="pa16-rv"><h2>Legenda</h2><div class="pa16-risk"><span><i style="background:#e5484d"></i>Tinggi</span><span><i style="background:#f5c542"></i>Sedang</span><span><i style="background:#30a46c"></i>Rendah</span>'
             '<span><i style="background:#E9B949"></i>Titik kontrol kunci (K)</span></div><p class="nt">Warna dan kode yang sama dipakai di Saturn, ITGC, dan Generator SOP.</p></div>'
             '<div style="margin-top:44px" class="pa16-rv"><h2>Semua Materi</h2>%s</div>' % (tt, met, app_panel_short(a)))
    return hub_block(a, inner)


# ---------------------------------------------------------------- halaman tool baru (SaaS shell)
TOOL_CSS = """<style id="pa16-saas">
.saas{--ln:rgba(255,255,255,.13);--mu:#a3a8b2;background:#0b0c0f;color:#eee}
.saas .bar{position:sticky;top:0;z-index:20;background:rgba(11,12,15,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--ln)}
.saas .bar .in{width:min(1280px,calc(100% - 24px));margin:0 auto;display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;padding:10px 0}
.saas .bar .nm{display:flex;align-items:center;gap:10px;font-weight:600;font-size:15px}.saas .bar .nm i{width:12px;height:12px;border-radius:50%;background:var(--c);box-shadow:0 0 12px var(--c)}
.saas .bar .nm small{font-weight:400;color:var(--mu);font-size:12.5px}
.saas .bar .sp{flex:1}.saas .bar select{max-width:220px}
.saas .bar .sv{font-size:12px;color:var(--mu)}
.saas .sb{all:unset;cursor:pointer;box-sizing:border-box;display:inline-flex;align-items:center;height:34px;padding:0 13px;border-radius:8px;border:1px solid var(--ln);font-size:13px;color:#eee}
.saas .sb:hover{border-color:var(--c)}.saas .sb.p{background:var(--c);border-color:var(--c);color:#0b0b0b;font-weight:600}
.saas .lay{width:min(1280px,calc(100% - 24px));margin:0 auto;display:grid;grid-template-columns:220px minmax(0,1fr);gap:28px;padding:26px 0 40px}
.saas .side{position:sticky;top:70px;align-self:start;display:grid;gap:4px}
.saas .side a{display:flex;gap:10px;align-items:center;padding:9px 12px;border-radius:8px;text-decoration:none;font-size:14px;color:#ddd}
.saas .side a:hover{background:rgba(255,255,255,.06)}.saas .side a b{display:inline-flex;width:22px;height:22px;border-radius:6px;border:1px solid var(--ln);align-items:center;justify-content:center;font-size:11px}
.saas .side .tip{margin-top:14px;padding:12px;border:1px dashed var(--ln);border-radius:10px;font-size:12.5px;color:var(--mu);line-height:1.5}
.saas .pn{border:1px solid var(--ln);border-radius:14px;padding:clamp(16px,2.4vw,26px);margin-bottom:18px;background:linear-gradient(180deg,rgba(255,255,255,.03),rgba(255,255,255,.01))}
.saas .pn>h2{font-family:var(--fa-serif,Georgia,serif);font-weight:400;font-size:clamp(22px,2.4vw,30px);margin:0 0 4px}
.saas .pn>h2::before{content:none;display:none}
.saas .pn>p.d{margin:0 0 16px;color:var(--mu);font-size:14px;line-height:1.55}
.saas input,.saas select{background:#14161b;color:#eee;border:1px solid var(--ln);border-radius:7px;padding:7px 9px;font:inherit;font-size:13.5px;max-width:100%;box-sizing:border-box}
.saas input[type=checkbox]{width:auto;padding:0;accent-color:var(--c)}
.saas .tw{overflow-x:auto}
.saas table.ct,.saas table.st{width:100%;border-collapse:collapse;font-size:13.5px}
.saas .ct th,.saas .st th{text-align:left;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--mu);font-weight:600;padding:9px 8px;border-bottom:1px solid rgba(255,255,255,.35);white-space:nowrap}
.saas .ct td,.saas .st td{padding:9px 8px;border-bottom:1px solid var(--ln);vertical-align:top;line-height:1.45}
.saas .ct td input{width:100%;min-width:150px}.saas #itg-dom table.ct{min-width:880px}.saas #itg-dom .ct td:first-child{min-width:250px}.saas #itg-apps input{min-width:200px}.saas .ct td small{display:block;color:var(--mu);font-size:11px;margin-top:3px}
.saas .ct u{text-decoration:none;display:inline-flex;width:18px;height:18px;border-radius:4px;background:#E9B949;color:#111;font-size:11px;font-weight:700;align-items:center;justify-content:center}
.saas tr.bad td:first-child{box-shadow:inset 3px 0 #e5484d}.saas tr.mid td:first-child{box-shadow:inset 3px 0 #f5c542}.saas tr.ok td:first-child{box-shadow:inset 3px 0 #30a46c}
.saas .x{all:unset;cursor:pointer;width:28px;height:28px;display:inline-flex;align-items:center;justify-content:center;border-radius:6px;color:var(--mu)}.saas .x:hover{background:rgba(229,72,77,.2);color:#fff}
.saas details.dm{border:1px solid var(--ln);border-radius:12px;margin-bottom:12px;overflow:hidden}
.saas details.dm>summary{list-style:none;cursor:pointer;display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:12px 14px;background:rgba(255,255,255,.03)}
.saas details.dm>summary::-webkit-details-marker{display:none}
.saas details.dm svg{width:22px;height:22px;fill:none;stroke:var(--c);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.saas details.dm summary b{font-size:13px;letter-spacing:.08em}.saas details.dm summary span{flex:1;min-width:160px}
.saas details.dm summary i{font-style:normal;font-size:12px;font-weight:600;padding:4px 10px;border-radius:999px;color:#111}.saas details.dm summary em{font-style:normal;font-size:12px;color:var(--mu)}
.saas .ip{display:grid;grid-template-columns:minmax(0,1.4fr) repeat(3,minmax(0,1fr));gap:8px;padding:9px 0;border-bottom:1px solid var(--ln);font-size:13.5px;align-items:center}
.saas .ip span{display:flex;gap:6px;align-items:center}
.saas .hm{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:14px}
.saas .hm>div{border:1px solid var(--ln);border-top:4px solid var(--c);border-radius:10px;padding:12px;background:color-mix(in srgb,var(--c) 10%,transparent)}
.saas .hm b{display:block;font-size:13px;letter-spacing:.08em}.saas .hm span{display:block;font-size:12.5px;color:var(--mu);margin:2px 0 8px;line-height:1.35}
.saas .hm i{font-style:normal;font-weight:600;font-size:15px}.saas .hm em{display:block;font-style:normal;font-size:12px;color:var(--mu)}
.saas .cc{border-left:4px solid;padding:12px 16px;border-radius:0 10px 10px 0;background:rgba(255,255,255,.04)}.saas .cc b{font-size:17px}.saas .cc p{margin:6px 0 0;color:#cfd2d8;line-height:1.6;font-size:14px}
.saas h4{margin:20px 0 8px;font-size:13px;letter-spacing:.1em;text-transform:uppercase}
.saas .nt{font-size:12.5px;color:var(--mu);margin:10px 0 0;line-height:1.5}
.saas .row{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}.saas .row label{display:grid;gap:6px;font-size:12.5px;color:var(--mu)}
.saas .pk{display:inline-flex;gap:7px;align-items:center;padding:7px 11px;border:1px solid var(--ln);border-radius:999px;margin:0 6px 8px 0;font-size:13px;cursor:pointer}.saas .pk.on{border-color:var(--c);background:color-mix(in srgb,var(--c) 14%,transparent)}
.saas .kp{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:16px 0 4px}.saas .kp div{border:1px solid var(--ln);border-radius:10px;padding:12px}.saas .kp b{display:block;font-size:26px;font-weight:500;color:var(--c)}.saas .kp span{font-size:12px;color:var(--mu)}
.saas .tabs{display:flex;gap:6px;overflow-x:auto;padding-bottom:6px;margin-bottom:12px}.saas .tabs button{all:unset;cursor:pointer;white-space:nowrap;padding:8px 13px;border-radius:8px;border:1px solid var(--ln);font-size:13px}.saas .tabs button.on{background:var(--c);color:#111;border-color:var(--c);font-weight:600}
.saas article.sop{background:#f7f7f5;color:#1a1a1a;border-radius:10px;padding:clamp(16px,3vw,34px);font-size:14px;line-height:1.6}
.saas article.sop h4{color:#111;margin:18px 0 6px;letter-spacing:.06em}.saas article.sop p,.saas article.sop li{color:#2a2a2a}
.saas article.sop table.hd{width:100%;border-collapse:collapse;margin-bottom:6px}.saas article.sop table.hd td{border:1px solid #999;padding:8px;font-size:12.5px;vertical-align:middle}
.saas article.sop .lg{font-weight:700;font-size:15px;width:30%}
.saas article.sop .st th{color:#555;border-bottom:1px solid #888}.saas article.sop .st td{border-bottom:1px solid #ddd}.saas article.sop .st tr.k td{background:#fbf3d9}
.saas article.sop .fl{background:#111;border-radius:8px;min-width:720px;width:100%;height:auto}
.saas article.sop .rc{display:inline-flex;width:22px;height:22px;border-radius:5px;align-items:center;justify-content:center;font-weight:700;font-size:12px}.saas .rcR{background:#1a1a1a;color:#fff}.saas .rcA{background:#E9B949;color:#111}.saas .rcI{background:#ddd;color:#333}
.saas article.sop .two{display:grid;grid-template-columns:1fr 1fr;gap:12px}.saas article.sop .ak{font-family:ui-monospace,Menlo,monospace;font-size:13px}
.saas article.sop .cp{background:#eef3ff;border-left:3px solid #4f8cff;padding:8px 12px}.saas article.sop .nt{color:#666}
.saas article.sop table.sg{width:100%;border-collapse:collapse;margin-top:22px}.saas article.sop table.sg td{border:1px solid #999;padding:10px;height:70px;vertical-align:top;font-size:12.5px;text-align:center}
.saas svg.pm{width:100%;height:auto;min-width:640px}.saas .nd{animation:pa16in .6s both}.saas .ln{stroke-dasharray:400;stroke-dashoffset:400;animation:pa16ln 1.2s .3s forwards}
@keyframes pa16in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}@keyframes pa16ln{to{stroke-dashoffset:0}}
.saas .c{text-align:center}
.saas .more{margin-top:8px}.saas .more>summary{cursor:pointer;color:var(--mu);font-size:13.5px}
.saas .more .in{color:#cfd2d8;font-size:14.5px;line-height:1.65;max-width:80ch}
@media(prefers-reduced-motion:reduce){.saas .nd,.saas .ln{animation:none;stroke-dashoffset:0}}
@media(max-width:900px){.saas .bar{position:static}.saas .bar .sp{display:none}.saas .lay{grid-template-columns:minmax(0,1fr)}.saas .side{position:static;grid-auto-flow:column;grid-auto-columns:max-content;overflow-x:auto}.saas .side .tip{display:none}
.saas .row,.saas .kp{grid-template-columns:repeat(2,minmax(0,1fr))}.saas .ip{grid-template-columns:minmax(0,1fr)}.saas article.sop .two{grid-template-columns:1fr}}
@media print{header.top,footer,.saas .bar,.saas .side,.saas .noprint{display:none!important}.saas{background:#fff;color:#000}}
</style>"""


def faq_html(lst):
    return "".join('<details class="more"><summary>%s</summary><div class="in"><p>%s</p></div></details>' % (E(q), E(a)) for q, a in lst)


ITGC_FAQ = [
    ("Apa itu ITGC dalam audit laporan keuangan?", "ITGC (IT general controls) adalah pengendalian umum atas sistem informasi: akses ke program dan data, perubahan program, pengembangan sistem, dan operasi komputer. Auditor menilainya karena kontrol otomatis dan laporan sistem hanya bisa diandalkan bila ITGC berjalan efektif (SA 315 dan ISA 315 Revisi 2019)."),
    ("Apa dampak ITGC yang lemah ke audit?", "Risiko pengendalian untuk asersi yang bergantung pada sistem dinilai maksimal, auditor memakai pendekatan substantif penuh, menguji langsung kelengkapan dan akurasi laporan sistem (IPE), dan memperluas uji jurnal."),
    ("Berapa sampel uji efektivitas operasi?", "Panduan modul ini: tahunan 1, kuartalan 2, bulanan 2 sampai 5, mingguan 5 sampai 15, harian 20 sampai 40, berulang per hari 25 sampai 60, dan kontrol saat terjadi 25 atau seluruh populasi bila kurang dari 25. Kebijakan KAP Anda tetap yang berlaku."),
    ("Apakah data saya terkirim ke server?", "Tidak. Isian tersimpan di browser Anda sendiri. Ringkasan bisa dikirim ke tim FA Indonesia lewat WhatsApp bila Anda memilihnya."),
    ("Bagaimana kalau perusahaan hanya memakai Excel?", "Aktifkan domain Spreadsheet Kritis (EUC). Modul memberi catatan agar fokus ke kontrol spreadsheet dan uji langsung angka."),
]
SOP_FAQ = [
    ("SOP apa saja yang bisa dibuat?", "Sebelas siklus: penjualan dan piutang, pembelian dan utang, kas dan bank, persediaan, aset tetap, penggajian, tutup buku bulanan, kepatuhan pajak, kontrak dan proyek, pendapatan layanan pasien, serta penerimaan dan penyaluran dana yayasan."),
    ("Apa isi tiap SOP?", "Tujuan, ruang lingkup, referensi standar, peran, prosedur bernomor dengan pelaksana dan dokumen, bagan alir swimlane, matriks RACI, titik kontrol kunci, akun terkait, laporan dan ukuran kinerja, serta kolom tanda tangan."),
    ("Bagaimana untuk usaha kecil dengan sedikit karyawan?", "Pilih skala Kecil. Peran digabung (Admin Operasional, Admin Keuangan, Pemilik) dan SOP menambahkan kontrol pengganti karena satu orang merangkap beberapa tugas."),
    ("Apa hubungannya dengan audit?", "Titik kontrol di SOP adalah kontrol yang diuji auditor saat walkthrough. SOP yang dijalankan membuat laporan keuangan lebih mudah dipertanggungjawabkan dan diaudit."),
    ("Apakah bisa dapat file Word?", "Ya. Tekan tombol permintaan paket SOP lengkap, tim FA Indonesia menyiapkan file Word sesuai pilihan Anda."),
]


def tool_ld(name, url, desc, parent, faq):
    g = [{"@type": "WebApplication", "@id": url + "#app", "name": name, "url": url, "description": desc, "applicationCategory": "BusinessApplication",
          "operatingSystem": "Web", "inLanguage": "id", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "IDR"},
          "publisher": {"@type": "Organization", "name": "FA Indonesia", "url": SITE + "/"}},
         {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
         {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Beranda", "item": SITE + "/"},
             {"@type": "ListItem", "position": 2, "name": "Apps", "item": SITE + "/apps/"},
             {"@type": "ListItem", "position": 3, "name": parent[0], "item": SITE + parent[1]},
             {"@type": "ListItem", "position": 4, "name": name, "item": url}]}]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)


def set_head(h, title, desc, path, ld):
    t, ds, url = E(title), E(desc), SITE + path
    h = re.sub(r"<title>.*?</title>", "<title>%s</title>" % t, h, count=1, flags=re.S)
    for pat, rep in [(r'<meta content="[^"]*" name="description"/>', '<meta content="%s" name="description"/>' % ds),
                     (r'<link href="[^"]*" rel="canonical"/>', '<link href="%s" rel="canonical"/>' % url),
                     (r'<meta content="[^"]*" property="og:title"/>', '<meta content="%s" property="og:title"/>' % t),
                     (r'<meta content="[^"]*" property="og:description"/>', '<meta content="%s" property="og:description"/>' % ds),
                     (r'<meta content="[^"]*" property="og:url"/>', '<meta content="%s" property="og:url"/>' % url),
                     (r'<meta content="[^"]*" name="twitter:title"/>', '<meta content="%s" name="twitter:title"/>' % t),
                     (r'<meta content="[^"]*" name="twitter:description"/>', '<meta content="%s" name="twitter:description"/>' % ds),
                     (r'<meta content="[^"]*" name="robots"/>', '<meta content="index,follow,max-image-preview:large" name="robots"/>')]:
        h = re.sub(pat, rep, h, count=1)
    hd, rest = h[:h.find("<body")], h[h.find("<body"):]
    hd = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", hd, flags=re.S)
    hd = hd.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % ld, 1)
    # hreflang alternatif dari template tidak berlaku untuk halaman baru
    hd = re.sub(r'<link href="[^"]*" hreflang="[^"]*" rel="alternate"/>\s*', "", hd)
    return hd + rest


def page(tpl, title, desc, path, ld, main):
    h = set_head(tpl, title, desc, path, ld)
    i, j = h.find("<main"), h.find("<footer")
    assert 0 < i < j
    return h[:i] + main + "\n" + h[j:]


TPL_CSS = """<style id="pa16-tpl">
.saas mark{background:#fff3b0;color:#5a4500;padding:0 3px;border-radius:3px}
.saas .rk{font-style:normal;font-size:11.5px;font-weight:600;color:#111;padding:3px 9px;border-radius:999px;display:inline-block;margin-top:6px}
.saas .mx{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:6px 0 10px}
.saas .mx>div,.saas .mx>button{all:unset;box-sizing:border-box;border:1px solid var(--ln);border-radius:10px;padding:12px;cursor:default}
.saas .mx b{display:block;font-size:13px}.saas .mx span{display:block;color:var(--mu);font-size:12.5px;margin-top:2px}
.saas .mx .sum{border-left:4px solid var(--c)}.saas .mx .sum em{display:block;font-style:normal;font-weight:600;margin-top:6px;color:var(--c)}
.saas .o4 button{cursor:pointer}.saas .o4 button.on{border-color:var(--c);background:color-mix(in srgb,var(--c) 18%,transparent)}
.saas .mxt td.hl{background:color-mix(in srgb,var(--c) 30%,transparent);font-weight:700}
.saas article.doc{background:#f7f7f5;color:#1a1a1a;border-radius:10px;padding:clamp(16px,3vw,34px);font-size:14px;line-height:1.65;margin-top:14px}
.saas article.doc h3{text-align:center;font-size:15px;letter-spacing:.04em;margin:0 0 14px}.saas article.doc h4{color:#111;margin:16px 0 6px;font-size:13px}
.saas article.doc h5{margin:16px 0 4px;font-size:14px;font-style:italic}.saas article.doc p,.saas article.doc li{color:#222}
.saas article.doc table.kv td{padding:2px 10px 2px 0;border:0;color:#222}.saas article.doc .st th{color:#555;border-bottom:1px solid #888}.saas article.doc .st td{border-bottom:1px solid #ddd;color:#222}
.saas article.doc table.sg{width:100%;border-collapse:collapse;margin-top:22px}.saas article.doc table.sg td{width:50%;vertical-align:top;padding:8px;font-size:13px;color:#222}
.saas article.doc .r{text-align:right}.saas article.doc .sgn{margin-top:22px}
.saas .kp4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:14px 0}.saas .kp4 div{border:1px solid var(--ln);border-radius:10px;padding:12px}.saas .kp4 b{display:block;font-size:22px;font-weight:500;color:var(--c)}.saas .kp4 span{font-size:12px;color:var(--mu)}
.saas .bars{display:grid;gap:8px;margin:6px 0 16px}.saas .br{display:grid;grid-template-columns:150px minmax(0,1fr) 110px;gap:10px;align-items:center;font-size:13px}
.saas .br>div{height:10px;background:#1c1e24;border-radius:6px;overflow:hidden}.saas .br i{display:block;height:100%;transition:width .8s}.saas .br em{font-style:normal;color:var(--mu);text-align:right}
.saas td.n{text-align:right;font-variant-numeric:tabular-nums}.saas .ct td input[type=number]{min-width:90px}
.saas #tpl-out .ct td input{min-width:110px}.saas #tpl-out .ct td select{min-width:80px}
.saas .gw{display:grid;gap:8px}.saas .gt,.saas .gh{display:grid;grid-template-columns:140px minmax(0,1fr);gap:10px;align-items:center;font-size:13px}
.saas .gt>div{position:relative;height:18px;background:#16181d;border-radius:5px}.saas .gt i{position:absolute;top:0;bottom:0;background:var(--c);border-radius:5px;animation:pa16in .7s both}
.saas .gh>div{display:grid;grid-template-columns:repeat(3,1fr)}.saas .gh em{font-style:normal;font-size:11px;color:var(--mu);border-left:1px dashed var(--ln);padding-left:6px}
@media(max-width:900px){.saas .mx,.saas .kp4{grid-template-columns:repeat(2,minmax(0,1fr))}.saas .br{grid-template-columns:110px minmax(0,1fr) 90px}.saas .gt,.saas .gh{grid-template-columns:100px minmax(0,1fr)}}
</style>"""

TPL_FAQ = [
    ("Apa isi Template KAP di Saturn?", "Empat template kerja KAP: PMPJ (pemetaan risiko pengguna jasa, formulir dan surat pernyataan), Jam Audit per penugasan untuk dipantau terhadap syarat izin Akuntan Publik, Budget Audit (jam per fase dan peran, realisasi, biaya tim), dan naskah Laporan Auditor Independen untuk opini WTM, WDP, TW, dan TMP."),
    ("Kapan PMPJ mendalam dipakai?", "Bila profil pengguna jasa, bidang usaha, dan domisili mayoritas berisiko tinggi, atau ada pemilik manfaat pada korporasi berisiko tinggi. Template memberi pemetaan awal; penilaian akhir tetap pertimbangan profesional Akuntan Publik berdasarkan penilaian risiko KAP."),
    ("Apakah jam audit di template menggantikan Pelita?", "Tidak. Jam resmi mengikuti keluaran Pelita. Template dipakai untuk memantau progres penugasan, peran ketua, jam, dan bidang industri."),
    ("Kapan opini WDP, TW, atau TMP?", "Salah saji material yang tidak pervasif atau tidak dapat memperoleh bukti yang tidak pervasif: WDP. Salah saji material dan pervasif: TW. Tidak dapat memperoleh bukti dan dampaknya bisa pervasif: TMP (SA 705)."),
    ("Apakah data klien terkirim?", "Tidak. Isian tersimpan di browser Anda. File Word atau Excel lengkap disiapkan tim FA Indonesia lewat permintaan WhatsApp."),
]


def tpl_main():
    a = AP["saturn"]
    return ('<main id="top" class="saas" data-pa16="1" style="--c:%s">%s%s'
            '<div id="tpl"><div class="bar"><div class="in"><span class="nm"><i></i>Saturn by FA Indonesia <small>Template KAP</small></span>'
            '<span class="sp"></span><span class="sv" id="tpl-saved">Tersimpan di browser ini</span>'
            '<button type="button" class="sb" id="tpl-demo">Isi data contoh</button><a class="sb p" href="/saturn/">Kembali ke Workspace</a></div></div>'
            '<div class="lay"><nav class="side" aria-label="Template"><a href="#tpl-k1"><b>1</b>Kop KAP dan Klien</a><a href="#tpl-k2"><b>2</b>Template</a>'
            '<a href="/saturn/itgc/"><b>+</b>Modul ITGC</a><div class="tip">Semua contoh memakai data dummy. Nomor LAI dan nomor surat selalu dari admin KAP, jangan dikarang.</div></nav><div>'
            '<h1 style="font-family:var(--fa-serif,Georgia,serif);font-weight:400;font-size:clamp(30px,4vw,46px);line-height:1.08;margin:0 0 8px">Template KAP: PMPJ, Jam Audit, Budget, Opini</h1>'
            '<p style="color:var(--mu);margin:0 0 22px;max-width:62ch">Isi kop sekali, empat dokumen kerja KAP tersusun otomatis.</p>'
            '<section class="pn" id="tpl-k1"><h2>1. Kop KAP dan Klien</h2><div id="tpl-kop"></div></section>'
            '<section class="pn" id="tpl-k2"><h2>2. Template</h2><div class="tabs" id="tpl-tabs" role="tablist"></div><div id="tpl-out"></div>'
            '<div class="noprint" style="display:flex;flex-wrap:wrap;gap:10px;margin-top:16px"><a class="sb p" id="tpl-wa" href="#" rel="noopener" target="_blank">Minta file Word/Excel lengkap</a></div></section>'
            '<section class="pn"><h2>Tanya Jawab</h2>%s<p class="nt">Rujukan: PP 43/2015 tentang pihak pelapor TPPU, ketentuan PMPJ bagi Akuntan Publik, SA 700, SA 705, SA 706, SA 570 (IAPI).</p></section>'
            '</div></div></div><script>(function(){var h=location.hash.slice(1);if(["pmpj","jam","bud","op"].indexOf(h)>=0)document.addEventListener("DOMContentLoaded",function(){setTimeout(function(){var b=document.querySelector(\'[data-tab="\'+h+\'"]\');if(b)b.click();var k=document.getElementById("tpl-k2");if(k)k.scrollIntoView()},50)})})();</script>'
            '<script src="/js/saturn-template.js" defer></script></main>' % (a["c"], TOOL_CSS, TPL_CSS, faq_html(TPL_FAQ)))


def itgc_main():
    a = AP["saturn"]
    return ('<main id="top" class="saas" data-pa16="1" style="--c:%s">%s'
            '<div id="itg"><div class="bar"><div class="in"><span class="nm"><i></i>Saturn by FA Indonesia <small>ITGC · B-6I</small></span>'
            '<label class="sv" for="itg-eng">Engagement</label><select id="itg-eng" aria-label="Pilih engagement"></select>'
            '<button type="button" class="sb" id="itg-new">+ Engagement</button><button type="button" class="sb" id="itg-ren">Ganti nama</button>'
            '<span class="sp"></span><span class="sv" id="itg-saved">Tersimpan di browser ini</span>'
            '<button type="button" class="sb" id="itg-demo">Isi data contoh</button><a class="sb p" href="/saturn/">Kembali ke Workspace</a></div></div>'
            '<div class="lay"><nav class="side" aria-label="Langkah ITGC"><a href="#itg-k1"><b>1</b>Lingkungan TI</a><a href="#itg-k2"><b>2</b>Kontrol ITGC</a>'
            '<a href="#itg-k3"><b>3</b>Laporan Sistem (IPE)</a><a href="#itg-k4"><b>4</b>Kesimpulan</a>'
            '<div class="tip">Warna mengikuti Saturn: merah Tinggi, kuning Sedang, hijau Rendah. K = kontrol kunci.</div></nav><div>'
            '<h1 style="font-family:var(--fa-serif,Georgia,serif);font-weight:400;font-size:clamp(30px,4vw,46px);line-height:1.08;margin:0 0 8px">Modul ITGC untuk Audit</h1>'
            '<p style="color:var(--mu);margin:0 0 22px;max-width:62ch">Nilai pengendalian umum TI klien dalam empat domain, hitung sampel uji, dan lihat dampaknya ke risiko pengendalian di B-8.</p>'
            '<section class="pn" id="itg-k1"><h2>1. Lingkungan TI</h2><p class="d">Sistem yang menghasilkan atau mengolah angka laporan keuangan.</p>'
            '<div class="tw"><table class="ct"><thead><tr><th>Sistem</th><th>Jenis</th><th>Hosting</th><th>Relevan ke LK</th><th></th></tr></thead><tbody id="itg-apps"></tbody></table></div>'
            '<p><button type="button" class="sb" id="itg-add">+ Tambah sistem</button></p>'
            '<label style="display:flex;gap:8px;align-items:center;font-size:14px"><input type="checkbox" id="itg-euc"/> Ada spreadsheet kritis (tambahkan domain EUC)</label></section>'
            '<section class="pn" id="itg-k2"><h2>2. Kontrol ITGC</h2><p class="d">Status desain dan implementasi, lalu hasil uji efektivitas operasi. Sampel uji mengikuti frekuensi kontrol.</p><div id="itg-dom"></div></section>'
            '<section class="pn" id="itg-k3"><h2>3. Laporan Sistem (IPE)</h2><p class="d">Laporan dari sistem yang dipakai sebagai bukti audit wajib diuji kelengkapan dan akurasinya.</p><div id="itg-ipe"></div></section>'
            '<section class="pn" id="itg-k4"><h2>4. Kesimpulan dan Dampak ke B-8</h2><div id="itg-sum"></div>'
            '<div class="pa16-act noprint" style="display:flex;flex-wrap:wrap;gap:10px;margin-top:18px"><a class="sb p" id="itg-wa" href="#" rel="noopener" target="_blank">Minta kertas kerja ITGC lengkap</a>'
            '<button type="button" class="sb" id="itg-reset">Kosongkan engagement ini</button></div></section>'
            '<section class="pn"><h2>Tanya Jawab</h2>%s<p class="nt">Rujukan: SA 315, SA 330, SA 265, ISA 315 (Revisi 2019). Baca juga <a href="/saturn/metodologi/">metodologi Saturn</a> dan <a href="/galaxy/#metodologi">Galaxy</a>.</p></section>'
            '</div></div></div><script src="/js/saturn-itgc.js" defer></script></main>' % (a["c"], TOOL_CSS, faq_html(ITGC_FAQ)))


def sop_main():
    a = AP["jupiter"]
    return ('<main id="top" class="saas" data-pa16="1" style="--c:%s">%s'
            '<div id="sop"><div class="bar"><div class="in"><span class="nm"><i></i>Jupiter by FA Indonesia <small>Generator SOP dan Sistem Informasi</small></span>'
            '<span class="sp"></span><span class="sv" id="sop-saved">Tersimpan di browser ini</span>'
            '<button type="button" class="sb" id="sop-demo">Isi data contoh</button><a class="sb p" href="/audit-ready/">Buka Jupiter Audit Ready</a></div></div>'
            '<div class="lay"><nav class="side" aria-label="Langkah"><a href="#sop-k1"><b>1</b>Profil</a><a href="#sop-k2"><b>2</b>Proses</a><a href="#sop-doc"><b>3</b>SOP</a>'
            '<a href="#sop-map"><b>4</b>Peta Sistem</a><a href="#sop-coa"><b>5</b>Struktur Akun</a><div class="tip">Kotak emas di bagan alir = titik kontrol kunci yang diuji auditor.</div></nav><div>'
            '<h1 style="font-family:var(--fa-serif,Georgia,serif);font-weight:400;font-size:clamp(30px,4vw,46px);line-height:1.08;margin:0 0 8px">Generator SOP dan Sistem Informasi Akuntansi</h1>'
            '<p style="color:var(--mu);margin:0 0 22px;max-width:62ch">Pilih industri dan proses. SOP, bagan alir, RACI, titik kontrol, dan struktur akun tersusun otomatis.</p>'
            '<section class="pn" id="sop-k1"><h2>1. Profil Perusahaan</h2><div class="row">'
            '<label>Nama perusahaan<input id="sop-co" placeholder="PT ..." maxlength="80"/></label>'
            '<label>Industri<select id="sop-ind"></select></label>'
            '<label>Skala<select id="sop-sk"><option value="b">Menengah dan besar (peran terpisah)</option><option value="k">Kecil (peran digabung)</option></select></label>'
            '<label>Sistem<select id="sop-sys"><option>Aplikasi akuntansi</option><option>ERP</option><option>SIMRS</option><option>Excel</option></select></label></div>'
            '<div class="kp" id="sop-kpi"></div></section>'
            '<section class="pn" id="sop-k2"><h2>2. Proses Bisnis</h2><p class="d">Proses terpilih otomatis sesuai industri. Tambah atau kurangi sesuai kebutuhan.</p><div id="sop-pick"></div></section>'
            '<section class="pn"><h2>3. SOP per Proses</h2><div class="tabs" id="sop-tabs" role="tablist"></div><div id="sop-doc"></div>'
            '<div class="noprint" style="display:flex;flex-wrap:wrap;gap:10px;margin-top:16px"><a class="sb p" id="sop-wa" href="#" rel="noopener" target="_blank">Minta paket SOP lengkap (Word)</a></div></section>'
            '<section class="pn"><h2>4. Peta Sistem Informasi</h2><p class="d">Alur dari siklus transaksi ke buku besar, neraca saldo, dan laporan keuangan.</p><div class="tw" id="sop-map"></div></section>'
            '<section class="pn"><h2>5. Struktur Akun Terkait</h2><div id="sop-coa"></div><p class="nt">Kode akun contoh, sesuaikan dengan COA perusahaan di Jupiter Audit Ready.</p></section>'
            '<section class="pn"><h2>Tanya Jawab</h2>%s</section>'
            '</div></div></div><script src="/js/jupiter-sop.js" defer></script></main>' % (a["c"], TOOL_CSS, faq_html(SOP_FAQ)))


# ---------------------------------------------------------------- penyapu nama (aman payment)
NAMES = ["Saturn", "Jupiter", "Venus", "Galaxy"]
RX_SUB = re.compile(r"\bFA (Saturn|Jupiter|Venus|Galaxy)(?= (Audit|Advanced|Valuasi|Live|Workspace)\b)")
RX = re.compile(r"\bFA (Saturn|Jupiter|Venus|Galaxy)\b")
SKIP_DIRS = ("toko", "bayar", "kkx", "api")
TAG = re.compile(r"(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>|<[^>]+>)", re.S | re.I)
ATTR_OK = re.compile(r'\b(alt|title|aria-label|content|data-title|placeholder)="([^"]*)"')


def ren(s):
    s = RX_SUB.sub(lambda m: "%s by FA Indonesia ·" % m.group(1), s)
    return RX.sub(lambda m: "%s by FA Indonesia" % m.group(1), s)


def sweep_html(h):
    if not RX.search(h):
        return h
    out = []
    for part in TAG.split(h):
        if not part:
            continue
        if part.startswith("<script"):
            if 'application/ld+json' in part[:80]:
                part = ren(part)
        elif part.startswith("<style"):
            pass
        elif part.startswith("<"):
            if RX.search(part):
                part = ATTR_OK.sub(lambda m: '%s="%s"' % (m.group(1), ren(m.group(2))), part)
        else:
            part = ren(part)
        out.append(part)
    h = "".join(out)
    # judul: hindari "X by FA Indonesia ... | FA Indonesia"
    def fix_t(m):
        t = m.group(0)
        if " by FA Indonesia" in t:
            t = t.replace(" | FA Indonesia", "")
        return t
    h = re.sub(r"<title>[^<]*</title>", fix_t, h, count=1)
    h = re.sub(r'<meta content="[^"]*" (property="og:title"|name="twitter:title")/>', fix_t, h)
    return h


def sweep(site_dir):
    n = 0
    for dp, dn, fn in os.walk(site_dir):
        rel = os.path.relpath(dp, site_dir).split(os.sep)
        if rel[0] in SKIP_DIRS:
            dn[:] = []
            continue
        for f in fn:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dp, f)
            h = rd(p)
            g = sweep_html(h)
            if g != h:
                wr(p, g)
                n += 1
    return n


def sweep_txt(p):
    if os.path.exists(p):
        h = rd(p)
        g = ren(h)
        if g != h:
            wr(p, g)


# ---------------------------------------------------------------- jalankan
def main():
    # 1) aset: JS tool + video ke 3 situs
    for f in ("saturn-itgc.js", "jupiter-sop.js", "saturn-template.js"):
        cp(os.path.join(SRC, f), os.path.join(FA, "js", f))
    for a in APPS:
        for ext in ("mp4", "jpg"):
            s = os.path.join(SRC, "media", "%s-by-fa-indonesia.%s" % (a["k"], ext))
            for site in (FA, CA, US):
                cp(s, os.path.join(site, "media", os.path.basename(s)))

    # 2) halaman tool baru
    tpl = rd(os.path.join(FA, "metode", "index.html"))
    wr(os.path.join(FA, "saturn", "itgc", "index.html"), page(
        tpl, "Modul ITGC Audit: Kontrol Umum TI, Sampel Uji, Dampak Risiko | Saturn by FA Indonesia",
        "Nilai ITGC klien di empat domain (akses, perubahan program, pengembangan, operasi), hitung sampel uji, uji IPE, dan lihat dampaknya ke risiko pengendalian. Gratis.",
        "/saturn/itgc/", tool_ld("Modul ITGC Saturn by FA Indonesia", SITE + "/saturn/itgc/",
                                 "Penilaian IT general controls untuk audit laporan keuangan: empat domain, sampel uji, IPE, kesimpulan risiko pengendalian.", ("Saturn by FA Indonesia", "/apps/saturn/"), ITGC_FAQ),
        itgc_main()))
    wr(os.path.join(FA, "audit-ready", "sop", "index.html"), page(
        tpl, "Generator SOP Akuntansi dan Sistem Informasi: Bagan Alir, RACI, COA | Jupiter by FA Indonesia",
        "Buat SOP penjualan, pembelian, kas, persediaan, aset, gaji, tutup buku, pajak, proyek, RS, yayasan lengkap dengan bagan alir, RACI, titik kontrol, dan akun. Gratis.",
        "/audit-ready/sop/", tool_ld("Generator SOP Jupiter by FA Indonesia", SITE + "/audit-ready/sop/",
                                     "Generator SOP dan sistem informasi akuntansi: prosedur, bagan alir swimlane, RACI, titik kontrol, struktur akun.", ("Jupiter by FA Indonesia", "/apps/jupiter/"), SOP_FAQ),
        sop_main()))

    wr(os.path.join(FA, "saturn", "template", "index.html"), page(
        tpl, "Template KAP: PMPJ, Jam Audit Pelita, Budget Audit, Opini WTM WDP TW TMP | Saturn by FA Indonesia",
        "Template kerja KAP gratis dicoba: formulir PMPJ dan surat pernyataan, jam audit per penugasan, budget audit per fase, dan naskah LAI opini WTM, WDP, TW, TMP.",
        "/saturn/template/", tool_ld("Template KAP Saturn by FA Indonesia", SITE + "/saturn/template/",
                                     "PMPJ, jam audit Pelita, budget audit, dan naskah opini auditor (SA 700, 705, 706, 570).", ("Saturn by FA Indonesia", "/apps/saturn/"), TPL_FAQ),
        tpl_main()))

    # 3) blok peta di FA /apps/ (setelah poster), hub, galaxy
    p = os.path.join(FA, "apps", "index.html")
    h = rd(p)
    h = put(h, "pa16", peta_full(), lambda s: s.find("</section>", s.find('class="p16-poster"')) + len("</section>"))
    wr(p, h)
    for k, fn in (("saturn", hub_saturn), ("jupiter", hub_jupiter), ("venus", hub_venus)):
        p = os.path.join(FA, "apps", k, "index.html")
        h = rd(p)
        h = put(h, "pa16", fn(), lambda s: s.find(">", s.find("<main")) + 1)
        wr(p, h)
    p = os.path.join(FA, "galaxy", "index.html")
    h = rd(p)
    h = put(h, "pa16", hub_galaxy(), lambda s: s.find(">", s.find("<main")) + 1)
    wr(p, h)

    # 4) link modul baru di dalam app (tanpa menyentuh script app)
    bar = ('<div class="pa16-new" style="background:#0f1a2e;border-bottom:1px solid #24406e;padding:8px 16px;font:500 13.5px/1.4 Poppins,system-ui,sans-serif;color:#dfe8ff;text-align:center">'
           'Baru di %s: <a href="%s" style="color:#fff;font-weight:600">%s</a></div>')
    p = os.path.join(FA, "saturn", "index.html")
    h = rd(p)
    h = h.replace('<b>FA Saturn</b><small>by FA Consult</small>', '<b>Saturn</b><small>by FA Indonesia</small>')
    h = put(h, "pa16bar", (bar % ("Saturn", "/saturn/itgc/", "Modul ITGC (B-6I)")).replace("</a></div>", '</a> · <a href="/saturn/template/" style="color:#fff;font-weight:600">Template KAP: PMPJ, Jam Audit, Budget, Opini</a></div>'), lambda s: s.find('<div class="demo" id="demobar"></div>'))
    wr(p, h)
    p = os.path.join(FA, "audit-ready", "index.html")
    h = rd(p)
    h = put(h, "pa16bar", bar % ("Jupiter", "/audit-ready/sop/", "Generator SOP dan Sistem Informasi"), lambda s: s.find("</header>", s.find("<body")) + len("</header>"))
    wr(p, h)

    # 5) CA dan US: video + peta (link ke FA), di beranda dan halaman relevan
    def caus(site, base_url):
        blk = peta_full(base="", ext=True, title="Apps by FA Indonesia")
        hp = os.path.join(site, "index.html")
        h = rd(hp)
        h = put(h, "pa16", blk, lambda s: s.find('<section class="final">'))
        wr(hp, h)

    caus(CA, CAU)
    caus(US, USU)

    def one(site, rel, keys, title):
        hp = os.path.join(site, rel, "index.html")
        h = rd(hp)
        blk = ('<section class="pa16">%s<div class="pw"><p class="ey">Apps by FA Indonesia</p><h2>%s</h2>%s</div>%s</section>'
               % (CSS, E(title), "".join(app_panel(AP[k], "", True) for k in keys), JS))
        h = put(h, "pa16", blk, lambda s: s.rfind("</main>") if "</main>" in s else s.find("<footer"))
        wr(hp, h)

    one(CA, "lk-siap-bank", ["jupiter"], "Susun LK dan SOP dengan Jupiter")
    one(CA, "cek-wajib-audit", ["saturn"], "Kalau Wajib Audit, Ini Alurnya")
    one(US, "standar-audit", ["saturn", "galaxy"], "Standar Audit dalam Praktik")
    one(US, "materi", ["galaxy"], "Tutorial dan Metodologi")

    # 6) sapu nama di 3 situs (lewati toko, bayar, isi script non JSON-LD)
    nf = sweep(FA) + sweep(CA) + sweep(US)
    for site in (FA, CA, US):
        for t in ("llms.txt", "llms-full.txt"):
            sweep_txt(os.path.join(site, t))

    # 7) sitemap + llms FA
    sm = os.path.join(FA, "sitemap.xml")
    h = rd(sm)
    for u in ("/saturn/itgc/", "/audit-ready/sop/", "/saturn/template/"):
        if SITE + u not in h:
            h = h.replace("</urlset>", "<url><loc>%s%s</loc><lastmod>2026-12-16</lastmod></url>\n</urlset>" % (SITE, u))
    wr(sm, h)
    ll = os.path.join(FA, "llms.txt")
    h = rd(ll)
    blk = ("<!--pa16-->\n## Apps by FA Indonesia\n"
           + "".join("- %s (%s): %s%s\n" % (nm(a), a["peran"], SITE, a["hub"]) for a in APPS)
           + "- Modul ITGC (Saturn): %s/saturn/itgc/\n- Template KAP PMPJ, Jam Audit, Budget, Opini (Saturn): %s/saturn/template/\n- Generator SOP dan Sistem Informasi (Jupiter): %s/audit-ready/sop/\n<!--/pa16-->\n" % (SITE, SITE, SITE))
    if "<!--pa16-->" in h:
        h = re.sub(r"<!--pa16-->.*?<!--/pa16-->\n", lambda m: blk, h, flags=re.S)
    else:
        h = h.rstrip("\n") + "\n\n" + blk
    wr(ll, h)
    print("file berubah:", len(CHANGED), "| halaman disapu nama:", nf, "| dry" if DRY else "")


if __name__ == "__main__":
    main()
