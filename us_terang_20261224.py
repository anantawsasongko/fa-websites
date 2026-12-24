#!/usr/bin/env python3
"""US: kotak yang jadi hitam di perangkat mode gelap padahal halamannya putih, dibuang aturannya (24 Des 2026). Idempoten."""
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "updatesak"); n = 0
X = re.compile(r"@media ?\(prefers-color-scheme: ?dark\)\{(?:[^{}]*\{[^{}]*\})*\}")
for d, _, f in os.walk(R):
    for x in f:
        if x == "index.html":
            p = os.path.join(d, x); t = open(p, encoding="utf-8").read(); b = X.sub("", t)
            if b != t: open(p, "w", encoding="utf-8").write(b); n += 1
print("halaman", n)
