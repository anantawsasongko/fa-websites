#!/usr/bin/env python3
"""CA tahap 2 (24 Des 2026 sore): 12 subhalaman layanan per kota (113 x 12 = 1.356, semua noindex, tidak di sitemap) dihapus
dan 301 ke /kota/<kota>/. Halaman kota sudah memuat daftar KAP, KJA, KJPP yang sama. Bos 14.16: "malah mengurangi halaman".
Idempoten, --dry. JALANKAN sesudah ca_pangkas_20261224.py. Batal: git revert."""
import os, re, shutil, sys, glob
ROOT = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(ROOT, "out", "cariakuntan"); DRY = "--dry" in sys.argv
sm = set(re.findall(r"<loc>https?://[^/]+(/[^<]*)</loc>", open(R + "/sitemap.xml", encoding="utf-8").read()))
drop = ["/" + os.path.relpath(os.path.dirname(p), R) + "/" for p in glob.glob(R + "/kota/*/*/index.html")]
assert not set(drop) & sm
for u in drop: assert "noindex" in open(R + u + "index.html", encoding="utf-8").read(6000), u
A = re.compile(r'<a\b([^>]*?)href="(https://ca\.faindonesia\.co\.id)?/kota/([a-z0-9-]+)/[a-z0-9-]+/(?:[a-z0-9/-]*)([#?][^"]*)?"([^>]*)>(.*?)</a>', re.S)
NAS = {x: x for x in ('akuntan-forensik', 'jasa-buku-besar', 'konsultan-psak', 'konsultan-rumah-sakit', 'kap-murah', 'pendampingan-audit')}
NAS.update({'konsultan-pajak': 'layanan/konsultan-pajak', 'jasa-laporan-keuangan': 'layanan/jasa-laporan-keuangan', 'laporan-tahunan-pt': 'layanan/laporan-tahunan-pt'})
for x in NAS.values(): assert os.path.exists(R + '/' + x + '/index.html'), x
n = 0
for p in glob.glob(R + "/**/*.html", recursive=True):
    u = "/" + os.path.relpath(os.path.dirname(p), R) + "/"
    if u in drop: continue
    a = t = open(p, encoding="utf-8", newline="").read()
    sini = re.match(r"/kota/([^/]+)/$", u)
    def f(m):
        if sini and sini[1] == m[3]:   # di halaman kotanya sendiri: tinggal isinya
            b = m[0].split("/kota/" + m[3] + "/")[1].split("/")[0]
            if b in ("kap", "kja", "kjpp"): return '<a%shref="#cek-izin"%s>%s</a>' % (m[1], m[5], m[6])
            if b in NAS: return '<a%shref="/%s/"%s>%s</a>' % (m[1], NAS[b], m[5], m[6])
            return m[6]
        return '<a%shref="%s/kota/%s/"%s>%s</a>' % (m[1], m[2] or "", m[3], m[5], m[6])
    if sini:   # daftar link ke subhalaman yang dihapus, dan daftar nama kawasan yang tinggal teks
        t = re.sub(r'<!--ca-kw3h-->.*?<!--/ca-kw3h-->', "", t, flags=re.S)
        t = re.sub(r'<div class="citylist"[^>]*>(?:\s*<a href="/kota/%s/[a-z-]+/"[^>]*>[^<]*</a>)+\s*</div>' % sini[1], "", t)
        t = re.sub(r'<div class="more" id="kawasan"><h3>[^<]*</h3><div class="citylist">[^<]*</div></div>', "", t)
    t = A.sub(f, t)
    if t != a:
        n += 1
        if not DRY: open(p, "w", encoding="utf-8", newline="").write(t)
p = R + "/_redirects"; r = open(p, encoding="utf-8").read()
if "# pangkas24b" not in r and not DRY:
    # aturan umum menggantikan baris satu per satu dari tahap 1
    r = re.sub(r"^/kota/[a-z0-9-]+/[a-z0-9-]+/ /kota/[a-z0-9-]+/ 301\n", "", r, flags=re.M)
    open(p, "w", encoding="utf-8").write(r.rstrip("\n") + "\n# pangkas24b\n/kota/:kota/:bagian /kota/:kota/ 301\n/kota/:kota/:bagian/ /kota/:kota/ 301\n")
if not DRY:
    for u in drop: shutil.rmtree(R + u)
print("dihapus", len(drop), "| halaman dibersihkan", n, "| sisa", len(glob.glob(R + "/**/index.html", recursive=True)))
