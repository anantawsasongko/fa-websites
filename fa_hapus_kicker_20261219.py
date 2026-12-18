#!/usr/bin/env python3
"""19 Des 2026: hapus "kicker" (garis pendek + kata-kata huruf besar berjarak di atas judul) di FA, CA, US.
Bos 00.32: "Ini hapus ya di web, 3 web, M dash lalu kata kata gitu. Itu Claude AI banget jadi hapus."
Idempoten. JALANKAN PALING AKHIR (sesudah semua script lain dan sesudah build CA/US), lalu commit.
  python3 fa_hapus_kicker_20261219.py [--dry]
Yang dihapus (elemennya, bukan disembunyikan dengan CSS):
  1. FA beranda: <p class="hk"> di hero.
  2. CA dan US: <p class="label"> di dalam <header class="rxh"> atau <section class="hero ..."> (sebelum <h1> atau <h2> pertama).
  3. CA dan US beranda: <p class="rx-ey"> di atas judul seksi; <h2 class="rx-ey"> dihapus dan <p class="rx-h"> sesudahnya naik jadi <h2>.
  4. CA dan US beranda: garis di depan judul "Saya Butuh" (.want .hd:before).
"""
import os, re, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv
HERO = re.compile(r'<(?:header|section)\b[^>]*\bclass="(?:rxh|hero)(?:\s[^"]*)?"[^>]*>')
LABEL = re.compile(r'<p class="label"[^>]*>.*?</p>', re.S)
HK = re.compile(r'\s*<p class="hk"[^>]*>.*?</p>', re.S)
EYP = re.compile(r'<p class="rx-ey"[^>]*>.*?</p>', re.S)
EYH = re.compile(r'<h2 class="rx-ey"[^>]*>.*?</h2>\s*<p class="rx-h"([^>]*)>(.*?)</p>', re.S)
WANT = re.compile(r'\.want \.hd:before\{[^{}]*\}')

def hero_label(s):
    out, pos, n = [], 0, 0
    for m in HERO.finditer(s):
        hm = re.compile(r"<h[12]\b").search(s, m.end())
        end = hm.start() if hm else -1
        if end < 0 or end - m.end() > 4000:
            continue
        seg = s[m.end():end]
        new, k = LABEL.subn("", seg)
        if k:
            out.append(s[pos:m.end()]); out.append(new); pos = end; n += k
    out.append(s[pos:])
    return "".join(out), n

def fix(path, site):
    s = open(path, encoding="utf-8").read(); o = s
    if site == "faindonesia":
        s = HK.sub("", s)
    else:
        s, _ = hero_label(s)
        if "rx-ey" in s:
            s = EYH.sub(lambda m: '<h2 class="rx-h"%s>%s</h2>' % (m.group(1), m.group(2)), s)
            s = EYP.sub("", s)
        if ".want .hd:before" in s:
            s = WANT.sub("", s)
    if s != o:
        if not DRY:
            open(path, "w", encoding="utf-8").write(s)
        return 1
    return 0

def main():
    tot = 0
    for site in ("faindonesia", "cariakuntan", "updatesak"):
        base, n = os.path.join(ROOT, "out", site), 0
        if site == "faindonesia":
            files = [os.path.join(base, "index.html")]
        else:
            files = [os.path.join(dp, f) for dp, _, fn in os.walk(base) for f in fn if f.endswith(".html")]
        for p in files:
            n += fix(p, site)
        print(site, "file berubah:", n); tot += n
    print("total:", tot, "| dry" if DRY else "")

if __name__ == "__main__":
    main()
