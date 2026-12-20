#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saturn: PDF pratinjau (tombol Lihat) tidak bisa dicopy dan tidak bisa dikonversi (Bos, 21 Des 2026 07.37).

"PDF yang gak bisa di convert, dicopy. Gausah pake watermark tapi pake tekstur kayak biasanya."
Per PDF di out/faindonesia/saturn/lihat:
  1. Semua teks diubah jadi garis vektor (lewat SVG MuPDF): tidak ada lapisan teks, copy dan PDF-ke-Word tidak dapat teks.
     Tiap bentuk huruf disimpan sekali sebagai Form XObject dan dipakai ulang supaya file tetap kecil.
     Logo dengan transparansi ditempel ulang dari gambar aslinya.
  2. Tekstur kertas sekuriti sebagai pola vektor berulang (tiling pattern): tiga keluarga garis gelombang (blend multiply),
     satu keluarga garis putih tipis dan titik putih halus yang memotong goresan huruf. Mata tetap nyaman membaca,
     OCR (Tesseract 200 dan 300 dpi) hanya menangkap 0 sampai 2 persen kata pada uji 19-21 Des 2026.
  3. Dikunci (AES-256): dibuka tanpa password, tetapi copy, ekstrak, edit, anotasi, dan cetak resolusi tinggi dilarang.
Tidak ada tulisan watermark. Ukuran tetap kecil karena vektor.
Batas jujur: tidak ada cara yang menghentikan orang mengetik ulang atau memotret layar; AI pembaca gambar mungkin tetap bisa membaca.
Idempoten: PDF yang Producer-nya sudah penanda dilewati. Jalankan SESUDAH fa_saturn_buka_20261219.py (yang membuat ulang PDF polos).
Butuh: pymupdf, pikepdf. Opsi: --dry, --only <substring path>.
"""
import pymupdf, pikepdf, math, io, os, secrets
from pikepdf import Operator
from pikepdf import Name, Dictionary, Array, Stream

def outline(src):
    """Semua teks jadi path vektor lewat SVG. Gambar (logo) ikut."""
    d = pymupdf.open(src); out = pymupdf.open()
    for p in d:
        svg = p.get_svg_image(text_as_path=True)
        s = pymupdf.open(stream=svg.encode(), filetype="svg")
        pdf = pymupdf.open("pdf", s.convert_to_pdf())
        out.insert_pdf(pdf)
        np_ = out[-1]
        if (np_.rect.width, np_.rect.height) != (p.rect.width, p.rect.height):
            raise SystemExit("ukuran halaman berubah: %s" % src)
        # gambar (logo) dengan transparansi rusak lewat SVG: tutup lalu tempel ulang gambar aslinya
        for info in p.get_image_info(xrefs=True):
            xr = info.get("xref") or 0
            if not xr: continue
            pix = pymupdf.Pixmap(d, xr)
            sm = d.xref_get_key(xr, "SMask")
            if sm[0] == "xref":
                mask = pymupdf.Pixmap(d, int(sm[1].split()[0]))
                pix = pymupdf.Pixmap(pix, mask)
            r = pymupdf.Rect(info["bbox"])
            np_.draw_rect(r, color=None, fill=(1, 1, 1), overlay=True)
            np_.insert_image(r, pixmap=pix, overlay=True)
    return out.tobytes(garbage=3, deflate=True)

def wave_tile(lam, amp, step, M, sub=0.35, w=0.45, col=None, white=False):
    """Satu ubin pola: M garis gelombang, fase naik 2pi/M per garis supaya ubin menyambung."""
    H = step * M; ops = []
    if col: ops.append("%.3f %.3f %.3f RG" % col)
    ops.append("%.2f w 1 J 1 j" % w)
    n = max(24, int(lam / 1.5))
    for k in range(-1, M + 1):
        y0 = k * step; ph = 2 * math.pi * k / M
        pts = []
        for i in range(n + 1):
            x = lam * i / n
            y = y0 + amp * math.sin(2 * math.pi * x / lam + ph) + sub * amp * math.sin(2 * math.pi * 3 * x / lam + 1.7 * ph)
            pts.append((x, y))
        ops.append("%.2f %.2f m " % pts[0] + " ".join("%.2f %.2f l" % q for q in pts[1:]) + " S")
    return "\n".join(ops).encode(), lam, H

def dot_tile(p, r):
    c = r * 0.552
    s = "1 1 1 rg %.2f %.2f m %.2f %.2f %.2f %.2f %.2f %.2f c %.2f %.2f %.2f %.2f %.2f %.2f c %.2f %.2f %.2f %.2f %.2f %.2f c %.2f %.2f %.2f %.2f %.2f %.2f c f" % (
        p/2+r, p/2, p/2+r, p/2+c, p/2+c, p/2+r, p/2, p/2+r, p/2-c, p/2+r, p/2-r, p/2+c, p/2-r, p/2, p/2-r, p/2-c, p/2-c, p/2-r, p/2, p/2-r, p/2+c, p/2-r, p/2+r, p/2-c, p/2+r, p/2)
    return s.encode(), p, p

def pattern(pdf, content, bw, bh, angle):
    a = math.radians(angle)
    st = Stream(pdf, content)
    st.Type = Name.Pattern; st.PatternType = 1; st.PaintType = 1; st.TilingType = 1
    st.BBox = Array([0, 0, bw, bh]); st.XStep = bw; st.YStep = bh
    st.Resources = Dictionary()
    st.Matrix = Array([math.cos(a), math.sin(a), -math.sin(a), math.cos(a), 0, 0])
    return pdf.make_indirect(st)

CFG = dict(
  fams=[((0.76, 0.82, 0.89), 95, 3.2, 3.0, 12, 18), ((0.89, 0.85, 0.78), 80, 2.6, 3.4, 10, -16), ((0.87, 0.79, 0.84), 60, 2.0, 3.8, 9, 3)],
  cut=(70, 2.2, 2.6, 11, -9, 0.42), dots=(2.4, 0.55, 45))

def protect(pdfbytes, out, cfg=CFG, producer="FA Saturn pratinjau"):
    pdf = pikepdf.open(io.BytesIO(pdfbytes))
    pats = []
    for col, lam, amp, step, M, ang in cfg["fams"]:
        c, bw, bh = wave_tile(lam, amp, step, M, col=col); pats.append(("m", pattern(pdf, c, bw, bh, ang)))
    lam, amp, step, M, ang, w = cfg["cut"]
    c, bw, bh = wave_tile(lam, amp, step, M, col=(1, 1, 1), w=w); pats.append(("n", pattern(pdf, c, bw, bh, ang)))
    p, r, ang = cfg["dots"]; c, bw, bh = dot_tile(p, r); pats.append(("n", pattern(pdf, c, bw, bh, ang)))
    gsm = pdf.make_indirect(Dictionary(Type=Name.ExtGState, BM=Name.Multiply))
    for pg in pdf.pages:
        res = pg.obj.get("/Resources")
        if res is None: pg.obj.Resources = Dictionary(); res = pg.obj.Resources
        if "/Pattern" not in res: res.Pattern = Dictionary()
        if "/ExtGState" not in res: res.ExtGState = Dictionary()
        res.ExtGState["/FAmul"] = gsm
        x0, y0, x1, y1 = [float(v) for v in pg.mediabox]
        ops = ["q"]
        for i, (mode, pt) in enumerate(pats):
            res.Pattern["/FAp%d" % i] = pt
            ops.append(("/FAmul gs " if mode == "m" else "") + "/Pattern cs /FAp%d scn %.2f %.2f %.2f %.2f re f" % (i, x0, y0, x1 - x0, y1 - y0))
            if mode == "m" and i == len(cfg["fams"]) - 1: ops.append("Q q")
        ops.append("Q")
        pg.contents_add(pdf.make_stream("\n".join(ops).encode()), prepend=False)
    pdf.docinfo["/Producer"] = producer; pdf.docinfo["/Creator"] = producer
    perm = pikepdf.Permissions(accessibility=False, extract=False, modify_annotation=False, modify_assembly=False, modify_form=False, modify_other=False, print_lowres=True, print_highres=False)
    pdf.save(out, encryption=pikepdf.Encryption(owner=secrets.token_hex(16), user="", R=6, allow=perm), compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)


PAINT = {"f", "f*"}
PATH = {"m", "l", "c", "v", "y", "h", "re"}
def r(x, n=3):
    v = round(float(x), n); return int(v) if v == int(v) else v
def dedupe(pdfbytes):
    """Path kecil (glyph dalam satuan em, semua angka di antara -3 dan 3) yang diakhiri f dijadikan Form XObject sekali pakai ulang."""
    pdf = pikepdf.open(io.BytesIO(pdfbytes)); cache = {}; made = 0
    for pg in pdf.pages:
        ops = pikepdf.parse_content_stream(pg); out = []; buf = []
        xo = pg.Resources.get("/XObject")
        if xo is None: pg.Resources.XObject = Dictionary(); xo = pg.Resources.XObject
        def flush(): out.extend(buf); buf.clear()
        for operands, op in ops:
            o = str(op)
            if o in PATH:
                buf.append((operands, op)); continue
            if o in PAINT and buf:
                nums = [float(v) for ops_, _ in buf for v in ops_]
                if nums and len(buf) >= 3 and all(-3 <= v <= 3 for v in nums):
                    key = (o, tuple((str(op_), tuple(r(v) for v in ops_)) for ops_, op_ in buf))
                    if key not in cache:
                        body = pikepdf.unparse_content_stream([(list(v), Operator(oo)) for oo, v in key[1]] + [([], Operator(o))])
                        st = pikepdf.Stream(pdf, body); st.Type = Name.XObject; st.Subtype = Name.Form; st.BBox = Array([-3, -3, 3, 3])
                        cache[key] = (pdf.make_indirect(st), "/Gl%d" % len(cache)); made += 1
                    ref, nm = cache[key]
                    xo[nm] = ref
                    out.append(([Name(nm)], Operator("Do"))); buf.clear(); continue
                flush(); out.append((operands, op)); continue
            flush(); out.append((operands, op))
        flush()
        pg.Contents = pdf.make_stream(pikepdf.unparse_content_stream(out))
    b = io.BytesIO(); pdf.save(b, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate); return b.getvalue(), made


ROOT = os.path.dirname(os.path.abspath(__file__))
LIHAT = os.path.join(ROOT, "out", "faindonesia", "saturn", "lihat")
MARK = "FA Saturn pratinjau terlindungi v2"


def done(path):
    try:
        with pikepdf.open(path) as p: return str(p.docinfo.get("/Producer", "")) == MARK
    except Exception:
        return False


def one(path):
    if done(path): return (path, "lewat", 0, 0)
    a = os.path.getsize(path)
    data, _ = dedupe(outline(path))
    tmp = path + ".tmp"
    protect(data, tmp, producer=MARK)
    chk = pymupdf.open(tmp)
    if sum(len(pg.get_text().strip()) for pg in chk): raise SystemExit("masih ada teks: " + path)
    if chk.page_count != pymupdf.open(path).page_count: raise SystemExit("jumlah halaman berubah: " + path)
    chk.close(); os.replace(tmp, path)
    return (path, "ok", a, os.path.getsize(path))


if __name__ == "__main__":
    import sys, glob
    from multiprocessing import Pool
    files = sorted(glob.glob(os.path.join(LIHAT, "*", "*.pdf")))
    if "--only" in sys.argv: files = [f for f in files if sys.argv[sys.argv.index("--only") + 1] in f]
    if "--dry" in sys.argv:
        print("akan diproses:", sum(1 for f in files if not done(f)), "dari", len(files)); raise SystemExit
    with Pool(2) as pool: res = pool.map(one, files, chunksize=1)
    ok = [r for r in res if r[1] == "ok"]
    print("diproses %d, dilewati %d, ukuran %.1f MB -> %.1f MB" % (len(ok), len(res) - len(ok), sum(r[2] for r in ok) / 1e6, sum(r[3] for r in ok) / 1e6))
