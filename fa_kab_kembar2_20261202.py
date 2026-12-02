#!/usr/bin/env python3
"""2 Des 2026 (2): pola kabupaten kembar untuk 10 keluarga daerah FA lain + Papua Pegunungan.

Bos: "Kerjakan pola yang sama, tapi hati hati jangan tabrakan." dan "setiap halaman gak perlu tombolnya tulisannya sama
Chat Ananta, CPA ... Inti dari semuanya adalah 1 tombol yang mengarah ke WA saya."

Keluarga: 8 keluarga konsultan RS/klinik, /pendanaan-rumah-sakit/, /akuntan-forensik/ (semuanya sudah mencakup kabupaten
lain, hanya 24 kabupaten kembar dan Papua Pegunungan yang bolong). TIDAK dibuat: /laporan-tahunan-pt/ per kabupaten
(bertabrakan dengan /jasa-penyusunan-laporan-keuangan/kabupaten-x/ yang title-nya sudah memuat SABH), keluarga 113 kota
(laporan-tahunan-pt, pendampingan-audit, buku-besar, penerapan-psak, menjual-rs, direktur-rs, wilayah), fractional-cfo
(Kab. Bima dan Kupang sudah ada).

Cara kerja sama dengan fa_kab_kembar_20261202.py (salin halaman kabupaten saudara satu provinsi, data lokal dibangun
ulang, blok unik <!--fa-kab02-->, link masuk dari kota kembar, provinsi, pilar, sitemap). Tambahan: label tombol WA
utama di hero halaman baru disesuaikan layanan + daerah (link WA tetap sama). BEKERJA DI out/faindonesia, idempoten, --dry.
Jalankan SEBELUM fa_kab_kembar_20261202.py (script itu lalu menautkan halaman audit/LK baru ke halaman RS baru).
"""
import csv, glob, html, os, re, sys, urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
FA = os.path.join(ROOT, "out", "faindonesia")
sys.path[:0] = [os.path.join(ROOT, "shared"), os.path.join(ROOT, "shared", "wilayah"), os.path.join(ROOT, "fa_content"),
                os.path.join(ROOT, "cariakuntan"), ROOT]
import lokal as L  # noqa: E402
import kec as KC  # noqa: E402
import area_layanan as AL  # noqa: E402
import uniq_lokal_20261109 as U  # noqa: E402
from kab_kembar_20261202 import K, P  # noqa: E402

DRY = "--dry" in sys.argv
E = html.escape
D = "https://faindonesia.co.id"
TODAY = "2026-12-02"
AUD, LK = "jasa-audit-laporan-keuangan", "jasa-penyusunan-laporan-keuangan"

# keluarga -> (nama layanan untuk link, label tombol hero, objek layanan, kalimat khusus keluarga)
F = {
    "konsultan-rumah-sakit": ("Konsultan Rumah Sakit", "Konsultasi RS di {d}", "rumah sakit dan RSIA",
        "Pekerjaan yang paling sering diminta rumah sakit kabupaten: membaca ulang arus kas setelah klaim BPJS tertunda, menghitung tarif, dan menyiapkan laporan keuangan untuk bank."),
    "konsultan-klinik": ("Konsultan Klinik", "Konsultasi Klinik di {d}", "klinik pratama, klinik utama, dan klinik spesialis",
        "Klinik di kecamatan yang jauh dari pusat kabupaten biasanya butuh studi kelayakan, perhitungan kapitasi, dan laporan keuangan untuk izin dan kredit."),
    "konsultan-klinik-bpjs": ("Konsultan Klinik BPJS", "Tanya Klinik BPJS di {d}", "klinik yang bekerja sama dengan BPJS Kesehatan",
        "Fokusnya kapitasi per peserta, capaian KBK, biaya per kunjungan, dan rujukan, supaya kerja sama dengan BPJS tetap menguntungkan."),
    "konsultan-simrs": ("Konsultan SIMRS", "Tanya SIMRS di {d}", "rumah sakit dan klinik",
        "Yang biasanya dibutuhkan: memilih vendor SIMRS, menyiapkan rekam medis elektronik, dan menyambungkan data ke SATUSEHAT tanpa mengganggu klaim."),
    "konsultan-unit-cost-rumah-sakit": ("Konsultan Unit Cost Rumah Sakit", "Hitung Unit Cost RS di {d}", "rumah sakit dan klinik",
        "Unit cost dihitung per layanan dan per kelas dengan activity based costing, supaya tarif dan negosiasi dengan penjamin punya dasar angka."),
    "konsultan-farmasi-rumah-sakit": ("Konsultan Farmasi Rumah Sakit", "Tanya Farmasi RS di {d}", "instalasi farmasi rumah sakit dan klinik",
        "Fokusnya stok obat dan BMHP, selisih stok, obat kedaluwarsa, dan pola pembelian yang menekan kas."),
    "konsultan-bpjs-rumah-sakit": ("Konsultan BPJS Rumah Sakit", "Tanya Klaim BPJS RS di {d}", "rumah sakit mitra BPJS Kesehatan",
        "Fokusnya pending claim, dispute, koding INA-CBG, dan dampaknya ke arus kas rumah sakit."),
    "konsultan-akreditasi-rumah-sakit": ("Konsultan Akreditasi Rumah Sakit", "Tanya Akreditasi RS di {d}", "rumah sakit",
        "Pendampingan mengikuti standar akreditasi yang berlaku, dengan dokumen keuangan dan tata kelola yang siap ditelusur surveior."),
    "pendanaan-rumah-sakit": ("Pendanaan Rumah Sakit", "Diskusi Pendanaan RS di {d}", "rumah sakit, RSIA, dan klinik",
        "Sumber dana yang biasa dibahas: kredit bank, sewa guna usaha alat kesehatan, investor strategis, dan private equity, dimulai dari laporan keuangan yang bisa dibaca pemberi dana."),
    "akuntan-forensik": ("Akuntan Forensik", "Tanya Audit Investigasi di {d}", "perusahaan, yayasan, dan koperasi",
        "Audit investigasi biasanya diminta saat ada selisih kas, dugaan kecurangan pengadaan, atau sengketa antarpemegang saham, dan hasilnya harus bisa dipertanggungjawabkan."),
}
ALL_FAMS = set(F) | {AUD, LK}
changed, created = [], []


def P_(fam, slug): return os.path.join(FA, fam, slug, "index.html")
def rd(p): return open(p, encoding="utf-8").read()


def wt(p, new, old=None):
    if new == old:
        return
    (created if old is None else changed).append(os.path.relpath(p, FA))
    if not DRY:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(new)


W = os.path.join(ROOT, "shared", "wilayah")
DIST, VIL = {}, {}
for r in csv.reader(open(os.path.join(W, "districts.csv"), encoding="utf-8")):
    DIST.setdefault(r[1], []).append(r)
for v in csv.reader(open(os.path.join(W, "villages.csv"), encoding="utf-8")):
    VIL.setdefault(v[1], []).append(KC.tc(v[2]))
_M = {"01": "Januari", "02": "Februari", "03": "Maret", "04": "April", "05": "Mei", "06": "Juni", "07": "Juli",
      "08": "Agustus", "09": "September", "10": "Oktober", "11": "November", "12": "Desember"}
y, m, d = L.UPDATED.split("-")
TGL_REG = f"{int(d)} {_M[m]} {y}"


def rows_for(regs):
    out = []
    for rc in regs:
        p, n, nn, j = L.REGS[rc]
        for dd in sorted(DIST.get(rc, []), key=lambda x: x[2]):
            out.append(dict(kab=f"{j} {nn}", kec=KC.tc(dd[2]), desa=sorted(VIL.get(dd[0], [])), kode=dd[0]))
    return out


def hid(s): return re.sub(r"[^a-z0-9]+", "-", html.unescape(re.sub(r"<[^>]+>", "", s)).lower()).strip("-")[:60].rstrip("-")


# ---------------- uq-lokal ----------------
def fam_grup(fam): return U.FA_FAM.get(fam, ("kap", "rs"))


def faq_twin(f, f2, focus, grup, seed):
    a = re.findall(r'<details class="faq-i">.*?</details>', U.faq(f2, focus, grup, seed), re.S)
    b = re.findall(r'<details class="faq-i">.*?</details>', U.faq(f, focus, grup, seed), re.S)
    return "".join(a[:1] + b[1:])


def uq_block(loc, fam, seed, txt, twin_city=None):
    focus, grup = fam_grup(fam)
    U.TGL = TGL_REG
    if not twin_city:
        return U.blok("fa", loc, focus, grup, seed, txt)
    f = L.facts(loc)
    f2 = dict(f, label=f"wilayah {twin_city} (kota dan kabupaten)")
    h2 = L.pick(seed + "h", U.JUDUL[grup]).format(L=f["label"])
    tb = U.tabel(f2, focus).replace(f"<th>{E(f2['label'])}</th>", f"<th>Wilayah {E(twin_city)} (kota + kabupaten)</th>")
    note = (f"<p>Registri PPPK mencatat alamat kantor per nama kota tanpa memisahkan Kota {E(twin_city)} dan "
            f"{E(f['label'])}, jadi angka di atas adalah gabungan keduanya.</p>")
    parts = [U.M0, f"<h2>{E(h2)}</h2>", f"<p>{E(U.wilayah_kalimat(f, seed))}</p>", tb, note,
             f"<p>{E(U.tafsir(f2, focus, seed, 'fa'))}</p>", U.daftar_kec(f, seed, txt),
             '<div class="faq-acc">' + faq_twin(f, f2, focus, grup, seed) + '</div>',
             f'<p style="font-size:13px;color:var(--muted,#666)">Sumber: registri PPPK Kemenkeu ({L.SRC.replace("https://", "")}), data per {TGL_REG}; data wilayah administrasi Kemendagri. Jumlah kantor dihitung dari kota tercatat di registri.</p>',
             U.M1]
    return "".join(x for x in parts if x)


def put_uq(t, block):
    i = t.find(U.M0)
    m_ = U.FAQ_RE.search(t, i if i != -1 else 0)
    assert m_, "FAQ"
    if i == -1:
        return t[:m_.start()] + block + t[m_.start():]
    region = t[i:m_.start()]
    j = region.find(U.M1)
    inner, suffix = region[len(U.M0):j], region[j + len(U.M1):]
    prefix = inner[:inner.find("<h2")]
    b_inner = block[len(U.M0):-len(U.M1)]
    if '</summary><div class="dfb">' in inner:
        b_inner = b_inner.replace("</h2>", '</h2></summary><div class="dfb">', 1)
    return t[:i] + U.M0 + prefix + b_inner + U.M1 + suffix + t[m_.start():]


# ---------------- nama dan link ----------------
def swap_names(t, sib, new):
    pairs = [(sib["slug"], new["slug"]), (sib["label"], new["label"]), (sib["short"], new["short"])]
    for a, b in list(pairs):
        pairs += [(urllib.parse.quote(a), urllib.parse.quote(b)), (a.replace(" ", "+"), b.replace(" ", "+")), (a.upper(), b.upper())]
    for a, b in pairs:
        if a != b:
            t = t.replace(a, b)
    return t


def fix_links(t, new_slug, twin, planned):
    def rep(m_):
        f2 = m_.group(1)
        if os.path.exists(P_(f2, new_slug)) or (f2 in ALL_FAMS and planned):
            return m_.group(0)
        if twin and os.path.exists(P_(f2, twin)):
            return f'href="/{f2}/{twin}/"'
        return f'href="/{f2}/"'
    return re.sub(r'href="/([a-z0-9-]+)/' + re.escape(new_slug) + r'/"', rep, t)


def leftover(t, name):
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    return [body[max(0, m_.start() - 60):m_.end() + 40].replace("\n", " ")
            for m_ in re.finditer(r"\b" + re.escape(name) + r"\b", body, re.I)]


# ---------------- data lokal ----------------
def rebuild_area(t, lab, rows, nk, nd, prov, twin_html=""):
    t = re.sub(re.escape(E(lab)) + r", [^,<]+, (yang )?terdiri dari \d+ kecamatan dan [\d.]+ desa/kelurahan",
               lambda m_: f"{E(lab)}, {E(prov)}, {m_.group(1) or ''}terdiri dari {nk} kecamatan dan {nd} desa/kelurahan", t, count=1)
    for mk in ("rsw-area", "fanas-area"):
        a, b = t.find(f"<!--{mk}-->"), t.find(f"<!--/{mk}-->")
        if a == -1:
            continue
        blk = t[a:b]
        old_id = re.search(r'<h2 id="([^"]+)"', blk).group(1)
        h2 = f"Area Layanan di {E(lab)}: {nk} Kecamatan, {nd} Desa dan Kelurahan"
        nid = hid(h2)
        blk = re.sub(r'<h2 id="[^"]+">.*?</h2>', f'<h2 id="{nid}">{h2}</h2>', blk, count=1, flags=re.S)
        # Halaman kota kembar sering sudah memuat semua desa kabupaten ini (area "kota dan kabupaten").
        # Supaya tidak bertabrakan, halaman kabupaten cukup menulis kecamatan + jumlah desa.
        dup = twin_html and sum(1 for r in rows if f"Kecamatan {r['kec']}:" in twin_html) >= len(rows) / 2
        if dup:
            lines = ("<p>" + E(", ".join(f"{r['kec']} ({len(r['desa'])} desa/kelurahan)" for r in rows)) + ".</p>")
        else:
            lines = "".join(f'<p><b>Kecamatan {E(AL.kec_txt(lab, r["kec"]))}:</b> {E(", ".join(AL.desa_txt(x) for x in r["desa"]))}.</p>'
                            for r in rows if r["desa"])
        blk = re.sub(r"(<details[^>]*><summary>.*?</summary>).*?(</details>)", lambda m_: m_.group(1) + lines + m_.group(2),
                     blk, count=1, flags=re.S)
        t = t[:a] + blk + t[b:]
        t = re.sub(r'href="#' + re.escape(old_id) + r'">[^<]*</a>', f'href="#{nid}">{h2}</a>', t)
        return t
    assert "Area Layanan" not in t, "area block " + lab
    return t


CSS = ('<style id="fa-kab02-css">.kab02{max-width:760px;margin:18px 0 6px}.kab02 b.kh{display:block;font-size:17px;'
       'margin:0 0 6px}.kab02 p{margin:0 0 10px;line-height:1.6}.kab02 a{text-decoration:underline;'
       'text-underline-offset:3px}</style>')


def kab_block(fam, k, label, rows, is_prov=False):
    svc, _, obj, khusus = F[fam]
    wil = re.split(r"(?<=\.)\s", k["audit"])[0]  # kalimat pertama: gambaran wilayah
    top = [r["kec"] for r in sorted(rows, key=lambda r: -len(r["desa"]))[:3]]
    kec = f" Kecamatan dengan desa terbanyak: {', '.join(top)}." if top and not is_prov else ""
    link = ""
    if not is_prov and os.path.exists(P_(fam, k["kota"])):
        link = f'<p>Untuk Kota {E(k["nama"])}, lihat <a href="/{fam}/{k["kota"]}/">{E(svc)} Kota {E(k["nama"])}</a>.</p>'
    h = f"{svc} untuk {obj} di {label}"
    return (f'<!--fa-kab02-->{CSS}<div class="kab02"><b class="kh">{E(h)}</b><p>{E(wil)}{E(kec)}</p>'
            f"<p>{E(khusus)}</p>{link}</div><!--/fa-kab02-->")


def put_kab(t, block):
    t = re.sub(r"<!--fa-kab02-->.*?<!--/fa-kab02-->", "", t, flags=re.S)
    k = t.find('<nav aria-label="Peta Isi"')
    if k == -1:
        k = t.find("<h2", t.find("</h1>"))
    assert k != -1, "peta isi"
    return t[:k] + block + t[k:]


def hero_button(t, label):
    m_ = re.search(r'(<a class="btn solid" href="https://wa\.me/[^"]*"[^>]*>)([^<]*)(</a>)', t)
    if not m_:
        return t
    return t[:m_.start(2)] + E(label) + t[m_.end(2):]


def add_capital(t, short, full, ibu):
    """Sisipkan nama pusat pemerintahan di title/og/twitter (<=60) dan description (<=158)."""
    tm = re.search(r"<title>(.*?)</title>", t, re.S)
    old_t = html.unescape(tm.group(1))
    new_t = old_t
    for nm in (short, full):
        if nm in old_t and f"({ibu})" not in old_t:
            cand = old_t.replace(nm, f"{nm} ({ibu})", 1)
            if len(cand) <= 60:
                new_t = cand
                break
            cand2 = re.sub(r"\s*\|\s*FA Indonesia$", "", cand)
            if len(cand2) <= 60:
                new_t = cand2
                break
    dm = re.search(r'<meta content="([^"]*)" name="description"/>', t)
    old_d = html.unescape(dm.group(1)) if dm else ""
    new_d = old_d
    if old_d and full in old_d and ibu not in old_d:
        cand = old_d.replace(full, f"{full} ({ibu} dan sekitarnya)", 1)
        if len(cand) > 158:
            cand = old_d.replace(full, f"{full} ({ibu})", 1)
        if len(cand) <= 158:
            new_d = cand
    for a, b in ((old_t, new_t), (old_d, new_d)):
        if a and a != b:
            t = t.replace(E(a, quote=True), E(b, quote=True)).replace(E(a, quote=False), E(b, quote=False))
    return t


def fix_desc_kec(t, srows, rows, nk):
    """Meta description keluarga RS memuat nama kecamatan saudara ("...: Ajibarang, Banyumas, dan kecamatan lain")."""
    names = [r["kec"] for r in rows]
    snames = {r["kec"] for r in srows}

    def rep_list(m_):
        old = [x.strip() for x in m_.group(1).split(",")]
        if not all(x in snames for x in old):
            return m_.group(0)
        return ": " + ", ".join(names[:len(old)]) + ", dan kecamatan lain"
    t = re.sub(r": ([A-Z][^:<>\"]*?), dan kecamatan lain", rep_list, t)

    def rep_inc(m_):
        if m_.group(2) not in snames:
            return m_.group(0)
        return f"Mencakup {nk} kecamatan, termasuk {names[0]}"
    t = re.sub(r"Mencakup (\d+) kecamatan, termasuk ([^.<\"]+)", rep_inc, t)
    return t


def check_page(t, path):
    import json
    assert t.count("<h1") == 1, path
    assert t.count("<details") == t.count("</details>"), path
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        json.loads(j)


def sibling(fam, prov):
    for p in sorted(glob.glob(os.path.join(FA, fam, "kabupaten-*", "index.html"))):
        s = p.split(os.sep)[-2]
        if s in K:
            continue
        loc = L.resolve(s)
        if loc and loc["prov"] == prov:
            return s, loc
    return None


NEW = {f: [] for f in F}
ITEMS = {}
for slug, k in K.items():
    loc = L.resolve(slug)
    prov = loc["prov"]
    rows = rows_for(loc["regs"])
    nk, nd = len(rows), sum(len(r["desa"]) for r in rows)
    new = dict(label=loc["label"], short=f"Kab. {k['nama']}", slug=slug, name=k["nama"])
    for fam in F:
        sib = sibling(fam, prov)
        assert sib, (fam, prov)
        sslug, sloc = sib
        sn = sloc["name"]
        sibd = dict(label=sloc["label"], short=f"Kab. {sn}", slug=sslug, name=sn)
        srows = rows_for(sloc["regs"])
        p = P_(fam, slug)
        old = rd(p) if os.path.exists(p) else None
        t = rd(P_(fam, sslug))
        sbare, nbare = sslug[len("kabupaten-"):], slug[len("kabupaten-"):]

        def bare(m_, nbare=nbare, slug=slug):
            f2 = m_.group(1)
            for c in (slug, nbare):
                if os.path.exists(P_(f2, c)) or (c == slug and f2 in ALL_FAMS):
                    return f'href="/{f2}/{c}/"'
            return f'href="/{f2}/"'
        t = re.sub(r'href="/([a-z0-9-]+)/' + re.escape(sbare) + r'/"', bare, t)
        t = swap_names(t, sibd, new)
        t = fix_links(t, slug, k["kota"], True)
        tw = rd(P_(fam, k["kota"])) if os.path.exists(P_(fam, k["kota"])) else ""
        t = rebuild_area(t, new["label"], rows, nk, nd, prov, tw)
        t = put_uq(t, uq_block(loc, fam, f"{fam}/{slug}", t, twin_city=k["nama"]))
        t = put_kab(t, kab_block(fam, k, new["label"], rows))
        t = hero_button(t, F[fam][1].format(d=new["short"]))
        t = fix_desc_kec(t, srows, rows, nk)
        t = add_capital(t, new["short"], new["label"], k["ibu"])
        sk = {r["kec"] for r in srows} - {r["kec"] for r in rows} - {sn}
        body = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
        hits = sorted({x for x in sk if len(x) > 4 and re.search(r"\b" + re.escape(x) + r"\b", body)})
        if hits:
            print("SISA KECAMATAN", fam, slug, hits[:5])
        # angka saudara yang tertinggal
        snk, snd = len(srows), sum(len(r["desa"]) for r in srows)
        for pat in (f"{snk} kecamatan dan {snd}", f"{snk} Kecamatan, {snd}"):
            if pat in t and (snk, snd) != (nk, nd):
                print("SISA ANGKA", fam, slug, pat)
        lo = [x for x in leftover(t, sn) if sn not in new["label"]]
        if lo:
            print("SISA NAMA", fam, slug, "<-", sslug, len(lo), lo[:2])
        check_page(t, p)
        wt(p, t, old)
        NEW[fam].append(slug)
        ITEMS.setdefault((fam, prov), []).append((slug, k["kota"], new["label"], nk))

# ---------------- Papua Pegunungan ----------------
for pslug, k in P.items():
    loc = L.resolve(pslug)
    f = L.facts(loc)
    kabs = sorted(loc["regs"], key=lambda c: L.REGS[c][2])
    for fam in F:
        tslug = k["template"]
        tloc = L.resolve(tslug)
        p = P_(fam, pslug)
        old = rd(p) if os.path.exists(p) else None
        t = rd(P_(fam, tslug))
        sibd = dict(label=tloc["label"], short=tloc["label"], slug=tslug, name=tloc["name"])
        new = dict(label=loc["label"], short=loc["label"], slug=pslug, name=k["nama"])
        t = swap_names(t, sibd, new)
        t = t.replace(tloc["name"], k["nama"]).replace(urllib.parse.quote(tloc["name"]), urllib.parse.quote(k["nama"]))
        t = fix_links(t, pslug, None, True)
        # daftar kabupaten: klon <li> pertama ke keluarga ini
        lis = list(re.finditer(r'<li><a href="/' + fam + r'/([a-z0-9-]+)/">([^<]*)</a> <small>\(\d+ kecamatan\)</small></li>', t))
        assert lis, ("li", fam)
        first = lis[0]
        prefix = re.sub(r"\s*Merauke$|\s*Kabupaten Merauke$", "", first.group(2))
        items = []
        for rc in kabs:
            nn = L.REGS[rc][2]
            s = L.slug(f"kabupaten {nn}")
            if not os.path.exists(P_(fam, s)):
                continue
            items.append(f'<li><a href="/{fam}/{s}/">{E(prefix)} Kabupaten {E(nn)}</a> <small>({len(DIST.get(rc, []))} kecamatan)</small></li>')
        t = t[:lis[0].start()] + "".join(items) + t[lis[-1].end():]
        n = len(items)
        t = re.sub(r"di \d+ Kabupaten dan Kota di", f"di {n} Kabupaten dan Kota di", t)
        t = re.sub(r"(-di-)\d+(-kabupaten-dan-kota-di)", lambda m_: f"{m_.group(1)}{n}{m_.group(2)}", t)
        t = re.sub(r"\d+ kabupaten dan kota dengan [\d.]+ kecamatan dan [\d.]+ desa/kelurahan",
                   f"{n} kabupaten dengan {L.rp(f['n_kec'])} kecamatan dan {L.rp(f['n_desa'])} desa/kelurahan", t)
        t = re.sub(r"(seluruh " + re.escape(k["nama"]) + r": )\d+ kabupaten dan kota", lambda m_: f"{m_.group(1)}{n} kabupaten", t)
        nm2 = [L.REGS[rc][2] for rc in kabs]
        t = re.sub(r"(di " + re.escape(k["nama"]) + r": )[^.<\"]*?, dan \d+ kabupaten/kota lain\.",
                   lambda m_: f"{m_.group(1)}{nm2[0]}, {nm2[1]}, dan {len(nm2) - 2} kabupaten lain.", t)
        t = put_uq(t, uq_block(loc, fam, f"{fam}/{pslug}", t))
        t = put_kab(t, kab_block(fam, k, loc["label"], [], is_prov=True))
        t = hero_button(t, F[fam][1].format(d=k["nama"]))
        t = add_capital(t, k["nama"], loc["label"], k["ibu"])
        lo = leftover(t, tloc["name"])
        if lo:
            print("SISA NAMA", fam, pslug, len(lo), lo[:2])
        check_page(t, p)
        wt(p, t, old)
        NEW[fam].append(pslug)


def edit(p, fn):
    old = rd(p)
    wt(p, fn(old), old)


# ---------------- link masuk ----------------
# kota kembar
for slug, k in K.items():
    for fam in F:
        p = P_(fam, k["kota"])
        if not os.path.exists(p):
            continue
        blk = (f'<!--fa-kab02-twin--><p class="kab02-x">Rumah sakit, klinik, atau perusahaan di Kabupaten {E(k["nama"])} ({E(k["ibu"])} dan sekitarnya)? '
               f'Lihat <a href="/{fam}/{slug}/">{E(F[fam][0])} Kabupaten {E(k["nama"])}</a>.</p><!--/fa-kab02-twin-->')
        if fam == "akuntan-forensik":
            blk = blk.replace("Rumah sakit, klinik, atau perusahaan", "Perusahaan, yayasan, atau koperasi")

        def fn(t, blk=blk):
            t = re.sub(r"<!--fa-kab02-twin-->.*?<!--/fa-kab02-twin-->", "", t, flags=re.S)
            m_ = U.FAQ_RE.search(t)
            assert m_
            return t[:m_.start()] + blk + t[m_.start():]
        edit(p, fn)


# provinsi: klon <li> kota kembar
def prov_fn(t, fam, items):
    added = 0
    for slug, kota, label, nk in items:
        if f'href="/{fam}/{slug}/"' in t:
            continue
        m_ = re.search(r'<li><a href="/' + fam + "/" + kota + r'/">([^<]*)</a> <small>\(\d+ kecamatan\)</small></li>', t)
        if not m_:
            print("LI KOTA TIDAK ADA", fam, kota)
            continue
        txt = re.sub(r"\b" + re.escape(label.split(" ", 1)[1]) + r"$", label, m_.group(1))
        li = f'<li><a href="/{fam}/{slug}/">{txt}</a> <small>({nk} kecamatan)</small></li>'
        t = t[:m_.end()] + li + t[m_.end():]
        added += 1
    if added:
        t = re.sub(r"(\d+)( [Kk]abupaten dan [Kk]ota)", lambda m_: f"{int(m_.group(1)) + added}{m_.group(2)}", t)
    return t


for (fam, prov), items in ITEMS.items():
    pp = P_(fam, "provinsi-" + L.slug(prov))
    if os.path.exists(pp):
        edit(pp, lambda t, fam=fam, items=items: prov_fn(t, fam, items))


# pilar: klon link kota kembar (format "Malang" -> "Kabupaten Malang"); provinsi baru setelah Papua Selatan
def pilar_fn(t, fam):
    for slug in NEW[fam]:
        if f'href="/{fam}/{slug}/"' in t:
            continue
        if slug in K:
            kota = K[slug]["kota"]
            m_ = re.search(r'<a href="/' + fam + "/" + kota + r'/">([^<]*)</a>', t)
            if not m_:
                print("PILAR KOTA TIDAK ADA", fam, kota)
                continue
            t = t[:m_.end()] + f' · <a href="/{fam}/{slug}/">Kabupaten {E(K[slug]["nama"])}</a>' + t[m_.end():]
        else:
            m_ = re.search(r'<a href="/' + fam + r'/provinsi-papua-selatan/">([^<]*)</a>', t)
            if not m_:
                print("PILAR PROV TIDAK ADA", fam)
                continue
            txt = m_.group(1).replace("Papua Selatan", P[slug]["nama"])
            t = t[:m_.end()] + f' · <a href="/{fam}/{slug}/">{E(txt)}</a>' + t[m_.end():]
    return t


for fam in F:
    edit(os.path.join(FA, fam, "index.html"), lambda t, fam=fam: pilar_fn(t, fam))

# sitemap
urls = [f"/{fam}/{s}/" for fam in F for s in NEW[fam]]


def sm(t):
    add = "".join(f"<url><loc>{D}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls if f"<loc>{D}{u}</loc>" not in t)
    return t.replace("</urlset>", add + "</urlset>", 1) if add else t


edit(os.path.join(FA, "sitemap.xml"), sm)
print(f"{'DRY ' if DRY else ''}baru {len(created)}, berubah {len(changed)}")
