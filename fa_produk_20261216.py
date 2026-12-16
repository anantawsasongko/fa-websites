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


ICON = {
    "bank": '<path d="M3 10h18M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18M12 3l9 5H3z"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "trend": '<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
    "hand": '<path d="M7 11l3-3 4 1 3-3 4 4-6 6-3-1-2 2-5-5z"/><path d="M3 13l4 4"/>',
    "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "file": '<path d="M6 3h9l5 5v13H6z"/><path d="M9 12h7M9 16h5"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 6h.01M4 12h.01M4 18h.01"/>',
    "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14a5 5 0 0 1 5 6"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    "hospital": '<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>',
    "factory": '<path d="M3 21V10l6 4V10l6 4V6l6 4v11z"/>',
    "crane": '<path d="M5 21V4l14 3M5 7h14M17 7v5"/><path d="M15 12h4v3h-4z"/><path d="M3 21h8"/>',
    "truck": '<path d="M3 6h11v10H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
    "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M12 12h2M16 12h.01M8 16h2M12 16h2M16 16h.01"/>',
    "check": '<path d="M5 12l5 5 9-10"/>',
}


def ic(name, cls="ic"):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, ICON.get(name, ICON["check"]))


CSS = """<style id="p16-css">
.p16 h1,.p16 h2{font-family:var(--fa-serif);font-weight:400;letter-spacing:-.01em}
.p16 h2{font-size:clamp(26px,3vw,38px);line-height:1.12;margin:0 0 22px}
.p16 h3{font-size:17px;font-weight:600;margin:0 0 4px;font-family:var(--body)}
.p16 .actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.p16 .btn.solid{background:#fff;color:#111}.p16 .btn.line{color:#fff}
.p16 svg.ic{width:30px;height:30px;fill:none;stroke:currentColor;stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round}
.p16 section.s{padding-block:clamp(36px,5vw,64px);border-top:1px solid var(--line)}
.p16 .note{font-size:13px;color:var(--muted);margin-top:14px}
.p16-poster{position:relative;min-height:clamp(460px,72vh,640px);display:flex;align-items:flex-end;overflow:hidden;background:#0d0d0d}
.p16-poster>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.15) brightness(.8);transform:scale(1.06);animation:p16zoom 14s ease-out forwards}
.p16-poster:after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(10,10,10,.96) 0%,rgba(10,10,10,.82) 38%,rgba(10,10,10,.25) 75%,rgba(10,10,10,.5) 100%),linear-gradient(0deg,#171717 0%,rgba(23,23,23,0) 35%)}
.p16-poster .wrap{position:relative;z-index:1;padding-block:clamp(48px,8vw,96px);width:100%}
.p16-poster .eyebrow{color:#cfcfcf}.p16-poster h1{font-size:clamp(36px,5.4vw,68px);line-height:1.04;margin:.2em 0 .3em;max-width:16ch}
.p16-poster .lede{font-size:clamp(17px,1.6vw,20px);color:#d8d8d8;max-width:46ch;line-height:1.5}
.p16-poster .p16-dl{display:inline-block;margin-top:22px;border:1px solid #6a5a24;background:rgba(40,32,10,.7);color:#E9B949;padding:8px 14px;font-size:14px;max-width:62ch;line-height:1.5}
@keyframes p16zoom{to{transform:scale(1)}}
.p16-ics{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.p16-ics>div{border:1px solid var(--line);padding:22px 18px;background:linear-gradient(160deg,#1f1f1f,#151515)}
.p16-ics b{display:block;font-family:var(--fa-serif);font-weight:400;font-size:22px;margin:14px 0 4px;line-height:1.15}.p16-ics span{color:var(--muted);font-size:14px;line-height:1.45}
.p16-flow4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));position:relative;counter-reset:f}
.p16-flow4:before{content:"";position:absolute;left:12%;right:12%;top:34px;height:1px;background:#fff;transform-origin:left;transform:scaleX(0);transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}
.p16-flow4.on:before{transform:scaleX(1)}
.p16-flow4>div{text-align:center;padding:0 10px;position:relative;counter-increment:f}
.p16-flow4 i{display:flex;align-items:center;justify-content:center;width:68px;height:68px;margin:0 auto 14px;border:1px solid #fff;border-radius:50%;background:#171717;font-style:normal;font-family:var(--fa-serif);font-size:26px;position:relative}
.p16-flow4 i:before{content:counter(f,decimal-leading-zero)}
.p16-flow4 b{display:block;font-size:16px}.p16-flow4 span{display:inline-block;margin-top:6px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);border:1px solid var(--line);padding:2px 8px}
.p16-more{margin-top:20px}.p16-more>summary{cursor:pointer;display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);border-radius:999px;padding:7px 15px;font-size:13px;color:var(--muted);list-style:none}
.p16-more>summary::-webkit-details-marker{display:none}.p16-more>summary:after{content:"+";font-size:16px}.p16-more[open]>summary:after{content:"\\2212"}
.p16-more>summary:hover{border-color:#fff;color:#fff}
.p16-more .in{margin-top:16px;color:var(--muted);font-size:15px;line-height:1.65;max-width:80ch}.p16-more .in p{margin:0 0 10px}.p16-more .in b{color:#fff}
.p16-nums{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.p16-nums.n3{grid-template-columns:repeat(3,minmax(0,1fr))}
.p16-nums>div{border-top:2px solid #fff;padding-top:14px}
.p16-nums b{display:block;font-family:var(--fa-serif);font-weight:400;font-size:clamp(34px,4vw,52px);line-height:1}.p16-nums span{display:block;color:var(--muted);font-size:14px;margin-top:8px;line-height:1.4}
.p16-t{width:100%;border-collapse:collapse;font-size:15px}.p16-tw{overflow-x:auto}
.p16-t th{text-align:left;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);font-weight:600;padding:12px 14px 12px 0;border-bottom:1px solid rgba(255,255,255,.55);white-space:nowrap}
.p16-t td{padding:14px 14px 14px 0;border-bottom:1px solid var(--line);vertical-align:middle;line-height:1.45}
.p16-t td.c,.p16-t th.c{text-align:center}.p16-t .y{display:inline-flex;width:24px;height:24px;border-radius:50%;background:#fff;color:#111;align-items:center;justify-content:center}
.p16-t .y svg{width:14px;height:14px;fill:none;stroke:#111;stroke-width:3}.p16-t .n{color:#444}
.p16-t tr.fa td{background:rgba(255,255,255,.04)}.p16-t td b{font-weight:600}.p16-t td .ic{width:22px;height:22px;vertical-align:-5px;margin-right:8px}
.p16-grid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.p16-grid>div{border:1px solid var(--line);padding:18px 14px;text-align:center;font-size:14px;line-height:1.4}.p16-grid .ic{display:block;margin:0 auto 10px}
.p16-badge{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.p16-badge>div{display:grid;grid-template-columns:34px minmax(0,1fr);gap:12px;align-items:start;padding:16px;border:1px dashed #444;font-size:15px;line-height:1.5}
.p16-tools{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.p16-tools a{display:block;padding:18px;border:1px solid var(--line);text-decoration:none}.p16-tools a:hover{border-color:#fff}.p16-tools b{display:block;margin:10px 0 2px}.p16-tools span{font-size:13px;color:var(--muted)}
.p16-faq details{border-bottom:1px solid var(--line)}.p16-faq summary{cursor:pointer;padding:15px 28px 15px 0;font-weight:600;list-style:none;position:relative}
.p16-faq summary::-webkit-details-marker{display:none}.p16-faq summary:after{content:"+";position:absolute;right:4px;top:13px;font-size:20px;color:var(--muted)}
.p16-faq details[open] summary:after{content:"\\2212"}.p16-faq details p{color:var(--muted);margin:0 0 18px;line-height:1.65;max-width:75ch}
.p16-end{position:relative;overflow:hidden;margin-block:clamp(36px,5vw,64px);padding:clamp(32px,5vw,56px);border:1px solid var(--line);background:#111}
.p16-end>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1) brightness(.45);opacity:.55}
.p16-end>div{position:relative}.p16-end h2{max-width:20ch}.p16-end p{color:#d0d0d0;max-width:52ch;margin:0 0 20px;line-height:1.55}
.p16-pairs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.p16-pairs a{position:relative;display:block;aspect-ratio:3/4;overflow:hidden;text-decoration:none;border:1px solid var(--line);background:#111}
.p16-pairs img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.1) brightness(.7);transition:transform .6s,filter .6s}
.p16-pairs a:hover img{transform:scale(1.05);filter:grayscale(.2) brightness(.75)}
.p16-pairs a:after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(8,8,8,.95) 0%,rgba(8,8,8,.2) 60%)}
.p16-pairs div{position:absolute;left:18px;right:18px;bottom:18px;z-index:1}.p16-pairs small{font-family:var(--fa-serif);color:#bbb;font-size:15px}
.p16-pairs b{display:block;font-family:var(--fa-serif);font-weight:400;font-size:clamp(22px,2.2vw,28px);line-height:1.1;margin:4px 0 6px}.p16-pairs span{font-size:13px;color:#ccc}
.p16-bars{display:grid;gap:14px;max-width:760px}.p16-bars>div{display:grid;grid-template-columns:110px minmax(0,1fr) 60px;gap:12px;align-items:center;font-size:14px}
.p16-bars .tr{position:relative;height:26px;background:#202020}.p16-bars .tr i{position:absolute;left:0;top:0;bottom:0;background:#fff;width:0;transition:width 1.2s cubic-bezier(.2,.7,.2,1)}
.p16-bars .tr i.r{background:#c9c9c9}.p16-bars .tr u{position:absolute;top:-6px;bottom:-6px;width:2px;background:#E9B949}
.p16-bars.on .tr i{width:var(--w)}.p16-bars em{font-style:normal;color:var(--muted)}
.p16-app{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(18px,3vw,40px);align-items:center;padding-block:26px;border-top:1px solid var(--line)}
.p16-app img{width:100%;height:auto;border:1px solid var(--line);box-shadow:0 20px 50px rgba(0,0,0,.5)}.p16-app .k{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.p16-app h3{font-family:var(--fa-serif);font-weight:400;font-size:32px;margin:4px 0 8px}.p16-app p{color:var(--muted);margin:0 0 10px;font-size:15px}
.p16-tag{display:flex;flex-wrap:wrap;gap:8px}.p16-tag a{border:1px solid var(--line);padding:7px 13px;text-decoration:none;font-size:13px;border-radius:999px}.p16-tag a:hover{border-color:#fff}
.p16-tim{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.p16-tim a{display:block;text-decoration:none;border:1px solid var(--line)}.p16-tim img{width:100%;aspect-ratio:4/5;object-fit:cover;object-position:center 15%;filter:grayscale(1)}
.p16-tim div{padding:12px 14px}.p16-tim b{display:block;font-size:15px}.p16-tim span{font-size:13px;color:var(--muted)}
.p16-gal{display:grid;grid-auto-flow:dense;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:200px;gap:10px}.p16-gal figure{position:relative;margin:0;overflow:hidden;background:#111}.p16-gal figure.w{grid-column:span 2;grid-row:span 2}.p16-gal img{width:100%;height:100%;object-fit:cover;transition:transform .6s}.p16-gal figure:hover img{transform:scale(1.04)}.p16-gal figcaption{position:absolute;left:0;right:0;bottom:0;padding:26px 12px 10px;font-size:12.5px;line-height:1.35;background:linear-gradient(0deg,rgba(0,0,0,.85),rgba(0,0,0,0))}
.rv{opacity:0;transform:translateY(18px);transition:opacity .7s,transform .7s}.rv.on{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){.rv{opacity:1;transform:none}.p16-poster>img{animation:none}.p16-flow4:before{transform:none}.p16-bars .tr i{transition:none}}
@media(max-width:900px){.p16-ics,.p16-nums,.p16-tools,.p16-pairs{grid-template-columns:repeat(2,minmax(0,1fr))}.p16-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
.p16-badge,.p16-tim,.p16-app,.p16-nums.n3{grid-template-columns:minmax(0,1fr)}
.p16-flow4{grid-template-columns:minmax(0,1fr);gap:18px}.p16-flow4:before{left:34px;right:auto;top:10px;bottom:10px;width:1px;height:auto;transform:scaleY(0);transform-origin:top}.p16-flow4.on:before{transform:scaleY(1)}
.p16-flow4>div{display:grid;grid-template-columns:68px minmax(0,1fr);gap:14px;text-align:left;align-items:center;padding:0}.p16-flow4 i{margin:0}
.p16-bars>div{grid-template-columns:80px minmax(0,1fr) 44px}.p16-t th{white-space:normal;letter-spacing:.04em}.p16-t td.c,.p16-t th.c{padding-right:6px}.p16-poster h1{max-width:none}}
@media(max-width:900px){.p16-gal{grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-rows:150px}}
@media(max-width:520px){.p16-ics,.p16-tools{grid-template-columns:minmax(0,1fr)}.p16-pairs{grid-template-columns:minmax(0,1fr)}.p16-pairs a{aspect-ratio:16/10}}
</style>"""

JS = """<script id="p16-js">(function(){var io='IntersectionObserver'in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.2}):null;
document.querySelectorAll('.rv,.p16-flow4,.p16-bars').forEach(function(el){if(io)io.observe(el);else el.classList.add('on')});})();</script>"""


def first_sentence(s):
    i = s.find(". ")
    return s if i < 0 else s[:i + 1]


def more(label, inner_html):
    return '<details class="p16-more"><summary>%s</summary><div class="in">%s</div></details>' % (E(label), inner_html)


def poster(d, tag=None):
    a1, a2 = d["cta1"], d["cta2"]
    t = ""
    if tag and not CABUT_SABH:
        t = '<!--p16-sabh--><div class="p16-dl">%s</div><!--/p16-sabh-->' % E(tag)
    return ('<section class="p16-poster"><img src="%s" alt="" width="1400" height="934" fetchpriority="high" decoding="async"/><div class="wrap">'
            '<p class="eyebrow">%s</p><h1>%s</h1><p class="lede">%s</p><div class="actions">%s%s</div>%s</div></section>'
            % (d["bg"], E(d["eyebrow"]), E(d["h1"]), E(first_sentence(d["lede"])), btn(a1[0], a1[1], "solid"), btn(a2[0], a2[1], "line"), t))


def sec(h2, body, sid=None):
    return '<section class="s"%s><div class="wrap"><h2>%s</h2>%s</div></section>' % (' id="%s"' % sid if sid else "", E(h2), body)


def flow(lst):
    vis = '<div class="p16-flow4">%s</div>' % "".join('<div><i></i><div><b>%s</b><span>%s</span></div></div>' % (E(h), E(t)) for h, t, p in lst)
    det = "".join("<p><b>%s.</b> %s</p>" % (E(h), E(p)) for h, t, p in lst)
    return vis + more("Rincian tiap langkah", det)


def nums(lst):
    return '<div class="p16-nums%s">%s</div>' % (" n3" if len(lst) == 3 else "", "".join('<div class="rv"><b>%s</b><span>%s</span></div>' % (E(a), E(b)) for a, b in lst))


def grid_ic(items, icons):
    return '<div class="p16-grid">%s</div>' % "".join('<div class="rv">%s%s</div>' % (ic(icons[i % len(icons)]), E(x)) for i, x in enumerate(items))


def terima(d):
    return (grid_ic(d["terima"], d["terima_ic"]) +
            more("Yang perlu Anda siapkan", "<p>%s</p>" % "<br/>".join(E(x) for x in d["siapkan"])))


def batas(lst):
    return '<div class="p16-badge">%s</div>' % "".join('<div>%s<span>%s</span></div>' % (ic("shield"), E(x)) for x in lst)


def tools(lst):
    icons = ["calc", "chart", "search", "doc"]
    return '<div class="p16-tools">%s</div>' % "".join(
        '<a class="rv" href="%s">%s<b>%s</b><span>%s</span></a>' % (u, ic(icons[i % 4]), E(n), E(s)) for i, (u, n, s) in enumerate(lst))


def faq(lst):
    return '<div class="p16-faq">%s</div>' % "".join("<details><summary>%s</summary><p>%s</p></details>" % (E(q), E(a)) for q, a in lst)


def end(d):
    a = d["end_cta"]
    img = '<img src="%s" alt="" loading="lazy" width="1400" height="934"/>' % d["bg"] if d.get("bg") else ""
    return '<div class="wrap"><div class="p16-end">%s<div><h2>%s</h2><p>%s</p>%s</div></div></div>' % (img, E(d["end_h"]), E(d["end_p"]), btn(a[0], a[1], "solid"))


def lede_more(d):
    rest = d["lede"][len(first_sentence(d["lede"])):].strip()
    return more("Tentang layanan ini", "<p>%s</p>" % E(d["lede"])) if rest else ""


def galeri(lst):
    return '<div class="p16-gal">%s</div><p class="note">Sebagian dokumentasi penugasan. Identitas klien tidak dicantumkan.</p>' % "".join(
        '<figure class="rv%s"><img src="/img/galeri/%s.jpg" alt="FA Indonesia: %s" loading="lazy" decoding="async"/><figcaption>%s</figcaption></figure>'
        % (" w" if i in (0, 4) else "", k, E(c), E(c)) for i, (k, c) in enumerate(lst))


def tim3(lst, note=""):
    return '<div class="p16-tim">%s</div>%s' % ("".join(
        '<a class="rv" href="%s"><img src="%s" alt="%s" loading="lazy"/><div><b>%s</b><span>%s</span></div></a>' % (u, s, E(n), E(n), E(r)) for s, n, r, u in lst),
        '<p class="note">%s</p>' % E(note) if note else "")


def main_pendanaan(d):
    j = '<div class="p16-ics">%s</div>' % "".join('<div class="rv">%s<b>%s</b><span>%s</span></div>' % (ic(i), E(a), E(b)) for i, a, b in d["jalur_ic"])
    j += more("Penjelasan tiap jalur", "".join("<p><b>%s.</b> %s</p>" % (E(a), E(b)) for a, b in d["jalur"]))
    rt = ('<div class="p16-tw"><table class="p16-t"><thead><tr><th>Rasio</th><th>Artinya</th><th>Patokan umum</th></tr></thead><tbody>%s</tbody></table></div><p class="note">%s</p>'
          % ("".join("<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>" % (E(a), E(b), E(c)) for a, b, c in d["rasio"]), E(d["rasio_note"])))
    cs = nums(d["nums"]) + more("Cerita singkat tiap penugasan", "".join("<p><b>%s.</b> %s</p>" % (E(a), E(b)) for a, b in d["cases"]) + "<p>%s</p>" % E(d["cases_note"]))
    return "".join([poster(d), sec(d["jalur_h"], j + lede_more(d), "jalur"), sec("Empat Langkah", flow(d["steps"]), "alur"),
                    sec(d["rasio_h"], rt, "rasio"), sec("Rekam Jejak", cs, "contoh"), sec("Di Balik Proses Pendanaan", galeri(d["galeri"]), "galeri"),
                    sec("Yang Anda Terima", terima(d), "terima"),
                    sec("Batas yang Kami Jaga", batas(d["batas"]), "batas"), sec(d["tools_h"], tools(d["tools"]), "alat"),
                    sec("Pertanyaan Umum", faq(d["faq"]), "faq"), end(d)])


PF_CACHE = os.path.join(ROOT, "fa_content", "produk16_pf_table.html")
Y = '<span class="y"><svg viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></svg></span>'


def main_audit(d):
    cols = d["matrix_cols"]
    mx = ('<div class="p16-tw"><table class="p16-t"><thead><tr><th>Pekerjaan</th>%s</tr></thead><tbody>%s</tbody></table></div><p class="note">%s</p>'
          % ("".join('<th class="c">%s</th>' % E(c) for c in cols),
             "".join("<tr><td>%s</td>%s</tr>" % (E(t), "".join('<td class="c">%s</td>' % (Y if v else '<span class="n">&middot;</span>') for v in vs)) for t, vs in d["matrix"]),
             E(d["pihak_note"])))
    mx += more("Peran tiap pihak", "".join("<p><b>%s.</b> %s</p>" % (E(a), E(b)) for a, b in d["pihak"]))
    wj = ('<div class="p16-tw"><table class="p16-t"><thead><tr><th>Situasi</th><th>Dasar</th><th class="c">Perlu audit</th></tr></thead><tbody>%s</tbody></table></div>'
          % "".join('<tr><td>%s</td><td>%s</td><td class="c">%s</td></tr>' % (E(a), E(b), Y) for a, b in d["wajib_t"]))
    wj += '<p class="note"><a href="%s">%s</a></p>' % (d["wajib_link"][0], E(d["wajib_link"][1]))
    sk = '<div class="p16-tag">%s</div>' % "".join('<a href="%s">%s</a>' % (u, E(n)) for u, n in d["sektor"])
    tbl = open(PF_CACHE, encoding="utf-8").read() if os.path.exists(PF_CACHE) else ""
    pf = nums(d["nums"]) + (more("Rincian klien audit per jenis usaha (anonim)",
                                 '<p>Penugasan audit laporan keuangan KAP DHN &amp; Rekan sepanjang 2026, anonim. Ditambah lebih dari 15 perusahaan swasta lain. '
                                 'Audit dan opini sepenuhnya milik KAP; FA Indonesia mendampingi sisi perusahaan.</p><div class="p16-tw">%s</div>' % tbl.replace("<table", '<table class="p16-t"', 1)) if tbl else "")
    return "".join([poster(d, d.get("sabh")), sec("Tim Kami", tim3(d["tim"], "Tiga kantor, tiga peran: FA Indonesia mendampingi, KJA Farhani menyusun laporan keuangan, KAP DHN & Rekan mengaudit secara independen."), "tim"),
                    sec(d["matrix_h"], mx + lede_more(d), "peran"), sec("Empat Langkah", flow(d["steps"]), "alur"),
                    sec(d["wajib_h"], wj, "wajib-audit"), sec("Pengalaman Audit 2026", pf, "pengalaman"),
                    sec("Yang Anda Terima", terima(d), "terima"), sec(d["sektor_h"], sk, "sektor"),
                    sec("Batas yang Kami Jaga", batas(d["batas"]), "batas"), sec("Pertanyaan Umum", faq(d["faq"]), "faq"), end(d)])


def main_manajemen(d):
    st = ('<div class="p16-tw"><table class="p16-t"><thead><tr><th>Sektor</th><th>Masalah</th><th>Yang Kami Hitung</th><th>Keputusan</th></tr></thead><tbody>%s</tbody></table></div>'
          % "".join("<tr><td><b>%s%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>" % (ic(i), E(a), E(b), E(c), E(k)) for i, a, b, c, k in d["sektor_t"]))
    st += more("Penjelasan per sektor", "".join("<p><b>%s.</b> %s %s</p>" % (E(a), E(b), E(c)) for a, b, c in d["sektor"]))
    mx = max(v for _, v, _ in d["ilus"]) * 1.1
    bars = '<div class="p16-bars">%s</div><p class="note">%s</p>' % ("".join(
        '<div><em>%s</em><div class="tr"><i class="%s" style="--w:%.0f%%"></i><u style="left:%.0f%%"></u></div><em>%s</em></div>'
        % (E(n), "r" if v > t else "", v / mx * 100, t / mx * 100, "rugi" if v > t else "untung") for n, v, t in d["ilus"]), E(d["ilus_note"]))
    jg = '<div class="p16-ics" style="grid-template-columns:repeat(3,minmax(0,1fr))">%s</div>' % "".join(
        '<div class="rv">%s<b>%s</b><span>%s</span>%s</div>' % (ic(["users", "shield", "trend"][i]), E(a), E(b), ' <a href="%s">Selengkapnya</a>' % u if u else "")
        for i, (a, b, u) in enumerate(d["juga"]))
    tim = '<div class="p16-tim">%s</div>' % "".join(
        '<a class="rv" href="%s"><img src="%s" alt="%s" loading="lazy"/><div><b>%s</b><span>%s</span></div></a>' % (u, s, E(n), E(n), E(r)) for s, n, r, u in d["tim"])
    cs = nums(d["nums"]) + more("Cerita singkat tiap penugasan", "".join("<p><b>%s.</b> %s</p>" % (E(a), E(b)) for a, b in d["cases"]) + "<p>%s</p>" % E(d["cases_note"]))
    return "".join([poster(d), sec(d["sektor_h"], st + lede_more(d), "sektor"), sec(d["ilus_h"], bars, "ilustrasi"),
                    sec("Empat Langkah", flow(d["steps"]), "alur"), sec(d["tim_h"], tim, "tim"), sec("Rekam Jejak", cs, "contoh"),
                    sec(d["juga_h"], jg, "juga"), sec(d["tools_h"], tools(d["tools"]), "alat"), sec("Pertanyaan Umum", faq(d["faq"]), "faq"), end(d)])


def main_apps(d):
    apps = "".join(
        '<div class="p16-app rv"><div><p class="k">%s</p><h3>%s</h3><p>%s</p><div class="p16-tag">%s</div><div class="actions" style="margin-top:14px">%s</div>%s</div>'
        '<a href="%s"><img src="%s" width="%d" height="%d" alt="Tampilan %s dengan data contoh" loading="lazy" decoding="async"/></a></div>'
        % (E(k), E(n), E(u), "".join('<a href="%s">%s</a>' % (x, E(y)) for x, y in links), btn("Buka " + n, href, "line"), more("Detail", "<p>%s</p>" % E(r)), href, img, w, h, E(n))
        for n, k, u, r, img, w, h, href, links in d["apps"])
    fl = '<div class="p16-flow4">%s</div>' % "".join('<div><i></i><div><b>%s</b><span>%s</span></div></div>' % (E(a), E(b)) for a, b in d["alur"])
    rows = [("Hasil ringkas dan kalkulator di browser", 1, 1, 1), ("Tanpa instalasi dan tanpa akun", 1, 1, 1),
            ("Template Excel, laporan lengkap, kertas kerja", 0, 1, 1), ("Dikerjakan dan didampingi tim FA", 0, 0, 1)]
    tb = ('<div class="p16-tw"><table class="p16-t"><thead><tr><th></th><th class="c">Coba Gratis</th><th class="c">Laporan Lengkap</th><th class="c">Dikerjakan Tim FA</th></tr></thead><tbody>%s</tbody></table></div>'
          '<p class="note">Ketentuan laporan lengkap tampil di halaman tiap aplikasi. Dikerjakan tim: <a href="/pendampingan-pendanaan/">Pendanaan</a> · <a href="/jasa-pendampingan-audit/">Audit</a> · <a href="/konsultan-manajemen/">Manajemen</a>.</p>'
          % "".join("<tr><td>%s</td>%s</tr>" % (E(t), "".join('<td class="c">%s</td>' % (Y if v else '<span class="n">&middot;</span>') for v in vs)) for t, *vs in rows))
    return "".join([poster(d), sec("Empat Aplikasi", apps + lede_more(d), "aplikasi"),
                    sec(d["alur_h"], fl, "alur"), sec(d["harga_h"], tb, "mulai"),
                    sec("Pertanyaan Umum", faq(d["faq"]), "faq"), end(d)])


def main_beranda(d, hero_html):
    pr = '<div class="p16-pairs">%s</div>' % "".join(
        '<a class="rv" href="%s"><img src="%s" alt="" loading="lazy"/><div><small>0%d</small><b>%s</b><span>%s</span></div></a>' % (u, img, i + 1, E(t), E(s))
        for i, (img, t, u, s) in enumerate(d["kartu"]))
    pp = '<div class="p16-ics" style="grid-template-columns:repeat(3,minmax(0,1fr))">%s</div>' % "".join(
        '<div class="rv">%s<b>%s</b><span>%s</span></div>' % (ic(d["prinsip_ic"][i]), E(a), E(b)) for i, (a, b) in enumerate(d["prinsip"]))
    fk = '<div style="margin-top:40px">%s</div><p class="note"><a href="/layanan/">Rekam jejak dan galeri penugasan</a> · <a href="/mitra-kap-kja/">Tim dan izin praktik</a></p>' % nums(d["fakta"])
    det = more("Tentang FA Indonesia", "".join("<p><b>%s.</b> %s %s.</p>" % (E(t), E(s), E("; ".join(b))) for n, t, u, s, b in d["produk"]))
    return hero_html + sec("Yang Kami Kerjakan", pr + det, "produk") + sec(d["prinsip_h"], pp + fk, "cara-kerja") + end(dict(d, bg="/img/fa/landscape.jpg"))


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
    return h[:i] + '<main id="top" class="p16" data-p16="1">' + CSS + main_html + JS + "</main>\n" + h[j:]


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
    t = ""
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
hh = hh[:i] + '<main id="top" class="p16" data-p16="1">' + CSS + main_beranda(C.BERANDA, hero_html) + JS + "</main>\n" + hh[j:]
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
