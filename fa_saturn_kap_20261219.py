#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn: tab "Pindah atau Buka KAP" untuk AP, terpisah dari alur audit (Bos, 19 Des 2026 11.04).

Arahan: "Kayak gini harusnya masuk ke Saturn untuk orang buka KAP. Jangan dicampur dengan Saturn yang versi KAP-nya
sudah ada. Jadi ada tab tambahan."
  - Saturn: satu menu baru di bawah Lainnya (grup "Untuk AP"), halaman checklist terlipat per bagian. Tidak menyentuh
    task, tahap, atau data engagement. Centang disimpan di S.kap (ikut aturan simpan yang ada).
  - Tetap ringkas di Saturn: tiap butir satu baris + link "Cara kerja" ke Galaxy.
  - Galaxy: halaman baru /galaxy/buka-kap/ (isi lengkap, kotak cari, hash #KAP-3.2 membuka butirnya), ubin, sitemap.
Isi: fa_content/saturn_kap.json (sumber: Panduan Layanan Perizinan PPPK, PMK 186/PMK.01/2021; dicek 19 Des 2026).
Idempoten (penanda /*kap*/). Dry run: --dry. Jalankan sesudah fa_saturn_5tahap dan fa_galaxy_prosedur_audit.
"""
import os, sys, re, json, html

ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
J = lambda *a: os.path.join(ROOT, *a)
e = html.escape
APP = [J("FA-Saturn_SIAP-UPLOAD-v4", "saturn", "index.html"), J("out", "faindonesia", "saturn", "index.html"), J("out", "faindonesia-saturn", "saturn", "index.html")]
OUT = J("out", "faindonesia")
URL = "https://faindonesia.co.id/galaxy/buka-kap/"
TITLE = "Pindah KAP atau Buka KAP Sendiri: Checklist untuk Akuntan Publik"
DESC = "Checklist AP yang pindah KAP atau membuka KAP sendiri: tenggat lapor 30 hari, batas 180 hari, syarat izin usaha KAP, perubahan susunan rekan, dan klausul akta."
MARK = "/*kap*/"
D = json.load(open(J("fa_content", "saturn_kap.json"), encoding="utf-8"))
for g in D["grup"]:
    for n, b in enumerate(g["butir"], 1): b["ref"] = "KAP-%s.%d" % (g["id"], n)
NB = sum(len(g["butir"]) for g in D["grup"])

# ---------- Saturn ----------
KD = [[g["id"], g["judul"], g["ket"], [[b["ref"], b["t"], b["s"]] for b in g["butir"]]] for g in D["grup"]]
JS = (MARK + "var KAPD=" + json.dumps(KD, ensure_ascii=False, separators=(",", ":")) + ";"
      "function kapN(g){var k=S.kap||{},a=0,n=0;KAPD.forEach(function(x){if(g&&x[0]!==g)return;x[3].forEach(function(b){n++;if(k[b[0]])a++})});return a+'/'+n}"
      "function renderKap(){var k=S.kap||{};"
      "var sec=KAPD.map(function(x){return '<section class=\"card\" style=\"padding:0;overflow:hidden;margin-bottom:12px\"><details'+(S._kapg===x[0]?' open':'')+'>"
      "<summary style=\"display:flex;justify-content:space-between;gap:10px;align-items:center;cursor:pointer;padding:12px 14px;text-transform:none;letter-spacing:0;font-size:14px;color:var(--ink)\">"
      "<span><span class=\"idx\" style=\"margin-right:10px\">'+x[0]+'</span><b style=\"font-weight:500\">'+esc(x[1])+'</b> <small class=\"muted\">'+esc(x[2])+'</small></span><span class=\"count\">'+kapN(x[0])+'</span></summary>'+"
      "x[3].map(function(b){var on=!!k[b[0]];return '<div style=\"display:flex;gap:10px;align-items:center;padding:10px 14px;border-top:1px solid var(--line)\">"
      "<button class=\"btn sm\" data-action=\"kap\" data-k=\"'+b[0]+'\" data-g=\"'+x[0]+'\" aria-pressed=\"'+on+'\" aria-label=\"Tandai selesai\" style=\"min-width:34px;padding:5px 0\">'+(on?'&#10003;':'&nbsp;')+'</button>"
      "<span style=\"flex:1;min-width:0'+(on?';color:var(--muted)':'')+'\">'+esc(b[1])+'</span><span class=\"chip\" style=\"font-size:10px\">'+esc(b[2])+'</span>"
      "<a href=\"https://faindonesia.co.id/galaxy/buka-kap/#'+b[0]+'\" target=\"_blank\" rel=\"noopener\" style=\"font-size:12px;white-space:nowrap\">Cara kerja</a></div>'}).join('')+'</details></section>'}).join('');"
      "return '<div class=\"head\"><div><h2>Untuk AP · di luar alur audit</h2><h1>Pindah atau Buka KAP</h1><p>Checklist AP yang pindah KAP atau membuka KAP sendiri. Terpisah dari kertas kerja audit.</p></div>"
      "<a class=\"btn sm\" href=\"https://faindonesia.co.id/galaxy/buka-kap/\" target=\"_blank\" rel=\"noopener\">Penjelasan lengkap</a></div>'+sec+"
      "'<p class=\"muted\" style=\"font-size:12px\">Sumber: Panduan Layanan Perizinan PPPK dan PMK 186/PMK.01/2021, dicek " + D["per"] + ". Cek ulang di pppk.kemenkeu.go.id sebelum mengajukan.</p>'}"
      "document.addEventListener('click',function(e){var b=e.target.closest('[data-action=\"kap\"]');if(!b)return;S.kap=S.kap||{};if(S.kap[b.dataset.k])delete S.kap[b.dataset.k];else S.kap[b.dataset.k]=1;S._kapg=b.dataset.g;render()});"
      "document.addEventListener('toggle',function(e){var d=e.target;if(S.view==='kap'&&d.tagName==='DETAILS'&&d.open){var i=d.querySelector('.idx');if(i)S._kapg=i.textContent}},true);")
NAV_OLD = "it('lib','Template KK','<span class=\"count\">'+list().length+'</span>','sub'));"
NAV_NEW = NAV_OLD[:-1] + "+'<div class=\"grp\">Untuk AP</div>'+it('kap','Pindah atau Buka KAP','<span class=\"count\">'+kapN()+'</span>');"
REPL = [
    (NAV_OLD, NAV_NEW),
    ("v==='met'?renderMet():renderPhase(v)", "v==='met'?renderMet():v==='kap'?renderKap():renderPhase(v)"),
    ("['imp','lic','met','psp','lib','gl','drv','start'].indexOf(v)>=0)return ''", "['imp','lic','met','psp','lib','gl','drv','start','kap'].indexOf(v)>=0)return ''"),
    ("function renderNav(){", JS + "\nfunction renderNav(){"),
]
for p in APP:
    s = open(p, encoding="utf-8").read()
    if MARK in s: print(os.path.relpath(p, ROOT), "sudah"); continue
    for a, b in REPL:
        if s.count(a) != 1: raise SystemExit("jangkar %r di %s: %d" % (a[:50], p, s.count(a)))
        s = s.replace(a, b)
    if not DRY: open(p, "w", encoding="utf-8").write(s)
    print(os.path.relpath(p, ROOT), "diubah")

# ---------- Galaxy ----------
sec = []
for g in D["grup"]:
    sec.append('<section class="pa-g"><h2><span class="pa-r">%s</span> %s</h2><p class="pa-k">%s</p>%s</section>' % (g["id"], e(g["judul"]), e(g["ket"]), "".join(
        '<details class="pa-i" id="%s"><summary><span class="pa-r">%s</span><b>%s</b><small>%s</small></summary><div class="pa-b">%s</div></details>'
        % (b["ref"], b["ref"].replace("KAP-", ""), e(b["t"]), e(b["s"]), "".join("<p>%s</p>" % e(x) for x in b["d"])) for b in g["butir"])))
src = "".join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (e(u), e(t)) for t, u in D["sumber"])
MAIN = ('<main class="wrap"><!--pa-kap--><style>'
        '.pa-top{position:sticky;top:0;z-index:3;background:var(--bg,#111);padding:12px 0;border-bottom:1px solid var(--line)}'
        '.pa-top input{width:100%%;box-sizing:border-box;padding:12px 14px;font:inherit;font-size:16px;border:1px solid var(--line);border-radius:8px;background:transparent;color:inherit}'
        '.pa-top small{display:block;margin-top:6px;color:var(--muted)}.pa-g{margin:28px 0}.pa-g h2{font-size:20px;margin:0 0 4px}.pa-k{margin:0 0 8px;color:var(--muted);font-size:14px}'
        '.pa-i{border-bottom:1px solid var(--line)}.pa-i summary{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;padding:10px 0;cursor:pointer}'
        '.pa-i small{color:var(--muted)}.pa-r{display:inline-block;min-width:34px;font-size:12px;font-weight:700;letter-spacing:.04em}'
        '.pa-b{padding:0 0 14px 44px;line-height:1.6}.pa-b p{margin:6px 0}.pa-s{margin:28px 0;font-size:14px;color:var(--muted)}.pa-s ul{margin:6px 0 0 20px;padding:0}'
        '@media (max-width:600px){.pa-b{padding-left:0}}[hidden]{display:none!important}</style>'
        '<h1>Pindah KAP atau Buka KAP Sendiri</h1>'
        '<p class="lead">Untuk Akuntan Publik yang izinnya sudah terbit: %d butir dalam %d bagian. Ketik kata kunci untuk mencari.</p>'
        '<div class="pa-top"><input id="pa-q" type="search" placeholder="Cari: 180 hari, akta, tenaga pemeriksa, elsa-pk ..." aria-label="Cari butir" autocomplete="off"><small id="pa-n"></small></div>'
        '%s'
        '<section class="pa-s"><p><b>Dasar.</b> %s</p><p><b>Sumber</b></p><ul>%s</ul><p>Dicek %s. Ketentuan dan tarif bisa berubah, cek ulang di pppk.kemenkeu.go.id sebelum mengajukan. '
        'Checklist-nya ada di <a href="/saturn/">Saturn</a>, menu Pindah atau Buka KAP.</p></section>'
        '<script>(function(){var q=document.getElementById("pa-q"),n=document.getElementById("pa-n"),it=[].slice.call(document.querySelectorAll(".pa-i")),gs=[].slice.call(document.querySelectorAll(".pa-g"));'
        'it.forEach(function(x){x._t=(x.textContent+" "+(x.closest(".pa-g").querySelector("h2").textContent)).toLowerCase()});'
        'function run(){var w=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean),c=0;it.forEach(function(x){var ok=w.every(function(k){return x._t.indexOf(k)>=0});x.hidden=!ok;if(ok)c++;x.open=!!w.length&&ok&&c<=6});'
        'gs.forEach(function(g){g.hidden=!g.querySelector(".pa-i:not([hidden])")});n.textContent=w.length?c+" butir cocok":""}'
        'q.addEventListener("input",run);function hash(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;var x=document.getElementById(h);if(x){x.open=true;x.scrollIntoView({block:"center"})}}'
        'window.addEventListener("hashchange",hash);hash()})();</script></main>') % (NB, len(D["grup"]), "".join(sec), e(D["dasar"]), src, e(D["per"]))

OLDURL = "https://faindonesia.co.id/galaxy/prosedur-audit/"
t = open(J(OUT, "galaxy", "prosedur-audit", "index.html"), encoding="utf-8").read()
a = t.index("<main"); b = t.index("</main>") + len("</main>")
head, tail = t[:a], t[b:]
head = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % e(TITLE), head, count=1, flags=re.S)
head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + e(DESC), head, count=1)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + e(TITLE), head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + e(DESC), head)
head = re.sub(r'(<meta name="twitter:title" content=")[^"]*', lambda m: m.group(1) + e(TITLE), head)
head = re.sub(r'(<meta name="twitter:description" content=")[^"]*', lambda m: m.group(1) + e(DESC), head)
head = re.sub(r'<script type="application/ld\+json">.*?</script>', "", head, flags=re.S)
head = head.replace(OLDURL, URL)
head = head.replace("</head>", '<script type="application/ld+json">%s</script></head>' % json.dumps(
    {"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC, "url": URL, "inLanguage": "id",
     "author": {"@type": "Organization", "name": "FA Indonesia"}, "dateModified": "2026-12-19"}, ensure_ascii=False), 1)
page = head + MAIN + tail.replace(OLDURL, URL)
log = []
dst = J(OUT, "galaxy", "buka-kap", "index.html")
if not DRY:
    os.makedirs(os.path.dirname(dst), exist_ok=True); open(dst, "w", encoding="utf-8").write(page)
log.append("halaman Galaxy: %d butir" % NB)

g = J(OUT, "galaxy", "index.html"); s = open(g, encoding="utf-8").read()
if "/galaxy/buka-kap/" not in s:
    m = re.search(r'<a class="pa16-rv" href="/galaxy/prosedur-audit/">(<svg.*?</svg>)<b>.*?</b><span>.*?</span></a>', s, flags=re.S)
    if m:
        s = s[:m.end()] + '<a class="pa16-rv" href="/galaxy/buka-kap/">%s<b>Pindah atau Buka KAP</b><span>Checklist AP: tenggat lapor, izin usaha KAP, susunan rekan. Bisa dicari.</span></a>' % m.group(1) + s[m.end():]
        if not DRY: open(g, "w", encoding="utf-8").write(s)
        log.append("ubin Galaxy dipasang")
    else:
        log.append("PERINGATAN: ubin Galaxy tidak ditemukan")
sm = J(OUT, "sitemap.xml"); s = open(sm, encoding="utf-8").read()
if URL not in s:
    s = s.replace("</urlset>", "<url><loc>%s</loc><lastmod>2026-12-19</lastmod><priority>0.6</priority></url></urlset>" % URL, 1)
    if not DRY: open(sm, "w", encoding="utf-8").write(s)
    log.append("sitemap ditambah")
print("; ".join(log))
