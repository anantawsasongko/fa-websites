#!/usr/bin/env python3
"""2 Des 2026: halaman audit LK dan penyusunan LK untuk 24 kabupaten "kembar" + Provinsi Papua Pegunungan.

Bos: "Cek mendalam untuk keyword audit kap, lapor sabh, audit lk pengajuan bank, dll (daerah) yang mungkin
daerah atau kota nya masih belum ada. Lalu tambahkan ya."

Temuan: fa_audit_kota_20261105.py dan fa_nasional_20261106.py melewati kabupaten yang namanya sama dengan kota
prioritas (`if slug(base) in HAVE: continue`). Akibatnya Kabupaten Bogor (Cibinong), Bekasi (Cikarang),
Tangerang (Tigaraksa), Malang (Kepanjen), Bandung (Soreang), Semarang (Ungaran), dst. tidak punya halaman
/jasa-audit-laporan-keuangan/kabupaten-x/ dan /jasa-penyusunan-laporan-keuangan/kabupaten-x/. Papua Pegunungan
(provinsi ke-38) juga belum ada di dua keluarga itu. Halaman kota kembar (mis. /malang/) tetap dipakai untuk kota.

Cara kerja (BEKERJA DI out/faindonesia, idempoten, --dry):
1. Halaman baru = salinan halaman kabupaten saudara di provinsi yang sama dari keluarga yang sama (head, header,
   kartu KAP DHN + KJA Farhani, Tim Kami, lipatan, footer ikut versi live), nama saudara diganti nama kabupaten.
2. Data lokal dibangun ulang: kalimat kecamatan/desa, tabel Area Layanan (audit) atau blok fanas-area (LK),
   blok uq-lokal (uniq_lokal_20261109.blok; jumlah kantor registri ditandai "kota dan kabupaten" karena registri
   PPPK tidak memisahkan alamat Kota/Kabupaten bernama sama).
3. Blok unik <!--fa-kab02--> dari fa_content/kab_kembar_20261202.py (pusat pemerintahan, kawasan, siapa yang
   butuh audit LK untuk bank dan SABH) + link ke halaman kota kembar.
4. Title "Audit LK Kab. X (Ibu Kota): KAP OJK, Bank, SABH" / "Jasa Laporan Keuangan Kab. X (Ibu Kota): SABH dan Bank".
5. Link masuk: halaman kota kembar (<!--fa-kab02-twin--> sebelum H2 Pertanyaan Umum), halaman provinsi keluarga
   yang sama (daftar wilayah + angka "N Kabupaten dan Kota"), pilar audit (grup huruf K / P) dan pilar LK
   (lipatan per provinsi), sitemap.xml + sitemap-audit.xml.
6. Teks "S I A K", "D U M A I", "B A T A M" (data Kemendagri) jadi Siak, Dumai, Batam di semua HTML (URL tetap).
Jalankan PALING AKHIR (setelah fa_audit_lk_20261120.py dan uniq_lokal_20261109.py).
"""
import glob, html, json, os, re, sys, urllib.parse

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
FAMS = (AUD, LK)
changed, created = [], []
_M = {"01": "Januari", "02": "Februari", "03": "Maret", "04": "April", "05": "Mei", "06": "Juni", "07": "Juli",
      "08": "Agustus", "09": "September", "10": "Oktober", "11": "November", "12": "Desember"}
y, m, d = L.UPDATED.split("-")
TGL_REG = f"{int(d)} {_M[m]} {y}"


def P_(fam, slug): return os.path.join(FA, fam, slug, "index.html")
def rd(p): return open(p, encoding="utf-8").read()


def wt(p, new, old=None):
    if new == old:
        return
    (created if old is None else changed).append(os.path.relpath(p, FA))
    if not DRY:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(new)


# ---------------- data wilayah ----------------
W = os.path.join(ROOT, "shared", "wilayah")
import csv  # noqa: E402
DIST, VIL = {}, {}
for r in csv.reader(open(os.path.join(W, "districts.csv"), encoding="utf-8")):
    DIST.setdefault(r[1], []).append(r)
for v in csv.reader(open(os.path.join(W, "villages.csv"), encoding="utf-8")):
    VIL.setdefault(v[1], []).append(KC.tc(v[2]))


def rows_for(regs, kab_label=None):
    out = []
    for rc in regs:
        p, n, nn, j = L.REGS[rc]
        lab = kab_label or f"{j} {nn}"
        for dd in sorted(DIST.get(rc, []), key=lambda x: x[2]):
            out.append(dict(kab=f"{j} {nn}", kec=KC.tc(dd[2]), desa=sorted(VIL.get(dd[0], [])), kode=dd[0]))
    return out


def hid(s): return re.sub(r"[^a-z0-9]+", "-", html.unescape(re.sub(r"<[^>]+>", "", s)).lower()).strip("-")[:60].rstrip("-")


# ---------------- uq-lokal versi kembar ----------------
def faq_twin(f, f2, focus, grup, seed):
    a = re.findall(r'<details class="faq-i">.*?</details>', U.faq(f2, focus, grup, seed), re.S)
    b = re.findall(r'<details class="faq-i">.*?</details>', U.faq(f, focus, grup, seed), re.S)
    return "".join(a[:1] + b[1:])


def uq_block(loc, fam, seed, txt, twin_city=None):
    focus, grup = U.FA_FAM[fam]
    U.TGL = TGL_REG
    if not twin_city:
        return U.blok("fa", loc, focus, grup, seed, txt)
    # Registri PPPK tidak memisahkan alamat Kota dan Kabupaten bernama sama: angka kantor = gabungan keduanya.
    f = L.facts(loc)
    f2 = dict(f, label=f"wilayah {twin_city} (kota dan kabupaten)")
    h2 = L.pick(seed + "h", U.JUDUL[grup]).format(L=f["label"])
    tb = U.tabel(f2, focus).replace(f"<th>{E(f2['label'])}</th>", f"<th>Wilayah {E(twin_city)} (kota + kabupaten)</th>")
    note = (f"<p>Registri PPPK mencatat alamat kantor per nama kota tanpa memisahkan Kota {E(twin_city)} dan "
            f"{E(f['label'])}, jadi angka di atas adalah gabungan keduanya. Izin KAP dan KJA berlaku nasional, "
            f"sehingga perusahaan di {E(f['label'])} bisa memakai kantor dari mana saja.</p>")
    parts = [U.M0, f"<h2>{E(h2)}</h2>", f"<p>{E(U.wilayah_kalimat(f, seed))}</p>", tb, note,
             f"<p>{E(U.tafsir(f2, focus, seed, 'fa'))}</p>", U.daftar_kec(f, seed, txt),
             '<div class="faq-acc">' + faq_twin(f, f2, focus, grup, seed) + '</div>',
             f'<p style="font-size:13px;color:var(--muted,#666)">Sumber: registri PPPK Kemenkeu ({L.SRC.replace("https://", "")}), data per {TGL_REG}; data wilayah administrasi Kemendagri. Jumlah kantor dihitung dari kota tercatat di registri.</p>',
             U.M1]
    return "".join(x for x in parts if x)


# ---------------- blok unik ----------------
CSS = ('<style id="fa-kab02-css">.kab02{max-width:760px;margin:18px 0 6px}.kab02 b.kh{display:block;font-size:17px;'
       'margin:0 0 6px}.kab02 p{margin:0 0 10px;line-height:1.6}.kab02 a{text-decoration:underline;'
       'text-underline-offset:3px}</style>')


def kab_block(fam, slug, k, label, is_prov=False):
    txt = k["audit"] if fam == AUD else k["lk"]
    h = (f"Audit LK di {label}: untuk Bank, SABH, dan Investor" if fam == AUD
         else f"Laporan Keuangan di {label}: untuk SABH dan Pengajuan Kredit")
    link = ""
    if not is_prov and os.path.exists(P_(fam, k["kota"])):
        what = "audit laporan keuangan" if fam == AUD else "penyusunan laporan keuangan"
        link = (f'<p>Perusahaan yang berkantor di Kota {E(k["nama"])} bisa melihat halaman '
                f'<a href="/{fam}/{k["kota"]}/">{what} Kota {E(k["nama"])}</a>.</p>')
    return (f"<!--fa-kab02-->{CSS}<div class=\"kab02\"><b class=\"kh\">{E(h)}</b><p>{E(txt)}</p>{link}</div>"
            "<!--/fa-kab02-->")


# ---------------- title & description ----------------
def titles(fam, short, ibu, full, is_prov=False):
    if fam == AUD:
        cand = [f"Audit LK {short} ({ibu}): KAP OJK, Bank, SABH", f"Audit LK {short}: KAP OJK, Bank, SABH"]
        dsc = [f"Audit LK (laporan keuangan) di {full}, termasuk {ibu} dan sekitarnya, oleh KAP DHN & Rekan terdaftar OJK: untuk kredit bank, laporan tahunan PT (SABH), dan investor.",
               f"Audit LK di {full} ({ibu}) oleh KAP DHN & Rekan terdaftar OJK: untuk kredit bank, laporan tahunan PT (SABH), dan investor.",
               f"Audit LK di {full} oleh KAP terdaftar OJK: untuk kredit bank, SABH, dan investor."]
    else:
        cand = [f"Jasa Laporan Keuangan {short} ({ibu}): SABH dan Bank", f"Laporan Keuangan {short} ({ibu}): SABH dan Bank",
                f"Jasa Laporan Keuangan {short}: SABH dan Bank"]
        dsc = [f"Penyusunan laporan keuangan PT, CV, yayasan, dan UMKM di {full} ({ibu} dan sekitarnya) oleh KJA Farhani: siap untuk SABH, kredit bank, pajak, dan audit.",
               f"Penyusunan laporan keuangan di {full} ({ibu}) oleh KJA Farhani: siap untuk SABH, kredit bank, pajak, dan audit.",
               f"Penyusunan laporan keuangan di {full} oleh KJA Farhani: siap untuk SABH, kredit bank, dan audit."]
    t = next(x for x in cand if len(x) <= 60)
    ds = next(x for x in dsc if len(x) <= 158)
    return t, ds


def set_head(t, title, desc):
    old_t = html.unescape(re.search(r"<title>(.*?)</title>", t, re.S).group(1))
    m = re.search(r'<meta content="([^"]*)" name="description"/>', t)
    old_d = html.unescape(m.group(1)) if m else None
    for a, b in ((old_t, title), (old_d, desc)):
        if not a:
            continue
        t = t.replace(E(a, quote=True), E(b, quote=True)).replace(E(a, quote=False), E(b, quote=False))
        t = t.replace(json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(b, ensure_ascii=False)[1:-1])
    return t


# ---------------- penggantian nama saudara ----------------
def swap_names(t, sib, new):
    """sib/new: dict(label='Kabupaten X', short='Kab. X', slug='kabupaten-x', name='X')."""
    pairs = [(sib["slug"], new["slug"]), (sib["label"], new["label"]), (sib["short"], new["short"])]
    for a, b in list(pairs):
        pairs.append((urllib.parse.quote(a), urllib.parse.quote(b)))
        pairs.append((a.replace(" ", "+"), b.replace(" ", "+")))
        pairs.append((a.upper(), b.upper()))
    for a, b in pairs:
        if a != b:
            t = t.replace(a, b)
    return t


def fix_links(t, fam, new_slug, twin):
    """Link /<keluarga lain>/<slug baru>/ yang belum ada -> halaman kota kembar, atau pilar keluarga itu."""
    def rep(m_):
        f2 = m_.group(1)
        if os.path.exists(P_(f2, new_slug)) or (f2 in FAMS and (new_slug in K or new_slug in P)):
            return m_.group(0)
        if twin and os.path.exists(P_(f2, twin)):
            return f'href="/{f2}/{twin}/"'
        return f'href="/{f2}/"'
    return re.sub(r'href="/([a-z0-9-]+)/' + re.escape(new_slug) + r'/"', rep, t)


def leftover(t, name):
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    return [body[max(0, m_.start() - 60):m_.end() + 40].replace("\n", " ")
            for m_ in re.finditer(r"\b" + re.escape(name) + r"\b", body, re.I)]


# ---------------- rebuild data lokal ----------------
def rebuild_audit(t, new, rows, nk, nd, prov):
    lab = new["label"]
    t = re.sub(r"(<p>)" + re.escape(E(lab)) + r", [^,<]+, terdiri dari \d+ kecamatan dan \d+ desa/kelurahan\.",
               lambda m_: f"{m_.group(1)}{E(lab)}, {E(prov)}, terdiri dari {nk} kecamatan dan {nd} desa/kelurahan.", t, count=1)
    trs = "".join(f'<tr><td>{E(r["kec"])}</td><td data-l="Jumlah desa/kelurahan">{len(r["desa"])}</td></tr>' for r in rows)
    i = t.find(f"Area Layanan: Kecamatan di {E(lab)}</h2>")
    assert i != -1, "area audit"
    a, b = t.find("<tbody>", i), t.find("</tbody>", i)
    t = t[:a + 7] + trs + t[b:]
    return t


def rebuild_lk(t, new, rows, nk, nd, prov, twin_html=""):
    lab = new["label"]
    t = re.sub(re.escape(E(lab)) + r", [^,<]+, yang terdiri dari \d+ kecamatan dan \d+ desa/kelurahan\.",
               f"{E(lab)}, {E(prov)}, yang terdiri dari {nk} kecamatan dan {nd} desa/kelurahan.", t, count=1)
    a, b = t.find("<!--fanas-area-->"), t.find("<!--/fanas-area-->")
    assert a != -1 and b != -1, "fanas-area"
    old_id = re.search(r'<h2 id="([^"]+)"', t[a:b]).group(1)
    blk = AL.block(lab, rows, "fa")
    blk = re.sub(r"<p>Kami melayani .*?</p>", f"<p>Kami melayani penyusunan laporan keuangan, pembukuan bulanan, dan tutup buku tahunan di seluruh {E(lab)}, termasuk kecamatan dan desa/kelurahan berikut. Pertemuan bisa di lokasi Anda atau daring.</p>", blk, count=1, flags=re.S)
    blk = blk.replace("<details open>", "<details>").replace(' id="area-layanan"', "")
    blk = blk.replace("<!--area-layanan-->", "<!--fanas-area-->").replace("<!--/area-layanan-->", "<!--/fanas-area-->")
    # kota kembar sudah memuat desa kabupaten ini: cukup kecamatan + jumlah desa supaya tidak bertabrakan
    if twin_html and sum(1 for r in rows if f"Kecamatan {r['kec']}:" in twin_html) >= len(rows) / 2:
        comp = "<p>" + E(", ".join(f"{r['kec']} ({len(r['desa'])} desa/kelurahan)" for r in rows)) + ".</p>"
        blk = re.sub(r"(<details[^>]*><summary>.*?</summary>).*?(</details>)", lambda m_: m_.group(1) + comp + m_.group(2), blk, count=1, flags=re.S)
    h2 = re.search(r"<h2>(.*?)</h2>", blk).group(1)
    nid = hid(h2)
    blk = blk.replace("<h2>", f'<h2 id="{nid}">', 1)
    t = t[:a] + blk + t[b + len("<!--/fanas-area-->"):]
    t = t.replace(f'href="#{old_id}"', f'href="#{nid}"')
    old_lbl = re.search(r'href="#' + re.escape(nid) + r'">(.*?)</a>', t)
    if old_lbl:
        t = t.replace(old_lbl.group(0), f'href="#{nid}">{h2}</a>')
    return t


def put_uq(t, block):
    """Ganti blok uq-lokal saudara dengan blok baru, dengan bentuk lipatan (dfold) yang sama seperti aslinya."""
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


def put_kab(t, fam, block):
    t = re.sub(r"<!--fa-kab02-->.*?<!--/fa-kab02-->", "", t, flags=re.S)
    if fam == AUD and "<!--/fa-geo-->" in t:
        k = t.find("<!--/fa-geo-->") + len("<!--/fa-geo-->")
    else:
        k = t.find('<nav aria-label="Peta Isi"')
        assert k != -1, "peta isi"
    return t[:k] + block + t[k:]


def hero_button(t, label):
    """Label tombol WA utama di hero disesuaikan layanan + daerah (Bos 2 Des: label boleh beda, WA tetap satu)."""
    m_ = re.search(r'(<a class="btn solid" href="https://wa\.me/[^"]*"[^>]*>)([^<]*)(</a>)', t)
    return t if not m_ else t[:m_.start(2)] + E(label) + t[m_.end(2):]


def check_page(t, path):
    assert t.count("<h1") == 1, path
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        json.loads(j)


# ---------------- 1. kabupaten kembar ----------------
def sibling(fam, prov, avoid):
    cands = []
    for p in sorted(glob.glob(os.path.join(FA, fam, "kabupaten-*", "index.html"))):
        s = p.split(os.sep)[-2]
        if s in avoid:
            continue
        loc = L.resolve(s)
        if loc and loc["prov"] == prov:
            cands.append((s, loc))
    return cands[0] if cands else None


NEW_URLS = {AUD: [], LK: []}
ITEMS = {}  # (fam, prov) -> [(slug, label, nk)]
for slug, k in K.items():
    loc = L.resolve(slug)
    assert loc and loc["label"] == f"Kabupaten {k['nama']}", (slug, loc)
    prov = loc["prov"]
    rows = rows_for(loc["regs"])
    nk, nd = len(rows), sum(len(r["desa"]) for r in rows)
    new = dict(label=loc["label"], short=f"Kab. {k['nama']}", slug=slug, name=k["nama"])
    for fam in FAMS:
        sib = sibling(fam, prov, set(K))
        assert sib, (fam, prov)
        sslug, sloc = sib
        sn = sloc["name"]
        sibd = dict(label=sloc["label"], short=f"Kab. {sn}", slug=sslug, name=sn)
        p = P_(fam, slug)
        old = rd(p) if os.path.exists(p) else None
        t = rd(P_(fam, sslug))
        sbare, nbare = sslug[len("kabupaten-"):], slug[len("kabupaten-"):]

        def bare(m_, nbare=nbare, slug=slug):
            f2 = m_.group(1)
            for c in (slug, nbare):
                if os.path.exists(P_(f2, c)):
                    return f'href="/{f2}/{c}/"'
            return f'href="/{f2}/"'
        t = re.sub(r'href="/([a-z0-9-]+)/' + re.escape(sbare) + r'/"', bare, t)
        t = swap_names(t, sibd, new)
        t = fix_links(t, fam, slug, k["kota"])
        if fam == AUD:
            t = rebuild_audit(t, new, rows, nk, nd, prov)
        else:
            tw = rd(P_(fam, k["kota"])) if os.path.exists(P_(fam, k["kota"])) else ""
            t = rebuild_lk(t, new, rows, nk, nd, prov, tw)
        t = put_uq(t, uq_block(loc, fam, f"{fam}/{slug}", t, twin_city=k["nama"]))
        t = put_kab(t, fam, kab_block(fam, slug, k, new["label"]))
        t = hero_button(t, ("Tanya Audit LK " if fam == AUD else "Tanya Laporan Keuangan ") + new["short"])
        ti, ds = titles(fam, new["short"], k["ibu"], new["label"])
        t = set_head(t, ti, ds)
        lo = [x for x in leftover(t, sn) if sn not in new["label"]]
        if lo:
            print("SISA NAMA", fam, slug, "<-", sslug, len(lo), lo[:3])
        check_page(t, p)
        wt(p, t, old)
        NEW_URLS[fam].append(f"/{fam}/{slug}/")
        ITEMS.setdefault((fam, prov), []).append((slug, new["label"], nk))

# ---------------- 2. Papua Pegunungan ----------------
for pslug, k in P.items():
    loc = L.resolve(pslug)
    assert loc and loc["name"] == k["nama"], loc
    f = L.facts(loc)
    kabs = sorted(loc["regs"], key=lambda c: L.REGS[c][2])
    for fam in FAMS:
        tslug = k["template"]
        tloc = L.resolve(tslug)
        sibd = dict(label=tloc["label"], short=tloc["label"], slug=tslug, name=tloc["name"])
        new = dict(label=loc["label"], short=loc["label"], slug=pslug, name=k["nama"])
        p = P_(fam, pslug)
        old = rd(p) if os.path.exists(p) else None
        t = rd(P_(fam, tslug))
        # nama provinsi tanpa kata "Provinsi" juga dipakai di template ("di Papua Selatan")
        t = swap_names(t, sibd, new)
        t = t.replace(tloc["name"], k["nama"]).replace(urllib.parse.quote(tloc["name"]), urllib.parse.quote(k["nama"]))
        t = fix_links(t, fam, pslug, None)
        # daftar kabupaten provinsi ini
        items = []
        for rc in kabs:
            nn = L.REGS[rc][2]
            s = L.slug(f"kabupaten {nn}")
            if not os.path.exists(P_(fam, s)):
                continue
            n_k = len(DIST.get(rc, []))
            what = "Jasa Audit Laporan Keuangan (KAP)" if fam == AUD else "Jasa Penyusunan Laporan Keuangan"
            items.append(f'<li><a href="/{fam}/{s}/">{what} Kabupaten {E(nn)}</a> <small>({n_k} kecamatan)</small></li>')
        ul = re.search(r"(<ul[^>]*>)(\s*<li><a href=\"/" + fam + r"/[^\"]+/\">(?:Jasa Audit Laporan Keuangan \(KAP\)|Jasa Penyusunan Laporan Keuangan).*?)</ul>", t, re.S)
        assert ul, ("ul", fam)
        t = t[:ul.start(2)] + "".join(items) + t[ul.end(2):]
        n = len(items)
        t = re.sub(r"di \d+ Kabupaten dan Kota di", f"di {n} Kabupaten dan Kota di", t)
        t = re.sub(r"(-di-)\d+(-kabupaten-dan-kota-di)", lambda m_: f"{m_.group(1)}{n}{m_.group(2)}", t)
        t = re.sub(re.escape(k["nama"]) + r" terdiri dari \d+ kabupaten dan kota dengan [\d.]+ kecamatan dan [\d.]+ desa/kelurahan\.",
                   f"{k['nama']} terdiri dari {n} kabupaten dengan {L.rp(f['n_kec'])} kecamatan dan {L.rp(f['n_desa'])} desa/kelurahan.", t)
        t = put_uq(t, uq_block(loc, fam, f"{fam}/{pslug}", t))
        t = put_kab(t, fam, kab_block(fam, pslug, k, loc["label"], is_prov=True))
        t = hero_button(t, ("Tanya Audit LK " if fam == AUD else "Tanya Laporan Keuangan ") + k["nama"])
        ti, ds = titles(fam, k["nama"], k["ibu"], loc["label"], is_prov=True)
        t = set_head(t, ti, ds)
        lo = leftover(t, tloc["name"])
        if lo:
            print("SISA NAMA", fam, pslug, len(lo), lo[:3])
        check_page(t, p)
        wt(p, t, old)
        NEW_URLS[fam].append(f"/{fam}/{pslug}/")


# ---------------- 3. link masuk ----------------
def edit(p, fn):
    old = rd(p)
    new = fn(old)
    wt(p, new, old)


# 3a. halaman kota kembar
for slug, k in K.items():
    for fam in FAMS:
        p = P_(fam, k["kota"])
        if not os.path.exists(p):
            print("KOTA TIDAK ADA", fam, k["kota"])
            continue
        what = "Jasa Audit LK" if fam == AUD else "Jasa Laporan Keuangan"
        blk = (f'<!--fa-kab02-twin--><p class="kab02-x">Perusahaan di Kabupaten {E(k["nama"])} ({E(k["ibu"])} dan sekitarnya)? '
               f'Lihat <a href="/{fam}/{slug}/">{what} Kabupaten {E(k["nama"])}</a>.</p><!--/fa-kab02-twin-->')

        def fn(t, blk=blk):
            t = re.sub(r"<!--fa-kab02-twin-->.*?<!--/fa-kab02-twin-->", "", t, flags=re.S)
            m_ = U.FAQ_RE.search(t)
            assert m_
            return t[:m_.start()] + blk + t[m_.start():]
        edit(p, fn)


# 3b. halaman provinsi keluarga yang sama
def add_items(t, fam, items):
    what = "Jasa Audit Laporan Keuangan (KAP)" if fam == AUD else "Jasa Penyusunan Laporan Keuangan"
    for slug, label, nk in items:
        if f'href="/{fam}/{slug}/"' in t:
            continue
        li = f'<li><a href="/{fam}/{slug}/">{what} {E(label)}</a> <small>({nk} kecamatan)</small></li>'
        lis = list(re.finditer(r'<li><a href="/' + fam + r'/([a-z0-9-]+)/">' + re.escape(what) + r' ([^<]+)</a> <small>\(\d+ kecamatan\)</small></li>', t))
        assert lis, ("prov list", fam)
        pos = None
        for m_ in lis:
            if html.unescape(m_.group(2)).lower() > label.lower():
                pos = m_.start()
                break
        if pos is None:
            pos = lis[-1].end()
        t = t[:pos] + li + t[pos:]
    n = len(re.findall(r'<li><a href="/' + fam + r'/[a-z0-9-]+/">' + re.escape(what), t))
    t = re.sub(r"di \d+ Kabupaten dan Kota di", f"di {n} Kabupaten dan Kota di", t)
    t = re.sub(r"terdiri dari \d+ kabupaten dan kota dengan", f"terdiri dari {n} kabupaten dan kota dengan", t)
    return t


for (fam, prov), items in ITEMS.items():
    pp = P_(fam, "provinsi-" + L.slug(prov))
    if not os.path.exists(pp):
        print("PROV TIDAK ADA", fam, prov)
        continue
    edit(pp, lambda t, fam=fam, items=items: add_items(t, fam, items))


# 3c. pilar audit (grup huruf) dan pilar LK (lipatan per provinsi)
def pilar_audit(t):
    for u in NEW_URLS[AUD]:
        s = u.strip("/").split("/")[-1]
        if f'href="{u}"' in t:
            continue
        lab = L.resolve(s)["label"]
        letter = s.split("-")[0][0].upper()   # kabupaten-* -> K, provinsi-* -> P
        g = re.search(r"<summary>" + letter + r" \((\d+)\)</summary><p>(.*?)</p>", t, re.S)
        assert g, letter
        links = re.findall(r'<a href="[^"]+">[^<]+</a>', g.group(2))
        links.append(f'<a href="{u}">{E(lab)}</a>')
        links.sort(key=lambda a: html.unescape(re.sub(r"<[^>]+>", "", a)).lower())
        t = t[:g.start()] + f"<summary>{letter} ({len(links)})</summary><p>" + ", ".join(links) + "</p>" + t[g.end():]
    return t


def pilar_lk(t):
    for u in NEW_URLS[LK]:
        s = u.strip("/").split("/")[-1]
        if f'href="{u}"' in t:
            continue
        loc = L.resolve(s)
        prov = loc["prov"]
        g = re.search(r'<summary>' + re.escape(E(prov)) + r' \((\d+)\)</summary><p class="t">(.*?)</p>', t, re.S)
        if not g:  # provinsi baru: lipatan sendiri, diletakkan sesudah Papua Barat Daya bila ada
            blk = (f'<details class="fold"><summary>{E(prov)} (1)</summary><p class="t"><a href="{u}"><b>Semua wilayah {E(prov)}</b></a></p></details>')
            a = re.search(r'<details class="fold"><summary>Papua Barat Daya \(\d+\)</summary>.*?</details>', t, re.S)
            assert a, "lipatan Papua"
            t = t[:a.end()] + blk + t[a.end():]
            continue
        parts = g.group(2).split(" · ")
        head, rest = parts[0], parts[1:]
        rest.append(f'<a href="{u}">{E(loc["label"])}</a>')
        rest.sort(key=lambda a: html.unescape(re.sub(r"<[^>]+>", "", a)).lower())
        n = int(g.group(1)) + 1
        t = t[:g.start()] + f'<summary>{E(prov)} ({n})</summary><p class="t">' + " · ".join([head] + rest) + "</p>" + t[g.end():]
    return t


edit(os.path.join(FA, AUD, "index.html"), pilar_audit)
edit(os.path.join(FA, LK, "index.html"), pilar_lk)


# 3d. sitemap
def add_sitemap(fn, urls):
    p = os.path.join(FA, fn)

    def f(t):
        add = "".join(f"<url><loc>{D}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls if f"<loc>{D}{u}</loc>" not in t)
        return t.replace("</urlset>", add + "</urlset>", 1) if add else t
    edit(p, f)


add_sitemap("sitemap.xml", NEW_URLS[AUD] + NEW_URLS[LK])
add_sitemap("sitemap-audit.xml", NEW_URLS[AUD])

# ---------------- 4. nama data Kemendagri berspasi ----------------
FIXN = {"S I A K": "Siak", "D U M A I": "Dumai", "B A T A M": "Batam"}
for p in glob.glob(os.path.join(FA, "**", "*.html"), recursive=True):
    t = rd(p)
    if not any(a in t for a in FIXN):
        continue
    n = t
    for a, b in FIXN.items():
        n = n.replace(a, b).replace(urllib.parse.quote(a), urllib.parse.quote(b))
    wt(p, n, t)

print(f"{'DRY ' if DRY else ''}baru {len(created)}, berubah {len(changed)}")
for x in created:
    print("  +", x)
