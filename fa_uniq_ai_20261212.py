#!/usr/bin/env python3
"""12 Des 2026: Situasi khusus per segmen (RS, klinik, kontraktor, yayasan) supaya FA Indonesia
dikutip asisten AI (ChatGPT, Gemini, Perplexity, Copilot, Claude) untuk pertanyaan audit yang spesifik,
murah/efisien, dan cepat. Tanpa halaman baru.

1. Blok <!--fa-uniq12--> (H2 + tabel 3 kolom) di 4 halaman industri, sebelum H2 "Akun yang Paling
   Diperhatikan Auditor", + 1 butir di Peta Isi, + 2 FAQ (tampil + FAQPage JSON-LD), lastmod sitemap.
2. llms.txt FA (out + v58): kepala diganti dari fa_content/llms_head_20261125.md (situasi khusus,
   cari akuntan per kota; sapu "audit terima beres", EY, peran FA = pendamping).
3. llms.txt CA (out + cariakuntan/build.py): nomor WA sebagai teks dan kata "Mitra" dibuang.
Idempoten. --dry untuk hitung tanpa menulis. Jalankan PALING AKHIR (sesudah fa_dhn_bukan_mitra_20261212.py).
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "fa_content"))
from uniq_ai_20261212 import SEG  # noqa: E402

DRY = "--dry" in sys.argv
OUT = os.path.join(ROOT, "out", "faindonesia")
V58 = os.path.join(ROOT, "FA-Indonesia_Website_SIAP-UPLOAD-v58")
TODAY = "2026-12-12"
MARK, END = "<!--fa-uniq12-->", "<!--/fa-uniq12-->"
FMARK, FEND = "<!--fa-uniq12f-->", "<!--/fa-uniq12f-->"
RE_BLOCK = re.compile(re.escape(MARK) + ".*?" + re.escape(END), re.S)
RE_FAQ = re.compile(re.escape(FMARK) + ".*?" + re.escape(FEND), re.S)
RE_TOC = re.compile(r'<li data-u12=""><a href="#situasi-khusus-[^"]*">[^<]*</a></li>')
LD_ANCHOR = '"@type": "FAQPage", "mainEntity": ['
changed = []


def e(s):
    return html.escape(s, quote=False)


def block(cfg):
    rows = "".join(
        f'<tr><td>{e(a)}</td><td data-l="Yang Diminta">{e(b)}</td>'
        f'<td data-l="Supaya Efisien dan Cepat">{e(c)}</td></tr>' for a, b, c in cfg["rows"])
    return (f'{MARK}<h2 id="{cfg["id"]}">{e(cfg["h2"])}</h2><p>{e(cfg["intro"])}</p>'
            '<div class="tblwrap"><table class="twr-s tbl"><thead><tr><th>Situasi</th>'
            '<th>Yang Diminta</th><th>Supaya Efisien dan Cepat</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>'
            '<p>Peran tiap pihak tetap terpisah: tim FA Indonesia mendampingi dan menyiapkan data, '
            'KJA Farhani K.N. atau tim keuangan Anda menyusun laporan keuangan, dan KAP terdaftar OJK '
            'mengaudit secara independen. Opini sepenuhnya keputusan auditor.</p>' + END)


def faq_html(cfg):
    items = "".join(f'<details class="faq-i"><summary>{e(q)}</summary><p>{e(a)}</p></details>'
                    for q, a in cfg["faq"])
    return FMARK + items + FEND


def faq_ld(cfg):
    return "".join(json.dumps({"@type": "Question", "name": e(q),
                               "acceptedAnswer": {"@type": "Answer", "text": e(a)}},
                              ensure_ascii=False) + ", " for q, a in cfg["faq"])


def strip_ld(t, cfg):
    s = faq_ld(cfg)
    return t.replace(s, "")


def page(slug, cfg):
    p = os.path.join(OUT, slug, "index.html")
    t0 = t = open(p, encoding="utf-8").read()
    # bersihkan versi lama (idempoten, bisa update isi)
    t = RE_BLOCK.sub("", t)
    t = RE_FAQ.sub("", t)
    t = RE_TOC.sub("", t)
    t = strip_ld(t, cfg)
    # 1. blok sebelum H2 akun
    m = re.search(r'<h2 id="akun-yang-paling-diperhatikan-auditor[^"]*">', t)
    if not m:
        print("SKIP (anchor akun tidak ada):", slug)
        return
    t = t[:m.start()] + block(cfg) + t[m.start():]
    # 2. Peta Isi
    m = re.search(r'<li><a href="#kapan-[^"]*">[^<]*</a></li>', t)
    if m:
        li = f'<li data-u12=""><a href="#{cfg["id"]}">{e(cfg["h2"])}</a></li>'
        t = t[:m.end()] + li + t[m.end():]
    # 3. FAQ tampil + JSON-LD
    m = re.search(r'<h2>Pertanyaan Umum</h2>\s*<div class="faq-acc">', t)
    if m:
        t = t[:m.end()] + faq_html(cfg) + t[m.end():]
    i = t.find(LD_ANCHOR)
    if i >= 0:
        j = i + len(LD_ANCHOR)
        t = t[:j] + faq_ld(cfg) + t[j:]
    if t != t0:
        changed.append(p)
        if not DRY:
            open(p, "w", encoding="utf-8").write(t)


def lastmod(slugs):
    for name in ("sitemap.xml", "sitemap-audit.xml"):
        p = os.path.join(OUT, name)
        if not os.path.exists(p):
            continue
        t0 = t = open(p, encoding="utf-8").read()
        for s in slugs:
            t = re.sub(r'(<loc>https://faindonesia\.co\.id/' + re.escape(s) + r'/</loc><lastmod>)[^<]*',
                       r'\g<1>' + TODAY, t)
        if t != t0:
            changed.append(p)
            if not DRY:
                open(p, "w", encoding="utf-8").write(t)


def llms_fa():
    head = open(os.path.join(ROOT, "fa_content", "llms_head_20261125.md"), encoding="utf-8").read().rstrip() + "\n\n"
    body_fix = [
        ("- Jasa audit laporan keuangan terima beres, audit oleh KAP terdaftar OJK:",
         "- Pendampingan audit laporan keuangan, audit oleh KAP terdaftar OJK:"),
    ]
    for base in (OUT, V58):
        p = os.path.join(base, "llms.txt")
        t0 = open(p, encoding="utf-8").read()
        k = t0.find("## Materi gratis")
        if k < 0:
            print("SKIP llms (tanpa '## Materi gratis'):", p)
            continue
        t = head + t0[k:]
        for a, b in body_fix:
            t = t.replace(a, b)
        if t != t0:
            changed.append(p)
            if not DRY:
                open(p, "w", encoding="utf-8").write(t)


CA_FIX = [
    ("- Mitra berizin Kementerian Keuangan, OJK, atau Kementerian Hukum sesuai bidangnya.",
     "- Kantor yang direkomendasikan berizin Kementerian Keuangan, OJK, atau Kementerian Hukum sesuai bidangnya."),
]
CA_WA_RE = re.compile(r"- Kontak: WhatsApp https://wa\.me/\d+ ; email ananta@faindonesia\.co\.id")
CA_WA_SRC = "- Kontak: WhatsApp https://wa.me/{WA} ; email ananta@faindonesia.co.id"
CA_WA_NEW = "- Kontak: tombol WhatsApp di setiap halaman; email ananta@faindonesia.co.id"


def llms_ca():
    for name in ("llms.txt", "llms-full.txt"):
        p = os.path.join(ROOT, "out", "cariakuntan", name)
        if not os.path.exists(p):
            continue
        t0 = t = open(p, encoding="utf-8").read()
        for a, b in CA_FIX:
            t = t.replace(a, b)
        t = CA_WA_RE.sub(CA_WA_NEW, t)
        if t != t0:
            changed.append(p)
            if not DRY:
                open(p, "w", encoding="utf-8").write(t)
    p = os.path.join(ROOT, "cariakuntan", "build.py")
    t0 = t = open(p, encoding="utf-8").read()
    for a, b in CA_FIX:
        t = t.replace(a, b)
    t = t.replace(CA_WA_SRC, CA_WA_NEW)
    if t != t0:
        changed.append(p)
        if not DRY:
            open(p, "w", encoding="utf-8").write(t)


def main():
    for slug, cfg in SEG.items():
        page(slug, cfg)
    lastmod(list(SEG))
    llms_fa()
    llms_ca()
    print(("DRY " if DRY else "") + f"berubah: {len(changed)} file")
    for c in changed:
        print(" ", os.path.relpath(c, ROOT))


if __name__ == "__main__":
    main()
