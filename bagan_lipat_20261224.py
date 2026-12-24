#!/usr/bin/env python3
"""FA, CA, US: tulisan panjang dilipat, isi halaman jadi bagan beranimasi (24 Des 2026).

Bos 24 Des: "Yang terlalu banyak tulisan, lipat. Lebih banyak animasi dan bagan. Untuk semua situs."
- Hanya halaman di sitemap tiap situs. Tidak ada halaman, URL, title, atau H1 yang berubah.
- Tiap bagian H2: satu kalimat pembuka tetap tampil, sisanya masuk <details class="lp24"> (teks tetap ada di HTML).
- Bagan dibuat dari isi halaman itu sendiri: langkah, angka tabel, jadwal, syarat, kesalahan, atau daftar.
  Bentuk dipilih dari makna isinya. PSAK, Standar Audit, dan 7 artikel memakai alur tulisan tangan
  (fa_content/bagan24/alur_standar.txt).
- Potongan string memakai offset (shared/htmltree.py), bagian lain file tidak disentuh.
Idempoten: halaman yang sudah punya penanda <!--b24--> dilewati. Ulang dari awal: git checkout file out/ lalu jalankan lagi.
--dry tidak menulis. JALANKAN sesudah semua generator dan sesudah fa_lepas_kap_kja_20261224.py.
"""
import html, json, os, re, sys, zlib
ROOT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ROOT, "shared"))
from htmltree import P, walk, txt
DRY = "--dry" in sys.argv
SRC = os.path.join(ROOT, "fa_content", "bagan24")
SITUS = {"faindonesia": "", "cariakuntan": ":root{--b-a:#2563EB;--b-ink:#10203A;--b-mu:#55647D;--b-cd:#F6F9FF;--b-ln:#CBD8EF;--b-on:#fff;--b-wr:#C2410C}\n.kw-tb td{white-space:normal!important}",
         "updatesak": ":root{--b-a:#0E7C61;--b-ink:#122B25;--b-mu:#50665F;--b-cd:#F4FAF7;--b-ln:#C5DDD4;--b-on:#fff;--b-wr:#C2410C}"}
# halaman aplikasi, transaksi, dan yang tata letaknya sudah visual: tidak disentuh
LEWAT = re.compile(r"^/(toko|bayar|saturn/(?!metodologi)|cek-kesiapan-pendanaan|psak-118-studio|rfp|screening|cek-izin|magang|syarat-ketentuan|kebijakan|frontiers|buku|kalkulator/|zh/|ja/|ko/|hokkien/|galaxy/|ananta-w|dr-)|^/$")
ALUR = {}
for l in open(os.path.join(SRC, "alur_standar.txt"), encoding="utf-8"):
    if "|" in l and not l.startswith("#"):
        q = [x.strip() for x in l.split("|")]; ALUR["/" + q[0] + "/"] = (q[1], [[y.strip() for y in x.split(" + ")] for x in q[2].split(" > ")], q[3] if len(q) > 3 else "")
E_ = html.escape
kata = lambda s: len(txt(s).split())


# ---------- bentuk bagan ----------
def bungkus(k, isi, label, cap=""):
    return '<figure class="b24" aria-label="Bagan: %s">%s<div class="b24-%s">%s</div></figure>' % (E_(label, True), "<figcaption>%s</figcaption>" % E_(cap) if cap else "", k, isi)


def f_alur(cap, st):
    s, i = "", 0
    for n, k in enumerate(st):
        if n: s += '<i class="b4p" style="--i:%d"></i>' % i
        s += '<div class="b4k%s">' % (" b4z" if n == len(st) - 1 else "")
        for x in k: s += '<span class="b4n" style="--i:%d">%s</span>' % (i, E_(x))
        s += "</div>"; i += 1
    pj = max(len(w) for k in st for x in k for w in x.split())
    return bungkus("alur%s" % (" b4h" if len(st) <= 4 and pj <= 14 else ""), s, cap, cap)


def ket(b, n=11):
    b = re.sub(r"\s+", " ", b).strip()
    return "<small>%s</small>" % E_(b[0].upper() + b[1:]) if b and len(b.split()) <= n else ""


def f_langkah(L, h):
    n = len(L); H = n <= 4 and all(len(a.split()) <= 9 for a, _ in L); r = (n + 1) // 2; D = not H and n >= 5
    s = "".join('<li style="--i:%d"%s><span class="b4o">%d</span><span><b>%s</b>%s</span>%s</li>' % (i, ' class="b4u"' if D and i == r - 1 else "", i + 1, E_(a), ket(b, 9), "<i></i>" if i < n - 1 else "") for i, (a, b) in enumerate(L))
    return bungkus("x", "", h).replace('<div class="b24-x"></div>', '<ol class="b24-lk%s" style="--n:%d;--r:%d">%s</ol>' % (" b4h" if H else " b4d" if D else "", n, r, s))


def f_cabang(L, h):
    n = len(L); g = "".join('<path d="M0 50C55 50 45 {y} 100 {y}"/><path class="b4g" pathLength="1" style="--i:{i}" d="M0 50C55 50 45 {y} 100 {y}"/>'.format(i=i, y=round((i + .5) * 100 / n, 2)) for i in range(n))
    return bungkus("cb", '<div class="b4a">%d<small>poin</small></div><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">%s</svg><ul>%s</ul>' % (n, g, "".join('<li style="--i:%d"><b>%s</b>%s</li>' % (i, E_(a), ket(b)) for i, (a, b) in enumerate(L))), h)


POS = {3: [(17, 50), (72, 13), (72, 87)], 4: [(17, 18), (83, 18), (17, 82), (83, 82)], 5: [(50, 9), (85, 36), (74, 88), (26, 88), (15, 36)], 6: [(17, 12), (83, 12), (15, 50), (85, 50), (17, 88), (83, 88)]}


def f_simpul(L, h):
    p = POS[len(L)]; g = "".join('<line x1="50" y1="50" x2="%s" y2="%s"/><line class="b4g" x1="50" y1="50" x2="%s" y2="%s"/>' % (x, y, x, y) for x, y in p)
    return bungkus("sp", '<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">%s</svg><span class="b4c" aria-hidden="true">%d</span><ul>%s</ul>' % (g, len(L), "".join('<li style="--i:%d;--x:%s%%;--y:%s%%">%s</li>' % (i, x, y, E_(a)) for i, ((a, _), (x, y)) in enumerate(zip(L, p)))), h).replace('class="b24-sp"', 'class="b24-sp" style="--h:%dpx"' % (300 if len(L) < 6 else 330))


def f_ubin(L, h):
    return bungkus("ub", "<ul>%s</ul>" % "".join('<li style="--i:%d"><i></i><b>%s</b>%s</li>' % (i, E_(a), ket(b, 13)) for i, (a, b) in enumerate(L)), h)


def f_cek(L, h):
    return bungkus("ck", "<ul>%s</ul>" % "".join('<li style="--i:%d"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><path d="M7 12.5l3.6 3.6L17.5 8.5"/></svg><span><b>%s</b>%s</span></li>' % (i, E_(a), ket(b)) for i, (a, b) in enumerate(L)), h)


def f_awas(L, h):
    return bungkus("aw", "<ul>%s</ul>" % "".join('<li style="--i:%d"><svg viewBox="0 0 26 24" aria-hidden="true"><path d="M13 2.5L24 21.5H2z"/><path d="M13 9v6M13 18v.6"/></svg><span><b>%s</b>%s</span></li>' % (i, E_(a), ket(b)) for i, (a, b) in enumerate(L)), h)


def f_waktu(L, h):
    return bungkus("x", "", h).replace('<div class="b24-x"></div>', '<ol class="b24-wk">%s</ol>' % "".join('<li style="--i:%d"><span class="b4t">%s</span><span class="b4m"></span><span>%s</span></li>' % (i, E_(a), E_(b)) for i, (a, b) in enumerate(L)))


def f_batang(L, h, cap):
    mx = max(v for _, v, _ in L)
    return bungkus("bt", "<ul>%s</ul>" % "".join('<li style="--i:%d;--v:%.4f" title="%s: %s"><span class="b4l">%s</span><span class="b4r"><i></i><em>%s</em></span></li>' % (i, v / mx, E_(a, True), E_(t, True), E_(a), E_(t)) for i, (a, v, t) in enumerate(L)), h, cap)


# ---------- baca isi ----------
def pecah(h):
    h = re.sub(r"<!--.*?-->", "", h, flags=re.S).strip()
    m = re.match(r"<(b|strong)\b[^>]*>(.*?)</\1>\s*[:.]?\s*(.*)$", h, re.S)
    if m:
        a, b = txt(m.group(2)).rstrip(" .:"), txt(m.group(3)).lstrip(" :.,;-")
        if 1 <= len(a.split()) <= 11: return a, b
    t = txt(h).strip()
    if not t: return None
    m = re.match(r"([^:]{3,60}):\s+(.+)$", t)
    if m and len(m.group(1).split()) <= 7: return m.group(1), m.group(2)
    s = re.split(r"(?<=[a-z\)%0-9])\.\s+(?=[A-Z])", t)
    if len(s[0].split()) <= 12: return s[0].rstrip("."), ". ".join(s[1:])
    if len(t.split()) <= 17: return t.rstrip("."), ""
    return None


def daftar(t, n):
    li = [k for k in n.kids if k.name == "li"]
    if not 3 <= len(li) <= 9: return None
    if any(k.name in ("ul", "ol", "table") for x in li for k in walk(x)): return None
    L = [pecah(t[k.cs:k.ce]) for k in li]
    link = sum("<a " in t[k.cs:k.ce] and len(txt(re.sub(r"<a .*?</a>", "", t[k.cs:k.ce], flags=re.S))) < 12 for k in li)
    if not all(L) or link > 1 or len({a for a, _ in L}) < len(L) or sum(len(a.split()) for a, _ in L) / len(L) > 13: return None
    return L


ANG = re.compile(r"^(Rp\s?)?(\d{1,3}(?:\.\d{3})+|\d+)(?:,(\d+))?\s?(%|persen|triliun|miliar|juta|ribu|kali|x|hari|jam|bulan|orang|menit)?$")


def tabel(t, n):
    """(judul kolom, baris) sel teks polos"""
    rows = []
    for r in walk(n):
        if r.name == "tr": rows.append([txt(t[k.cs:k.ce]) for k in r.kids if k.name in ("td", "th")])
    rows = [r for r in rows if r]
    return (rows[0], rows[1:]) if len(rows) >= 4 and len(rows[0]) >= 2 else None


def batang(H, B):
    if re.search(r"debit|kredit$|\bno\b", " ".join(H).lower()): return None
    for c in range(1, len(H)):
        g = {}
        for r in B:
            if len(r) != len(H): return None
            m = ANG.match(r[c])
            if m and len(r[0]) <= 60:
                v = float(m.group(2).replace(".", "") + "." + (m.group(3) or "0")); u = ("Rp " if m.group(1) else "") + (m.group(4) or "")
                if not m.group(1) and not m.group(4) and (1990 < v < 2100 or v < 1): continue
                g.setdefault(u, []).append((r[0], v, r[c]))
        if g:
            u, L = max(g.items(), key=lambda x: len(x[1]))
            v = [x[1] for x in L]
            if 3 <= len(L) <= 9 and len(L) >= .6 * len(B) and min(v) > 0 and max(v) / min(v) <= 60 and len(set(v)) > 1 and u and len({x[0] for x in L}) == len(L): return L, H[c]
    return None


KW = re.compile(r"^(waktu|tahap|bulan|periode|tanggal|jadwal|kapan|minggu|tenggat|when|timing|hari|triwulan)\b", re.I)


def waktu(H, B):
    if not KW.match(H[0]) or not 3 <= len(B) <= 8: return None
    L = [(r[0], r[1]) for r in B if len(r) >= 2]
    return L if L and all(len(a.split()) <= 9 and 1 <= len(b.split()) <= 20 for a, b in L) else None


def bentuk(h, L, urut, ada, benih):
    x = h.lower(); n = len(L)
    if re.search(r"kesalahan|temuan|risiko|tanda|red flag|persoal|ditolak|bocor|jebakan|sering (terjadi|muncul|ditemukan)|masalah|mistake|keliru|bahaya|dihindari|rawan", x): k = "awas"
    elif re.search(r"dokumen|siapkan|disiapkan|syarat|checklist|kriteria|daftar periksa|pastikan|documents|kelengkapan|wajib ada", x): k = "cek"
    elif urut or re.search(r"langkah|tahap|alur|urutan|cara |proses|how|steps", x): k = "langkah"
    else:
        opsi = ["cabang", "ubin"] + (["simpul"] if n in POS and max(len(a) for a, _ in L) <= 52 else [])
        k = sorted(opsi, key=lambda o: (ada.count(o), zlib.crc32((benih + h + o).encode())))[0]
    if ada.count(k) and k in ("cek", "awas", "langkah") and not urut: k = "cabang" if "cabang" not in ada else k
    return k


# ---------- lipat ----------
BUANG = {"eyebrow", "meta", "sub", "upd", "crumb", "lede", "meta-line", "tldr", "src", "lead", "note"}


def lipat_ok(t, n):
    c = set(n.cls)
    if n.name == "p": return not c & BUANG and not re.search(r'class="btn|<button|<input|<img', t[n.s:n.e])
    if n.name in ("ul", "ol"): return not c or c & {"us-steps", "flags", "flow5"}
    if n.name in ("h3", "h4", "blockquote"): return not c
    if n.name == "div": return "pf-fold" in c
    return n.name == "button" and "pf-more" in c


def kalimat(h):
    """potong sesudah kalimat pertama; hanya di luar tag"""
    for m in re.finditer(r"(?:(?<=[a-z\)%\d”>])|(?<=[A-Z]{3}))[.?!]\"?(?=\s+[A-Z<\d])", h):
        a = h[:m.end()]
        if a.count("<") != a.count(">") or re.search(r"\b(Rp|No|Pasal|dr|Dr|dll|dkk|vs|art|hlm|S|M|E)\.$", a): continue
        if len(re.findall(r"<(?!/|br|!)", a)) != a.count("</"): continue
        if kata(a) >= 5 and kata(h[m.end():]) >= 5: return a, h[m.end():].strip()
    return None


KW3 = re.compile(r'(?:<!--([\w-]+)-->\s*<p class="kw3">(?:(?!</p>).)*</p>\s*<!--/\1-->\s*)+', re.S)


def olah(situs, u, t):
    t = KW3.sub(lambda m: '<details class="lp24"><summary>Bacaan terkait</summary><div class="isi">%s</div></details>\n' % m.group(0).strip(), t)
    en = bool(re.search(r'<html[^>]*lang="en', t))
    T = lambda a, b: b if en else a
    r = P(t).root; ed = []; ada = []; bagan = 0; ALR = ALUR.get(u)
    main = next((n for n in walk(r) if n.name == "main"), None) or next((n for n in walk(r) if n.name == "article"), None)
    if not main: return t, 0, 0
    wadah = [n for n in [main] + list(walk(main)) if sum(k.name == "h2" for k in n.kids) >= 2 and n.name not in ("details", "nav", "ul")]
    wadah = [w for w in wadah if not (lambda p: any(q.name in ("details", "nav", "footer") or "pf-fold" in q.cls for q in p))([w] + jalur(w))]
    nl = 0
    for w in wadah:
        h2, seg = "", []; run = []; judul = txt(re.search(r"<h1.*?</h1>", t, re.S).group(0)) if "<h1" in t else u

        def tutup():
            nonlocal nl, bagan, run
            if not run: return
            R_, run = run, []
            a0, a1 = R_[0].s, R_[-1].e; tot = kata(t[a0:a1]); hh = h2 or judul
            # bagan dari daftar pertama yang memenuhi syarat di potongan ini
            fig = ""
            if bagan < 4:
                kand = [x for n in R_ for x in ([n] + list(walk(n))) if x.name in ("ul", "ol")]
                for x in kand:
                    L = daftar(t, x)
                    if L and not re.search(r"sumber|baca juga|terkait|referensi|sources|read", hh.lower()):
                        k = bentuk(hh, L, x.name == "ol", ada, u); fig = {"awas": f_awas, "cek": f_cek, "langkah": f_langkah, "cabang": f_cabang, "ubin": f_ubin, "simpul": f_simpul}[k](L, hh); ada.append(k); bagan += 1; break
            if tot <= 34 and not fig: return
            f = R_[0]; lead, rest0 = "", ""; isi = R_
            if f.name == "p":
                h = t[f.cs:f.ce]; tag = t[f.s:f.cs]
                if kata(h) <= 30 or f.name != "p": lead = t[f.s:f.e]
                else:
                    c = kalimat(h)
                    if c: lead, rest0 = tag + c[0] + "</p>", tag + c[1] + "</p>"
                    else: lead = t[f.s:f.e]
                isi = R_[1:]
            if f.name in ("ul", "ol") and not fig:  # tidak ada paragraf pembuka: dua butir pertama tetap tampil
                li = [x for x in f.kids if x.name == "li"]
                if len(li) < 3 and len(R_) == 1: return
                if len(li) >= 3:
                    lead = t[f.s:li[1].e] + "</%s>" % f.name; rest0 = (t[f.s:f.cs] if f.name == "ul" else t[f.s:f.cs].replace("<ol", '<ol start="3"', 1)) + t[li[1].e:f.e]; isi = R_[1:]
                else: lead = t[f.s:f.e]; isi = R_[1:]
            b = rest0; pos = f.e if f.name == "p" or lead else a0
            if f.name in ("h3", "h4") and len(R_) > 1 and R_[1].name == "p" and not fig:  # subjudul dulu: kalimat pertamanya jadi pembuka
                q = R_[1]; c = kalimat(t[q.cs:q.ce]); tag = t[q.s:q.cs]
                lead = tag + c[0] + "</p>" if c else t[q.s:q.e]
                b = t[f.s:f.e] + (tag + c[1] + "</p>" if c else ""); isi = R_[2:]; pos = q.e
            for n in isi:
                b += t[pos:n.s]
                if n.name == "div": b += t[n.cs:n.ce]
                elif n.name != "button": b += t[n.s:n.e]
                pos = n.e
            k = kata(b)
            if k < 14 and not fig: return
            if k and (k >= 14 or fig):
                ln = len(re.findall(r"<a ", b)); li = b.count("<li")
                s = T("Tautan terkait", "Related links") if ln >= 4 and ln * 6 > k else T("Lihat %d poin lengkap", "See all %d points") % li if li >= 3 and li * 6 > k * .5 else T("Baca penjelasannya", "Read the details")
                if fig and li >= 3: s = T("Lihat rinciannya", "See the details")
                b = '<details class="lp24"><summary>%s</summary><div class="isi">%s</div></details>' % (s, b.strip()); nl += 1
            ed.append((a0, a1, lead + fig + b))

        prev = None
        for n in w.kids:
            gap = t[prev.e:n.s] if prev is not None else ""
            if run and re.search(r"\S", gap): tutup()
            if n.name == "h2":
                tutup(); h2 = txt(t[n.cs:n.ce])
            elif lipat_ok(t, n): run.append(n)
            else:
                tutup()
                tb = n if n.name == "table" else next((x for x in walk(n) if x.name == "table"), None) if n.name == "div" and set(n.cls) & {"tblwrap", "tx", "scroll", "tw", "tbl-w"} else None
                if tb and bagan < 4:
                    X = tabel(t, tb)
                    if X:
                        g = waktu(*X); f = ""
                        if g and "waktu" not in ada: f = f_waktu(g, h2 or judul); ada.append("waktu")
                        elif batang(*X) and ada.count("batang") < 2:
                            L, c = batang(*X); f = f_batang(L, h2 or judul, "%s: %s" % (X[0][0], c) if X[0][0] else c); ada.append("batang")
                        if f:
                            bagan += 1; nl += 1
                            ed.append((n.s, n.e, f + '<details class="lp24"><summary>%s</summary><div class="isi">%s</div></details>' % (T("Lihat tabel lengkap", "See the full table"), t[n.s:n.e])))
            prev = n
        tutup()
    if ALR:
        an = next((n for n in walk(main) if n.attrs.get("id") == "pfmap"), None) or next((n for n in walk(main) if n.name == "h2" and not any(q.name in ("details", "nav") for q in jalur(n))), None)
        if ALR[2]:
            an = next((n for n in walk(r) if n.name == "h2" and txt(t[n.cs:n.ce]).startswith(ALR[2])), None)
            if an: ed.append((an.e, an.e, f_alur(*ALR[:2]))); bagan += 1
            else: print("jangkar tidak ketemu", u)
        elif an: ed.append((an.s, an.s, f_alur(*ALR[:2]))); bagan += 1
    pm = next((n for n in walk(main) if n.attrs.get("id") == "pfmap"), None)
    if pm and ed: ed.append((pm.s, pm.e, '<details class="lp24"><summary>%s</summary><div class="isi">%s</div></details>' % (T("Daftar isi", "Contents"), t[pm.s:pm.e])))
    if not ed: return t, 0, 0
    ed.sort(key=lambda e: (e[0], e[1])); o, p = [], 0
    for a, b, x in ed:
        if a < p: continue  # wadah bersarang: potongan luar sudah memuatnya
        o += [t[p:a], x]; p = b
    return "".join(o) + t[p:], bagan, nl


def jalur(n):
    o = []
    while n.par: n = n.par; o.append(n)
    return o


def padat(u, t):
    """Halaman yang bagiannya dibungkus wadah sendiri (h2 bukan saudara isinya): dilipat per blok."""
    r = P(t).root; ed = []
    D = lambda s, b: '<details class="lp24"><summary>%s</summary><div class="isi">%s</div></details>' % (s, b)
    main = next(n for n in walk(r) if n.name == "main")
    if u == "/saturn/metodologi/":
        for n in walk(main):
            if n.name == "div" and "tw" in n.cls and n.attrs.get("id", "").startswith("psp-"):
                c = next(x for x in walk(n) if x.name == "caption"); s = re.sub(r'<span class="idx">(.*?)</span>', r"\1 &middot; ", t[c.cs:c.ce]); ed.append((n.s, n.e, D(s, t[n.s:n.e])))
            elif n.name == "article" and set(n.cls) & {"ind", "task"}:
                h = next(x for x in n.kids if x.name == "h3")
                p1 = next((x for x in n.kids if x.name == "p"), None) if "task" in n.cls else None
                a = p1.e if p1 else h.e
                ed.append((a, n.ce, D("Lihat petunjuknya" if p1 else "Lihat prosedurnya", t[a:n.ce])))
            elif n.name == "section" and n.attrs.get("id", "").startswith("m-"):
                q = [x for x in n.kids if x.name == "p"]
                if q and kata(t[q[0].s:n.ce]) > 60:
                    c = kalimat(t[q[0].cs:q[0].ce]); tag = t[q[0].s:q[0].cs]
                    a = q[0].s if c else q[0].e
                    ed.append((a, n.ce, (tag + c[0] + "</p>" + D("Baca penjelasannya", tag + c[1] + "</p>" + t[q[0].e:n.ce])) if c else D("Baca penjelasannya", t[a:n.ce])))
    elif u == "/dosen/call-for-paper/":
        c = [n for n in walk(main) if "cfp" in n.cls and n.attrs.get("data-d")]
        a = [n for n in c if n.attrs["data-d"] > "2027-01-31"]; k = [n for n in c if "2026-12-24" < n.attrs["data-d"] <= "2027-01-31"]
        bl = "Jan Feb Mar Apr Mei Jun Jul Agu Sep Okt Nov Des".split(); g = {}
        for n in c:
            if n.attrs["data-d"] >= "2026-12-25": g.setdefault(n.attrs["data-d"][:7], []).append(n)
        L = [("%s %s" % (bl[int(m[5:]) - 1], m[:4]), len(v), "%d tenggat" % len(v)) for m, v in sorted(g.items())]
        ed.append((c[0].s, c[0].s, f_batang(L, "Jumlah Tenggat per Bulan", "Jumlah Tenggat per Bulan")))
        x = [n for n in c if n.attrs["data-d"] < "2026-12-25"]  # sudah tutup: pindah ke lipatan paling bawah
        ed.append((x[0].s, x[-1].e, ""))
        ed.append((a[0].s, a[-1].e, D("Lihat %d tenggat sesudah Januari 2027" % len(a), t[a[0].s:a[-1].e]) + D("Lihat %d tenggat yang sudah ditutup" % len(x), t[x[0].s:x[-1].e])))
    else:  # wadah .head berisi h2, isinya saudara .head
        for w in walk(main):
            H = [n for n in w.kids if n.name == "div" and "head" in n.cls and any(x.name == "h2" for x in walk(n))]
            if len(H) < 3: continue
            for i, h in enumerate(w.kids):
                if h not in H: continue
                j = i + 1; R_ = []
                while j < len(w.kids) and w.kids[j].name in ("p", "ul", "ol") and w.kids[j].name != "div": R_.append(w.kids[j]); j += 1
                hh = [txt(t[x.cs:x.ce]) for x in walk(h) if x.name == "h2"][-1]
                if not R_: continue
                if re.search("Pertanyaan|FAQ", hh):
                    for n in R_:
                        m = re.match(r"<b>(.*?)</b><br/?>(.*)$", t[n.cs:n.ce].strip(), re.S)
                        if n.name == "p" and m: ed.append((n.s, n.e, D(m.group(1), t[n.s:n.cs] + m.group(2) + "</p>")))
                    continue
                if re.search("Baca Juga|Terkait", hh) or kata(t[R_[0].s:R_[-1].e]) < 28: continue
                x = R_[0]; L = daftar(t, x) if x.name in ("ul", "ol") else None
                if L and len(ed) < 40:
                    k = bentuk(hh, L, x.name == "ol", ADA, u); ADA.append(k)
                    ed.append((x.s, x.e, {"awas": f_awas, "cek": f_cek, "langkah": f_langkah, "cabang": f_cabang, "ubin": f_ubin, "simpul": f_simpul}[k](L, hh) + D("Lihat rinciannya", t[x.s:x.e])))
                elif x.name == "p" and len(R_) == 1:
                    c = kalimat(t[x.cs:x.ce]); tag = t[x.s:x.cs]
                    if c: ed.append((x.s, x.e, tag + c[0] + "</p>" + D("Baca penjelasannya", tag + c[1] + "</p>")))
            break
        ADA.clear()
    ed.sort(); o, p = [], 0
    if u == "/dosen/call-for-paper/": t = re.sub(r"\b29(?= kesempatan)", "22", t)  # panjang tetap, offset aman
    for a, b, x in ed:
        if a < p: continue
        o += [t[p:a], x]; p = b
    return "".join(o) + t[p:], sum(x.count('class="b24"') for *_, x in ed), sum(x.count('class="lp24"') for *_, x in ed)


ADA = []
PADAT = {"faindonesia": ["/saturn/metodologi/", "/jasa-penyusunan-laporan-keuangan/", "/laporan-keuangan-umkm/", "/laporan-tahunan-pt/", "/cfo-direktur-keuangan-ipo/", "/komite-audit-komisaris-independen/"], "updatesak": ["/dosen/call-for-paper/"]}


def urls(s):
    t = open(os.path.join(ROOT, "out", s, "sitemap.xml"), encoding="utf-8").read()
    return [u for u in dict.fromkeys(re.findall(r"<loc>https://[^/]+(/[^<]*)</loc>", t)) if u.endswith("/")]


if __name__ == "__main__":
    css, js = open(os.path.join(SRC, "bagan24.css"), encoding="utf-8").read(), open(os.path.join(SRC, "bagan24.js"), encoding="utf-8").read()
    for s, var in SITUS.items():
        c = css + var + "\n"; v = "%08x" % zlib.crc32((c + js).encode()); st = [0, 0, 0, 0]; sisa = []
        if not DRY:
            open(os.path.join(ROOT, "out", s, "css", "bagan24.css"), "w", encoding="utf-8").write(c)
            open(os.path.join(ROOT, "out", s, "js", "bagan24.js"), "w", encoding="utf-8").write(js)
        for u in urls(s):
            f = os.path.join(ROOT, "out", s, u.strip("/"), "index.html"); a = t = open(f, encoding="utf-8").read()
            if "<!--b24-->" not in t:
                if LEWAT.search(u): st[3] += 1; continue
                t, b, l = olah(s, u, t)
                if u in PADAT.get(s, ()): t, b2, l2 = padat(u, t); b += b2; l += l2
                if not b: sisa.append(u)
                if t != a:
                    st[1] += b; st[2] += l
                    t = t.replace("</head>", '<!--b24--><link rel="stylesheet" href="/css/bagan24.css?v=0"/><script defer src="/js/bagan24.js?v=0"></script><!--/b24-->\n</head>', 1)
            t = re.sub(r"(/bagan24\.(?:css|js))\?v=\w+", r"\1?v=" + v, t)
            if t != a:
                st[0] += 1
                if not DRY: open(f, "w", encoding="utf-8").write(t)
        print(s, "halaman berubah", st[0], "bagan", st[1], "lipatan", st[2], "dilewati", st[3], "tanpa bagan", len(sisa), sisa[:40])
