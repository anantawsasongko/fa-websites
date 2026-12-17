# -*- coding: utf-8 -*-
"""Keluarga FA Indonesia (16 Des 2026 malam): halaman tanpa tab di FA
  /cariakuntan-dan-updatesak/  pengenalan singkat CariAkuntan (CA) dan Update SAK (US), persiapan penggabungan ke FA
  /penerbit-fa/                pengenalan Penerbit FA (penerbitfa.com)
Visual, tabel, animasi; teks panjang dilipat. Link di footer "Menu Lainnya". Idempoten, --dry. Jalankan sesudah fa_peta_apps_20261216.py.
Tidak menyentuh toko/bayar/worker/payment.
"""
import os, re, sys, shutil
import fa_peta_apps_20261216 as P

FA, CA, US, SITE, E = P.FA, P.CA, P.US, P.SITE, P.E
DRY = "--dry" in sys.argv
P.DRY = DRY
CH = P.CHANGED

CSS = """<style id="kf16-css">
.kf{--ln:rgba(255,255,255,.14);--mu:#a9adb6;background:#0c0d10;color:#f1f1f1}
.kf .kpw{width:min(1120px,calc(100% - 32px));margin:0 auto;padding:clamp(36px,5vw,64px) 0}
.kf h1{font-family:var(--fa-serif,Georgia,serif);font-weight:400;font-size:clamp(32px,4.6vw,54px);line-height:1.06;margin:0 0 10px}
.kf h2{font-family:var(--fa-serif,Georgia,serif);font-weight:400;font-size:clamp(24px,3vw,36px);margin:0 0 14px}
.kf h2::before,.kf h3::before{content:none;display:none}
.kf .key{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--mu);margin:0 0 8px}
.kf .kld{color:var(--mu);font-size:16.5px;line-height:1.6;max-width:56ch;margin:0}
.kf .khero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,4vw,48px);align-items:center}
.kf svg.hub{width:100%;height:auto}
.kf .kfl{stroke-dasharray:6 8;animation:kff 1.4s linear infinite}@keyframes kff{to{stroke-dashoffset:-28}}
.kf .kpu{transform-box:fill-box;transform-origin:center;animation:kfp 3s ease-in-out infinite}@keyframes kfp{50%{transform:scale(1.08)}}
.kf .kcards{display:grid;grid-template-columns:repeat(var(--n,2),minmax(0,1fr));gap:14px}
.kf .kcd{border:1px solid var(--ln);border-top:3px solid var(--c);border-radius:14px;padding:20px;background:linear-gradient(160deg,rgba(255,255,255,.05),rgba(255,255,255,.01));opacity:0;transform:translateY(14px);transition:opacity .7s,transform .7s}
.kf .on .kcd,.kf .kcd.on{opacity:1;transform:none}
.kf .kcd .klg{display:flex;align-items:center;gap:12px;margin-bottom:10px}.kf .kcd .klg img,.kf .kcd .klg svg{width:44px;height:44px;border-radius:10px;background:#fff}
.kf .kcd b{font-size:19px;font-weight:500}.kf .kcd small{display:block;color:var(--c);font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.kf .kcd p{color:var(--mu);font-size:14.5px;line-height:1.55;margin:0 0 12px}
.kf .kch{display:flex;flex-wrap:wrap;gap:6px}.kf .kch a,.kf .kch span{font-size:12.5px;padding:6px 10px;border:1px solid var(--ln);border-radius:999px;text-decoration:none;color:inherit}
.kf .kch a:hover{border-color:var(--c)}
.kf .kact{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}.kf .kact a{display:inline-flex;align-items:center;height:42px;padding:0 18px;border-radius:999px;border:1px solid var(--ln);text-decoration:none;color:inherit;font-weight:500;font-size:14px}
.kf .kact a.p{background:var(--c,#E9B949);border-color:var(--c,#E9B949);color:#111}
.kf .ktw{overflow-x:auto}.kf table{width:100%;border-collapse:collapse;font-size:14.5px}
.kf th{text-align:left;font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--mu);font-weight:600;padding:12px 12px 12px 0;border-bottom:1px solid rgba(255,255,255,.4)}
.kf td{padding:13px 12px 13px 0;border-bottom:1px solid var(--ln);vertical-align:top;line-height:1.45}.kf td:first-child{color:var(--mu)}
.kf .ksteps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;counter-reset:s}
.kf .ksteps div{border:1px solid var(--ln);border-radius:12px;padding:16px;counter-increment:s;opacity:.25;transition:opacity .6s}
.kf .ksteps.on div,.kf .on .ksteps div{opacity:1}.kf .ksteps div:nth-child(2){transition-delay:.2s}.kf .ksteps div:nth-child(3){transition-delay:.4s}.kf .ksteps div:nth-child(4){transition-delay:.6s}
.kf .ksteps div:before{content:counter(s,decimal-leading-zero);display:block;color:var(--c,#E9B949);font-size:12px;letter-spacing:.1em;margin-bottom:6px}
.kf .ksteps b{display:block;font-weight:500}.kf .ksteps span{display:block;color:var(--mu);font-size:13px;margin-top:4px;line-height:1.45}
.kf details{border:1px solid var(--ln);border-radius:12px;margin-top:12px}.kf details summary{cursor:pointer;padding:14px 16px;font-weight:500}
.kf details .kin{padding:0 16px 14px;color:#cfd2d8;line-height:1.65;font-size:14.5px}
.kf .knum{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-top:22px}.kf .knum div{border:1px solid var(--ln);border-radius:12px;padding:14px}
.kf .knum b{display:block;font-size:30px;font-weight:300;color:var(--c,#E9B949)}.kf .knum span{font-size:12.5px;color:var(--mu)}
.kf .kvd{max-width:260px;aspect-ratio:9/16;border-radius:16px;overflow:hidden;border:1px solid var(--ln);background:#000}.kf .kvd video{width:100%;height:100%;object-fit:cover;display:block}
.kf .ktwo{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:28px;align-items:start}
.kf .krv{opacity:0;transform:translateY(14px);transition:opacity .7s,transform .7s}.kf .krv.on{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){.kf .kfl,.kf .kpu{animation:none}.kf .kcd,.kf .krv,.kf .ksteps div{opacity:1;transform:none;transition:none}}
@media(max-width:860px){.kf .khero,.kf .ktwo{grid-template-columns:minmax(0,1fr)}.kf .kcards{grid-template-columns:minmax(0,1fr)}.kf .ksteps,.kf .knum{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>"""
JS = """<script>(function(){var q=document.querySelectorAll('.kf .krv,.kf .kcards,.kf .ksteps');if(!('IntersectionObserver'in window)){q.forEach(function(e){e.classList.add('on')});return}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.15});q.forEach(function(e){io.observe(e)});setTimeout(function(){q.forEach(function(e){e.classList.add('on')})},2500)})();</script>"""

BOOK = '<svg viewBox="0 0 44 44" aria-hidden="true"><rect width="44" height="44" rx="10" fill="#fff"/><path d="M10 13h10a4 4 0 0 1 4 4v15a3 3 0 0 0-3-3H10zM34 13H24a4 4 0 0 0-4 4" fill="none" stroke="#7a4bd1" stroke-width="2.2" stroke-linejoin="round"/><path d="M34 13v16H24" fill="none" stroke="#7a4bd1" stroke-width="2.2"/></svg>'


def hub_svg(nodes):
    """nodes: [(label, sub, color, x, y)] mengelilingi FA di tengah."""
    o = ['<svg class="hub" viewBox="0 0 520 420" role="img" aria-label="FA Indonesia dan keluarga situsnya">']
    for lb, sb, c, x, y in nodes:
        o.append('<path class="kfl" d="M260 210 Q %d %d %d %d" fill="none" stroke="%s" stroke-width="1.6" opacity=".75"/>' % ((260 + x) / 2, y, x, y, c))
    o.append('<circle class="kpu" cx="260" cy="210" r="58" fill="#14161b" stroke="#E9B949" stroke-width="1.6"/>'
             '<text x="260" y="206" fill="#fff" font-size="20" text-anchor="middle" font-family="Georgia,serif">FA</text>'
             '<text x="260" y="226" fill="#E9B949" font-size="10" letter-spacing="2" text-anchor="middle" font-family="Poppins,sans-serif">INDONESIA</text>')
    for i, (lb, sb, c, x, y) in enumerate(nodes):
        o.append('<g class="kpu" style="animation-delay:%.1fs"><circle cx="%d" cy="%d" r="44" fill="#101216" stroke="%s" stroke-width="1.6"/>'
                 '<text x="%d" y="%d" fill="#fff" font-size="13.5" text-anchor="middle" font-family="Poppins,sans-serif">%s</text>'
                 '<text x="%d" y="%d" fill="%s" font-size="10" text-anchor="middle" font-family="Poppins,sans-serif">%s</text></g>'
                 % (i * .6, x, y, c, x, y - 2, E(lb), x, y + 14, c, E(sb)))
    o.append("</svg>")
    return "".join(o)


def table(head, rows):
    return ('<div class="ktw krv"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
            % ("".join("<th>%s</th>" % E(h) for h in head), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)))


def fold(title, html):
    return '<details><summary>%s</summary><div class="kin">%s</div></details>' % (E(title), html)


def vid(k):
    return ('<div class="kvd"><video controls playsinline muted preload="none" poster="/media/%s-by-fa-indonesia.jpg"><source src="/media/%s-by-fa-indonesia.mp4" type="video/mp4"/></video></div>' % (k, k))


def caus_main():
    CAc, USc = "#2f9e8f", "#4f6bff"
    hero = ('<div class="kpw"><div class="khero"><div><p class="key">Keluarga FA Indonesia</p><h1>CariAkuntan dan Update SAK</h1>'
            '<p class="kld">Dua situs, satu tim. CariAkuntan untuk menyusun laporan keuangan dan menepati kewajiban lapor. Update SAK untuk belajar standar akuntansi dan audit.</p>'
            '<div class="kact"><a class="p" style="--c:%s" href="https://ca.faindonesia.co.id/" rel="noopener">Buka CariAkuntan</a><a href="https://us.faindonesia.co.id/" rel="noopener">Buka Update SAK</a></div></div>%s</div></div>'
            % (CAc, hub_svg([("CariAkuntan", "Laporan Keuangan", CAc, 90, 90), ("Update SAK", "Belajar Standar", USc, 430, 90), ("Apps", "Saturn · Jupiter", "#f2994a", 90, 330), ("Penerbit FA", "Buku", "#b07cf5", 430, 330)])))
    cards = ('<div class="kpw" style="padding-top:0"><div class="kcards" style="--n:2">'
             '<div class="kcd" style="--c:%s"><div class="klg"><img src="/img/brand/ca-mark.svg" alt="" width="44" height="44"/><div><small>cariakuntan.com</small><b>CariAkuntan</b></div></div>'
             '<p>Penyusunan laporan keuangan per jenjang dan pengingat kewajiban lapor tahunan.</p>'
             '<div class="kch"><span>SAK EMKM</span><span>SAK EP</span><span>PSAK</span><span>Konsolidasi</span><a href="https://ca.faindonesia.co.id/kalender-kewajiban/" rel="noopener">Kalender Kewajiban</a><a href="https://ca.faindonesia.co.id/cek-izin/" rel="noopener">Cek Izin KAP, KJA, KJPP</a><a href="https://ca.faindonesia.co.id/lk-siap-bank/" rel="noopener">LK Siap Bank</a></div></div>'
             '<div class="kcd" style="--c:%s;transition-delay:.15s"><div class="klg"><img src="/img/brand/us-mark.svg" alt="" width="44" height="44"/><div><small>updatesak.com</small><b>Update SAK</b></div></div>'
             '<p>Belajar standar akuntansi dan audit, dari pemula sampai mahir, dalam bahasa yang mudah.</p>'
             '<div class="kch"><a href="https://us.faindonesia.co.id/update-psak-terbaru/" rel="noopener">PSAK Terbaru</a><a href="https://us.faindonesia.co.id/standar-audit/" rel="noopener">Standar Audit</a><a href="https://us.faindonesia.co.id/eksplor/" rel="noopener">Linimasa SAK</a><a href="https://us.faindonesia.co.id/kertas-kerja/" rel="noopener">Kertas Kerja PSAK</a><a href="https://us.faindonesia.co.id/jadwal-ujian/" rel="noopener">Jadwal Ujian Profesi</a></div></div>'
             '</div></div>' % (CAc, USc))
    tb = ('<div class="kpw" style="padding-top:0"><h2 class="krv">Mana yang Anda Butuhkan</h2>%s</div>'
          % table(["Kebutuhan", "Situs", "Mulai dari"], [
              ["Laporan keuangan usaha belum rapi", "CariAkuntan", '<a href="https://ca.faindonesia.co.id/" rel="noopener">Beranda CariAkuntan</a>'],
              ["Takut lewat tenggat lapor (SPT, LKPM, SABH)", "CariAkuntan", '<a href="https://ca.faindonesia.co.id/kalender-kewajiban/" rel="noopener">Kalender Kewajiban</a>'],
              ["Cek izin kantor akuntan atau penilai", "CariAkuntan", '<a href="https://ca.faindonesia.co.id/cek-izin/" rel="noopener">Cek Izin</a>'],
              ["Memahami PSAK baru dan dampaknya", "Update SAK", '<a href="https://us.faindonesia.co.id/update-psak-terbaru/" rel="noopener">PSAK Terbaru</a>'],
              ["Belajar standar audit atau siap ujian", "Update SAK", '<a href="https://us.faindonesia.co.id/standar-audit/" rel="noopener">Standar Audit</a>'],
              ["Pendanaan, pendampingan audit, aplikasi", "FA Indonesia", '<a href="/pendampingan-pendanaan/">Pendanaan</a> · <a href="/apps/">Apps</a>']]))
    flow = ('<div class="kpw" style="padding-top:0"><h2 class="krv">Satu Alur</h2><div class="ksteps">'
            '<div><b>Belajar</b><span>Update SAK: standar dan contoh.</span></div><div><b>Susun</b><span>CariAkuntan: laporan keuangan per jenjang.</span></div>'
            '<div><b>Siap diaudit</b><span>FA Indonesia mendampingi, KAP mengaudit independen.</span></div><div><b>Didanai</b><span>FA Indonesia: bank dan investor.</span></div></div></div>')
    vids = ('<div class="kpw" style="padding-top:0"><div class="ktwo"><div class="krv"><h2>Dibantu Aplikasi</h2>'
            '<p class="kld">Penyusunan di CariAkuntan memakai Jupiter by FA Indonesia. Materi Update SAK terhubung ke Galaxy by FA Indonesia.</p>'
            '<div class="kact"><a class="p" style="--c:#f2994a" href="/apps/jupiter/">Jupiter</a><a href="/galaxy/">Galaxy</a></div>'
            + fold("Mengapa tiga situs dan rencana ke depan", "<p>CariAkuntan dan Update SAK dibangun untuk kebutuhan yang berbeda: yang satu untuk pemilik usaha yang perlu laporan keuangan dan kepatuhan, yang lain untuk siapa pun yang belajar standar. Keduanya dikelola tim yang sama dengan FA Indonesia, sehingga cara kerja, standar, dan aplikasinya sama.</p><p>Ke depan isi kedua situs akan makin menyatu dengan faindonesia.co.id. Alamat lama tetap bisa dibuka.</p>")
            + fold("Siapa yang mengerjakan", "<p>Penyusunan laporan keuangan dikerjakan KJA Farhani K.N. Audit dikerjakan KAP yang independen, terpisah dari penyusun. FA Indonesia mendampingi sampai data siap diaudit dan sampai pendanaan.</p>")
            + '</div>%s</div></div>' % vid("jupiter"))
    return '<main id="top" class="kf">%s%s%s%s%s%s%s</main>' % (CSS, hero, cards, tb, flow, vids, JS)


def penerbit_main():
    C = "#b07cf5"
    hero = ('<div class="kpw"><div class="khero"><div><p class="key">Keluarga FA Indonesia</p><h1>Penerbit FA</h1>'
            '<p class="kld">Penerbit buku referensi: bahasa Jepang dan linguistik, manajemen dan bisnis untuk UMKM, pendidikan, serta sastra.</p>'
            '<div class="kact"><a class="p" style="--c:%s" href="https://penerbitfa.com/" rel="noopener">Buka penerbitfa.com</a><a href="/buku/">E-book Akuntansi dan Audit</a></div>'
            '<div class="knum"><div><b>26</b><span>judul di katalog</span></div><div><b>5</b><span>kategori</span></div><div><b>ISBN</b><span>untuk setiap terbitan</span></div><div><b>Mitra</b><span>program reseller</span></div></div></div>%s</div></div>'
            % (C, hub_svg([("Bahasa Jepang", "Linguistik", C, 90, 90), ("Manajemen", "Bisnis UMKM", "#f2994a", 430, 90), ("Pendidikan", "Sains", "#19b5a5", 90, 330), ("Sastra", "Budaya", "#4f8cff", 430, 330)])))
    cats = ('<div class="kpw" style="padding-top:0"><div class="kcards" style="--n:3">'
            + "".join('<div class="kcd" style="--c:%s;transition-delay:%.2fs"><div class="klg">%s<div><small>%s</small><b>%s</b></div></div><p>%s</p></div>' % (c, i * .12, BOOK, s, t, d)
                      for i, (c, s, t, d) in enumerate([
                          (C, "Seri unggulan", "Bahasa Jepang dan Linguistik", "Referensi bahasa asing, terutama bahasa Jepang, untuk mahasiswa, pengajar, dan pembelajar mandiri."),
                          ("#f2994a", "Praktis", "Manajemen dan Bisnis", "Buku bisnis untuk UMKM, termasuk akuntansi, audit, dan pendanaan dari tim FA Indonesia."),
                          ("#19b5a5", "Akademik", "Pendidikan, Sastra, Pengetahuan Umum", "Karya akademik, antologi sastra, dan bacaan umum.")]))
            + '</div></div>')
    svc = ('<div class="kpw" style="padding-top:0"><h2 class="krv">Menerbitkan Bersama Penerbit FA</h2><div class="ksteps" style="--c:%s">'
           '<div><b>Kirim naskah</b><span>Naskah dan sinopsis ke redaksi.</span></div><div><b>Penyuntingan</b><span>Penyuntingan bahasa dan tata letak.</span></div>'
           '<div><b>ISBN</b><span>Pengurusan ISBN.</span></div><div><b>Terbit dan dijual</b><span>Katalog penerbit dan program reseller.</span></div></div>%s</div>'
           % (C, table(["Layanan", "Untuk"], [["Penerbitan naskah", "Dosen, peneliti, praktisi, penulis umum"], ["ISBN", "Buku cetak dan e-book"],
                                                ["Penyuntingan bahasa dan tata letak", "Naskah yang siap dirapikan"], ["Reseller dan mitra", "Toko buku, komunitas, kampus"]])))
    more = ('<div class="kpw" style="padding-top:0"><div class="krv">'
            + fold("Tentang Penerbit FA", "<p>Penerbit FA menerbitkan buku referensi, karya akademik, dan bacaan bisnis. Katalog lengkap, berita, dan layanan kolaborasi penerbitan ada di penerbitfa.com. E-book akuntansi, audit, dan UMKM dari tim FA Indonesia dijual di Toko Buku Penerbit FA di situs ini.</p>")
            + fold("Cara menghubungi redaksi", '<p>Kirim naskah atau pertanyaan ke <a href="mailto:redaksi@penerbitfa.com">redaksi@penerbitfa.com</a>, atau lewat halaman layanan di <a href="https://penerbitfa.com/" rel="noopener">penerbitfa.com</a>.</p>')
            + '<div class="kact"><a class="p" style="--c:%s" href="https://penerbitfa.com/" rel="noopener">Katalog di penerbitfa.com</a><a href="/buku/">Toko Buku Penerbit FA</a><a href="/cariakuntan-dan-updatesak/">CariAkuntan dan Update SAK</a></div></div></div>' % C)
    return '<main id="top" class="kf">%s%s%s%s%s%s</main>' % (CSS, hero, cats, svc, more, JS)


def ld(name, url, desc, extra):
    import json
    g = [{"@type": "WebPage", "@id": url, "url": url, "name": name, "description": desc, "inLanguage": "id",
          "isPartOf": {"@type": "WebSite", "name": "FA Indonesia", "url": SITE + "/"}}, extra,
         {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Beranda", "item": SITE + "/"},
                                                        {"@type": "ListItem", "position": 2, "name": name, "item": url}]}]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)


def main():
    for site, dst in ((CA, "ca-mark.svg"), (US, "us-mark.svg")):
        P.cp(os.path.join(site, "favicon.svg"), os.path.join(FA, "img", "brand", dst))
    tpl = P.rd(os.path.join(FA, "metode", "index.html"))
    u1, u2 = SITE + "/cariakuntan-dan-updatesak/", SITE + "/penerbit-fa/"
    P.wr(os.path.join(FA, "cariakuntan-dan-updatesak", "index.html"), P.page(
        tpl, "CariAkuntan dan Update SAK: Bagian dari FA Indonesia",
        "CariAkuntan untuk menyusun laporan keuangan dan menepati kewajiban lapor. Update SAK untuk belajar standar akuntansi dan audit. Satu tim dengan FA Indonesia.",
        "/cariakuntan-dan-updatesak/", ld("CariAkuntan dan Update SAK", u1, "Pengenalan CariAkuntan dan Update SAK, bagian dari FA Indonesia.",
                                          {"@type": "Organization", "name": "FA Indonesia", "url": SITE + "/", "subOrganization": [
                                              {"@type": "Organization", "name": "CariAkuntan", "url": "https://ca.faindonesia.co.id/"},
                                              {"@type": "Organization", "name": "Update SAK", "url": "https://us.faindonesia.co.id/"},
                                              {"@type": "Organization", "name": "Penerbit FA", "url": "https://penerbitfa.com/"}]}),
        caus_main()))
    P.wr(os.path.join(FA, "penerbit-fa", "index.html"), P.page(
        tpl, "Penerbit FA: Buku Bahasa Jepang, Bisnis UMKM, Pendidikan, ISBN",
        "Penerbit FA menerbitkan buku referensi bahasa Jepang dan linguistik, manajemen dan bisnis UMKM, pendidikan, dan sastra. Kirim naskah, ISBN, penyuntingan, reseller.",
        "/penerbit-fa/", ld("Penerbit FA", u2, "Pengenalan Penerbit FA dan layanan penerbitan.",
                            {"@type": "Organization", "name": "Penerbit FA", "url": "https://penerbitfa.com/", "email": "redaksi@penerbitfa.com",
                             "parentOrganization": {"@type": "Organization", "name": "FA Indonesia", "url": SITE + "/"}}),
        penerbit_main()))
    # link di footer "Menu Lainnya" (bukan tab menu); toko/bayar dilewati
    add = '<li><a href="/cariakuntan-dan-updatesak/">CariAkuntan dan Update SAK</a></li><li><a href="/penerbit-fa/">Penerbit FA</a></li>'
    anchor = '<li><a href="/artikel/">Artikel</a></li>'
    n = 0
    for dp, dn, fn in os.walk(FA):
        rel = os.path.relpath(dp, FA).split(os.sep)[0]
        if rel in ("toko", "bayar", "kkx", "api"):
            dn[:] = []
            continue
        for f in fn:
            if f != "index.html":
                continue
            p = os.path.join(dp, f)
            h = P.rd(p)
            if 'class="ents flinks"' not in h or "/penerbit-fa/" in h.split('class="ents flinks"', 1)[1][:3000]:
                continue
            seg = h.split('class="ents flinks"', 1)
            if anchor not in seg[1][:3000]:
                continue
            h2 = seg[0] + 'class="ents flinks"' + seg[1].replace(anchor, add + anchor, 1)
            P.wr(p, h2)
            n += 1
    sm = os.path.join(FA, "sitemap.xml")
    h = P.rd(sm)
    for u in ("/cariakuntan-dan-updatesak/", "/penerbit-fa/"):
        if SITE + u not in h:
            h = h.replace("</urlset>", "<url><loc>%s%s</loc><lastmod>2026-12-16</lastmod></url>\n</urlset>" % (SITE, u))
    P.wr(sm, h)
    ll = os.path.join(FA, "llms.txt")
    h = P.rd(ll)
    blk = ("<!--kf16-->\n## Keluarga FA Indonesia\n- CariAkuntan (penyusunan LK dan kewajiban lapor): %s/cariakuntan-dan-updatesak/ , https://ca.faindonesia.co.id/\n"
           "- Update SAK (belajar standar akuntansi dan audit): https://us.faindonesia.co.id/\n- Penerbit FA (buku referensi, ISBN): %s/penerbit-fa/ , https://penerbitfa.com/\n<!--/kf16-->\n" % (SITE, SITE))
    h = re.sub(r"<!--kf16-->.*?<!--/kf16-->\n", lambda m: blk, h, flags=re.S) if "<!--kf16-->" in h else h.rstrip("\n") + "\n\n" + blk
    P.wr(ll, h)
    print("file berubah:", len(CH), "| footer:", n, "| dry" if DRY else "")


if __name__ == "__main__":
    main()
