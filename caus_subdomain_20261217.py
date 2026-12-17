# -*- coding: utf-8 -*-
"""17 Des 2026: CariAkuntan dan UpdateSAK pindah ke subdomain FA.
  cariakuntan.com -> https://ca.faindonesia.co.id     updatesak.com -> https://us.faindonesia.co.id
Domain lama tidak diperpanjang 2027; selama masih aktif, Redirect Rule Cloudflare 301 per path ke subdomain.
Idempoten, --dry. JALANKAN PALING AKHIR (sesudah semua script lain yang menulis out/ CA, US, FA).
- URL (termasuk www dan bentuk %3A%2F%2F) diganti ke subdomain; teks domain polos jadi nama merek (CariAkuntan / UpdateSAK).
- Folder pembayaran FA (toko, bayar, kkx, api) dan _worker.js tidak diproses; _worker.js hanya ditambah origin baru di AI_ORIGINS.
- share.js: deteksi merek ikut subdomain (^ca. / ^us.).
"""
import os, re, sys
DRY = "--dry" in sys.argv
ROOT = os.path.dirname(os.path.abspath(__file__))
NEW = {"cariakuntan": ("https://ca.faindonesia.co.id", "CariAkuntan"), "updatesak": ("https://us.faindonesia.co.id", "UpdateSAK")}
EXT = (".html", ".xml", ".txt", ".js", ".json", ".webmanifest", ".css", ".py", "_headers", "_redirects")
SKIP_DIRS = {"toko", "bayar", "kkx", "api", ".git", "node_modules", "backup", "zips", "midtrans"}
TARGETS = ["out/cariakuntan", "out/updatesak", "out/faindonesia", "out/kja-farhani", "out/faindonesia-jupiter", "out/faindonesia-saturn",
           "out/faindonesia-venus", "out/faindonesia-apps", "cariakuntan", "updatesak", "shared", "fa_content", "FA-Indonesia_Website_SIAP-UPLOAD-v58",
           "KJA-Farhani_site_v12-netlify-primary"]
CHANGED = []


def conv(s):
    for k, (url, brand) in NEW.items():
        s = re.sub(r"https?://(?:www\.)?%s\.com" % k, url, s)
        s = re.sub(r"https?%%3A%%2F%%2F(?:www\.)?%s\.com" % k, url.replace("://", "%3A%2F%2F"), s, flags=re.I)
        s = re.sub(r"https?%%3A//(?:www\.)?%s\.com" % k, url.replace("://", "%3A//"), s, flags=re.I)
        s = re.sub(r"(?<![\w/.@-])(?:www\.)?%s\.com\b" % k, brand, s)
        s = re.sub(r"(?<=%%20)(?:www\.)?%s\.com\b" % k, brand, s)
        s = re.sub(r"(?<=\+)(?:www\.)?%s\.com\b" % k, brand, s)
    s = s.replace("/cariakuntan/.test(H)", "/cariakuntan|^ca\\./.test(H)").replace("/updatesak/.test(H)", "/updatesak|^us\\./.test(H)")
    return s


def conv_url(s):
    for k, (url, _) in NEW.items():
        s = re.sub(r"https?://(?:www\.)?%s\.com" % k, url, s)
    return s


def walk(base):
    for root, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if f == "_worker.js" or not f.endswith(EXT) or f == os.path.basename(__file__):
                continue
            yield os.path.join(root, f)


def worker(p):
    s = open(p, encoding="utf-8").read()
    if '"https://ca.faindonesia.co.id"' in s:
        return
    old = 'const AI_ORIGINS = ['
    assert s.count(old) == 1, p
    s = s.replace(old, old + '"https://ca.faindonesia.co.id", "https://us.faindonesia.co.id", ', 1)
    CHANGED.append(p)
    if not DRY:
        open(p, "w", encoding="utf-8").write(s)


def main():
    for t in TARGETS:
        b = os.path.join(ROOT, t)
        if not os.path.isdir(b):
            continue
        for p in walk(b):
            try:
                s = open(p, encoding="utf-8").read()
            except UnicodeDecodeError:
                continue
            if "cariakuntan" not in s and "updatesak" not in s:
                continue
            n = conv_url(s) if p.endswith(".py") else conv(s)
            if n != s:
                CHANGED.append(p)
                if not DRY:
                    open(p, "w", encoding="utf-8").write(n)
    # script python di root (konstanta domain untuk build berikutnya)
    for f in os.listdir(ROOT):
        p = os.path.join(ROOT, f)
        if f.endswith(".py") and f != os.path.basename(__file__) and os.path.isfile(p):
            s = open(p, encoding="utf-8").read()
            n = s
            for k, (url, _) in NEW.items():
                n = re.sub(r"https?://(?:www\.)?%s\.com" % k, url, n)
            if n != s:
                CHANGED.append(p)
                if not DRY:
                    open(p, "w", encoding="utf-8").write(n)
    for p in ("shared/pay/_worker.js", "out/faindonesia/_worker.js"):
        if os.path.exists(os.path.join(ROOT, p)):
            worker(os.path.join(ROOT, p))
    print("file berubah:", len(CHANGED), "| dry" if DRY else "")


if __name__ == "__main__":
    main()
