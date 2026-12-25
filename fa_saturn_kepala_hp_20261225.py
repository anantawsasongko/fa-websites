# -*- coding: utf-8 -*-
"""25 Des 2026 (Bos: "Halaman saturn rusak", screenshot iPhone). Info klien di kepala Saturn terjepit jadi satu kata per baris
karena .eng boleh menyusut sampai nol. Sekarang di bawah 1100 px info klien punya baris sendiri; di HP dua dropdown berdampingan,
kepala tidak lengket (tingginya memakan layar), dan dua tombol mengambang diringkas. Hanya CSS. Idempoten, --dry."""
import os, sys, re
R = os.path.dirname(os.path.abspath(__file__)); DRY = "--dry" in sys.argv
APP = ["FA-Saturn_SIAP-UPLOAD-v4/saturn/index.html", "out/faindonesia/saturn/index.html", "out/faindonesia-saturn/saturn/index.html"]
CSS = """<style id="sat-kepala-hp">
@media(max-width:1100px){.top-inner{row-gap:10px}.top .eng{order:3;flex:1 0 100%}.top .ind{margin-left:auto}}
@media(max-width:900px){.top{position:static}.top .brand{flex:1 0 100%}.top .eng{order:2}.top .eng strong{white-space:normal}
.top .ind,.top .role{order:3;flex:1 1 0;min-width:0;margin:0;flex-direction:column;align-items:stretch;gap:5px}.top .ind select,.top .role select{width:100%;min-width:0;box-sizing:border-box;min-height:42px}
#faai-b{width:50px;height:50px;padding:0!important;justify-content:center;right:14px;bottom:14px}#faai-b .t{position:absolute!important;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
#faDonPill{bottom:18px!important}main,.shell{padding-bottom:84px}}
</style>"""
for p in APP:
    f = os.path.join(R, p); s = open(f, encoding="utf-8").read(); t = re.sub(r'<style id="sat-kepala-hp">.*?</style>\n?', "", s, flags=re.S)
    m = re.findall(r'<header class="top"[^>]*>|<div class="top"[^>]*>', t); assert len(m) == 1, (p, m)
    t = t.replace(m[0], CSS + "\n" + m[0]).replace("ganti peran di kanan atas", "ganti peran di atas")
    if t != s:
        print("ubah", p)
        if not DRY: open(f, "w", encoding="utf-8").write(t)
