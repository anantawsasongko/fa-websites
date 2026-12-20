"""GSC 21 Des 2026: 404 /cdn-cgi/l/email-protection (US) muncul lagi.

Akar masalah: Disallow /cdn-cgi/ hanya ada di grup "User-agent: *", padahal robots.txt
juga punya grup khusus "User-agent: Googlebot / Allow: /". Googlebot hanya mengikuti grup
paling spesifik, jadi Disallow di grup * tidak berlaku untuknya. Link /cdn-cgi/ berasal dari
Cloudflare Email Obfuscation (zone faindonesia.co.id, berlaku di FA, CA, US).

Perbaikan: tambah "Disallow: /cdn-cgi/" di SETIAP grup User-agent (FA, CA, US; out/ dan sumber).
Idempoten. Jalankan PALING AKHIR (setelah cariakuntan/build.py dan prep.py).
"""
import os, re
ROOT = os.path.dirname(os.path.abspath(__file__))
FILES = [
    "out/faindonesia/robots.txt", "out/cariakuntan/robots.txt", "out/updatesak/robots.txt",
    "FA-Indonesia_Website_SIAP-UPLOAD-v58/robots.txt", "cariakuntan/site/robots.txt", "updatesak/site/robots.txt",
]

def fix(t):
    out, lines = [], t.split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i]
        out.append(ln)
        if ln.startswith("User-agent:"):
            # kumpulkan baris aturan grup ini
            j = i + 1
            grp = []
            while j < len(lines) and lines[j].strip() and not lines[j].startswith(("User-agent:", "Sitemap:", "#")):
                grp.append(lines[j]); j += 1
            # User-agent berturut-turut (berbagi grup) dibiarkan
            if grp and "Disallow: /cdn-cgi/" not in grp and not any(g.strip() == "Disallow: /" for g in grp):
                grp.append("Disallow: /cdn-cgi/")
            out.extend(grp)
            i = j
            continue
        i += 1
    return "\n".join(out)

n = 0
for f in FILES:
    p = os.path.join(ROOT, f)
    if not os.path.exists(p):
        continue
    t = open(p).read(); nt = fix(t)
    if nt != t:
        open(p, "w").write(nt); n += 1
    ua = len(re.findall(r"^User-agent:", nt, re.M)); dc = nt.count("Disallow: /cdn-cgi/")
    print(f"{f}: user-agent {ua}, disallow cdn-cgi {dc}")
print(n, "file berubah")
