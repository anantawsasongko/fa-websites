# -*- coding: utf-8 -*-
"""24 Des 2026 (Bos: "English Indonesia Mandarin situs FA rusak. Selesaikan").
Satu mesin bahasa untuk semua halaman FA: js/fa-lang.js + kamus js/fa-i18n.json.
Sumber kamus: fa_content/bahasa/{urutan.json,a.txt,b.txt,lama.json,tambahan.json,khusus.json (khusus satu halaman, menang atas yang lain)}.
 - urutan.json: teks Indonesia; a.txt/b.txt: nomor|English|中文 ("nomor|=" berarti sama di semua bahasa)
 - lama.json: kamus I18N lama /layanan/ dan /galaxy/ yang masih cocok; tambahan.json: teks buatan JS, judul tab, pola
Kamus per halaman hanya memuat teks yang benar-benar ada di halaman itu. Teks baru yang belum ada di kamus otomatis
ditangani Google di browser; script ini mencetak daftarnya supaya bisa ditulis terjemahannya.
Idempoten. --dry tanpa menulis. JALANKAN PALING AKHIR (menggantikan fa_lang_global_20261114.py)."""
import os, re, json, sys, glob
from bs4 import BeautifulSoup, Comment
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(ROOT, "out", "faindonesia"); B = os.path.join(ROOT, "fa_content", "bahasa")
V = "20261224h"; DRY = "--dry" in sys.argv
TAG = '<script defer id="fa-lang-js" src="/js/fa-lang.js?v=%s"></script>' % V
INTI = ["/", "/layanan/", "/pendampingan-pendanaan/", "/jasa-pendampingan-audit/", "/konsultan-manajemen/", "/apps/"]
UI = '<script>window.__ui=function(k){return ({id:{copy:"Salin",copied:"Tersalin",selected:"Terpilih"},en:{copy:"Copy",copied:"Copied",selected:"Selected"},zh:{copy:"复制",copied:"已复制",selected:"已选中"}}[(document.documentElement.lang||"id").slice(0,2)]||{copy:"Salin",copied:"Tersalin",selected:"Terpilih"})[k]};</script>'
rapi = lambda t: re.sub(r"\s+", " ", t).strip()
baca = lambda f: json.load(open(os.path.join(B, f), encoding="utf-8"))


def teks(node):
    return [rapi(t) for t in node.find_all(string=True) if not isinstance(t, Comment) and re.search("[A-Za-z]{2}", t)]


def sup(u):
    s = BeautifulSoup(open(OUT + u + "index.html", encoding="utf-8").read(), "html.parser")
    for x in s(["script", "style", "noscript", "template", "svg"]): x.decompose()
    return s


urut, T = baca("urutan.json"), {}
for f in ("a.txt", "b.txt"):
    for l in open(os.path.join(B, f), encoding="utf-8"):
        c = l.rstrip("\n").split("|"); i = int(c[0]); T[urut[i]] = [urut[i]] * 2 if c[1] == "=" else c[1:3]
lama, plus, khusus = baca("lama.json"), baca("tambahan.json"), baca("khusus.json")
T.update(plus["umum"])
S = sup("/"); umum = dict(plus["umum"])
for sel in ("nav.fx5", "footer", "dialog", ".modal"):
    for e in S.select(sel):
        for t in teks(e):
            if t in T: umum[t] = T[t]
# kalimat panjang tidak ambigu: berlaku di semua halaman, bukan hanya halaman asalnya
for d in [T, *lama.values(), *khusus.values()]:
    for k, v in d.items():
        if len(k) >= 25 or re.search(r"\b(Saturn|Jupiter|Venus|Galaxy|Apps)\b", k): umum.setdefault(k, v)
hal, kurang = {}, {}
for u in INTI + [x for x in khusus if x not in INTI]:
    d = dict(lama["/layanan/"] if u != "/galaxy/" else lama[u]); d.update({k: v for k, v in T.items() if u != "/galaxy/"}); d.update(khusus.get(u, {})); o = {}
    for t in teks(sup(u).body):
        if t in umum and umum[t] == d.get(t, umum[t]): continue
        if t in d: o[t] = d[t]
        elif t not in ("ID", "EN"): kurang.setdefault(u, []).append(t)
    if u in plus["judul"]: o["#title"] = plus["judul"][u]
    hal[u] = o
for u, l in kurang.items(): print("BELUM ADA DI KAMUS", u, len(l), *l, sep="\n | ")
j = json.dumps({"umum": umum, "pola": plus["pola"], "halaman": hal}, ensure_ascii=False, separators=(",", ":"))
p = os.path.join(OUT, "js", "fa-i18n.json"); n = 0
if not os.path.exists(p) or open(p, encoding="utf-8").read() != j:
    n += 1
    if not DRY: open(p, "w", encoding="utf-8").write(j)
for p in glob.glob(os.path.join(OUT, "**", "index.html"), recursive=True) + glob.glob(os.path.join(OUT, "*.html")):
    t = open(p, encoding="utf-8", newline="").read(); a = t
    if "var I18N=" in t and '<div aria-label="Bahasa / Language" class="lang"' in t or p.endswith("galaxy/index.html") and "I18N" in t:
        i = t.index("I18N="); x, y = t.rindex("<script", 0, i), t.index("</script>", i) + 9
        t = t[:x] + UI + t[y:]
    if p.endswith("jasa-pendampingan-audit/index.html"):   # pesan WA tetap berbahasa Indonesia walau halaman diterjemahkan
        t = t.replace("miss.push(x.querySelector('span').textContent)", "miss.push(x.querySelector('span').getAttribute('data-idn')||x.querySelector('span').textContent)")
        t = t.replace("tj=b.classList.contains('on')?'':b.textContent;", "tj=b.classList.contains('on')?'':(b.getAttribute('data-idn')||b.textContent);")
    # hero /apps/<nama>/: grid inline mengalahkan aturan HP, judul terpotong per suku kata di layar kecil
    t = t.replace('class="pa16-orb" style="grid-template-columns:minmax(0,1.2fr) minmax(0,260px)"', 'class="pa16-orb" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))"')
    if TAG not in t and "<header" in t and "</body>" in t and p != os.path.join(OUT, "saturn", "index.html"):
        t = re.sub(r'<script defer id="fa-lang-js" src="[^"]*"></script>', "", t)
        k = t.rindex("</body>"); t = t[:k] + TAG + t[k:]
    if t != a:
        n += 1
        if not DRY: open(p, "w", encoding="utf-8", newline="").write(t)
print("berubah", n, "| kamus", len(umum), {u: len(v) for u, v in hal.items()}, len(j) // 1024, "KB")
