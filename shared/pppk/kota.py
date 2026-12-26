# -*- coding: utf-8 -*-
"""Halaman kota CA (/kota/<kota>/ dan /kota/), 26 Des 2026.
Bos: "Screen halaman kota yang masih identik, diblock, dan tidak diindeks google, redesign, push ulang, yang mindful."
Isi setiap halaman dihitung dari registri PPPK (bukan template jasa): cabang dan kota pusatnya, jumlah akuntan publik per KAP,
sebaran tahun registrasi, jenis kantor yang tidak ada dan kota terdekat yang punya. Teks template, daftar kecamatan/desa,
dan FAQ yang sama di 113 halaman dibuang.
Yang dibuka untuk Google hanya kota di fa_content/kota26/indeks.txt. Kota lain tetap noindex,follow.
JANGAN membuka semuanya sekaligus: halaman daerah massal adalah pola yang membuat situs ini jatuh 9 Nov dan 8 Des 2026.
Dipanggil izin.py (termasuk --refresh-only bulanan) supaya angka selalu sama dengan daftar. Manual: python3 shared/pppk/kota.py [--dry]"""
import os, re, sys, json, math, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE)
import izin as Z
E = Z.E; BASE = "https://ca.faindonesia.co.id"
BLN = "Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember".split()
XY = {}
for _l in """banda-aceh 5.55 95.32;lhokseumawe 5.18 97.15;medan 3.59 98.67;pematangsiantar 2.96 99.06;padang -0.95 100.35;bukittinggi -0.31 100.37;pekanbaru 0.51 101.45;dumai 1.67 101.45;batam 1.13 104.05;tanjungpinang 0.92 104.45
jambi -1.61 103.61;palembang -2.98 104.76;bengkulu -3.80 102.27;bandar-lampung -5.43 105.26;pangkalpinang -2.13 106.11;jakarta -6.20 106.84;bogor -6.60 106.80;depok -6.40 106.82;tangerang -6.18 106.63;bekasi -6.24 107.00
bandung -6.91 107.61;cirebon -6.73 108.55;tasikmalaya -7.33 108.22;serang -6.12 106.15;cilegon -6.01 106.05;semarang -6.98 110.42;surakarta -7.57 110.82;pekalongan -6.89 109.68;tegal -6.87 109.13;purwokerto -7.42 109.23
kudus -6.80 110.84;magelang -7.48 110.22;yogyakarta -7.80 110.37;surabaya -7.26 112.75;sidoarjo -7.45 112.72;gresik -7.16 112.65;malang -7.98 112.63;kediri -7.82 112.01;jember -8.17 113.70;madiun -7.63 111.52
banyuwangi -8.22 114.37;tuban -6.90 112.05;pasuruan -7.65 112.90;denpasar -8.66 115.22;badung -8.58 115.18;singaraja -8.11 115.09;mataram -8.58 116.12;sumbawa-besar -8.50 117.43;bima -8.46 118.73;kupang -10.17 123.61
labuan-bajo -8.49 119.89;maumere -8.62 122.21;pontianak -0.03 109.34;singkawang 0.91 108.98;palangka-raya -2.21 113.92;banjarmasin -3.32 114.59;banjarbaru -3.44 114.83;balikpapan -1.27 116.83;samarinda -0.50 117.15;bontang 0.13 117.50
tarakan 3.30 117.63;makassar -5.15 119.43;parepare -4.01 119.63;palopo -3.00 120.20;mamuju -2.68 118.89;palu -0.90 119.87;morowali -2.55 121.97;luwuk -0.95 122.79;kendari -3.99 122.51;kolaka -4.05 121.60;baubau -5.47 122.61
gorontalo 0.54 123.06;manado 1.49 124.84;bitung 1.44 125.19;ambon -3.70 128.18;tual -5.63 132.75;ternate 0.79 127.38;weda 0.33 127.87;sorong -0.88 131.25;manokwari -0.86 134.06;fakfak -2.93 132.30;jayapura -2.54 140.70
biak -1.18 136.08;nabire -3.37 135.50;timika -4.55 136.89;merauke -8.50 140.40;tangerang-selatan -6.29 106.72;karawang -6.31 107.29;purwakarta -6.56 107.44;cimahi -6.88 107.54;sukabumi -6.92 106.93;mojokerto -7.47 112.43
probolinggo -7.75 113.22;batu -7.87 112.52;kebumen -7.67 109.65;cilacap -7.73 109.01;purbalingga -7.39 109.36;banjarnegara -7.40 109.69;wonosobo -7.36 109.90;purworejo -7.71 110.01;klaten -7.71 110.60;salatiga -7.33 110.50
jepara -6.59 110.67;pati -6.75 111.04;brebes -6.87 109.04;sleman -7.72 110.36;bantul -7.89 110.33;blitar -8.10 112.16;tulungagung -8.07 111.90;lamongan -7.12 112.42;bojonegoro -7.15 111.88;lumajang -8.13 113.22;ponorogo -7.87 111.46""".replace("\n", ";").split(";"):
    _s, _a, _b = _l.split(); XY[_s] = (float(_a), float(_b))
WIL = [("jawa", "Jawa"), ("sumatera", "Sumatera"), ("nusra", "Bali dan Nusa Tenggara"), ("kalimantan", "Kalimantan"), ("sulawesi", "Sulawesi"), ("maluku-papua", "Maluku dan Papua")]
LAB = {"kap": "KAP", "kja": "KJA", "kjpp": "KJPP"}
PJG = {"kap": "kantor akuntan publik (KAP)", "kja": "kantor jasa akuntansi (KJA)", "kjpp": "kantor jasa penilai publik (KJPP)"}
KAB = {"purwokerto": "Banyumas", "singaraja": "Buleleng", "timika": "Mimika", "luwuk": "Banggai", "labuan-bajo": "Manggarai Barat", "maumere": "Sikka", "sumbawa-besar": "Sumbawa", "weda": "Halmahera Tengah"}


# nama provinsi di registri; provinsi baru di Papua masih dicatat sebagai Papua atau Papua Barat
PROV = {"Aceh": ("Nanggroe Aceh Darussalam", "Nangroe Aceh Darussalam", "Aceh"), "Kepulauan Bangka Belitung": ("Bangka Belitung",)}
PAPUA = ("Papua", "Papua Irian Jaya", "Papua Barat", "Papua Selatan", "Papua Tengah", "Papua Barat Daya", "Papua Pegunungan")


# 26 Des 2026 (8), Bos: halaman kota mengarah ke WhatsApp, bukan cuma daftar kantor. Gaya: css/wa26.css (ca_wa_20261226.py)
WAV = "20261226c"
def wa(m, label, kls="btn btn-wa wa26"):
    from urllib.parse import quote
    return '<a class="%s" href="https://wa.me/6282245260121?text=%s" rel="nofollow noopener" target="_blank">%s</a>' % (kls, quote("Halo Pak Ananta, saya dari CariAkuntan. " + m), label)


def ribu(n): return f"{n:,}".replace(",", ".")
def tglid(s): y, m, d = map(int, s.split("-")); return f"{d} {BLN[m - 1]} {y}"
def induk(n): return Z.slug(re.sub(r"\s+[Cc]abang\b.*", "", n))
def cabang(r): return "cabang" in r["n"].lower()
def judul(c): return " ".join(w if w in ("DKI", "DI") else w.capitalize() for w in c.split())
def dan(L): L = list(L); return L[0] if len(L) == 1 else (" dan ".join(L) if len(L) == 2 else ", ".join(L[:-1]) + ", dan " + L[-1])


def km(a, b):
    (p, q), (r, s) = XY[a], XY[b]; f = math.radians
    h = math.sin(f(r - p) / 2) ** 2 + math.cos(f(p)) * math.cos(f(r)) * math.sin(f(s - q) / 2) ** 2
    d = 12742 * math.asin(math.sqrt(h)); return max(5, int(round(d / 5) * 5)) if d < 100 else int(round(d / 10) * 10)


def tahun(k, no):
    m = re.search(r"(\d{2})\.\d\.\d+" if k != "kjpp" else r"\d\.(\d{2})\.\d+", no or "")
    if not m: return None
    y = int(m.group(1)); return 1900 + y if y > 90 else 2000 + y


class Data:
    def __init__(s, reg):
        s.reg = reg; s.idx = Z.city_index(reg); s.nm = {k: v for k, v in Z.city_names().items() if k in XY}
        sys.path.insert(0, os.path.join(ROOT, "cariakuntan")); import cities as C
        s.meta = {Z.slug(c[0]): c for c in C.CITIES}; assert set(s.meta) == set(XY), set(s.meta) ^ set(XY)
        s.semua = {k: {t: Z.sort_rows(s.idx[t].get(Z.norm_city(n), [])) for t in LAB} for k, n in s.nm.items()}
        s.akt = {k: {t: [r for r in v[t] if Z.st_cls(r.get("s")) == "ok"] for t in LAB} for k, v in s.semua.items()}
        s.n = {k: {t: len(v[t]) for t in LAB} for k, v in s.akt.items()}; s.tot = {k: sum(v.values()) for k, v in s.n.items()}
        s.pusat = {t: {induk(r["n"]): r for r in reg["sets"][t] if not cabang(r) and Z.st_cls(r["s"]) == "ok"} for t in LAB}
        s.ap = collections.Counter(Z.slug(r.get("o") or "") for r in reg["sets"]["ap"] if Z.st_cls(r["s"]) == "ok")
        s.dekat = {k: sorted((km(k, j), j) for j in XY if j != k) for k in XY}
        p = os.path.join(ROOT, "fa_content", "kota26", "indeks.txt"); s.buka = set(open(p).read().split())


def pt(D, k, r, t):
    """kota pusat dari sebuah kantor cabang"""
    q = D.pusat[t].get(induk(r["n"])); return judul(Z.norm_city(q.get("k"))) if q and Z.norm_city(q.get("k")) else None


def radar(D, k):
    """peta arah dan jarak 6 kota terdekat; posisi dihitung dari koordinat"""
    L = D.dekat[k][:6]; mx = L[-1][0]; W, H, cx, cy = 440, 380, 220, 190; o = []; la, lo = XY[k]
    for i, f in enumerate((.36, .68, 1)):
        o.append('<circle class="r" cx="%d" cy="%d" r="%d"/>' % (cx, cy, 112 * f))
    lb = []
    for d, j in L:
        a, b = XY[j]; an = math.atan2((a - la), (b - lo) * math.cos(math.radians(la))); rr = 40 + 62 * (d / mx) ** .7
        x, y = cx + rr * math.cos(an), cy - rr * math.sin(an); lb.append([y, x, j, d])
    lb.sort(); K = []
    for n, (y, x, j, d) in enumerate(lb):
        sub = "%s km, %d kantor" % (ribu(d), D.tot[j]); lb2 = max(len(D.nm[j]) * 7.8, len(sub) * 6.4); ki = x < cx
        kn = max(lb2 + 4, x - 11) if ki else min(W - 4 - lb2, x + 11); K.append([n, y, x, j, sub, lb2, ki, kn, min(max(y, 16), H - 22)])
    kiri = lambda q: q[7] - q[5] if q[6] else q[7]
    for _ in range(200):
        g = 0
        for a in range(len(K)):
            for b in range(a + 1, len(K)):
                p, q = K[a], K[b]
                if kiri(p) < kiri(q) + q[5] + 6 and kiri(q) < kiri(p) + p[5] + 6 and abs(p[8] - q[8]) < 35:
                    c, e = (p, q) if p[8] <= q[8] else (q, p); c[8] = max(16, c[8] - 2); e[8] = min(H - 22, e[8] + 2); g = 1
        if not g: break
    R = lambda j: 4 + min(6, math.sqrt(D.tot[j]) * .6)
    for q in K:   # label tidak menimpa titik mana pun di barisnya
        for _ in range(8):
            for r in K:
                if abs(r[1] - q[8]) < 20 + R(r[3]) and kiri(q) - 5 < r[2] + R(r[3]) and kiri(q) + q[5] + 5 > r[2] - R(r[3]):
                    q[7] = r[2] - R(r[3]) - 6 if q[6] else r[2] + R(r[3]) + 6
        q[7] = max(q[7], q[5] - 19) if q[6] else min(q[7], W + 19 - q[5])
    for n, y, x, j, sub, lb2, ki, kn, ty in K:
        o.append('<path class="l" pathLength="1" style="--i:%d" d="M%d %dL%d %d"/><circle class="%s" cx="%d" cy="%d" r="%.1f"/><text x="%d" y="%d"%s><tspan>%s</tspan><tspan class="s" x="%d" dy="15">%s</tspan></text>' % (n, cx, cy, x, y, "t" if D.tot[j] else "t z", x, y, R(j), kn, ty, ' text-anchor="end"' if ki else "", E(D.nm[j]), kn, sub))
    o.append('<circle class="p" cx="%d" cy="%d" r="13"/><circle class="c" cx="%d" cy="%d" r="8"/>' % (cx, cy, cx, cy))
    al = "Kota terdekat dari %s: %s" % (D.nm[k], ", ".join("%s %s km" % (D.nm[j], ribu(d)) for d, j in L))
    return '<svg class="kt-rd" viewBox="0 0 %d %d" role="img" aria-label="%s">%s</svg>' % (W, H, E(al), "".join(o))


def batang(L, akhir=""):
    mx = max(v for _, v in L) or 1
    return '<ul class="kt-b">' + "".join('<li><span>%s</span><i style="--w:%d%%"></i><b>%s</b></li>' % (E(a), max(3, round(100 * v / mx)) if v else 0, ribu(v) + akhir) for a, v in L) + "</ul>"


def temuan(D, k):
    N = E(D.nm[k]); A = D.akt[k]; n = D.n[k]; S = D.semua[k]; out = []
    # 1. cabang
    cb = [r for r in A["kap"] if cabang(r)]
    if cb:
        c = collections.Counter(filter(None, (pt(D, k, r, "kap") for r in cb))).most_common(5)
        if len(c) and len(cb) > 2:
            out.append(("%d dari %d KAP adalah Kantor Cabang" % (len(cb), n["kap"]), ("Sebagian besar pusatnya juga di kota ini." if Z.norm_city(D.nm[k]) == c[0][0].lower() else "Kantor pusatnya paling banyak di %s." % E(c[0][0])) + " Tanyakan sejak awal siapa akuntan publik yang menandatangani laporan dan dari kantor mana timnya datang.", batang(c)))
        else:
            d = ["%s (pusat di %s)" % (E(re.sub(r"\s+[Cc]abang.*", "", r["n"])), E(pt(D, k, r, "kap") or "kota lain")) for r in cb]
            out.append(("%s KAP Berstatus Cabang" % ("Semua" if len(cb) == n["kap"] and n["kap"] > 1 else ("Satu-satunya" if n["kap"] == 1 else "%d dari %d" % (len(cb), n["kap"]))), dan(d) + ". Penandatangan laporan bisa berkantor di kota pusat.", ""))
    # 2. akuntan publik per KAP
    ps = sorted(((D.ap.get(induk(r["n"]), 0), r) for r in A["kap"] if not cabang(r)), key=lambda x: (-x[0], x[1]["n"]))
    if len(ps) == 1:
        a, r = ps[0]; out.append(("Satu KAP Berpusat di %s" % N, E(r["n"]) + (", dengan %d akuntan publik aktif." % a if a else ".") + (" Tanda tangan bergantung pada satu orang, jadi pesan jadwal sebelum tutup buku." if a == 1 else ""), ""))
    elif ps:
        c = [(x, y) for x, y in (("1 akuntan publik", sum(a == 1 for a, _ in ps)), ("2 akuntan publik", sum(a == 2 for a, _ in ps)), ("3 sampai 5", sum(3 <= a <= 5 for a, _ in ps)), ("Lebih dari 5", sum(a > 5 for a, _ in ps)), ("Belum tercatat", sum(a == 0 for a, _ in ps))) if y]
        s1 = sum(a == 1 for a, _ in ps)
        out.append(("%d dari %d KAP Berpusat di Sini Punya Satu Akuntan Publik" % (s1, len(ps)) if s1 else "%d KAP Berpusat di %s" % (len(ps), N), "Jumlah akuntan publik menentukan kapasitas tanda tangan, bukan mutu. Kalau hanya satu, pesan jadwal lebih awal.", batang(c)))
    # 3. jenis kantor yang tidak ada
    for t in LAB:
        if not n[t]:
            q = [(d, j) for d, j in D.dekat[k] if D.n[j][t]][:3]
            out.append(("Belum Ada %s di %s" % (LAB[t], N), "Yang terdekat: " + dan('<a href="/kota/%s/">%s</a> (%d %s, %s km)' % (j, E(D.nm[j]), D.n[j][t], LAB[t], ribu(d)) for d, j in q) + ".", ""))
    # 4. tahun registrasi
    T = [(tahun(t, r.get("no")), t, r) for t in LAB for r in A[t]]; T = [x for x in T if x[0]]
    if len(T) >= 8:
        G = [("Sampai 2005", 0, 2005), ("2006 sampai 2010", 2006, 2010), ("2011 sampai 2015", 2011, 2015), ("2016 sampai 2020", 2016, 2020), ("Sejak 2021", 2021, 9999)]
        g = [(a, sum(b <= x[0] <= c for x in T)) for a, b, c in G]; w = min(T, key=lambda x: (x[0], x[2]["n"])); z = max(T, key=lambda x: (x[0], x[2]["n"]))
        out.append(("%d%% Kantor Terdaftar Sejak 2021" % round(100 * g[4][1] / len(T)), "Tertua %s (%d), terbaru %s (%d), menurut tahun pada nomor registrasi." % (E(w[2]["n"]), w[0], E(z[2]["n"]), z[0]), batang(g)))
    elif T:
        w = min(T, key=lambda x: (x[0], x[2]["n"])); out.append(("Terdaftar Paling Lama: %d" % w[0], "%s, sebuah %s." % (E(w[2]["n"]), LAB[w[1]]), ""))
    # 5. penilai
    kj = [r for r in A["kjpp"] if cabang(r) and (pt(D, k, r, "kjpp") or "").lower() not in ("", Z.norm_city(D.nm[k]))]
    if len(kj) > 2:
        c = collections.Counter(filter(None, (pt(D, k, r, "kjpp") for r in kj))).most_common(4)
        if c: out.append(("%d dari %d KJPP Cabang dari Kota Lain" % (len(kj), n["kjpp"]), "Untuk agunan kredit, cek dulu apakah kantor pusatnya rekanan bank Anda.", batang(c)))
    # 6. non-aktif
    of = {t: sum(Z.st_cls(r.get("s")) == "off" for r in S[t]) for t in LAB}
    if sum(of.values()):
        out.append(("%s Kantor Sudah Tidak Aktif" % ribu(sum(of.values())), dan("%d %s" % (v, LAB[t]) for t, v in of.items() if v) + " pernah terdaftar di %s. Cocokkan nomor registrasinya sebelum memakai laporan lama." % N, ""))
    return out


def blok(D, k):
    """blok cek izin: markup sama dengan izin.py, keterangan diringkas"""
    b = Z.block(D.reg, D.idx, D.nm[k], None, "ca")
    i = b.index('<p class="pk-sub">'); j = b.index("</p>", i) + 4
    b = b[:i] + '<p class="pk-sub">Data 1 Desember 2026. Ketik nama kantor, akuntan, atau nomor izin.</p>'.replace("1 Desember 2026", tglid(D.reg["updated"])) + b[j:]
    b = re.sub(r"<h2>.*?</h2>", "<h2>Daftar Kantor Berizin di %s</h2>" % E(D.nm[k]), b, count=1)
    if 'class="pk-r" hidden' in b: b = b.replace('class="pk-r" hidden', 'class="pk-r" aria-live="polite" hidden')
    i = b.rindex('<p class="pk-note">'); b = b[:i] + '<p class="pk-note">Alamat dan kontak resmi ada di link registri tiap kantor.</p></section><!--/pk-->'
    if not sum(len(v) for v in D.semua[k].values()):
        b = re.sub(r'<div class="pk-city">.*?</div>', "", b, count=1, flags=re.S)
    return b


def kalimat(D, k):
    c = D.meta[k]; n = D.n[k]; N = D.nm[k]; ds = c[4][0].upper() + c[4][1:]
    if D.tot[k]:
        return "%s. Registri Kementerian Keuangan mencatat %s aktif di sini." % (ds, dan("%d %s" % (n[t], LAB[t]) for t in LAB if n[t]))
    d, j = next((d, j) for d, j in D.dekat[k] if D.tot[j]); return "%s. Belum ada KAP, KJA, atau KJPP aktif yang tercatat di sini. Terdekat di %s, sekitar %s km." % (ds, D.nm[j], ribu(d))


def isi(D, k):
    N = E(D.nm[k]); c = D.meta[k]; pr = "Tanah Papua" if c[1] in PAPUA else c[1]; n = D.n[k]; wl = dict(WIL)[c[2]]; tg = tglid(D.reg["updated"])
    dp = PAPUA if c[1] in PAPUA else PROV.get(c[1], (c[1],))
    pv = {t: sum(1 for r in D.reg["sets"][t] if r.get("p") in dp and Z.st_cls(r["s"]) == "ok") for t in LAB}
    h = ['<header class="rxh kt-h"><div class="kt-g"><div><p class="crumb"><a href="/">Beranda</a> / <a href="/kota/">Wilayah</a> / <a href="/kota/#%s">%s</a></p><h1>KAP, KJA, dan KJPP di %s</h1><p class="sub">%s</p>' % (c[2], wl, N, E(kalimat(D, k)))]
    Nk = D.nm[k]; q = lambda x: "Saya butuh %s di %s." % (x, Nk)
    h.append('<p class="sub">Tidak perlu menghubungi satu per satu. Ceritakan kebutuhannya, kami bantu sampai bertemu kantor yang sesuai.</p><div class="kt-c">%s<a class="btn btn-line" href="%s">%s</a></div></div>%s</div>' % ((wa("Saya mencari akuntan di %s." % Nk, "Tanya untuk %s" % N),) + (("#cek-izin", "Lihat Daftar Kantor") if D.tot[k] else ("#terdekat", "Lihat Kota Terdekat")) + (radar(D, k),)))
    h.append('<div class="kt-n">' + "".join('<div><b>%d</b><span>%s</span><i style="--w:%d%%"></i><small>%s</small></div>' % (n[t], LAB[t], round(100 * n[t] / pv[t]) if pv[t] else 0, ("dari %d di %s" % (pv[t], E(pr)) if pv[t] > n[t] else ("semua yang ada di " + E(pr) if n[t] else "belum ada di " + E(pr)))) for t in LAB) + "</div></header>")
    h.append('<section class="kt-s"><h2>Butuh untuk Apa di %s?</h2><div class="kt-w">%s</div></section>' % (N, "".join(wa(q(m), "<b>%s</b><span>%s</span>" % (a, b), "kt-wa") for a, b, m in (
        ("Audit Laporan Keuangan", "Untuk RUPS, SABH, tender, atau bank", "audit laporan keuangan"), ("Susun Laporan Keuangan", "Dari catatan atau mutasi rekening", "penyusunan laporan keuangan"),
        ("Penilaian Aset", "Tanah, bangunan, mesin, atau usaha", "penilaian aset oleh KJPP"), ("Pajak Perusahaan", "SPT Badan, SP2DK, atau Coretax", "bantuan pajak perusahaan")))))
    T = temuan(D, k)
    if T: h.append('<section class="kt-s"><h2>Yang Terbaca dari Registri</h2><div class="kt-k">' + "".join('<article%s><h3>%s</h3><p>%s</p>%s</article>' % (' class="v"' if v else "", a, b, v) for a, b, v in T) + "</div></section>")
    if D.tot[k] or sum(len(v) for v in D.semua[k].values()): h.append('<details class="kt-d kt-s"><summary>Daftar Kantor Berizin di %s <small>%s aktif, untuk mengecek izin</small></summary>%s</details>' % (N, ribu(D.tot[k]), blok(D, k)))
    h.append('<section class="kt-s" id="terdekat"><h2>Pilihan di Sekitar %s</h2><div class="kt-t"><table><thead><tr><th>Kota</th><th>Jarak</th><th>KAP</th><th>KJA</th><th>KJPP</th></tr></thead><tbody>%s</tbody></table></div><p class="kt-f">Jarak garis lurus, perkiraan. Data registri PPPK Kementerian Keuangan per %s%s</p></section>' % (N, "".join('<tr><th><a href="/kota/%s/">%s</a></th><td>%s km</td><td>%d</td><td>%d</td><td>%d</td></tr>' % (j, E(D.nm[j]), ribu(d), D.n[j]["kap"], D.n[j]["kja"], D.n[j]["kjpp"]) for d, j in D.dekat[k][:6]), tg, (", termasuk Kabupaten %s." % KAB[k]) if k in KAB else ". Kota dan kabupaten bernama sama dihitung bersama."))
    h.append('<nav class="kt-l" aria-label="Langkah berikutnya"><a href="/cek-wajib-audit/"><b>Cek Wajib Audit</b><span>Kuis 1 menit</span></a><a href="/artikel/beda-kap-kja-kkp-kjpp/"><b>Beda KAP, KJA, dan KJPP</b><span>Siapa mengerjakan apa</span></a><a href="/pendampingan-audit/"><b>Jadwal Musim Audit</b><span>Tutup buku sampai RUPS</span></a></nav>')
    return "<!--kt26-->" + "".join(h) + "<!--/kt26-->"


def kepala(t, title, desc, url, ld, noindex):
    t = re.sub(r"<title>.*?</title>", lambda m: "<title>%s</title>" % E(title), t, count=1, flags=re.S)
    for a, v in (("name=\"description\"", desc), ("property=\"og:title\"", title), ("property=\"og:description\"", desc), ("name=\"twitter:title\"", title), ("name=\"twitter:description\"", desc)):
        t = re.sub(r'<meta content="[^"]*" %s' % a, lambda m: '<meta content="%s" %s' % (E(v), a), t, count=1); t = re.sub(r'<meta %s content="[^"]*"' % a, lambda m: '<meta %s content="%s"' % (a, E(v)), t, count=1)
    i = t.find('<script type="application/ld+json">'); j = t.index("</script>", i) + 9 if i >= 0 else -1
    new = '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False)
    t = t[:i] + new + t[j:] if i >= 0 else t.replace("</head>", new + "</head>", 1)
    t = re.sub(r'<meta name="robots" content="noindex,follow">', "", t)
    if noindex: t = t.replace("<head>", '<head><meta name="robots" content="noindex,follow">', 1)
    t = re.sub(r'<style id="(?:area-layanan-css|dhn-css|dhn2-css|ca-tanya-css|ecobar-css|pag-css|tshare-css)">.*?</style>', "", t, flags=re.S)
    v = "20261226b"; t = re.sub(r'/js/izin\.js(?:\?v=\w+)?"', '/js/izin.js?v=20261226"', t)
    if "kt26-css" not in t: t = t.replace("</head>", '<link href="/css/kt26.css?v=%s" id="kt26-css" rel="stylesheet"/></head>' % v, 1)
    return re.sub(r"/css/kt26\.css\?v=\w+", "/css/kt26.css?v=" + v, t)


def remah(*L): return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": a, "item": BASE + b} for i, (a, b) in enumerate(L)]}


def ganti_main(t, x, kelas="wrap art kt26"):
    i = t.index("<main"); j = t.index("</main>"); return t[:i] + '<main class="%s">' % kelas + x + t[j:]


def bingkai(t, m, label):
    """css wa26, bar WA bawah di HP, js"""
    t = re.sub(r"<!--waf26-->.*?<!--/waf26-->\n?", "", t, flags=re.S); t = re.sub(r'<link href="/css/wa26\.css[^>]*>', "", t)
    t = t.replace("</head>", '<link href="/css/wa26.css?v=%s" rel="stylesheet"/></head>' % WAV, 1); i = t.rindex("</body>")
    return t[:i] + "<!--waf26-->" + wa(m, label, "wa26 wa26f") + '<script defer src="/js/wa26.js?v=%s"></script><!--/waf26-->\n' % WAV + t[i:]


def halaman(D, k, t):
    n = D.n[k]; N = D.nm[k]; tg = D.reg["updated"]; bl = BLN[int(tg[5:7]) - 1][:3] + " " + tg[:4]
    if D.tot[k]:
        ti = "Daftar KAP, KJA, KJPP di %s: %s Kantor Aktif (%s)" % (N, ribu(D.tot[k]), bl)
        cb = sum(cabang(r) for r in D.akt[k]["kap"]); d, j = D.dekat[k][0]
        de = "%s aktif di %s per %s%s. Nomor izin dan link registri Kemenkeu untuk tiap kantor." % (dan("%d %s" % (n[x], LAB[x]) for x in LAB if n[x]), N, tglid(tg), (", %d KAP di antaranya cabang" % cb) if cb else "")
    else:
        d, j = next((d, j) for d, j in D.dekat[k] if D.tot[j]); ti = "Kantor Akuntan Terdekat dari %s (%s)" % (N, bl)
        de = "Belum ada KAP, KJA, atau KJPP aktif yang tercatat di %s. Terdekat di %s, sekitar %s km, dengan %d kantor." % (N, D.nm[j], ribu(d), D.tot[j])
    u = "%s/kota/%s/" % (BASE, k)
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "CollectionPage", "name": ti, "url": u, "description": de, "inLanguage": "id", "dateModified": tg, "isBasedOn": Z.BASE, "about": {"@type": "Place", "name": N, "geo": {"@type": "GeoCoordinates", "latitude": XY[k][0], "longitude": XY[k][1]}}}, remah(("Beranda", "/"), ("Wilayah", "/kota/"), (N, "/kota/%s/" % k))]}
    t = bingkai(t, "Saya mencari akuntan di %s." % N, "Tanya untuk %s" % E(N))
    return ganti_main(kepala(t, ti, de, u, ld, k not in D.buka), isi(D, k))


def pusat_kota(D, t):
    tot = sum(D.tot.values()); W, H = 920, 380; X = lambda lo: (lo - 94.5) * W / 47; Y = lambda la: (6.8 - la) * H / 18.6
    mx = max(D.tot.values()); dots = "".join('<circle cx="%.0f" cy="%.0f" r="%.1f" style="--i:%d"%s/>' % (X(XY[k][1]), Y(XY[k][0]), 2.5 + 20 * math.sqrt(D.tot[k] / mx), i % 9, "" if D.tot[k] else ' class="z"') for i, k in enumerate(sorted(XY, key=lambda k: (-D.tot[k], k))))
    lb = "".join('<text x="%.0f" y="%.0f">%s</text>' % (X(XY[k][1]) + dx, Y(XY[k][0]) + dy, D.nm[k]) for k, dx, dy in (("medan", 12, 4), ("jakarta", -48, -28), ("surabaya", 2, -18), ("makassar", 12, 4), ("samarinda", 12, 4), ("denpasar", 0, 26), ("manado", 10, 4), ("jayapura", -62, -8), ("pekanbaru", 12, -4), ("ambon", 8, 4)))
    atas = sorted(D.buka, key=lambda k: (-D.tot[k], k))
    x = ['<header class="rxh kt-h"><p class="crumb"><a href="/">Beranda</a> / Wilayah</p><h1>Direktori KAP, KJA, dan KJPP Berizin dari Aceh hingga Papua</h1><p class="sub">%s kantor aktif di 113 kota. Tidak perlu memilih sendiri: sebutkan kota dan kebutuhannya, kami bantu sampai bertemu kantor yang sesuai.</p><div class="kt-c">%s</div><svg class="kt-id" viewBox="0 0 %d %d" role="img" aria-label="Sebaran kantor berizin di Indonesia, terbanyak di %s">%s%s</svg></header>' % (ribu(tot), wa("Saya mencari akuntan untuk perusahaan kami.", "Tanya Lewat WhatsApp"), W, H, dan(D.nm[k] for k in atas[:3]), dots, lb)]
    x.append('<section class="kt-s"><h2>Kota dengan Pilihan Terbanyak</h2><div class="kt-a">' + "".join('<a href="/kota/%s/"><b>%s</b><span>%s kantor</span><i style="--w:%d%%"></i></a>' % (k, E(D.nm[k]), ribu(D.tot[k]), max(4, round(100 * math.sqrt(D.tot[k] / mx)))) for k in atas) + "</div></section>")
    x.append('<section class="kt-s"><h2>Semua Kota</h2>' + "".join('<details class="kt-d" id="%s"><summary>%s <small>%d kota, %s kantor</small></summary><div>%s</div></details>' % (w, l, len(ks), ribu(sum(D.tot[k] for k in ks)), "".join('<a href="/kota/%s/">%s <small>%s</small></a>' % (k, E(D.nm[k]), D.tot[k]) for k in ks)) for w, l in WIL for ks in [sorted((k for k in XY if D.meta[k][2] == w), key=lambda k: (-D.tot[k], k))]) + '<p class="kt-f">Registri PPPK Kementerian Keuangan per %s. <a href="/cek-izin/">Cari nama kantor di seluruh Indonesia</a></p></section>' % tglid(D.reg["updated"]))
    ti = "Direktori KAP, KJA, KJPP Berizin di 113 Kota | CariAkuntan"; de = "%s kantor akuntan dan penilai berizin aktif di 113 kota, dari registri Kementerian Keuangan per %s." % (ribu(tot), tglid(D.reg["updated"])); u = BASE + "/kota/"
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "CollectionPage", "name": ti, "url": u, "description": de, "inLanguage": "id", "dateModified": D.reg["updated"]}, remah(("Beranda", "/"), ("Wilayah", "/kota/"))]}
    js = "<script>(function(){function b(){var e=location.hash&&document.getElementById(location.hash.slice(1));if(e&&e.tagName=='DETAILS'){e.open=true;e.scrollIntoView()}}b();addEventListener('hashchange',b)})();</script>"
    t = bingkai(t, "Saya mencari akuntan untuk perusahaan kami.", "Tanya Lewat WhatsApp")
    return ganti_main(kepala(t, ti, de, u, ld, False), "<!--kt26-->" + "".join(x) + js + "<!--/kt26-->")


def apply(out, reg, dry=False):
    ca = os.path.join(out, "cariakuntan"); D = Data(reg); n = 0
    def tulis(p, a, b):
        if a == b: return 0
        print("  ubah", p.split("cariakuntan/")[1]) if "--rinci" in sys.argv else None
        if not dry: open(p, "w", encoding="utf-8").write(b)
        return 1
    for k in sorted(XY):
        p = os.path.join(ca, "kota", k, "index.html"); a = open(p, encoding="utf-8").read(); n += tulis(p, a, halaman(D, k, a))
    p = os.path.join(ca, "kota", "index.html"); a = open(p, encoding="utf-8").read(); n += tulis(p, a, pusat_kota(D, a))
    p = os.path.join(ca, "sitemap.xml"); a = open(p, encoding="utf-8").read(); b = re.sub(r"\s*<url>\s*<loc>%s/kota/[a-z-]+/</loc>.*?</url>" % re.escape(BASE), "", a, flags=re.S)
    lm = max(D.reg["updated"], "2026-12-26"); b = re.sub(r"(<loc>%s/kota/</loc>\s*<lastmod>)[^<]*" % re.escape(BASE), r"\g<1>" + lm, b)
    b = b.replace("</urlset>", "".join("<url><loc>%s/kota/%s/</loc><lastmod>%s</lastmod></url>\n" % (BASE, k, lm) for k in sorted(D.buka)) + "</urlset>"); n += tulis(p, a, b)
    print("kota: %d file berubah; %d kota dibuka, %d noindex" % (n, len(D.buka), len(XY) - len(D.buka))); return n


if __name__ == "__main__": apply(os.path.join(ROOT, "out"), Z.load(), "--dry" in sys.argv)
