#!/usr/bin/env python3
"""19 Des 2026: lisensi Accurance diganti CC BY 4.0 -> CC BY-SA 4.0 (keputusan Bos 06.2x) + badge CC BY-SA di semua halaman jurnal.
Menambal out/ langsung (JANGAN rerun fa_jurnal_20261217.py tanpa --artikel; lihat README-DEPLOY 19 Des). Idempoten, --dry.
Generator fa_jurnal_20261217.py sudah memuat teks dan badge yang sama (LICBLK), jadi regenerasi kelak tetap konsisten.
"""
import os, sys, re
ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv
sys.path.insert(0, ROOT)
SLUG = "frontiers-in-accounting-and-assurance"
OLD = "Articles are free to read and reuse under CC BY 4.0. Authors keep copyright"
NEW = "Articles are free to read, share and adapt under CC BY-SA 4.0, with credit to the authors and adaptations shared under the same licence. Authors keep copyright"

def licblk():
    s = open(os.path.join(ROOT, "fa_jurnal_20261217.py"), encoding="utf-8").read()
    m = re.search(r"^LICBLK = \((.*?)\)\n\n", s, re.S | re.M)
    return eval("(" + m.group(1) + ")")

def main():
    blk, n = licblk(), 0
    svg = open(os.path.join(ROOT, "fa_content", "jurnal", "cc-by-sa.svg"), "rb").read()
    files = []
    for site in ("faindonesia", "updatesak"):
        base = os.path.join(ROOT, "out", site, SLUG)
        dst = os.path.join(base, "cc-by-sa.svg")
        if not os.path.exists(dst) or open(dst, "rb").read() != svg:
            n += 1
            if not DRY: open(dst, "wb").write(svg)
        files += [os.path.join(dp, f) for dp, _, fn in os.walk(base) for f in fn if f == "index.html"]
    for p in files:
        s = open(p, encoding="utf-8").read(); o = s
        s = s.replace(OLD, NEW).replace("CC BY 4.0", "CC BY-SA 4.0").replace("creativecommons.org/licenses/by/4.0/", "creativecommons.org/licenses/by-sa/4.0/")
        if "<!--cc19-->" in s:
            s = re.sub(r"<!--cc19-->.*?<!--/cc19-->", lambda m: blk, s, flags=re.S)
        else:
            i = s.rfind("</main>")
            j = s.rfind("<script", 0, i)  # sisipkan sebelum script penutup di dalam main bila ada
            k = j if j > s.rfind("</div>", 0, i) - 1 and j > 0 and s.find("</script>", j) < i and i - j < 6000 else i
            s = s[:k] + blk + s[k:]
        if s != o:
            n += 1
            if not DRY: open(p, "w", encoding="utf-8").write(s)
    print("file berubah:", n, "| dry" if DRY else "")

if __name__ == "__main__":
    main()
