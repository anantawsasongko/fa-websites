#!/usr/bin/env python3
"""CA dan US: nama dan logo KAP DHN dan KJA Farhani dilepas dari kalimat jasa (24 Des 2026, lanjutan fa_lepas_kap_kja).
Daftar registri Kemenkeu (data/izin.json dan daftar kantor per kota) tetap: itu data publik semua kantor.
Editor jurnal (Farhani) tetap: itu perorangan. Idempoten, --dry tidak menulis. Jalankan SEBELUM bagan_lipat_20261224.py."""
import os, re, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
D = r"KAP DHN (?:&amp;|&|dan) Rekan"; J = r"KJA Farhani(?: K\.N\.(?=[\s,]|[^<\"\s]))?"
A = [
 (r"KJA Farhani</b>, Kantor Jasa Akuntansi berizin Kementerian Keuangan \(KMK No\. 232/KM\.1/PPPK/2020\)", "Kantor Jasa Akuntansi</b> berizin Kementerian Keuangan"),
 (r"KJA Farhani adalah Kantor Jasa Akuntansi berizin", "Pembukuan dikerjakan Kantor Jasa Akuntansi berizin"),
 (r"KJA Farhani K\.N\., Kantor Jasa Akuntansi, menyusun", "Kantor Jasa Akuntansi berizin menyusun"),
 (D + r", Kantor Akuntan Publik terdaftar OJK, untuk", "Kantor Akuntan Publik terdaftar OJK, untuk"),
 (r", izin KMK No\. (?:232/KM\.1/PPPK/2020|592/KM\.1/2023)", ""),
 (r"<b>KJA Farhani</b>", "<b>Kantor Jasa Akuntansi berizin</b>"),
 (r"<b>" + D + "</b>", "<b>Kantor Akuntan Publik berizin</b>"),
 (r"oleh " + D + r" yang terdaftar OJK", "oleh KAP yang terdaftar OJK"),
 (D + r" yang terdaftar OJK", "KAP yang terdaftar OJK"),
 (D + r" \(terdaftar OJK\)", "KAP yang terdaftar OJK"),
 (r"akuntan publik " + D + r" yang pemimpin rekannya", "akuntan publik dari KAP berizin yang pemimpin rekannya"),
 (r"Akuntan publik dari " + D + r"\.", "Akuntan publik dari KAP berizin."),
 (D, "KAP berizin"),
 (r'"name": "KJA Farhani"', '"name": "CariAkuntan"'),
 (r"Tim KJA Farhani menyusun", "Tim KJA berizin menyusun"),
 (r"tim KJA Farhani", "tim KJA berizin"),
 (r"KJA Farhani berkantor", "Kantor Jasa Akuntansi yang mengerjakan berkantor"),
 (r"KJA Farhani yang menyusun", "KJA berizin yang menyusun"),
 (r"KJA Farhani K\.N\.(?= [a-z]|,)", "KJA berizin"),
 (r"KJA Farhani K\.N\.", "KJA berizin."),
 (r"KJA Farhani", "KJA berizin"),
 (r"Rekanan yang Kami Sarankan", "Siapa yang Mengerjakan"),
]
A = [(re.compile(a), b) for a, b in A]
n = 0
for s in ("cariakuntan", "updatesak"):
    for d, _, fs in os.walk(os.path.join(ROOT, "out", s)):
        for f in fs:
            p = os.path.join(d, f)
            if not DRY and f in ("kap-dhn-mark.png", "kja-farhani-mark.png"): os.remove(p); continue
            if not (f.endswith(".html") or f in ("llms.txt", "llms-full.txt")): continue
            t = a = open(p, encoding="utf-8").read()
            if "DHN" not in t and "KJA Farhani" not in t: continue
            for r, b in A: t = r.sub(b, t)
            # "(profil)" dulu tautan ke halaman kantor, sekarang teks yatim
            t = re.sub(r" ?\(profil\)(?=[<.,])", "", t); t = re.sub(r"\.? Profil(?=</li>)", ".", t)
            if t != a:
                n += 1
                if not DRY: open(p, "w", encoding="utf-8").write(t)
print("halaman berubah", n)
