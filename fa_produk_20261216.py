# -*- coding: utf-8 -*-
"""FA Indonesia fokus 4 produk unggulan (16 Des 2026).

Bos 16 Des: "Jadi lebih fokus lah. 1 situs punya beberapa produk unggulan, halamannya gak kayak instan dibuatin AI.
Simpel, tapi meaningfull." FA = pendampingan pendanaan, pendampingan audit, aplikasi, + konsultan manajemen
(RS, unit cost, manufaktur, kontraktor). 16 kota dilebur ke halaman produk dan /indonesia-timur/.

Yang dikerjakan (out/faindonesia, idempoten, --dry):
 1. Halaman produk ditulis ulang/baru dari konten fa_content/produk16.py:
    /pendampingan-pendanaan/ (baru), /jasa-pendampingan-audit/, /konsultan-manajemen/ (baru), /apps/, beranda.
 2. Halaman yang tumpang tindih dengan produk di-301 ke produknya (blok PROD16 di worker, dijalankan sebelum LEBUR13),
    termasuk /wilayah/ + 16 kota dan 11 halaman audit kota.
 3. Menu atas jadi Pendanaan, Audit, Manajemen, Apps, Kontak; "Menu Lainnya" di footer jadi daftar ringkas.
 4. Link internal di halaman yang masih tayang diarahkan langsung ke tujuan (tanpa rantai redirect).
 5. sitemap.xml + sitemap-audit.xml + llms.txt disesuaikan.
JALANKAN PALING AKHIR untuk FA (sesudah fa_lebur_20261213.py dan caus_pisah_20261216.py).
--cabut-sabh: buang kotak tenggat SABH (penanda p16-sabh) setelah 2 Jan 2027.
"""
import html as H
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "fa_content"))
import produk16 as C  # noqa: E402

FA = os.path.join(ROOT, "out", "faindonesia")
PAY = os.path.join(ROOT, "shared", "pay")
DRY = "--dry" in sys.argv
CABUT_SABH = "--cabut-sabh" in sys.argv
SITE = "https://faindonesia.co.id"
TODAY = "2026-12-16"

# ------------------------------------------------------------------ redirect
R = {}
for p in ["/konsultan-kredit-bank/", "/konsultan-kredit-distributor-importir/", "/konsultan-persiapan-ipo/",
          "/pendanaan-rumah-sakit/", "/menjual-rumah-sakit/", "/rumah-sakit-dijual/", "/bpr-dijual/", "/jasa-valuasi-usaha/"]:
    R[p] = "/pendampingan-pendanaan/"
KEEP_AUDIT_IND = {"rumah-sakit", "klinik", "kontraktor", "yayasan"}
AUD_IND = sorted(d[len("audit-laporan-keuangan-"):] for d in os.listdir(FA)
                 if d.startswith("audit-laporan-keuangan-") and os.path.isdir(os.path.join(FA, d)))
for k in AUD_IND:
    if k not in KEEP_AUDIT_IND:
        R["/audit-laporan-keuangan-%s/" % k] = "/jasa-pendampingan-audit/"
for p in ["/jasa-audit-laporan-keuangan/", "/akuntan-terdekat/", "/jasa-audit-laporan-keuangan-bpr/",
          "/audit-dana-kampanye/", "/audit-koperasi-desa-merah-putih/", "/laporan-keuangan-audit-sppg/"]:
    R[p] = "/jasa-pendampingan-audit/"
for p in ["/konsultan-rumah-sakit/", "/konsultan-unit-cost-rumah-sakit/", "/konsultan-akreditasi-rumah-sakit/",
          "/konsultan-bpjs-rumah-sakit/", "/konsultan-klinik/", "/konsultan-klinik-bpjs/", "/konsultan-farmasi-rumah-sakit/",
          "/konsultan-simrs/", "/direktur-rumah-sakit/", "/pendampingan-gcg/", "/konsultan-keuangan/", "/cfo-paruh-waktu/",
          "/fractional-cfo/"]:
    R[p] = "/konsultan-manajemen/"
R["/wilayah/"] = "/indonesia-timur/"
W_AUDIT = {"jakarta", "bekasi", "sukabumi"}  # kota WIB ke pendampingan audit; kota lain ikut prefix /wilayah/ ke /indonesia-timur/
for d in W_AUDIT:
    R["/wilayah/%s/" % d] = "/jasa-pendampingan-audit/"
R = {k: v for k, v in R.items() if os.path.isfile(os.path.join(FA, k.strip("/"), "index.html"))}
# prefix: anak halaman yang dialihkan ikut ke tujuan yang sama (kota di /wilayah/ dan /jasa-audit-laporan-keuangan/ lewat sini)
PREFIX = sorted({k for k in R if k.count("/") <= 3}, key=lambda x: (-len(x), x))


def lebur13():
    """Muat fungsi lebur() dari fa_lebur (tanpa menjalankan script): dibaca dari worker yang sudah terpasang."""
    w = open(os.path.join(PAY, "_worker.js"), encoding="utf-8").read()
    m = re.search(r"const LBW = new Set\((.*?)\);\nconst LBD = new Set\((.*?)\);\nconst LBA = new Set\((.*?)\);\nconst LBX = (.*?);\nconst LB_FAM = /\^\\/\((.*?)\)\\/", w, re.S)
    LBW, LBD, LBA = set(json.loads(m.group(1))), set(json.loads(m.group(2))), set(json.loads(m.group(3)))
    fam = re.compile(r"^/(%s)/([^/]+)/(.*)$" % m.group(5))

    def lebur(p):
        if not p.endswith("/"):
            p += "/"
        mm = re.match(r"^/wilayah/([^/]+)/(.*)$", p)
        if mm:
            if mm.group(2):
                return "/wilayah/%s/" % mm.group(1) if mm.group(1) in LBW else "/wilayah/"
            return "/wilayah/" if mm.group(1) in LBD else None
        mm = fam.match(p)
        if mm:
            if mm.group(1) == "jasa-audit-laporan-keuangan" and not mm.group(3) and mm.group(2) in LBA:
                return None
            if mm.group(2) in LBW:
                return "/wilayah/%s/" % mm.group(2)
            return "/%s/" % mm.group(1)
        return None
    return lebur


LEBUR = lebur13()


def tujuan(p):
    """Tujuan akhir redirect untuk path p (tanpa query/hash), atau None."""
    if re.search(r"\.[a-z0-9]{2,5}$", p, re.I):
        return None
    if not p.endswith("/"):
        p += "/"
    t = LEBUR(p)
    b = t or p
    if b in R:
        return R[b]
    for pre in PREFIX:
        if b.startswith(pre):
            return R[pre]
    return t


# ------------------------------------------------------------------ html helpers
E = H.escape


def btn(label, href, cls="solid"):
    ext = href.startswith("http")
    return '<a class="btn %s" href="%s"%s>%s</a>' % (cls, E(href), ' rel="noopener" target="_blank"' if ext else "", E(label))


CSS = """<style id="p16-css">
.p16{--pl:#2c2c2c}.p16 h1,.p16 h2{font-family:var(--fa-serif);font-weight:400;letter-spacing:-.01em}
.p16 h1{font-size:clamp(34px,4.6vw,56px);line-height:1.08;margin:.25em 0 .35em}.p16 h1 em{font-style:italic;color:var(--muted)}
.p16 h2{font-size:clamp(26px,3vw,36px);line-height:1.15;margin:0 0 18px}
.p16 h3{font-size:18px;font-weight:600;margin:0 0 6px;font-family:var(--body);letter-spacing:0}
.p16 .lede{font-size:18px;line-height:1.6;color:var(--muted);max-width:60ch}
.p16 .actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.p16 .btn.solid{background:#fff;color:#111}.p16 .btn.line{color:#fff}
.p16-hero{padding-block:clamp(44px,7vw,88px) clamp(28px,4vw,48px)}
.p16-hero .g{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:clamp(24px,4vw,56px);align-items:center}
.p16-hero figure{margin:0}.p16-hero figure img{width:100%;aspect-ratio:4/3;object-fit:cover;border:1px solid var(--line);filter:grayscale(.25) contrast(1.05)}
.p16-hero figcaption{font-size:13px;color:var(--muted);margin-top:8px}
.p16 section.s{padding-block:clamp(32px,5vw,56px);border-top:1px solid var(--line)}
.p16 .note{font-size:14px;color:var(--muted);margin-top:14px}
.p16-sabh{border:1px solid #5a4a1a;background:linear-gradient(120deg,#231d0c,#171717 70%);padding:16px 18px;font-size:15px;line-height:1.55;margin-top:28px;max-width:860px}
.p16-sabh b{color:#E9B949}
.p16-g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.p16-g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.p16-g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.p16-c{border:1px solid var(--line);padding:20px;background:linear-gradient(160deg,#1e1e1e,#171717)}
.p16-c p{color:var(--muted);font-size:15px;line-height:1.6;margin:0}.p16-c p+p{margin-top:10px}
.p16-c .k{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.p16-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;counter-reset:s}
.p16-steps li{position:relative;padding:22px 20px 20px;border-top:2px solid #fff;counter-increment:s}
.p16-steps li+li{border-left:1px solid var(--line)}
.p16-steps li:before{content:"0" counter(s);font-family:var(--fa-serif);font-size:34px;line-height:1;display:block;margin-bottom:12px}
.p16-steps .t{display:inline-block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);border:1px solid var(--line);padding:2px 8px;margin-bottom:10px}
.p16-steps p{color:var(--muted);font-size:15px;line-height:1.6;margin:0}
.p16-ul{list-style:none;margin:0;padding:0}.p16-ul li{padding:10px 0 10px 26px;border-bottom:1px solid var(--line);position:relative;line-height:1.5}
.p16-ul li:before{content:"";position:absolute;left:2px;top:18px;width:12px;height:1px;background:#fff}
.p16-ul.x li:before{width:8px;height:8px;border:1px solid var(--muted);background:none;top:16px}
.p16-case{border-left:2px solid #fff;padding:4px 0 4px 18px}.p16-case b{display:block;margin-bottom:6px}.p16-case p{color:var(--muted);margin:0;line-height:1.6;font-size:15px}
.p16-tools{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.p16-tools a{display:block;padding:16px;border:1px solid var(--line);text-decoration:none}.p16-tools a:hover{border-color:#fff}
.p16-tools b{display:block;margin-bottom:4px}.p16-tools span{font-size:14px;color:var(--muted);line-height:1.5}
.p16-faq details{border-bottom:1px solid var(--line)}.p16-faq summary{cursor:pointer;padding:16px 28px 16px 0;font-weight:600;list-style:none;position:relative}
.p16-faq summary::-webkit-details-marker{display:none}.p16-faq summary:after{content:"+";position:absolute;right:4px;top:14px;font-size:20px;color:var(--muted)}
.p16-faq details[open] summary:after{content:"\\2212"}.p16-faq details p{color:var(--muted);margin:0 0 18px;line-height:1.65;max-width:75ch}
.p16-end{margin-block:clamp(36px,5vw,64px);padding:clamp(28px,4vw,44px);border:1px solid var(--line);background:linear-gradient(135deg,#232323,#141414)}
.p16-end p{color:var(--muted);max-width:60ch;margin:0 0 20px;line-height:1.6}
.p16-pihak{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;border:1px solid var(--line)}
.p16-pihak div{padding:20px}.p16-pihak div+div{border-left:1px solid var(--line)}.p16-pihak div.fa{background:#222}
.p16-pihak p{color:var(--muted);font-size:15px;line-height:1.55;margin:0}
.p16-tag{display:flex;flex-wrap:wrap;gap:8px}.p16-tag a{border:1px solid var(--line);padding:8px 14px;text-decoration:none;font-size:14px;border-radius:999px}.p16-tag a:hover{border-color:#fff}
.p16-tim{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.p16-tim a{display:grid;grid-template-columns:64px minmax(0,1fr);gap:14px;align-items:center;text-decoration:none;border:1px solid var(--line);padding:14px}
.p16-tim img{width:64px;height:80px;object-fit:cover;object-position:center 20%}.p16-tim b{display:block;font-size:15px}.p16-tim span{font-size:14px;color:var(--muted);line-height:1.45}
.p16-app{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(18px,3vw,36px);align-items:center;padding-block:28px;border-top:1px solid var(--line)}
.p16-app img{width:100%;height:auto;border:1px solid var(--line)}.p16-app .k{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.p16-app h3{font-family:var(--fa-serif);font-weight:400;font-size:30px;margin:4px 0 10px}.p16-app p{color:var(--muted);line-height:1.6;margin:0 0 10px}
.p16-flow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;align-items:stretch}
.p16-flow div{padding:18px;border:1px solid var(--line);position:relative}.p16-flow div+div{border-left:0}
.p16-flow div+div:before{content:"";position:absolute;left:-7px;top:50%;width:12px;height:12px;border-top:1px solid #fff;border-right:1px solid #fff;transform:translateY(-50%) rotate(45deg);background:#171717}
.p16-flow b{display:block}.p16-flow span{font-size:14px;color:var(--muted)}
.p16-prod{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.p16-prod a{display:block;text-decoration:none;border:1px solid var(--line);padding:clamp(20px,3vw,30px);background:linear-gradient(160deg,#1f1f1f,#151515);transition:border-color .2s}
.p16-prod a:hover{border-color:#fff}.p16-prod .n{font-family:var(--fa-serif);font-size:15px;color:var(--muted)}
.p16-prod h3{font-family:var(--fa-serif);font-weight:400;font-size:clamp(24px,2.6vw,32px);margin:6px 0 8px}
.p16-prod p{color:var(--muted);margin:0 0 14px;line-height:1.55}.p16-prod ul{margin:0 0 16px;padding:0;list-style:none}
.p16-prod li{font-size:15px;padding:6px 0;border-top:1px solid var(--line)}.p16-prod .go{font-size:14px;font-weight:600}
.p16-fakta{margin-top:40px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}.p16-fakta b{font-family:var(--fa-serif);font-weight:400;font-size:clamp(28px,3vw,40px);display:block}.p16-fakta span{color:var(--muted);font-size:14px}
.p16-more summary{cursor:pointer;display:inline-block;border:1px solid var(--line);border-radius:999px;padding:8px 16px;font-size:14px;margin-bottom:14px}.p16-more summary:hover{border-color:#fff}.p16-tbl{overflow-x:auto}.p16-tbl table{width:100%;border-collapse:collapse;font-size:15px;min-width:520px}.p16-tbl th{text-align:left;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:600;padding:10px 12px 10px 0;border-bottom:1px solid rgba(255,255,255,.5)}.p16-tbl td{padding:10px 12px 10px 0;border-bottom:1px solid var(--line);vertical-align:top}
@media(max-width:900px){.p16-hero .g,.p16-g4,.p16-g3,.p16-pihak,.p16-steps,.p16-tools,.p16-tim,.p16-app,.p16-prod,.p16-flow{grid-template-columns:minmax(0,1fr)}
.p16-steps li+li,.p16-pihak div+div{border-left:0;border-top:1px solid var(--line)}.p16-steps li+li{border-top:2px solid #fff}
.p16-flow div+div{border-left:1px solid var(--line);border-top:0}.p16-flow div+div:before{left:50%;top:-7px;transform:translateX(-50%) rotate(135deg)}
.p16-fakta,.p16-g2{grid-template-columns:repeat(2,minmax(0,1fr))}.p16-hero figure img{aspect-ratio:16/10}}
@media(max-width:520px){.p16-g2{grid-template-columns:minmax(0,1fr)}}
</style>"""


def hero(d, photo=True):
    ph = ""
    if photo and d.get("photo"):
        src, w, h, alt = d["photo"]
        ph = '<figure><img src="%s" width="%d" height="%d" alt="%s" decoding="async" fetchpriority="high"/><figcaption>%s</figcaption></figure>' % (src, w, h, E(alt), E(alt))
    sabh = ""
    if d.get("sabh") and not CABUT_SABH:
        sabh = '<!--p16-sabh--><div class="p16-sabh"><b>Desember 2026.</b> %s</div><!--/p16-sabh-->' % E(d["sabh"])
    a1, a2 = d["cta1"], d["cta2"]
    inner = ('<p class="eyebrow">%s</p><h1>%s</h1><p class="lede">%s</p><div class="actions">%s%s</div>%s'
             % (E(d["eyebrow"]), E(d["h1"]), E(d["lede"]), btn(a1[0], a1[1], "solid"), btn(a2[0], a2[1], "line"), sabh))
    if ph:
        inner = '<div class="g"><div>%s</div>%s</div>' % (inner, ph)
    return '<section class="p16-hero"><div class="wrap">%s</div></section>' % inner


def sec(h2, body, sid=None):
    return '<section class="s"%s><div class="wrap"><h2>%s</h2>%s</div></section>' % (' id="%s"' % sid if sid else "", E(h2), body)


def steps(lst):
    return '<ol class="p16-steps">%s</ol>' % "".join(
        '<li><span class="t">%s</span><h3>%s</h3><p>%s</p></li>' % (E(t), E(h), E(p)) for h, t, p in lst)


def ul(items, cls=""):
    return '<ul class="p16-ul %s">%s</ul>' % (cls, "".join("<li>%s</li>" % E(x) for x in items))


def cases(d):
    return '<div class="p16-g3">%s</div><p class="note">%s</p>' % (
        "".join('<div class="p16-case"><b>%s</b><p>%s</p></div>' % (E(a), E(b)) for a, b in d["cases"]), E(d["cases_note"]))


def terima(d):
    return ('<div class="p16-g2"><div><h3>Yang Anda Terima</h3>%s</div><div><h3>Yang Perlu Anda Siapkan</h3>%s</div></div>'
            % (ul(d["terima"]), ul(d["siapkan"], "x")))


def tools(lst):
    return '<div class="p16-tools">%s</div>' % "".join(
        '<a href="%s"><b>%s</b><span>%s</span></a>' % (u, E(n), E(s)) for u, n, s in lst)


def faq(lst):
    return '<div class="p16-faq">%s</div>' % "".join(
        "<details><summary>%s</summary><p>%s</p></details>" % (E(q), E(a)) for q, a in lst)


def end(d):
    a = d["end_cta"]
    return '<div class="wrap"><div class="p16-end"><h2>%s</h2><p>%s</p>%s</div></div>' % (E(d["end_h"]), E(d["end_p"]), btn(a[0], a[1], "solid"))


def batas(lst):
    return ul(lst, "x")


def main_pendanaan(d):
    j = '<div class="p16-g4">%s</div>' % "".join('<div class="p16-c"><h3>%s</h3><p>%s</p></div>' % (E(a), E(b)) for a, b in d["jalur"])
    return "".join([hero(d), sec(d["jalur_h"], j, "jalur"), sec("Cara Kerjanya", steps(d["steps"]), "alur"),
                    sec(d["cases_h"], cases(d), "contoh"), sec("Yang Anda Terima dan Siapkan", terima(d), "terima"),
                    sec("Batas yang Kami Jaga", batas(d["batas"]), "batas"), sec(d["tools_h"], tools(d["tools"]), "alat"),
                    sec("Pertanyaan Umum", faq(d["faq"]), "faq"), end(d)])


def portofolio_audit():
    """Ambil tabel anonim klien audit (blok pf13, 13 Des) dari halaman lama, bila ada."""
    try:
        h = open(os.path.join(FA, "jasa-pendampingan-audit", "index.html"), encoding="utf-8").read()
    except OSError:
        return ""
    m = re.search(r"<table[^>]*>.*?</table>", h[h.find("Sebagian Klien Audit"):] if "Sebagian Klien Audit" in h else "", re.S)
    return m.group(0) if m else ""


PF_CACHE = os.path.join(ROOT, "fa_content", "produk16_pf_table.html")


def main_audit(d):
    pih = '<div class="p16-pihak">%s</div><p class="note">%s</p>' % ("".join(
        '<div%s><h3>%s</h3><p>%s</p></div>' % (' class="fa"' if a == "FA Indonesia" else "", E(a), E(b)) for a, b in d["pihak"]), E(d["pihak_note"]))
    w = '%s<p class="note"><a href="%s">%s</a></p>' % (ul(d["wajib"]), d["wajib_link"][0], E(d["wajib_link"][1]))
    sk = '<div class="p16-tag">%s</div>' % "".join('<a href="%s">%s</a>' % (u, E(n)) for u, n in d["sektor"])
    tbl = open(PF_CACHE, encoding="utf-8").read() if os.path.exists(PF_CACHE) else ""
    pf = ('<p style="color:var(--muted);max-width:70ch;margin:0 0 16px">Penugasan audit laporan keuangan KAP DHN &amp; Rekan sepanjang 2026, '
          'anonim: hanya jenis usaha, jumlah, dan wilayah. Ditambah lebih dari 15 perusahaan swasta lain, totalnya lebih dari 60 klien. '
          'Audit dan opini sepenuhnya milik KAP; FA Indonesia mendampingi sisi perusahaan.</p><details class="p16-more"><summary>Lihat rincian per jenis usaha</summary><div class="p16-tbl">%s</div></details>' % tbl) if tbl else ""
    return "".join([hero(d, photo=False), sec(d["pihak_h"], pih, "peran"), sec("Cara Kerjanya", steps(d["steps"]), "alur"),
                    sec(d["wajib_h"], w, "wajib-audit"), sec(d["sektor_h"], sk, "sektor"),
                    sec("Yang Anda Terima dan Siapkan", terima(d), "terima"),
                    sec("Pengalaman Audit 2026", pf, "pengalaman") if pf else "",
                    sec("Batas yang Kami Jaga", batas(d["batas"]), "batas"), sec("Pertanyaan Umum", faq(d["faq"]), "faq"), end(d)])


def main_manajemen(d):
    sk = '<div class="p16-g2">%s</div>' % "".join(
        '<div class="p16-c"><h3>%s</h3><p><span class="k">Masalah</span><br/>%s</p><p><span class="k">Yang kami kerjakan</span><br/>%s</p></div>'
        % (E(a), E(b), E(c)) for a, b, c in d["sektor"])
    jg = '<div class="p16-g3">%s</div>' % "".join(
        '<div class="p16-c"><h3>%s</h3><p>%s</p>%s</div>' % (E(a), E(b), '<p><a href="%s">Selengkapnya</a></p>' % u if u else "") for a, b, u in d["juga"])
    tim = '<div class="p16-tim">%s</div>' % "".join(
        '<a href="%s"><img src="%s" alt="%s" width="64" height="80" loading="lazy"/><div><b>%s</b><span>%s</span></div></a>' % (u, s, E(n), E(n), E(r)) for s, n, r, u in d["tim"])
    return "".join([hero(d), sec(d["sektor_h"], sk, "sektor"), sec("Cara Kerjanya", steps(d["steps"]), "alur"),
                    sec(d["juga_h"], jg, "juga"), sec(d["tim_h"], tim, "tim"), sec(d["cases_h"], cases(d), "contoh"),
                    sec(d["tools_h"], tools(d["tools"]), "alat"), sec("Pertanyaan Umum", faq(d["faq"]), "faq"), end(d)])


def main_apps(d):
    apps = "".join(
        '<div class="p16-app"><div><p class="k">%s</p><h3>%s</h3><p><b style="color:#fff">Untuk:</b> %s</p><p>%s</p><div class="p16-tag">%s</div>'
        '<div class="actions" style="margin-top:16px">%s</div></div><a href="%s"><img src="%s" width="%d" height="%d" alt="Tampilan %s dengan data contoh" loading="lazy" decoding="async"/></a></div>'
        % (E(k), E(n), E(u), E(r), "".join('<a href="%s">%s</a>' % (x, E(y)) for x, y in links), btn("Buka " + n, href, "line"), href, img, w, h, E(n))
        for n, k, u, r, img, w, h, href, links in d["apps"])
    fl = '<div class="p16-flow">%s</div>' % "".join('<div><b>%s</b><span>%s</span></div>' % (E(a), E(b)) for a, b in d["alur"])
    hg = []
    for t, items in d["harga"]:
        li = "".join("<li>%s</li>" % (E(x) if isinstance(x, str) else '<a href="%s">%s</a>' % (x[1], E(x[0]))) for x in items)
        hg.append('<div class="p16-c"><h3>%s</h3><ul class="p16-ul">%s</ul></div>' % (E(t), li))
    return "".join([hero(d, photo=False), sec("Empat Aplikasi", apps + '<p class="note">Tampilan memakai data contoh, bukan data klien.</p>', "aplikasi"),
                    sec(d["alur_h"], fl, "alur"), sec(d["harga_h"], '<div class="p16-g3">%s</div>' % "".join(hg), "mulai"),
                    sec("Pertanyaan Umum", faq(d["faq"]), "faq"), end(d)])


def main_beranda(d, hero_html):
    pr = '<div class="p16-prod">%s</div>' % "".join(
        '<a href="%s"><span class="n">%s</span><h3>%s</h3><p>%s</p><ul>%s</ul><span class="go">Pelajari %s</span></a>'
        % (u, n, E(t), E(s), "".join("<li>%s</li>" % E(x) for x in b), E(t)) for n, t, u, s, b in d["produk"])
    pp = '<div class="p16-g3">%s</div>' % "".join('<div class="p16-c"><h3>%s</h3><p>%s</p></div>' % (E(a), E(b)) for a, b in d["prinsip"])
    fk = '<div class="p16-fakta">%s</div><p class="note"><a href="/layanan/">Rekam jejak dan galeri penugasan</a> · <a href="/mitra-kap-kja/">Tim dan izin praktik</a></p>' % "".join(
        '<div><b>%s</b><span>%s</span></div>' % (E(a), E(b)) for a, b in d["fakta"])
    return hero_html + sec("Yang Kami Kerjakan", pr, "produk") + sec(d["prinsip_h"], pp + fk, "cara-kerja") + end(d)


# ------------------------------------------------------------------ JSON-LD
def ld_service(d, name):
    url = SITE + d["path"]
    g = [{"@type": "Service", "@id": url + "#service", "name": name, "url": url, "description": d["desc"],
          "provider": {"@id": SITE + "/#organization"}, "areaServed": {"@type": "Country", "name": "Indonesia"}},
         {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
             {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]},
         {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Beranda", "item": SITE + "/"},
             {"@type": "ListItem", "position": 2, "name": name, "item": url}]}]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)


# ------------------------------------------------------------------ page assembly
NAV = ('<nav aria-label="Navigasi utama" class="links"> <a href="/pendampingan-pendanaan/">Pendanaan</a> '
       '<a href="/jasa-pendampingan-audit/">Audit</a> <a href="/konsultan-manajemen/">Manajemen</a> '
       '<a data-i18n="kapp" href="/apps/">Apps</a> <a data-i18n="k321" href="https://wa.me/6282245260121" rel="noopener" target="_blank">Kontak</a> </nav>')
NAV_RE = re.compile(r'<nav aria-label="Navigasi utama" class="links">.*?</nav>', re.S)
FT_LINKS = [("/pendampingan-pendanaan/", "Pendampingan Pendanaan"), ("/jasa-pendampingan-audit/", "Pendampingan Audit"),
            ("/konsultan-manajemen/", "Konsultan Manajemen"), ("/apps/", "FA Apps"), ("/layanan/", "Rekam Jejak dan Galeri"),
            ("/mitra-kap-kja/", "Tim dan Izin"), ("/kap-dhn/", "KAP DHN &amp; Rekan"), ("/kja-farhani/", "KJA Farhani K.N."),
            ("/laporan-keuangan-sabh/", "Laporan Tahunan PT di SABH"), ("/indonesia-timur/", "Indonesia Tengah dan Timur"),
            ("/metode/", "Metode Kerja"), ("/artikel/", "Artikel"), ("/ananta-w-sasongko/", "Dr. (C) Ananta W. Sasongko, CPA")]
FT = '<details class="ft-more"><summary>Menu Lainnya</summary><ul class="ents flinks">%s</ul></details>' % "".join(
    '<li><a href="%s">%s</a></li>' % (u, n) for u, n in FT_LINKS)
FT_RE = re.compile(r'<details class="ft-more">.*?</details>', re.S)


def set_head(h, d, ld=None):
    t, ds, url = E(d["title"]), E(d["desc"]), SITE + d.get("path", "/")
    h = re.sub(r"<title>.*?</title>", "<title>%s</title>" % t, h, count=1, flags=re.S)
    h = re.sub(r'<meta content="[^"]*" name="description"/>', '<meta content="%s" name="description"/>' % ds, h, count=1)
    h = re.sub(r'<link href="[^"]*" rel="canonical"/>', '<link href="%s" rel="canonical"/>' % url, h, count=1)
    h = re.sub(r'<meta content="[^"]*" property="og:title"/>', '<meta content="%s" property="og:title"/>' % t, h, count=1)
    h = re.sub(r'<meta content="[^"]*" property="og:description"/>', '<meta content="%s" property="og:description"/>' % ds, h, count=1)
    h = re.sub(r'<meta content="[^"]*" property="og:url"/>', '<meta content="%s" property="og:url"/>' % url, h, count=1)
    h = re.sub(r'<meta content="[^"]*" name="robots"/>', '<meta content="index,follow,max-image-preview:large" name="robots"/>', h, count=1)
    if d.get("og"):
        h = re.sub(r'<meta content="[^"]*" property="og:image"/>', '<meta content="%s%s" property="og:image"/>' % (SITE, d["og"]), h, count=1)
        h = re.sub(r'<meta content="[^"]*" name="twitter:image"/>', '<meta content="%s%s" name="twitter:image"/>' % (SITE, d["og"]), h, count=1)
    for k in ("twitter:title", "twitter:description"):
        v = t if k.endswith("title") else ds
        h = re.sub(r'<meta content="[^"]*" name="%s"/>' % k, '<meta content="%s" name="%s"/>' % (v, k), h, count=1)
    if ld is not None:
        hd, rest = h[:h.find("<body")], h[h.find("<body"):]
        hd = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", hd, flags=re.S)
        hd = hd.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % ld, 1)
        h = hd + rest
    return h


def build(base_html, d, main_html, ld):
    h = set_head(base_html, d, ld)
    i, j = h.find("<main"), h.find("<footer")
    assert i > 0 and j > i
    return h[:i] + '<main id="top" class="p16" data-p16="1">' + CSS + main_html + "</main>\n" + h[j:]


# ------------------------------------------------------------------ jalankan
def rd(p):
    return open(os.path.join(FA, p), encoding="utf-8").read()


def wr(p, s):
    fp = os.path.join(FA, p)
    old = open(fp, encoding="utf-8").read() if os.path.exists(fp) else None
    if old == s:
        return False
    if not DRY:
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, "w", encoding="utf-8").write(s)
    return True


changed = []
# simpan tabel portofolio audit sekali (halaman lama ditimpa setelah ini)
if not os.path.exists(PF_CACHE):
    t = portofolio_audit()
    if t and not DRY:
        open(PF_CACHE, "w", encoding="utf-8").write(t)

TPL = rd("metode/index.html")
PAGES = [(C.PENDANAAN, main_pendanaan, "Pendampingan Pendanaan", "pendampingan-pendanaan/index.html"),
         (C.AUDIT, main_audit, "Pendampingan Audit", "jasa-pendampingan-audit/index.html"),
         (C.MANAJEMEN, main_manajemen, "Konsultan Manajemen", "konsultan-manajemen/index.html"),
         (C.APPS, main_apps, "FA Apps", "apps/index.html")]
for d, fn, name, fp in PAGES:
    if wr(fp, build(TPL, d, fn(d), ld_service(d, name))):
        changed.append(d["path"])

# beranda: head sendiri (JSON-LD organisasi tetap), hero foto tetap, isi diganti
home = rd("index.html")
if 'data-p16="1"' in home:
    hero_html = re.search(r"<!--p16-hero-->.*?<!--/p16-hero-->", home, re.S).group(0)
else:
    hs = re.search(r'<section class="hero">.*?</section>', home, re.S).group(0)
    hs = re.sub(r"<h1[^>]*>.*?</h1>", "<h1>%s</h1>" % C.BERANDA["h1"], hs, count=1, flags=re.S)
    hs = re.sub(r'<p class="lede"[^>]*>.*?</p>', '<p class="lede">%s</p>' % E(C.BERANDA["lede"]), hs, count=1, flags=re.S)
    hs = re.sub(r'<div class="actions">.*?</div>', '<div class="actions">%s%s</div>' % (
        btn("Chat Ananta, CPA", C.wa("Halo, saya ingin konsultasi soal usaha saya."), "red"), btn("Lihat Layanan", "#produk", "line")), hs, count=1, flags=re.S)
    hs = re.sub(r'<p class="hk"[^>]*>.*?</p>', '<p class="hk">Pendanaan · Audit · Manajemen · Apps</p>', hs, count=1, flags=re.S)
    hero_html = "<!--p16-hero-->" + hs + "<!--/p16-hero-->"
bd = dict(C.BERANDA, path="/", og=None)
hh = set_head(home, bd)
i, j = hh.find("<main"), hh.find("<footer")
hh = hh[:i] + '<main id="top" class="p16" data-p16="1">' + CSS + main_beranda(C.BERANDA, hero_html) + "</main>\n" + hh[j:]
if wr("index.html", hh):
    changed.append("/")
print("halaman produk/beranda berubah:", changed)

# ------------------------------------------------------------------ worker + routes
JS = """/* PROD16:start (fa_produk_20261216.py; jangan diedit manual) */
const P16 = %s;
const P16P = %s;
function prod16(p) {
  if (/\\.[a-z0-9]{2,5}$/i.test(p)) return null;
  if (!p.endsWith("/")) p += "/";
  const t = lebur(p); const b = (t || p).split("#")[0];
  if (P16[b]) return P16[b];
  for (const x of P16P) if (b.startsWith(x)) return P16[x];
  return null;
}
/* PROD16:end */
""" % (json.dumps(R, sort_keys=True), json.dumps(PREFIX))
HOOK = '    const pr16 = prod16(url.pathname); if (pr16) return new Response(null, { status: 301, headers: { location: pr16, "cache-control": "public, max-age=3600" } }); /* PROD16:hook */\n'
wp = os.path.join(PAY, "_worker.js")
w = open(wp, encoding="utf-8").read()
w2 = re.sub(r"/\* PROD16:start.*?/\* PROD16:end \*/\n", "", w, flags=re.S)
w2 = re.sub(r"[^\n]*/\* PROD16:hook \*/\n", "", w2)
w2 = w2.replace("export default {", JS + "export default {", 1)
w2 = w2.replace("    const url = new URL(req.url);\n", "    const url = new URL(req.url);\n" + HOOK, 1)
assert "PROD16:hook" in w2 and "LEBUR13:hook" in w2 and w2.index("PROD16:hook") < w2.index("LEBUR13:hook")

rp = os.path.join(PAY, "_routes.json")
r = json.load(open(rp, encoding="utf-8"))
inc = list(r["include"])


def routed(p):
    for x in inc:
        if x.endswith("/*") and (p.startswith(x[:-1]) or p == x[:-2] + "/"):
            return True
        if x == p:
            return True
    return False


for p in sorted(R):
    if not routed(p):
        inc.append(p.rstrip("/") + "/*")
assert len(inc) <= 100, len(inc)
r2s = json.dumps(dict(r, include=inc), indent=2) + "\n"
print("redirect PROD16:", len(R), "| routes include:", len(inc), "| worker berubah:", w2 != w)
if not DRY:
    open(wp, "w", encoding="utf-8").write(w2)
    open(rp, "w", encoding="utf-8").write(r2s)
    for f in ("_worker.js", "_routes.json"):
        open(os.path.join(FA, f), "w", encoding="utf-8").write(open(os.path.join(PAY, f), encoding="utf-8").read())

# ------------------------------------------------------------------ nav, footer, link di semua halaman yang tayang
HREF = re.compile(r'(<a\b[^>]*?)\s+href="((?:https://faindonesia\.co\.id)?/[^"]*)"')
n_file = n_link = n_lepas = 0
for dpath, _, fs in os.walk(FA):
    for f in fs:
        if not f.endswith(".html"):
            continue
        fp = os.path.join(dpath, f)
        rel = os.path.relpath(fp, FA).replace(os.sep, "/")
        page = "/" + rel[:-len("index.html")] if rel.endswith("index.html") else "/" + rel
        if tujuan(page) and f == "index.html":
            continue  # halaman yang dialihkan tidak pernah tayang
        h = open(fp, encoding="utf-8", errors="ignore").read()
        h2 = NAV_RE.sub(NAV, h, count=1)
        h2 = FT_RE.sub(FT, h2, count=1)
        cnt = [0, 0]

        def sub(m, page=page, cnt=cnt):
            raw = m.group(2)
            u = raw[len(SITE):] if raw.startswith("https://") else raw
            if u.startswith("//"):
                return m.group(0)
            parts = re.split(r"([?#])", u, maxsplit=1)
            t = tujuan(parts[0])
            if not t:
                return m.group(0)
            if t == page:
                cnt[1] += 1
                return m.group(1)
            cnt[0] += 1
            return '%s href="%s"' % (m.group(1), t)

        h2 = HREF.sub(sub, h2)
        if h2 != h:
            n_file += 1; n_link += cnt[0]; n_lepas += cnt[1]
            if not DRY:
                open(fp, "w", encoding="utf-8").write(h2)
print("file html diubah (menu/footer/link):", n_file, "| link diarahkan:", n_link, "| link dilepas:", n_lepas)

# ------------------------------------------------------------------ sitemap
for sm in ("sitemap.xml", "sitemap-audit.xml"):
    fp = os.path.join(FA, sm)
    if not os.path.exists(fp):
        continue
    s = open(fp, encoding="utf-8").read()
    urls = re.findall(r"<url>.*?</url>", s, re.S)
    keep = []
    for u in urls:
        loc = re.search(r"<loc>(.*?)</loc>", u).group(1)
        if tujuan(loc[len(SITE):] or "/"):
            continue
        if loc[len(SITE):] in ("/", "/jasa-pendampingan-audit/", "/apps/"):
            u = re.sub(r"<lastmod>.*?</lastmod>", "<lastmod>%s</lastmod>" % TODAY, u)
        keep.append(u)
    if sm == "sitemap.xml":
        have = {re.search(r"<loc>(.*?)</loc>", u).group(1) for u in keep}
        for p in ("/pendampingan-pendanaan/", "/konsultan-manajemen/"):
            if SITE + p not in have:
                keep.insert(1, "<url><loc>%s%s</loc><lastmod>%s</lastmod></url>" % (SITE, p, TODAY))
    s2 = s[:s.find("<url>")] + "\n".join(keep) + "\n</urlset>\n" if keep else s
    if s2 != s:
        print(sm, ":", len(urls), "->", len(keep))
        if not DRY:
            open(fp, "w", encoding="utf-8").write(s2)

# ------------------------------------------------------------------ llms.txt
lp = os.path.join(FA, "llms.txt")
if os.path.exists(lp):
    s = open(lp, encoding="utf-8").read()
    s2 = re.sub(r"\n?<!--p16-->.*?<!--/p16-->\n?", "\n", s, flags=re.S)

    def lsub(m):
        t = tujuan(m.group(1))
        return SITE + t if t else m.group(0)
    s2 = re.sub(r"https://faindonesia\.co\.id(/[^\s)\]\"']*)", lsub, s2)
    blk = ("<!--p16-->\n## Produk Unggulan FA Indonesia\n"
           "- Pendampingan Pendanaan: %s/pendampingan-pendanaan/ (kredit bank, sindikasi, investor, jual atau beli usaha)\n"
           "- Pendampingan Audit: %s/jasa-pendampingan-audit/ (data dirapikan, LK disusun penyusun berizin, audit oleh KAP terdaftar OJK; penyusun dan auditor pihak berbeda)\n"
           "- Konsultan Manajemen: %s/konsultan-manajemen/ (unit cost rumah sakit dan klinik, harga pokok manufaktur, biaya proyek kontraktor, CFO paruh waktu)\n"
           "- FA Apps: %s/apps/ (FA Jupiter, FA Saturn, FA Venus, FA Galaxy)\n<!--/p16-->\n") % (SITE, SITE, SITE, SITE)
    lines = s2.split("\n", 2)
    s2 = (lines[0] + "\n" + (lines[1] + "\n" if len(lines) > 1 else "") + "\n" + blk + (lines[2] if len(lines) > 2 else "")).replace("\n\n\n", "\n\n")
    if s2 != s:
        print("llms.txt diubah")
        if not DRY:
            open(lp, "w", encoding="utf-8").write(s2)
print("selesai%s" % (" (dry run)" if DRY else ""))
