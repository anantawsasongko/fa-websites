#!/usr/bin/env python3
"""CA: halaman tipis dihapus fisik dan di-301 ke induk (24 Des 2026).
Bos 24 Des 11.03: "Jangan kebanyakan halaman." Semua yang dihapus sudah noindex sejak 4 dan 17 Nov, tidak ada di sitemap:
KDMP provinsi/kabupaten/desa -> /kdmp/, kecamatan, kawasan, dan layanan per kawasan -> /kota/<kota>/.
Tetap: /kdmp/, 113 kota, 12 layanan per kota. Batal: git revert. Idempoten. JALANKAN sesudah prep.py, sebelum bagan_lipat_20261224.py. --dry tidak menulis."""
import os, re, shutil, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(ROOT, "out", "cariakuntan"); DRY = "--dry" in sys.argv
SV = {"jasa-laporan-keuangan", "kap-murah", "konsultan-rumah-sakit", "laporan-tahunan-pt", "kap", "kja", "konsultan-psak", "kjpp", "jasa-buku-besar", "pendampingan-audit", "akuntan-forensik", "konsultan-pajak"}
sm = set(re.findall(r"<loc>https?://[^/]+(/[^<]*)</loc>", open(R + "/sitemap.xml", encoding="utf-8").read()))
al = {}
for d, _, f in os.walk(R):
    if "index.html" in f: al["/" if d == R else "/" + os.path.relpath(d, R) + "/"] = os.path.join(d, "index.html")
drop = set(); kaw = set()
for u in al:
    p = u.strip("/").split("/")
    if p[0] == "kdmp" and len(p) > 1: drop.add(u)
    elif p[0] == "kota" and (len(p) > 3 or (len(p) == 3 and p[2] not in SV)):
        drop.add(u)
        if len(p) == 3 and p[2] != "kecamatan": kaw.add(u)
assert not drop & sm, "ada halaman sitemap yang ikut terhapus"
for u in drop: assert "noindex" in open(al[u], encoding="utf-8").read(5000), u
n = 0
mati = lambda h: bool(re.match(r"/kdmp/[^/]+/|/kota/[^/]+/(kecamatan/|[^/]+/[^/]+/)", h)) or h in drop
for u, f in al.items():
    if u in drop: continue
    t = a = open(f, encoding="utf-8").read()
    t = re.sub(r'<details class="fold kec-hub">.*?</details>', "", t, flags=re.S)
    if u == "/kdmp/": t = re.sub(r'<div class="prose"><h2>Pilih Provinsi</h2></div><div class="citylist">.*?</div>', "", t, flags=re.S)
    t = re.sub(r'<a\b[^>]*?href="(?:https://ca\.faindonesia\.co\.id)?(/[^"#?]*)[^"]*"[^>]*>(.*?)</a>', lambda m: m.group(2) if mati(m.group(1)) else m.group(0), t, flags=re.S)
    if t != a:
        n += 1
        if not DRY: open(f, "w", encoding="utf-8").write(t)
B = "# pangkas24"
r = open(R + "/_redirects", encoding="utf-8").read()
if B not in r and not DRY:
    L = ["%s %s 301" % (u, "/kota/%s/" % u.split("/")[2]) for u in sorted(kaw)]
    r = r.rstrip() + "\n" * bool(r.strip()) + B + "\n" + "\n".join(L) + "\n/kota/:kota/kecamatan/* /kota/:kota/ 301\n/kota/:kota/:bagian/:isi/* /kota/:kota/ 301\n/kdmp/:prov/* /kdmp/ 301\n"
    open(R + "/_redirects", "w", encoding="utf-8").write(r)
if not DRY:
    for u in sorted(drop, key=len):
        d = os.path.dirname(al[u])
        if os.path.isdir(d): shutil.rmtree(d)
print("dihapus", len(drop), "halaman dibersihkan", n, "sisa", len(al) - len(drop))
