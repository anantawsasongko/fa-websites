#!/usr/bin/env python3
"""SEO PSAK 118 lintas FA, UpdateSAK (US), CariAkuntan (CA). Idempoten, --dry.

Target kata kunci: PSAK 118, konsultan PSAK 118, jasa implementasi PSAK 118, implementasi PSAK baru,
PSAK baru 2027, aplikasi/software PSAK 118, contoh laba rugi PSAK 118, IFRS 18.
- FA: judul/H1 halaman jasa PSAK 118 dan hub implementasi PSAK diarahkan ke kata kunci konsultan dan PSAK baru;
  kotak "PSAK Baru 2027" di hub; artikel panduan tanpa kata "gratis" untuk template berbayar; cek-psak-118 menaut ke jasa.
- US dan CA: kotak tautan ke PSAK 118 Studio, konsultan PSAK 118, dan konverter gratis di halaman PSAK 118 terkait;
  judul halaman US /psak/118/ dan CA /konsultan-psak/ diperkaya.
- lastmod sitemap halaman yang diubah diperbarui.
Jalankan sesudah build US/CA dan sesudah fa_psak118_studio_page_20261129.py.
"""
import os, re, sys

DRY = "--dry" in sys.argv
ROOT = os.path.dirname(os.path.abspath(__file__))
TODAY = "2026-11-29"
FA_TREES = ["out/faindonesia", "FA-Indonesia_Website_SIAP-UPLOAD-v58"]
CHANGED = {"faindonesia.co.id": set(), "updatesak.com": set(), "cariakuntan.com": set()}


def esc(t):
    return t.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def set_title(s, t):
    t = esc(t)
    s = re.sub(r"<title>.*?</title>", f"<title>{t}</title>", s, count=1, flags=re.S)
    s = re.sub(r'<meta (content="[^"]*" property="og:title"|property="og:title" content="[^"]*")\s*/?>', f'<meta property="og:title" content="{t}">', s, count=1)
    s = re.sub(r'<meta (content="[^"]*" name="twitter:title"|name="twitter:title" content="[^"]*")\s*/?>', f'<meta name="twitter:title" content="{t}">', s, count=1)
    return s


def set_desc(s, d):
    d = esc(d)
    s = re.sub(r'<meta (content="[^"]*" name="description"|name="description" content="[^"]*")\s*/?>', f'<meta name="description" content="{d}">', s, count=1)
    s = re.sub(r'<meta (content="[^"]*" property="og:description"|property="og:description" content="[^"]*")\s*/?>', f'<meta property="og:description" content="{d}">', s, count=1)
    return s


def set_h1(s, h):
    return re.sub(r"(<h1[^>]*>).*?(</h1>)", lambda m: m.group(1) + h + m.group(2), s, count=1, flags=re.S)


def box(title, body, links):
    a = " · ".join(f'<a href="{u}">{t}</a>' for t, u in links)
    return ('<!--psak118x--><aside class="psak118x" style="border:1px solid rgba(127,127,127,.35);border-radius:12px;'
            'padding:18px 20px;margin:28px 0;line-height:1.6">'
            f'<p style="margin:0 0 6px;font-weight:600">{title}</p><p style="margin:0 0 10px">{body}</p>'
            f'<p style="margin:0">{a}</p></aside>')


X_LINKS = [("PSAK 118 Studio", "https://faindonesia.co.id/psak-118-studio/"),
           ("Konsultan PSAK 118", "https://faindonesia.co.id/jasa-implementasi-psak-118/"),
           ("Konverter gratis", "https://faindonesia.co.id/cek-psak-118/")]
THEME = {"us": dict(bg="#0E2A24", ac="#7EE0C3", btn="#0E7C66"), "ca": dict(bg="#0B1F33", ac="#8FB2FF", btn="#1F5BFF")}


def xbox(site):
    t = THEME[site]
    a = "".join(
        f'<a href="{u}" style="display:inline-block;padding:11px 18px;border-radius:999px;font-weight:600;font-size:.95rem;'
        f'text-decoration:none;{"background:" + t["btn"] + ";color:#fff;border:1px solid " + t["btn"] if i == 0 else "color:#fff;border:1px solid rgba(255,255,255,.45)"}">{l}</a>'
        for i, (l, u) in enumerate(X_LINKS))
    return ('<!--psak118x--><aside class="psak118x" style="background:' + t["bg"] + ';color:#fff;border-radius:14px;'
            'padding:28px 30px;margin:36px auto;width:min(1080px,calc(100% - 32px));box-sizing:border-box;line-height:1.6">'
            f'<p style="margin:0 0 8px;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;font-weight:600;color:{t["ac"]}">PSAK 118 · Berlaku 1 Januari 2027</p>'
            '<p style="margin:0 0 8px;font-family:Georgia,\'Times New Roman\',serif;font-size:1.45rem;line-height:1.25;color:#fff">Siap implementasi PSAK 118?</p>'
            '<p style="margin:0 0 18px;color:rgba(255,255,255,.82)">Klasifikasi akun ke kategori operasi, investasi, dan pendanaan, laba rugi format baru, '
            'rekonsiliasi transisi 2026, MPM, dan draf CALK.</p>'
            f'<div style="display:flex;flex-wrap:wrap;gap:10px">{a}</div></aside><!--/psak118x-->')


def strip_box(s):
    return re.sub(r"<!--psak118x--><aside class=\"psak118x\".*?</aside>(<!--/psak118x-->)?", "", s, flags=re.S)


def insert_before(s, keys, html):
    if "<!--psak118x-->" in s:
        return s
    for k in keys:
        i = s.find(k)
        if i > -1:
            return s[:i] + html + s[i:]
    return s


def edit(path, fn, host, url):
    if not os.path.exists(path):
        print("  (tidak ada)", path); return
    s = open(path, encoding="utf8").read(); n = fn(s)
    if n != s:
        CHANGED[host].add(url)
        if not DRY:
            open(path, "w", encoding="utf8").write(n)
        print("  edit", path)


# ---------- FA ----------
FA118_T = "Konsultan PSAK 118 & Jasa Implementasi PSAK 118 (2027) | FA Indonesia"
FA118_H1 = "Konsultan PSAK 118: Jasa Implementasi dari Gap Assessment sampai Siap Audit"


def fa118(s):
    s = set_title(s, FA118_T)
    s = set_h1(s, FA118_H1)
    s = s.replace('"name": "Jasa Implementasi PSAK 118", "serviceType"',
                  '"name": "Jasa Implementasi PSAK 118", "alternateName": ["Konsultan PSAK 118", "Konsultan IFRS 18 Indonesia"], "serviceType"')
    s = s.replace('data-tool="Jasa Implementasi PSAK 118: Dari Gap Assessment sampai Siap Audit"', f'data-tool="{FA118_H1}"')
    return s


FAHUB_T = "Jasa Implementasi PSAK Baru 2027 & Konsultan PSAK | FA Indonesia"
FAHUB_D = ("Konsultan implementasi PSAK baru: PSAK 118 berlaku 2027, PSAK 119, 109, 115, 116, 117, 212, 219, "
           "konsolidasi 110, transisi SAK EP. Tim CPA, seluruh Indonesia.")
FAHUB_H1 = "Jasa Implementasi PSAK Baru: Pendampingan Standar Akuntansi Terbaru sampai Siap Audit"
FAHUB_BOX = box("PSAK baru yang berlaku 1 Januari 2027",
                "PSAK 118 menggantikan PSAK 201 dan mengubah struktur laba rugi, dengan komparatif 2026 disajikan kembali. "
                "Berlaku bersamaan: PSAK 119, amendemen PSAK 221 dan 228, ISAK 335, PSAK 401 dan ISAK 403.",
                [("Konsultan PSAK 118", "/jasa-implementasi-psak-118/"), ("PSAK 118 Studio", "/psak-118-studio/"),
                 ("Panduan implementasi PSAK 118", "/artikel/panduan-implementasi-psak-118/"),
                 ("Daftar PSAK dan ISAK 2026-2027", "/artikel/daftar-psak-isak-2026-2027/")])


def fahub(s):
    s = set_title(s, FAHUB_T); s = set_desc(s, FAHUB_D); s = set_h1(s, FAHUB_H1)
    s = s.replace('data-tool="Jasa Implementasi PSAK: Pendampingan Standar Akuntansi Terbaru sampai Siap Audit"', f'data-tool="{FAHUB_H1}"')
    if "<!--psak118x-->" not in s:
        m = re.search(r'<p class="t"[^>]*>.*?</p>', s, re.S)
        if m:
            s = s[:m.end()] + FAHUB_BOX + s[m.end():]
    return s


def faart(s):
    s = s.replace("Template Excel Gratis", "Template Excel").replace("template Excel gratis", "template Excel")
    return s


def facek(s):
    old = 'Lihat PSAK 118 Studio (Rp49.000)</a></p></section>'
    new = ('Lihat PSAK 118 Studio (Rp49.000)</a></p><p>Perlu dikerjakan konsultan? <a href="/jasa-implementasi-psak-118/">'
           'Konsultan PSAK 118 FA Indonesia</a> mendampingi dari gap assessment sampai siap audit.</p></section>')
    if "Konsultan PSAK 118 FA Indonesia" in s:
        return s
    return s.replace(old, new, 1)


# ---------- US ----------
US = "out/updatesak"
US_PAGES = [
    ("psak/118", ['<section aria-label="Bantuan Tim" class="fa-cta2">', "<h2>Perlu Menerapkan Standar Ini"]),
    ("update-sak-2027", ['<h2><i aria-hidden="true"></i>Konsultasi, Audit, dan Penyusunan']),
    ("penerapan-psak", ['<section aria-label="Bantuan Tim" class="fa-cta2">', "<h2>Perlu Menerapkan Standar Ini"]),
    ("artikel/contoh-laba-rugi-psak-118", ["<h2>Artikel Lainnya</h2>"]),
    ("artikel/psak-118-untuk-pemilik-usaha", ["<h2>Artikel Lainnya</h2>"]),
]
US118_T = "PSAK 118 Penyajian dan Pengungkapan (IFRS 18): Ringkasan dan Implementasi"


# ---------- CA ----------
CA = "out/cariakuntan"
CA_PAGES = [
    ("konsultan-psak", ["<h2>Konsultan PSAK per Kota</h2>"]),
    ("artikel/psak-118-berlaku-2027-format-laba-rugi-berubah", ["<h2>Artikel Lainnya</h2>"]),
]
CAK_T = "Konsultan PSAK 118 dan PSAK Baru 2027: Standar Mana yang Berlaku"


def sitemap_bump(path, urls):
    if not os.path.exists(path) or not urls:
        return
    s = open(path, encoding="utf8").read(); n = s
    for u in urls:
        n = re.sub(r"(<url><loc>" + re.escape(u) + r"</loc>\s*<lastmod>)[^<]*(</lastmod>)", r"\g<1>" + TODAY + r"\g<2>", n)
    if n != s and not DRY:
        open(path, "w", encoding="utf8").write(n)
        print("  sitemap", path)


def run():
    for t in FA_TREES:
        base = os.path.join(ROOT, t)
        print("##", t)
        edit(os.path.join(base, "jasa-implementasi-psak-118/index.html"), fa118, "faindonesia.co.id", "https://faindonesia.co.id/jasa-implementasi-psak-118/")
        edit(os.path.join(base, "jasa-implementasi-psak/index.html"), fahub, "faindonesia.co.id", "https://faindonesia.co.id/jasa-implementasi-psak/")
        edit(os.path.join(base, "artikel/panduan-implementasi-psak-118/index.html"), faart, "faindonesia.co.id", "https://faindonesia.co.id/artikel/panduan-implementasi-psak-118/")
        edit(os.path.join(base, "cek-psak-118/index.html"), facek, "faindonesia.co.id", "https://faindonesia.co.id/cek-psak-118/")
    print("## US")
    for p, keys in US_PAGES:
        def fn(s, keys=keys, p=p):
            if p == "psak/118":
                s = set_title(s, US118_T)
            return insert_before(strip_box(s), keys + ["</article>", "</main>"], xbox("us"))
        edit(os.path.join(ROOT, US, p, "index.html"), fn, "updatesak.com", f"https://us.faindonesia.co.id/{p}/")
    print("## CA")
    for p, keys in CA_PAGES:
        def fn(s, keys=keys, p=p):
            if p == "konsultan-psak":
                s = set_title(s, CAK_T)
                s = s.replace('data-tool="Konsultan PSAK: Standar Mana yang Berlaku untuk Usaha Anda"', f'data-tool="{CAK_T}"')
                s = set_h1(s, CAK_T)
            return insert_before(strip_box(s), keys + ["</article>", "</main>"], xbox("ca"))
        edit(os.path.join(ROOT, CA, p, "index.html"), fn, "cariakuntan.com", f"https://ca.faindonesia.co.id/{p}/")
    sitemap_bump(os.path.join(ROOT, "out/faindonesia/sitemap.xml"), CHANGED["faindonesia.co.id"] | {"https://faindonesia.co.id/psak-118-studio/"})
    sitemap_bump(os.path.join(ROOT, US, "sitemap.xml"), CHANGED["updatesak.com"])
    sitemap_bump(os.path.join(ROOT, CA, "sitemap.xml"), CHANGED["cariakuntan.com"])
    print("diubah:", sum(len(v) for v in CHANGED.values()), "URL")


if __name__ == "__main__":
    run()
