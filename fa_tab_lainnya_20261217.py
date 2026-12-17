# -*- coding: utf-8 -*-
"""17 Des 2026: tab terlipat "Lainnya" di menu atas FA (Bos 11.52: "Buat tab yang sesuai di situs FA, biar gak campur aduk.
Tab terlipat lebih bagus. Semua bisa dibuka dari FA.").
Isi: CariAkuntan (ca.faindonesia.co.id), UpdateSAK (us.faindonesia.co.id), Jurnal Accurance, Penerbit FA, Tentang keluarga FA.
<details> tanpa JS (bisa dibuka di HP dan desktop), klik di luar menutup. Menu lain tidak diubah.
Bekerja di out/faindonesia. Idempoten, --dry. JALANKAN PALING AKHIR (sesudah caus_subdomain_20261217.py).
Folder pembayaran (toko, bayar, kkx, api) dilewati.
"""
import os, re, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
FA = os.path.join(ROOT, "out", "faindonesia")
DRY = "--dry" in sys.argv
SKIP = {"toko", "bayar", "kkx", "api"}
LBL = {"id": ("Lainnya", [("CariAkuntan", "Direktori KAP, KJA, KJPP berizin"), ("UpdateSAK", "Standar akuntansi dan audit terbaru"),
                          ("Jurnal Accurance", "Jurnal akuntansi, audit, dan asurans"), ("Penerbit FA", "Buku dan e-book"), ("Keluarga FA Indonesia", "Kenali semua situs kami")]),
       "en": ("More", [("CariAkuntan", "Directory of licensed audit and accounting firms"), ("UpdateSAK", "Latest accounting and auditing standards"),
                       ("Accurance Journal", "Journal of accounting, audit and assurance"), ("Penerbit FA", "Books and e-books"), ("The FA Indonesia family", "All our sites")]),
       "zh": ("更多", [("CariAkuntan", "持牌会计师事务所名录"), ("UpdateSAK", "最新会计与审计准则"),
                     ("Accurance 期刊", "会计、审计与鉴证期刊"), ("Penerbit FA", "图书与电子书"), ("FA Indonesia 家族", "我们的所有网站")]),
       "ja": ("その他", [("CariAkuntan", "認可会計事務所ディレクトリ"), ("UpdateSAK", "最新の会計・監査基準"),
                      ("Accurance ジャーナル", "会計・監査・保証の学術誌"), ("Penerbit FA", "書籍と電子書籍"), ("FA Indonesia ファミリー", "すべてのサイト")])}
URLS = ["https://ca.faindonesia.co.id/", "https://us.faindonesia.co.id/", "/frontiers-in-accounting-and-assurance/", "/penerbit-fa/", "/cariakuntan-dan-updatesak/"]
CSS = ('<style id="fx17-css">.fx17{position:relative;display:inline-block}.fx17>summary{list-style:none;cursor:pointer;color:var(--muted,#9aa0a6);white-space:nowrap}'
       '.fx17>summary::-webkit-details-marker{display:none}.fx17>summary::after{content:"";display:inline-block;width:6px;height:6px;margin-left:6px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:translateY(-3px) rotate(45deg);transition:transform .2s}'
       '.fx17[open]>summary{color:#fff}.fx17[open]>summary::after{transform:translateY(0) rotate(-135deg)}'
       '.fx17p{position:absolute;right:0;top:calc(100% + 14px);width:290px;background:#111316;border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:6px;z-index:80;box-shadow:0 18px 40px rgba(0,0,0,.5);display:grid;gap:2px}'
       'nav .fx17p a,nav.links .fx17p a,nav.main .fx17p a{display:block!important;padding:10px 12px!important;border-radius:8px;color:#eee!important;text-decoration:none;white-space:normal!important;text-align:left!important;font-size:14px!important;letter-spacing:0!important}'
       'nav .fx17p a::after{display:none!important}nav .fx17p a:hover{background:rgba(255,255,255,.07)}.fx17p b{display:block;font-weight:500}.fx17p small{display:block;color:#9aa0a6;font-size:12px;margin-top:2px;line-height:1.35}'
       '.fx17p a.fx17s{border-top:1px solid rgba(255,255,255,.1);border-radius:0 0 8px 8px}'
       '@media(max-width:820px){nav.links{grid-template-columns:none!important;grid-auto-flow:column!important;grid-auto-columns:1fr!important}nav.links,nav.main{position:relative}.fx17{position:static;display:block;text-align:center}.fx17>summary{padding:8px 0;font-size:12.5px}'
       '.fx17p{left:8px;right:8px;width:auto;top:100%}}@media(max-width:390px){.fx17>summary{font-size:11.5px}}</style>')
import json as _j
_L = {k: [v[0]] + [x for it in v[1] for x in it] for k, v in LBL.items()}
JS = ('<script id="fx17-js">(function(){var L=' + _j.dumps(_L, ensure_ascii=False) + ';function ap(){var l=(document.documentElement.lang||"id").slice(0,2);var t=L[l];if(!t)return;'
      'document.querySelectorAll("details.fx17").forEach(function(d){d.querySelector("summary").textContent=t[0];d.querySelectorAll(".fx17p a").forEach(function(a,i){a.querySelector("b").textContent=t[1+2*i];a.querySelector("small").textContent=t[2+2*i]})})}'
      'ap();new MutationObserver(ap).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]})})();')
JS += ('document.addEventListener("click",function(e){document.querySelectorAll("details.fx17[open]").forEach(function(d){if(!d.contains(e.target))d.removeAttribute("open")})});'
      'document.addEventListener("keydown",function(e){if(e.key==="Escape")document.querySelectorAll("details.fx17[open]").forEach(function(d){d.removeAttribute("open")})});</script>')
NAV = re.compile(r'(<nav\b[^>]*(?:aria-label="(?:Navigasi utama|Menu utama|Main navigation)"|class="(?:links|main)")[^>]*>)(.*?)(</nav>)', re.S)
# Bos 12.05: tab Kontak (link WA) dibuang dari menu atas; WA tetap lewat tombol di halaman.
KONTAK = re.compile(r'\s*<a\b[^>]*href="https://wa\.me/[^"]*"[^>]*>\s*(?:Kontak|Contact|联系)\s*</a>')
OLD = re.compile(r'<details class="fx17".*?</details>', re.S)


def lang_of(h, rel):
    m = re.search(r'<html[^>]*\blang="([a-zA-Z-]+)"', h)
    l = (m.group(1) if m else "id").lower()[:2]
    if rel.startswith(("en/",)):
        l = "en"
    return l if l in LBL else "id"


def block(l):
    t, items = LBL[l]
    a = "".join('<a href="%s"%s><b>%s</b><small>%s</small></a>' % (u, ' class="fx17s"' if i == 4 else "", n, d)
                for i, (u, (n, d)) in enumerate(zip(URLS, items)))
    return '<details class="fx17"><summary>%s</summary><div class="fx17p">%s</div></details>' % (t, a)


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
            inner = KONTAK.sub("", OLD.sub("", m.group(2))).rstrip()
            new_nav = m.group(1) + inner + " " + block(lang_of(h, rel)) + " " + m.group(3)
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
    main()
