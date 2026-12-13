#!/usr/bin/env python3
"""13 Des 2026: LEBUR halaman daerah beku (noindex) FA ke halaman kota dan pilar.

Bos 13 Des: "Benerin dulu lah google ini, dan convert halaman2 yang dibekukan dan tidak diindeks google menjadi
halaman2 yang lebih efektif." Pilihan Bos: "Lebur ke halaman kota".

Yang dikerjakan (idempoten, --dry):
1. Redirect 301 di worker (shared/pay/_worker.js, blok LEBUR13) untuk SEMUA halaman daerah yang noindex:
   - /wilayah/<kota>/<anak>/...            -> /wilayah/<kota>/ (kota yang masih index) atau /wilayah/
   - /wilayah/<kota tanpa potensi>/        -> /wilayah/
   - /<keluarga>/<kota yang masih index>/  -> /wilayah/<kota>/ (keluarga audit mendarat di bagian audit)
   - /<keluarga>/<kabupaten|provinsi|kota lain>/ -> /<keluarga>/ (pilar)
   Pengecualian: 31 halaman /jasa-audit-laporan-keuangan/<kota tengah/timur>/ (FA_KEEP_AUDIT) tetap ada.
   Aturan dicek terhadap out/: redirect harus persis sama dengan himpunan halaman noindex berpola daerah.
2. shared/pay/_routes.json: prefix keluarga daerah masuk worker (halaman lain tetap statis).
3. Di halaman yang masih index: link ke halaman beku diarahkan langsung ke tujuannya (tanpa rantai redirect);
   link yang tujuannya halaman itu sendiri dilepas href-nya (teks tetap, bukan link lagi).
File halaman beku TIDAK dihapus (bisa dibatalkan dengan membuang blok LEBUR13 dan prefix di _routes.json).
JALANKAN PALING AKHIR untuk FA (sesudah prep.py / thin_noindex).
"""
import os, re, sys, json

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "shared"))
import thin_noindex as T

FA = os.path.join(ROOT, "out", "faindonesia")
PAY = os.path.join(ROOT, "shared", "pay")
DRY = "--dry" in sys.argv
FAM_RE = re.compile(r"^/(%s)/([^/]+)/(.*)$" % T.FA_FAM)
W_RE = re.compile(r"^/wilayah/([^/]+)/(.*)$")
AUDIT_FAM = re.compile(r"^(jasa-audit-laporan-keuangan|jasa-pendampingan-audit|audit-laporan-keuangan-[a-z0-9-]+|jasa-audit-laporan-keuangan-bpr)$")


def scan():
    pages = {}
    for d, _, fs in os.walk(FA):
        if "index.html" not in fs:
            continue
        rel = os.path.relpath(d, FA).replace(os.sep, "/")
        path = "/" if rel == "." else "/" + rel + "/"
        head = open(os.path.join(d, "index.html"), encoding="utf-8", errors="ignore").read(4000)
        pages[path] = bool(re.search(r'<meta\b(?=[^>]*name="robots")[^>]*noindex', head))
    return pages


PAGES = scan()
KEEP_W = sorted(m.group(1) for p, ni in PAGES.items() if not ni for m in [re.match(r"^/wilayah/([^/]+)/$", p)] if m)
DROP_W = sorted(m.group(1) for p, ni in PAGES.items() if ni for m in [re.match(r"^/wilayah/([^/]+)/$", p)] if m)
KEEP_A = sorted(m.group(1) for p, ni in PAGES.items() if not ni for m in [re.match(r"^/jasa-audit-laporan-keuangan/([^/]+)/$", p)] if m)
SW, SD, SA = set(KEEP_W), set(DROP_W), set(KEEP_A)

ANCH = {}
for k in KEEP_W:
    h = open(os.path.join(FA, "wilayah", k, "index.html"), encoding="utf-8").read()
    m = re.search(r'<h2[^>]*id="(jasa-audit-laporan-keuangan-di-[^"]+)"', h)
    if m:
        ANCH[k] = m.group(1)


def lebur(p):
    """Tujuan redirect untuk path p, atau None. HARUS sama dengan fungsi lebur() di worker."""
    if re.search(r"\.[a-z0-9]{2,5}$", p, re.I):
        return None
    if not p.endswith("/"):
        p += "/"
    m = W_RE.match(p)
    if m:
        k, rest = m.group(1), m.group(2)
        if rest:
            return "/wilayah/%s/" % k if k in SW else "/wilayah/"
        return "/wilayah/" if k in SD else None
    m = FAM_RE.match(p)
    if m:
        f, k, rest = m.group(1), m.group(2), m.group(3)
        if f == "jasa-audit-laporan-keuangan" and not rest and k in SA:
            return None
        if k in SW:
            return "/wilayah/%s/" % k + ("#" + ANCH[k] if AUDIT_FAM.match(f) and k in ANCH else "")
        return "/%s/" % f
    return None


# ---------- 1. cek aturan == himpunan halaman beku ----------
salah = []
n_red = 0
for p, ni in PAGES.items():
    t = lebur(p)
    if t:
        n_red += 1
        tp = t.split("#")[0]
        if not ni:
            salah.append(("index tapi kena redirect", p))
        elif tp not in PAGES or PAGES[tp]:
            salah.append(("tujuan tidak ada / noindex", p + " -> " + t))
        elif lebur(tp):
            salah.append(("rantai redirect", p + " -> " + t))
    elif ni and (W_RE.match(p) or FAM_RE.match(p)):
        salah.append(("beku tapi tidak kena redirect", p))
print("halaman FA:", len(PAGES), "| index:", sum(1 for v in PAGES.values() if not v), "| redirect:", n_red,
      "| kota index:", len(KEEP_W), "| audit kota tetap:", len(KEEP_A), "| wilayah dibuang:", len(DROP_W))
if salah:
    print("ATURAN TIDAK COCOK:", len(salah))
    for s in salah[:25]:
        print("  ", s)
    sys.exit(1)

# ---------- 2. worker + routes ----------
fams = sorted({m.group(1) for p in PAGES for m in [FAM_RE.match(p)] if m})
JS = """/* LEBUR13:start (fa_lebur_20261213.py; jangan diedit manual) */
const LBW = new Set(%s);
const LBD = new Set(%s);
const LBA = new Set(%s);
const LBX = %s;
const LB_FAM = /^\\/(%s)\\/([^\\/]+)\\/(.*)$/;
const LB_AUD = /^(jasa-audit-laporan-keuangan|jasa-pendampingan-audit|audit-laporan-keuangan-[a-z0-9-]+|jasa-audit-laporan-keuangan-bpr)$/;
function lebur(p) {
  if (/\\.[a-z0-9]{2,5}$/i.test(p)) return null;
  if (!p.endsWith("/")) p += "/";
  let m = p.match(/^\\/wilayah\\/([^\\/]+)\\/(.*)$/);
  if (m) {
    if (m[2]) return LBW.has(m[1]) ? "/wilayah/" + m[1] + "/" : "/wilayah/";
    return LBD.has(m[1]) ? "/wilayah/" : null;
  }
  m = p.match(LB_FAM);
  if (m) {
    if (m[1] === "jasa-audit-laporan-keuangan" && !m[3] && LBA.has(m[2])) return null;
    if (LBW.has(m[2])) return "/wilayah/" + m[2] + "/" + (LB_AUD.test(m[1]) && LBX[m[2]] ? "#" + LBX[m[2]] : "");
    return "/" + m[1] + "/";
  }
  return null;
}
/* LEBUR13:end */
""" % (json.dumps(KEEP_W), json.dumps(DROP_W), json.dumps(KEEP_A), json.dumps(ANCH, sort_keys=True), T.FA_FAM)
HOOK = '    const lb13 = lebur(url.pathname); if (lb13) return new Response(null, { status: 301, headers: { location: lb13, "cache-control": "public, max-age=3600" } }); /* LEBUR13:hook */\n'

wp = os.path.join(PAY, "_worker.js")
w = open(wp, encoding="utf-8").read()
w2 = re.sub(r"/\* LEBUR13:start.*?/\* LEBUR13:end \*/\n", "", w, flags=re.S)
w2 = re.sub(r"[^\n]*/\* LEBUR13:hook \*/\n", "", w2)
w2 = w2.replace("export default {", JS + "export default {", 1)
w2 = w2.replace("    const url = new URL(req.url);\n", "    const url = new URL(req.url);\n" + HOOK, 1)
assert "LEBUR13:hook" in w2 and "LEBUR13:start" in w2

rp = os.path.join(PAY, "_routes.json")
r = json.load(open(rp, encoding="utf-8"))
inc = [x for x in r["include"] if not x.endswith("/*") or x in ("/api/*", "/kkx/*")]
inc = [x for x in inc if x not in ("/wilayah/*",)]
inc += ["/wilayah/*"] + ["/%s/*" % f for f in fams]
assert len(inc) + len(r.get("exclude", [])) <= 100, len(inc)
r2 = dict(r, include=inc)
r2s = json.dumps(r2, indent=2) + "\n"
print("worker berubah:", w2 != w, "| routes include:", len(inc))
if not DRY:
    open(wp, "w", encoding="utf-8").write(w2)
    open(rp, "w", encoding="utf-8").write(r2s)
    for f in ("_worker.js", "_routes.json"):
        open(os.path.join(FA, f), "w", encoding="utf-8").write(open(os.path.join(PAY, f), encoding="utf-8").read())

# ---------- 3. link di halaman index ----------
HREF = re.compile(r'(<a\b[^>]*?)\s+href="((?:https://faindonesia\.co\.id)?/[^"]*)"')
tot_file = tot_ganti = tot_lepas = 0
for p, ni in sorted(PAGES.items()):
    if ni:
        continue
    fp = os.path.join(FA, p.strip("/"), "index.html") if p != "/" else os.path.join(FA, "index.html")
    h = open(fp, encoding="utf-8").read()
    cnt = [0, 0]

    def sub(m):
        raw = m.group(2)
        u = raw[len("https://faindonesia.co.id"):] if raw.startswith("https://") else raw
        if u.startswith("//"):
            return m.group(0)
        path = re.split(r"[?#]", u, maxsplit=1)[0]
        t = lebur(path)
        if not t:
            return m.group(0)
        if t.split("#")[0] == p:
            fm = FAM_RE.match(path if path.endswith("/") else path + "/")
            if fm and "/%s/" % fm.group(1) != p:
                cnt[0] += 1
                return '%s href="/%s/"' % (m.group(1), fm.group(1))
            cnt[1] += 1
            return m.group(1)
        cnt[0] += 1
        return '%s href="%s"' % (m.group(1), t)

    h2 = HREF.sub(sub, h)
    if h2 != h:
        tot_file += 1; tot_ganti += cnt[0]; tot_lepas += cnt[1]
        if not DRY:
            open(fp, "w", encoding="utf-8").write(h2)
print("halaman index diubah:", tot_file, "| link diarahkan:", tot_ganti, "| link dilepas (tujuan = halaman sendiri):", tot_lepas)
