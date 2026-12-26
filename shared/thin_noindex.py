"""Noindex halaman programatik tipis + keluarkan dari sitemap (4 Nov 2026).

Aturan:
- cariakuntan: /kdmp/<prov>/<kab>/<desa>/ (level 3) dan /kota/<kota>/kecamatan/<kec>/ -> noindex,follow
- faindonesia: /wilayah/<kota>/kecamatan/<kec>/ -> noindex,follow; sitemap-kecamatan.xml tidak diiklankan
Hub (provinsi, kabupaten, kota, kota x layanan) tetap index.
17 Nov 2026 (Bos: "noindex halaman tipis CA, sisakan kota, cek izin, artikel"): cariakuntan sekarang juga noindex,follow
untuk SEMUA /kdmp/ (beranda, provinsi, kabupaten, desa), hub /kota/<kota>/kecamatan/, dan semua kawasan bisnis
(/kota/<kota>/<kawasan>/ + 4 halaman layanannya). Kawasan dikenali dari struktur folder (punya anak kap/ atau kjpp/).
20 Nov 2026 (Bos setuju CA diciutkan jadi alat/direktori): cariakuntan juga noindex,follow untuk 9 halaman
layanan per kota yang isinya penawaran jasa tanpa data registri (CA_JASA di bawah, niatnya sama dengan halaman FA),
dan /kota/<kota>/{kap,kja,kjpp}/ yang daftar registrinya kosong (0 kantor aktif jenis itu di kota tersebut).
Yang tetap index: /kota/<kota>/ dan /kota/<kota>/{kap,kja,kjpp}/ yang punya daftar kantor aktif.
27 Nov 2026 (Bos: "tidak berbenturan di google"): 10 halaman pilar jasa CA (CA_PILAR) ikut noindex,follow; kueri jasa milik FA.
28 Nov 2026 (Bos: CA jualan sendiri konsultasi, audit, penyusunan LK per kota): /kota/<kota>/jasa-laporan-keuangan/ dikeluarkan
dari CA_JASA dan index lagi dengan sudut "Susun Laporan Keuangan di <Kota> oleh KJA Berizin" (caus_reach_20261128.py).
30 Nov 2026 (Bos: "hilangkan dan selesaikan risiko" SEO): (a) /kota/<kota>/{kap,kja,kjpp,jasa-laporan-keuangan}/ yang 0 impresi
di GSC 23 Okt sampai 27 Nov 2026 -> noindex,follow (daftar yang DAPAT impresi: fa_content/kw20261130/gsc_kota_impresi.txt, 162 URL;
hub /kota/<kota>/ tetap index); (b) /cek-wajib-audit/ noindex,follow karena kueri "wajib audit" milik artikel FA
/artikel/kapan-perusahaan-wajib-diaudit/ (hindari kanibalisasi; kuis tetap bisa dipakai dari kalender).
12 Des 2026 (Bos: "Ya pangkas", "turutin aturan Google"): FA jatuh seluruh situs 8-9 Des (GSC: 3.367 impresi/930 halaman pada 7 Des
jadi 240/37 pada 9 Des) bersamaan December 2026 spam update. FA sekarang noindex,follow untuk SEMUA halaman daerah turunan
keluarga layanan (FA_FAM: <keluarga>/<kota|kabupaten|provinsi>/...). Yang tetap index: beranda, pilar tiap keluarga, artikel,
profil, halaman satuan, dan satu halaman per kota /wilayah/<kota>/. Semua sitemap*.xml FA ikut dibersihkan.
JANGAN dibuka lagi tanpa keputusan Bos dan data GSC yang pulih.
26 Des 2026: /kota/<kota>/ CA dirombak dari data registri (shared/pppk/kota.py). Yang index hanya kota di fa_content/kota26/indeks.txt; robots dan sitemap-nya diatur kota.py.
Idempoten. Dipanggil dari prep.py setelah semua build. Mode lokal: python3 shared/thin_noindex.py out cariakuntan [--dry]
"""
import os, re

META = '<meta name="robots" content="noindex,follow">'
CA_JASA = ("kap-murah|konsultan-rumah-sakit|laporan-tahunan-pt|konsultan-psak|"
           "jasa-buku-besar|pendampingan-audit|akuntan-forensik|konsultan-pajak")
# 27 Nov 2026 (tiga situs, tiga niat): pilar jasa CA yang kuerinya milik FA -> noindex,follow.
CA_PILAR = ("konsultan-rumah-sakit|konsultan-psak|jasa-buku-besar|pendampingan-audit|akuntan-forensik|"
            "laporan-keuangan-sabh|jasa-pembukuan(?:/[^/]+)?|layanan/jasa-laporan-keuangan|layanan/laporan-tahunan-pt")
_GSC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fa_content", "kw20261130", "gsc_kota_impresi.txt")
CA_GSC_KEEP = set(open(_GSC, encoding="utf-8").read().split()) if os.path.exists(_GSC) else None
CA_SVC = re.compile(r"^kota/([^/]+/(?:kap|kja|kjpp|jasa-laporan-keuangan))/index\.html$")
CA_REG = re.compile(r"^kota/[^/]+/(kap|kja|kjpp)/index\.html$")
# 12 Des 2026: keluarga layanan FA yang punya turunan per daerah (pilar <keluarga>/ tetap index, turunannya noindex)
FA_FAM = ("pendanaan-rumah-sakit|konsultan-unit-cost-rumah-sakit|konsultan-simrs|konsultan-rumah-sakit|konsultan-klinik|"
          "konsultan-klinik-bpjs|konsultan-farmasi-rumah-sakit|konsultan-bpjs-rumah-sakit|konsultan-akreditasi-rumah-sakit|"
          "jasa-penyusunan-laporan-keuangan|jasa-audit-laporan-keuangan|akuntan-forensik|menjual-rumah-sakit|laporan-tahunan-pt|"
          "konsultan-penerapan-psak|jasa-pendampingan-audit|jasa-buku-besar|direktur-rumah-sakit|fractional-cfo|"
          "laporan-keuangan-[a-z0-9-]+|audit-laporan-keuangan-[a-z0-9-]+|jasa-penyusunan-laporan-keuangan-bpr|jasa-audit-laporan-keuangan-bpr")
# 12 Des 2026 (Bos: "Fokus ke Indonesia tengah dan Indonesia timur"): halaman audit kota WITA/WIT yang punya isi lokal unik
# (blok fa-lok26 / fa-tim02a) TETAP index. Kota lain cukup diwakili /wilayah/<kota>/.
FA_KEEP_AUDIT = set("ambon balikpapan baubau biak bima bitung denpasar fakfak gorontalo jayapura kendari kolaka kupang labuan-bajo luwuk makassar mamuju manado manokwari mataram maumere merauke morowali palu parepare samarinda sorong sumbawa-besar ternate timika weda".split())
# 12 Des 2026 (Bos: "deteksi wilayah yang tidak berpotensi menghadirkan lead, hapus aja"): /wilayah/<kota>/ tanpa potensi
# di GSC 8 Sep sampai 7 Des 2026 -> noindex,follow + keluar sitemap. Ambang: kota WIB < 2 klik DAN < 100 impresi;
# kota WITA/WIT (fokus Bos) 0 klik DAN < 10 impresi. Halaman tidak dihapus fisik supaya link internal tidak putus.
FA_DROP_WILAYAH = set("bandar-lampung banjarnegara batam batu bogor brebes cilacap cilegon dumai jambi jepara kediri lhokseumawe lumajang mojokerto nabire palopo pematangsiantar probolinggo purbalingga purworejo salatiga serang tangerang-selatan tanjungpinang tasikmalaya tual tuban".split())
# 16 Des 2026 (Bos: "Pangkas ke kota nyata"): FA tinggal kota yang ada klien atau bukti kerja nyata.
# Klien FA: Jakarta, Bekasi, Sukabumi. Indonesia tengah dan timur: klien KAP DHN (Bali, NTB, NTT, Papua),
# lead (Mataram, Kalimantan Selatan), dan kota yang pernah menghasilkan klik di GSC 8 Sep sampai 7 Des.
# Kota lain: /wilayah/<kota>/ dan /jasa-audit-laporan-keuangan/<kota>/ noindex lalu 301 lewat fa_lebur_20261213.py.
FA_KOTA_NYATA = set("jakarta bekasi sukabumi denpasar mataram kupang labuan-bajo makassar kendari banjarmasin banjarbaru samarinda balikpapan manado palu jayapura".split())
FA_KEEP_AUDIT &= FA_KOTA_NYATA
FA_DROPW = re.compile(r"^wilayah/([^/]+)/index\.html$")
FA_KEEP = re.compile(r"^jasa-audit-laporan-keuangan/([^/]+)/index\.html$")
RULES = {
    "cariakuntan": [re.compile(r"^kdmp/(?:[^/]+/)*index\.html$"),
                    re.compile(r"^kota/[^/]+/(?:.+/)?index\.html$"),  # 16 Des 2026: semua halaman kota CA noindex
                    re.compile(r"^kota/[^/]+/kecamatan/(?:[^/]+/)?index\.html$"),
                    re.compile(r"^kota/[^/]+/(?:%s)/index\.html$" % CA_JASA),
                    re.compile(r"^(?:%s)/index\.html$" % CA_PILAR),
                    re.compile(r"^cek-wajib-audit/index\.html$")],
    "faindonesia": [re.compile(r"^wilayah/[^/]+/.+/index\.html$"),
                    re.compile(r"^(?:%s)/.+/index\.html$" % FA_FAM)],
}
DOMAIN = {"cariakuntan": "https://ca.faindonesia.co.id", "faindonesia": "https://faindonesia.co.id"}


def _url(site, rel):
    return DOMAIN[site] + "/" + rel[: -len("index.html")]


def _kawasan_prefixes(root):
    """kota/<kota>/<kawasan>/ = folder yang punya anak kap/ atau kjpp/ (folder layanan tingkat kota tidak punya)."""
    kroot = os.path.join(root, "kota")
    res = set()
    if not os.path.isdir(kroot):
        return res
    for city in os.listdir(kroot):
        cp = os.path.join(kroot, city)
        if not os.path.isdir(cp):
            continue
        for s in os.listdir(cp):
            sp = os.path.join(cp, s)
            if os.path.isdir(sp) and (os.path.exists(os.path.join(sp, "kap", "index.html")) or os.path.exists(os.path.join(sp, "kjpp", "index.html"))):
                res.add("kota/%s/%s/" % (city, s))
    return res


def _reg_kosong(path, jenis):
    """True bila halaman /kota/<kota>/<jenis>/ tidak punya kantor aktif jenis itu di blok registri (pk-sum)."""
    h = open(path, encoding="utf-8").read()
    m = re.search(r'<div class="pk-sum">(.*?)</div>', h, re.S)
    if not m:
        return True
    a = re.search(r"<b>%s \d+</b> \((\d+) aktif\)" % jenis.upper(), m.group(1))
    return not a or int(a.group(1)) == 0


def run(out_root, sites=None, dry=False):
    stats = {}
    for site, pats in RULES.items():
        if sites and site not in sites:
            continue
        root = os.path.join(out_root, site)
        if not os.path.isdir(root):
            continue
        kaw = _kawasan_prefixes(root) if site == "cariakuntan" else set()
        urls, n = set(), 0
        for d, _, fs in os.walk(root):
            if "index.html" not in fs:
                continue
            p = os.path.join(d, "index.html")
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            hit = any(r.match(rel) for r in pats) or (kaw and any(rel.startswith(k) for k in kaw))
            if not hit and site == "faindonesia":
                md = FA_DROPW.match(rel)
                hit = bool(md) and (md.group(1) in FA_DROP_WILAYAH or md.group(1) not in FA_KOTA_NYATA)
            if hit and site == "faindonesia":
                mk = FA_KEEP.match(rel)
                if mk and mk.group(1) in FA_KEEP_AUDIT:
                    hit = False
            if not hit and site == "cariakuntan":
                mr = CA_REG.match(rel)
                hit = bool(mr) and _reg_kosong(p, mr.group(1))
            if not hit and site == "cariakuntan" and CA_GSC_KEEP is not None:
                ms = CA_SVC.match(rel)
                hit = bool(ms) and ms.group(1) not in CA_GSC_KEEP
            if not hit:
                continue
            urls.add(_url(site, rel))
            h = open(p, encoding="utf-8").read()
            # 12 Des 2026: buang SEMUA meta robots (urutan atribut apa pun, mis. <meta content="index,follow" name="robots"/>)
            # supaya tidak ada dua tag yang bertentangan, lalu pasang satu META.
            h2 = re.sub(r'<meta\b(?=[^>]*\bname="robots")[^>]*>\s*', "", h)
            if META not in h2:
                h2 = h2.replace("<head>", "<head>" + META, 1) if "<head>" in h2 else re.sub(r"(<head[^>]*>)", r"\1" + META, h2, 1)
            if h2 != h:
                if not dry:
                    open(p, "w", encoding="utf-8").write(h2)
                n += 1
        # sitemap utama: buang URL yang noindex
        removed = 0
        for sm in sorted(f for f in os.listdir(root) if re.match(r"sitemap[\w-]*\.xml$", f) and f != "sitemap-kecamatan.xml"):
            sp = os.path.join(root, sm)
            if os.path.exists(sp):
                s = open(sp, encoding="utf-8").read()
                parts = re.split(r"(?=\s*<url>)", s)
                keep = []
                for part in parts:
                    m = re.search(r"<loc>([^<]+)</loc>", part)
                    if m and m.group(1) in urls:
                        removed += 1
                        continue
                    keep.append(part)
                s2 = "".join(keep)
                if "</urlset>" not in s2:
                    s2 = s2.rstrip() + "\n</urlset>\n"
                if not dry:
                    open(sp, "w", encoding="utf-8").write(s2)
        # sitemap-kecamatan: hapus file dan barisnya di robots.txt
        for extra in ("sitemap-kecamatan.xml",):
            ep = os.path.join(root, extra)
            if os.path.exists(ep) and not dry:
                os.remove(ep)
        rp = os.path.join(root, "robots.txt")
        if os.path.exists(rp):
            r = open(rp, encoding="utf-8").read()
            r2 = re.sub(r"(?m)^Sitemap: \S*sitemap-kecamatan\.xml\s*\n?", "", r)
            if r2 != r and not dry:
                open(rp, "w", encoding="utf-8").write(r2)
        stats[site] = {"noindex_pages": len(urls), "changed": n, "removed_from_sitemap": removed}
    return stats


if __name__ == "__main__":
    import sys, json
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    print(json.dumps(run(a[0] if a else "out", a[1:] or None, "--dry" in sys.argv), indent=1))


GA_SITE = {"cariakuntan": "G-ST6NBQ1D77", "updatesak": "G-ZFJDEKN947"}  # FA tetap G-09VZKH3JRJ


def ga_split(out_root, old="G-09VZKH3JRJ"):
    st = {}
    for site, new in GA_SITE.items():
        n = 0
        for d, _, fs in os.walk(os.path.join(out_root, site)):
            for f in fs:
                if f.endswith((".html", ".js")):
                    p = os.path.join(d, f)
                    try:
                        h = open(p, encoding="utf-8").read()
                    except UnicodeDecodeError:
                        continue
                    if old in h:
                        open(p, "w", encoding="utf-8").write(h.replace(old, new)); n += 1
        st[site] = n
    return st
