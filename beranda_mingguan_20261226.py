# -*- coding: utf-8 -*-
"""26 Des 2026 siang (Bos: "Beranda 3 situs lebih bagus dan modern, seakan setiap minggu update").
Beranda FA, CA, US: hero baru, kartu bento, dan panel "Minggu Ini" dari fa_content/mingguan/minggu.json.
Label "Minggu Ini" otomatis jadi "Terbaru" bila item terbaru lebih dari 7 hari; hitung mundur berganti sendiri tiap hari. Tidak ada tanggal palsu.
Idempoten, --dry. Jalankan sesudah fa_rapi3 dan fa_pojk25, sebelum fa_bahasa_20261224.py."""
import re, os, sys, json, html, datetime
A = os.path.dirname(os.path.abspath(__file__)); R = A + "/out/"; DRY = "--dry" in sys.argv; kena = 0
D = json.load(open(A + "/fa_content/mingguan/minggu.json", encoding="utf-8")); BL = "Jan Feb Mar Apr Mei Jun Jul Agu Sep Okt Nov Des".split()
rd = lambda p: open(R + p, encoding="utf-8").read()
e = lambda s: html.escape(s, quote=False)


def tulis(p, a, b):
    global kena
    if a != b:
        kena += 1; print("ubah", p)
        if not DRY: open(R + p, "w", encoding="utf-8").write(b)


def bungkus(n, x): return "<!--%s-->%s<!--/%s-->" % (n, x, n)


def pasang(t, n, x, ganti):
    """ganti = regex bagian lama (dipakai sekali), sesudah itu lewat penanda"""
    a, z = "<!--%s-->" % n, "<!--/%s-->" % n
    if a in t: return t[:t.index(a)] + bungkus(n, x) + t[t.index(z) + len(z):]
    m = re.search(ganti, t, re.S); assert m, (n, "jangkar hilang")
    return t[:m.start()] + bungkus(n, x) + t[m.end():]


def tgl(s): y, m, d = s.split("-"); return "%d %s" % (int(d), BL[int(m) - 1])


def item(s):
    L = D[s][:3]
    for x in L:
        u = x["url"].split("#")[0]; assert os.path.exists(R + s + u + "index.html"), u
        if "#" in x["url"]: assert 'id="%s"' % x["url"].split("#")[1] in rd(s + u + "index.html"), x["url"]
        assert x["tgl"] <= datetime.date.today().isoformat() or os.environ.get("TZ_LEWAT"), x
    return "".join('<li><a href="%s"><time datetime="%s">%s</time><b>%s</b></a></li>' % (x["url"], x["tgl"], tgl(x["tgl"]), e(x["judul"][0] if isinstance(x["judul"], list) else x["judul"])) for x in L)


def mundur(s): return "".join('<p data-cd="%s"%s><b>%s</b><span>%s</span></p>' % (d, "" if i == 0 else " hidden", tgl(d), e(x)) for i, (d, x) in enumerate(D["tenggat"][s]))


JS = """<script>(function(){var n=new Date(Date.now()+252e5).toISOString().slice(0,10),h=function(a){return Math.round((Date.parse(a)-Date.parse(n))/864e5)};
[].forEach.call(document.querySelectorAll('.wk26'),function(w){var t=w.querySelector('time'),l=w.querySelector('[data-wk]'),k=0;if(t&&l&&h(t.getAttribute('datetime'))<-7)l.textContent='Terbaru';
[].forEach.call(w.querySelectorAll('[data-cd]'),function(p){var d=h(p.getAttribute('data-cd'));p.hidden=!!k||d<1;if(!p.hidden){k=1;p.querySelector('b').innerHTML='<i>'+d+'</i> <em>hari</em>'}})})})();</script>"""


def panel(s, cd=True): return '<aside class="wk26" aria-label="Update terbaru"><h2 data-wk>Minggu Ini</h2>' + (mundur(s) if cd else "") + "<ol>" + item(s) + "</ol></aside>" + JS


def css(ac, br, bg, f, r):
    return ("""<style>.wk26{border:1px solid %(br)s;border-radius:%(r)s;background:%(bg)s;-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);color:#fff;padding:22px 22px 10px;align-self:center;min-width:0;text-align:left}
.wk26 h2{display:flex;align-items:center;gap:10px;margin:0 0 14px!important;font:600 16px/1.3 %(f)s!important;letter-spacing:0!important;color:#fff!important}.wk26 h2:before{content:"";width:8px;height:8px;border-radius:50%%;background:%(ac)s;box-shadow:0 0 0 0 %(ac)s;animation:wk26 2.4s infinite}.wk26 h2:after{display:none!important}@keyframes wk26{70%%{box-shadow:0 0 0 9px transparent}100%%{box-shadow:0 0 0 0 transparent}}
.wk26 p[data-cd]{display:flex;align-items:center;gap:14px;margin:0;padding:0 0 16px;font-size:15px;line-height:1.4;color:rgba(255,255,255,.8);max-width:none}.wk26 p[hidden]{display:none}.wk26 p b{flex:none;font-weight:600;color:#fff;font-size:22px}.wk26 p i{font:400 54px/1 var(--fa-serif,"Source Serif 4",Newsreader,Georgia,serif);color:%(ac)s;font-style:normal;font-variant-numeric:lining-nums tabular-nums}.wk26 p em{font:500 14px/1 inherit;font-style:normal}
.wk26 ol{list-style:none;margin:0;padding:0}.wk26 li{margin:0;padding:0;border-top:1px solid %(br)s}.wk26 li a{display:grid;grid-template-columns:56px minmax(0,1fr);gap:10px;padding:13px 0;color:#fff!important;text-decoration:none;font-size:15px;line-height:1.4}.wk26 li time{color:rgba(255,255,255,.66);font-size:14px}.wk26 li b{font-weight:500}.wk26 li a:hover b,.wk26 li a:focus-visible b{text-decoration:underline;text-underline-offset:4px;text-decoration-color:%(ac)s}
@media(prefers-reduced-motion:reduce){.wk26 h2:before{animation:none}}""" % dict(ac=ac, br=br, bg=bg, f=f, r=r))


# ---------- FA ----------
p = "faindonesia/index.html"; a = t = rd(p)
FA_CSS = css("#E9B949", "rgba(255,255,255,.2)", "rgba(12,12,12,.58)", "inherit", "0") + """
main.p16>.hero .bg{filter:brightness(.62) contrast(1.12)}
main.p16>.hero .wrap{grid-template-columns:minmax(0,1fr) minmax(0,372px);gap:56px!important;align-items:center;min-height:min(680px,calc(100vh - 80px));padding-block:72px!important}
.hl26{min-width:0;display:grid;gap:20px}.hl26 h1{font-size:clamp(40px,4.7vw,66px)!important}.hl26 .tagline{margin-top:18px}
.ln26{position:absolute;inset:auto 0 0 0;width:100%;height:58%;z-index:0;pointer-events:none}.ln26 path{fill:none;stroke:rgba(255,255,255,.14);vector-effect:non-scaling-stroke}.ln26 path.g{stroke:#E9B949;stroke-width:1.6;stroke-dasharray:6 94;animation:ln26 9s linear infinite}@keyframes ln26{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}
.p16-pairs{grid-auto-flow:dense}.p16-pairs a{aspect-ratio:auto;min-height:232px}.p16-pairs a:nth-child(1){grid-column:span 2;grid-row:span 2;min-height:478px}.p16-pairs a:nth-child(2){grid-column:span 2}
.p16-pairs img{filter:grayscale(.75) contrast(1.05) brightness(.62)}.p16-pairs a:nth-child(1) b{font-size:clamp(28px,3vw,40px)}
.p16-pairs a:before{content:""!important;position:absolute!important;inset:0!important;background:linear-gradient(180deg,rgba(8,8,8,.05) 25%,rgba(8,8,8,.9) 82%)!important;z-index:1;pointer-events:none}.p16-pairs a>div{z-index:2}.p16-pairs a:after{z-index:3;content:"";position:absolute;left:0;bottom:0;height:3px;width:100%;background:#E9B949;transform:scaleX(0);transform-origin:left;transition:transform .5s}.p16-pairs a:hover:after,.p16-pairs a:focus-visible:after{transform:none}
@media(max-width:900px){main.p16>.hero .wrap{grid-template-columns:minmax(0,1fr);gap:36px!important;min-height:0;padding-block:52px 40px!important}.p16-pairs{grid-template-columns:repeat(2,minmax(0,1fr))}.p16-pairs a:nth-child(1){min-height:340px}.p16-pairs a:nth-child(n+3) b{font-size:19px}.p16-pairs a:nth-child(n+3){min-height:210px}.p16-pairs a:nth-child(2){min-height:210px}}
@media(prefers-reduced-motion:reduce){.ln26 path.g{animation:none}}</style>"""
t = pasang(t, "bm-css", FA_CSS, r"(?=<!--p16-hero-->)")
GR = '<svg class="ln26" viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true">' + "".join('<path d="{0}"/><path class="g" pathLength="100" style="animation-delay:-{1}s" d="{0}"/>'.format("M0 %d C22 %d 34 %d 52 %d S82 %d 100 %d" % (38 - i * 3, 36 - i * 4, 30 - i * 2, 24 - i * 3, 16 - i * 2, 12 - i * 3), i * 2.3) for i in range(4)) + "</svg>"
t = pasang(t, "bm-ln", GR, r'<div aria-hidden="true" class="hmark">.*?</div>')
if 'class="hl26"' not in t:
    i = t.index("<!--bo12-hero-->"); j = t.index("</div>\n</section><!--/p16-hero-->"); t = t[:i] + '<div class="hl26">' + t[i:j] + "</div><!--bm-wk--><!--/bm-wk-->" + t[j:]
t = pasang(t, "bm-wk", panel("faindonesia"), "(?!)")
tulis(p, a, t)
# terjemahan judul mingguan
f = A + "/fa_content/bahasa/tambahan.json"; raw = open(f, encoding="utf-8").read(); K = json.loads(raw); lama = json.dumps(K, ensure_ascii=False)
EN = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
for x in D["faindonesia"][:3]:
    y, m, d = map(int, x["tgl"].split("-")); K["umum"][x["judul"][0]] = x["judul"][1:]; K["umum"][tgl(x["tgl"])] = ["%d %s" % (d, EN[m - 1]), "%d月%d日" % (m, d)]
for k, v in {"Minggu Ini": ["This Week", "本周更新"], "Terbaru": ["Latest", "最新"], "hari": ["days", "天"], "menuju tutup buku 2026": ["to the 2026 year-end close", "距 2026 年度结账"], "menuju batas SPT Badan 2026": ["to the 2026 corporate tax return deadline", "距 2026 年企业所得税申报截止"], "menuju tutup buku 2027": ["to the 2027 year-end close", "距 2027 年度结账"], "menuju batas RUPS tahunan": ["to the annual shareholders' meeting deadline", "距年度股东大会截止"]}.items(): K["umum"][k] = v
if json.dumps(K, ensure_ascii=False) != lama and not DRY: open(f, "w", encoding="utf-8").write(json.dumps(K, ensure_ascii=False, indent=1 if '\n "' in raw else (0 if raw.count("\n") > 3 else None)))

# ---------- CA ----------
p = "cariakuntan/index.html"; a = t = rd(p)
CA_CSS = """<style>.kw-hero{position:relative;overflow:hidden}.kw-hero .wrap{position:relative;z-index:1}.kw-hero:after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(157,183,255,.09) 0 1px,transparent 1px calc(100%/13));-webkit-mask:linear-gradient(0deg,#000,transparent 75%);mask:linear-gradient(0deg,#000,transparent 75%);pointer-events:none}
.kw-next{border-radius:14px!important;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px)}.kw-next>b{letter-spacing:0!important;text-transform:none!important;font-size:16px!important;color:#fff!important}.kw-next .kw-n small{letter-spacing:0}
.kw-next li:first-child .kw-n{font-size:3.1rem;color:#9DB7FF}.kw-next li:first-child{grid-template-columns:92px minmax(0,1fr);padding-bottom:18px}.kw-next li:first-child a{font-size:1.16rem}
.bn26{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.bn26>a,.bn26>div{position:relative;display:flex;flex-direction:column;border:1px solid var(--line);border-radius:14px;padding:22px 20px;background:#fff;color:var(--ink);text-decoration:none;min-height:190px;transition:transform .25s,box-shadow .25s,border-color .25s;min-width:0}
.bn26>a:hover,.bn26>a:focus-visible{transform:translateY(-3px);border-color:var(--accent);box-shadow:0 16px 34px -20px rgba(31,91,255,.55)}.bn26 b{font:600 1.16rem/1.3 var(--display)}.bn26 small{font-size:.95rem;line-height:1.5;color:var(--muted);margin-top:6px}.bn26 svg.i{width:30px;height:30px;fill:none;stroke:var(--accent);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;margin-bottom:auto}.bn26>a b{margin-top:22px}
.bn26 .big{grid-column:span 2;grid-row:span 2;background:linear-gradient(150deg,#0B1F33,#12386b);color:#fff;padding:28px 26px;border:0}.bn26 .big h2{font:500 clamp(1.7rem,3vw,2.4rem)/1.15 var(--display);margin:0;color:#fff}.bn26 .big p{color:#C9D6F5;margin:12px 0 18px;line-height:1.55;max-width:46ch}
.bn26 .ch{display:flex;align-items:flex-end;gap:8px;height:104px;margin:auto 0 22px}.bn26 .ch i{flex:1;background:linear-gradient(180deg,#7ea3ff,#1F5BFF);border-radius:4px 4px 0 0;height:var(--h);transform-origin:bottom;animation:bn26 3.6s calc(var(--i)*.12s) ease-in-out infinite alternate}@keyframes bn26{from{transform:scaleY(.55)}to{transform:none}}
.bn26 .big .c{display:flex;flex-wrap:wrap;gap:10px}.bn26 .big .btn{background:#fff;color:#0B1F33;border:1px solid #fff}.bn26 .big .btn.g{background:transparent;color:#fff}
.ws26{margin-top:22px}.ws26 .wk26{background:#0B1F33;display:grid;grid-template-columns:150px minmax(0,1fr);gap:18px;padding:8px 24px;align-items:center}.ws26 .wk26 h2{margin:0!important}.ws26 .wk26 ol{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.ws26 .wk26 li{border:0}.ws26 .wk26 li a{grid-template-columns:minmax(0,1fr);gap:3px}
@media(max-width:900px){.bn26{grid-template-columns:repeat(2,minmax(0,1fr))}.bn26 .big{padding:24px 20px}.ws26 .wk26{grid-template-columns:minmax(0,1fr);padding:18px 20px 6px;gap:8px}.ws26 .wk26 ol{grid-template-columns:minmax(0,1fr);gap:0}.ws26 .wk26 li{border-top:1px solid rgba(255,255,255,.16)}}
@media(max-width:560px){.bn26{gap:10px}.bn26>a{padding:16px 14px;min-height:168px}.bn26 b{font-size:1.04rem}.bn26 small{font-size:.9rem}}
@media(prefers-reduced-motion:reduce){.bn26 .ch i{animation:none}.bn26>a{transition:none}}</style>"""
IK = {"audit": '<path d="M6 3h9l4 4v14H6zM15 3v4h4M9 13l2 2 4-4"/>', "izin": '<path d="M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6zM8.500 12l2.500 2.500 4.500-5"/>', "kota": '<path d="M12 21s7-6.500 7-11.500A7 7 0 0 0 5 9.500C5 14.500 12 21 12 21zM12 7a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5z"/>', "butuh": '<path d="M4 6h10M4 12h7M4 18h6M15 16l2.500 2.500L22 13"/>'}
kt = lambda u, i, b, s: '<a href="%s"><svg class="i" viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><small>%s</small></a>' % (u, IK[i], b, s)
BN = css("#7ea3ff", "rgba(255,255,255,.16)", "#0B1F33", "var(--body)", "14px") + "</style>" + CA_CSS + '<section class="rx-s" id="mulai-cepat"><div class="wrap"><div class="bn26"><div class="big"><h2>Laporan Keuangan Siap Bank, Jadi dalam 10 Menit</h2><p>Upload mutasi rekening usaha, lengkapi beberapa angka, lalu lihat laba rugi, posisi keuangan, dan skor kesiapan kredit. Diolah di browser Anda.</p><div class="ch" aria-hidden="true">' + "".join('<i style="--h:%d%%;--i:%d"></i>' % (h, i) for i, h in enumerate([34, 46, 40, 58, 52, 70, 64, 82, 76, 100])) + '</div><div class="c"><a class="btn" href="/lk-siap-bank/">Buat LK Sekarang</a><a class="btn g" href="/lk-siap-bank/?contoh=1">Lihat Contoh Hasil</a></div></div>' + \
    kt("/cek-wajib-audit/", "audit", "Cek Wajib Audit", "Kuis 1 menit, lengkap dengan dasar hukumnya.") + kt("/cek-izin/", "izin", "Cek Izin Kantor", "KAP, KJA, KJPP, dan konsultan pajak di registri resmi.") + kt("/kota/", "kota", "Cari Kantor per Kota", "Kantor berizin di 113 kota.") + kt("/cek-kebutuhan/", "butuh", "Cek Kebutuhan", "Audit, review, kompilasi, atau cukup pembukuan.") + \
    '</div><div class="ws26">' + panel("cariakuntan", False) + '</div><details class="fold" id="direktori"><summary>Cara kerja LK Siap Bank</summary><ol><li><b>Upload mutasi rekening.</b> CSV atau Excel dari internet banking, bank apa saja.</li><li><b>Lengkapi beberapa angka.</b> Persediaan, piutang, aset tetap, utang, rencana pinjaman.</li><li><b>Lihat LK dan skor siap bank.</b> Laba rugi, posisi keuangan, kemampuan bayar angsuran.</li><li><b><a href="/lk-siap-bank/#naik-kelas">Naik kelas bila bank meminta.</a></b> Disusun kantor jasa akuntan, lalu diaudit kantor akuntan publik.</li></ol><p>Untuk indikasi awal kredit, investor, atau IPO, pakai <a href="/screening/">Screening Perusahaan</a>.</p></details></div></section>'
t = pasang(t, "bn26", BN, r'<!--lsb20-home-->.*?<!--/lsb20-home--><section class="want" id="mulai-cepat".*?</section>')
for x, y in [("Tutup buku 31 Desember tinggal hitungan hari. Setelah itu blokir SABH, LKPM, SPT Badan, dan RUPS tahunan datang berurutan. Cek mana yang wajib, kapan batasnya, dan pastikan kantor yang Anda pilih berizin resmi.", "Tutup buku, SABH, LKPM, SPT Badan, dan RUPS tahunan. Cek mana yang wajib, kapan batasnya, dan kantor berizin yang mengerjakannya."),
             ('<div class="cta"><a class="btn btn-line" href="/kalender-kewajiban/">Kalender Kewajiban 2027</a></div><a class="rx-link" href="/cek-wajib-audit/">Cek: apakah perusahaan saya wajib audit?</a>', '<div class="cta"><a class="btn btn-wa" href="/cek-wajib-audit/">Cek Wajib Audit, 1 Menit</a><a class="btn btn-line" href="/kalender-kewajiban/">Kalender Kewajiban 2027</a></div>'),
             ("/js/kw30.js?v=20261226\"", "/js/kw30.js?v=20261226b\"")]:
    assert x in t or y in t, x[:60]; t = t.replace(x, y)
tulis(p, a, t)
# deadline lewat dibuang dari daftar; dulu tetap menghabiskan jatah 4 baris sehingga daftar menyusut
p = "cariakuntan/js/kw30.js"; a = t = rd(p); x = "if(d<0){el.classList.add('kw-past');"; y = "if(d<0&&el.closest('.kw-next')){el.remove();return}\n    " + x
if y not in t: assert x in t; t = t.replace(x, y)
tulis(p, a, t)

# ---------- US ----------
p = "updatesak/index.html"; a = t = rd(p)
US_CSS = css("#3fd3ae", "rgba(255,255,255,.18)", "rgba(255,255,255,.06)", "inherit", "14px") + """.up26{border-top:1px solid var(--line,#d5e2dc)}.up26 a{display:grid;grid-template-columns:minmax(0,230px) minmax(0,1fr) 24px;gap:20px;align-items:center;padding:18px 6px;border-bottom:1px solid var(--line,#d5e2dc);color:inherit;text-decoration:none;transition:padding .25s,background .25s}.up26 a:hover,.up26 a:focus-visible{padding-left:16px;background:#eef6f2}.up26 b{font-size:1.1rem}.up26 span{line-height:1.5;color:#3f5650}.up26 details{margin:0;padding:0;border:0;background:none;max-width:none}.up26 summary{cursor:pointer;padding:18px 6px;font-weight:600;color:#0F7B63;border-bottom:1px solid var(--line,#d5e2dc)}.up26 i{font-style:normal;color:#0F7B63;font-size:20px}
@media(max-width:700px){.up26 a{grid-template-columns:minmax(0,1fr) 20px;gap:4px 12px}.up26 span{grid-column:1;grid-row:2}.up26 i{grid-column:2;grid-row:1/3}}</style>"""
t = pasang(t, "bm-wk", US_CSS + panel("updatesak"), r'<div aria-hidden="true" class="viz">.*?</svg>\s*</div>')
SAK = [("update-psak-terbaru", "Update PSAK", "PSAK 118 menggantikan PSAK 201 mulai 1 Januari 2027."), ("update-sak-2027", "Update SAK 2027", "Sedikitnya sembilan standar dan amendemen; sebagian besar butuh pembanding 2026."), ("update-sak-ep", "Update SAK EP", "Berlaku sejak 1 Januari 2025 dan menggantikan SAK ETAP."), ("update-sak-emkm", "Update SAK EMKM", "SAK ETAP sudah diganti SAK EP; tidak bisa turun kelas ke SAK EMKM."),
       ("update-isak-terbaru", "Update ISAK", "Amendemen ISAK 335 untuk nonlaba dan ISAK 403 untuk entitas syariah kecil."), ("update-sak-syariah-terbaru", "Update SAK Syariah", "PSAK 401 baru menyelaraskan penyajian syariah dengan PSAK 118."), ("penomoran-psak-baru", "Penomoran PSAK Baru", "Nomor tiga digit sejak 1 Januari 2024; isi standar tidak berubah.")]
brs = lambda x: '<a href="/%s/"><b>%s</b><span>%s</span><i aria-hidden="true">→</i></a>' % x
t = pasang(t, "up26", '<div class="up26">' + "".join(map(brs, SAK[:3])) + '<details><summary>4 update lain</summary>' + "".join(map(brs, SAK[3:])) + "</details></div>", r'(?<=dalam satu tempat\. Diperbarui 31 Oktober 2026\.</p></div>)<div class="rx-grid">.*?</div>(?=</div></section><section class="rx-s alt" id="peta">)')
t = t.replace("dalam satu tempat. Diperbarui 31 Oktober 2026.", "dalam satu tempat.")
t = t.replace("⚖️ Cek Balance", "Cek Balance").replace("<span>🔒</span>", '<span><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M6 11h12v9H6zM8.500 11V8a3.500 3.500 0 0 1 7 0v3"/></svg></span>').replace("/js/app.js?v=20261226b", "/js/app.js?v=20261226c")
tulis(p, a, t)
p = "updatesak/js/app.js"; a = rd(p); tulis(p, a, a.replace("⚖️ Cek Balance", "Cek Balance"))
# lastmod beranda = item terbaru
for s, h in (("faindonesia", "faindonesia.co.id"), ("cariakuntan", "ca.faindonesia.co.id"), ("updatesak", "us.faindonesia.co.id")):
    p = s + "/sitemap.xml"; a = rd(p); tulis(p, a, re.sub(r"(<loc>https://%s/</loc>\s*<lastmod>)[^<]*" % re.escape(h), r"\g<1>" + D[s][0]["tgl"], a))
print("berubah", kena)
