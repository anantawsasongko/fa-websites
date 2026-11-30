#!/usr/bin/env python3
"""Kurangi jejak "satu jaringan" CA/US -> FA (30 Nov 2026, Bos: "hilangkan dan selesaikan risiko" SEO).
1. US: kartu KAP DHN & KJA Farhani (blok <!--dhn-->...<!--/dhn-->) dibuang di semua halaman US; US = Pesan Konsultan,
   tabel rx28 US tetap (tidak menyebut nama kantor).
2. CA + US: setiap link ke faindonesia.co.id diberi rel="nofollow" (link tetap jalan untuk pengunjung, tidak mengalirkan PageRank).
Idempoten, --dry. JALANKAN PALING AKHIR untuk CA dan US (setelah caus_pesan_20261130.py dan thin_noindex)."""
import os, re, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = '--dry' in sys.argv
A = re.compile(r'<a\b([^>]*\bhref="https://(?:www\.)?faindonesia\.co\.id[^"]*"[^>]*)>')
def nf(m):
    at = m.group(1)
    if re.search(r'\brel="[^"]*nofollow', at): return m.group(0)
    if re.search(r'\brel="', at): at = re.sub(r'\brel="([^"]*)"', lambda r: 'rel="%s nofollow"' % r.group(1).strip(), at, count=1)
    else: at += ' rel="nofollow"'
    return '<a%s>' % at
stat = {}
for site in ('cariakuntan', 'updatesak'):
    n = d = 0
    for dp, _, fn in os.walk(os.path.join(ROOT, 'out', site)):
        for f in fn:
            if not f.endswith('.html'): continue
            p = os.path.join(dp, f); h = open(p, encoding='utf-8').read(); o = h
            if site == 'updatesak' and '<!--dhn-->' in h:
                h = re.sub(r'<!--dhn-->.*?<!--/dhn-->', '', h, flags=re.S); d += 1
            h = A.sub(nf, h)
            if h != o:
                n += 1
                if not DRY: open(p, 'w', encoding='utf-8').write(h)
    stat[site] = {'berubah': n, 'kartu_dhn_dibuang': d}
print(('[DRY] ' if DRY else '') + str(stat))
