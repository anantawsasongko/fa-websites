#!/usr/bin/env python3
"""Halaman profil Dr. (C) Ananta W. Sasongko, CPA (30 Nov 2026, revisi 2).
Satu desain, tiga versi (FA, CA, US) dengan sudut dan warna masing-masing.
Tanpa tab menu; ditemukan lewat Google (title, JSON-LD Person, sitemap).
Pesan inti: pendampingan audit sampai WTP/WTM, nilai tambahnya pencairan pendanaan.
Pakai: python3 profil_ananta_20261130.py [--draft DIR]  (idempoten)
"""
import os, sys, json, shutil, urllib.parse
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
WA = "6282245260121"
EMAIL = "ananta@faindonesia.co.id"
PERSON_ID = "https://faindonesia.co.id/ananta-w-sasongko/#person"
FULL = "Dr. (C) Ananta W. Sasongko, S.E., M.S.A., Ak., CPA, CTT, FMVA, FPAP"
FA = "https://faindonesia.co.id"

SITES = {
 "fa": dict(domain="faindonesia.co.id", out="out/faindonesia", src="FA-Indonesia_Website_SIAP-UPLOAD-v58", home="FA Indonesia",
   accent="#A97C0E", accent2="#E9B949", dark="#101010", dark2="#1d1a14", bg="#F3F1EC",
   title="Dr. (C) Ananta W. Sasongko, CPA | Big 4, Audit, Pendanaan",
   desc="Dr. (C) Ananta W. Sasongko, CPA: berlatar audit Big 4, mendampingi ratusan klien sampai audit WTP/WTM dan pencairan pendanaan Rp1,1 triliun.",
   eyebrow="Group CFO dan Direktur di Perusahaan Pre IPO · Managing Partner FA Indonesia",
   intro="Berlatar <b>Assurance Big 4</b> dan <b>Business-Financial Advisory</b>, <b>CPA</b>. Menyusun laporan keuangan standalone sampai konsolidasi, mendampingi proses audit perusahaan sampai menghasilkan opini wajar, lalu mengubahnya jadi <b>pencairan pendanaan</b> dan <b>chip in investasi</b>.",
   src_tag="profil FA Indonesia"),
 "ca": dict(domain="cariakuntan.com", out="out/cariakuntan", src=None, home="CariAkuntan",
   accent="#1F5BFF", accent2="#7FA2FF", dark="#0B1F33", dark2="#10294a", bg="#F1F3F7",
   title="Dr. (C) Ananta W. Sasongko, CPA | Konsultan CariAkuntan",
   desc="Konsultan di balik CariAkuntan: Dr. (C) Ananta W. Sasongko, CPA, berlatar audit Big 4, mendampingi audit sampai WTP/WTM dan pencairan kredit bank.",
   eyebrow="Konsultan CariAkuntan · CPA · Business-Financial Advisory",
   intro="Konsultan di balik CariAkuntan. Berlatar <b>Assurance Big 4</b> dan <b>Business-Financial Advisory</b>, <b>CPA</b>. Menyusun laporan keuangan standalone sampai konsolidasi, mendampingi proses audit perusahaan sampai menghasilkan opini wajar, lalu mengubahnya jadi <b>pencairan pendanaan</b> dan <b>chip in investasi</b>.",
   src_tag="profil CariAkuntan"),
 "us": dict(domain="updatesak.com", out="out/updatesak", src=None, home="UpdateSAK",
   accent="#0E8A82", accent2="#4FD1C5", dark="#0E2A24", dark2="#123830", bg="#F1F4F2",
   title="Dr. (C) Ananta W. Sasongko, CPA | Peninjau Materi UpdateSAK",
   desc="Peninjau materi UpdateSAK: Dr. (C) Ananta W. Sasongko, CPA, berlatar audit Big 4, kandidat doktor akuntansi, praktisi audit WTP/WTM dan pendanaan perusahaan.",
   eyebrow="Peninjau Materi UpdateSAK · CPA · Business-Financial Advisory",
   intro="Peninjau materi UpdateSAK. Berlatar <b>Assurance Big 4</b> dan <b>Business-Financial Advisory</b>, <b>CPA</b>. Menyusun laporan keuangan standalone sampai konsolidasi, mendampingi proses audit perusahaan sampai menghasilkan opini wajar, lalu mengubahnya jadi <b>pencairan pendanaan</b> dan <b>chip in investasi</b>.",
   src_tag="profil UpdateSAK"),
}

CASES = [
 ("Holding Rumah Sakit", "Akuisisi 3 RS, ekspansi dibiayai bank dan investor", [("3 RS", "diakuisisi"), ("D ke B", "kelas RS")], FA + "/pendanaan-rumah-sakit/"),
 ("Perbankan", "DD analis kredit lancar sampai kredit sindikasi", [("4 jenis", "bank"), ("Sindikasi", "kredit bersama")], FA + "/cfo-paruh-waktu/"),
 ("Calon Emiten", "Perusahaan swasta dibawa ke standar Tbk", [("PSAK 115", "pendapatan"), ("GCG", "organ dan komite")], FA + "/cfo-direktur-keuangan-ipo/"),
 ("BPR dan Usaha Menengah", "Audit pertama sampai kredit pertama cair", [("5 BPR", "Jawa Tengah"), ("WTP/WTM", "opini KAP")], FA + "/jasa-audit-laporan-keuangan/"),
]
WORKS = [
 ("WTM", "Pendampingan Audit", "Data dirapikan sampai laporan audit terbit WTP/WTM.", FA + "/jasa-audit-laporan-keuangan/"),
 ("DD", "Due Diligence Bank dan Investor", "Data room, model, dan jawaban analis siap.", FA + "/cfo-paruh-waktu/"),
 ("M&A", "Akuisisi Rumah Sakit", "Valuasi, DD, sampai integrasi laporan.", FA + "/pendanaan-rumah-sakit/"),
 ("IPO", "Persiapan IPO", "Standar Tbk, GCG, dan audit historis.", FA + "/cfo-direktur-keuangan-ipo/"),
 ("CFO", "Fractional CFO PT PMA", "Bali, NTB, dan NTT.", FA + "/fractional-cfo-pt-pma-bali/"),
 ("KA", "Komite Audit dan Komisaris", "Latar CPA dan audit.", FA + "/komite-audit-komisaris-independen/"),
]
TIMELINE = [
 ("Auditor", "Audit dan assurance Big 4"),
 ("Direksi", "Direktur Keuangan dan Group CFO, Indonesia sampai Singapura"),
 ("Pendamping", "Ratusan klien audit, pembiayaan bank dan investor"),
 ("Sekarang", "Group CFO dan Direktur di Perusahaan Pre IPO"),
]
CERTS = [  # (badge, nama, lembaga, warna, file gambar sertifikat atau None)
 ("CPA", "Certified Public Accountant (CPA)", "Institut Akuntan Publik Indonesia (IAPI)", "#0b3a6e", "cpa"),
 ("ACPA", "Associate Certified Public Accountant (ACPA)", "Institut Akuntan Publik Indonesia (IAPI)", "#0b3a6e", "acpa"),
 ("FMVA", "Financial Modeling & Valuation Analyst (FMVA)", "Corporate Finance Institute (CFI)", "#14233f", "fmva"),
 ("FPAP", "Financial Planning & Analysis Professional (FPAP)", "Corporate Finance Institute (CFI)", "#14233f", "fpap"),
 ("CTT", "Certified Tax Technician (CTT)", "Asosiasi Teknisi Perpajakan Indonesia (ATPI)", "#7a1d1d", "ctt"),
 ("Ak.", "Akuntan Beregister (Ak.), Register Negara Akuntan", "Kementerian Keuangan Republik Indonesia", "#123b7a", "rna"),
 ("PPAk", "Pendidikan Profesi Akuntansi, Lulus Dengan Pujian (Cumlaude)", "Universitas Brawijaya", "#6b1d2e", "ppak"),
 ("M.S.A.", "Magister Sains Akuntansi (M.S.A.)", "Universitas Brawijaya", "#123b7a", "msa"),
 ("Dr. (C)", "Kandidat Doktor Ilmu Akuntansi", "STIE YKPN Business School", "#1f4d3a", "doktor"),
]
FAQ_BASE = [
 ("Siapa Ananta W. Sasongko?", "Dr. (C) Ananta W. Sasongko, CPA: akuntan berlatar audit Big 4, mantan direktur keuangan dan group CFO, Managing Partner FA Indonesia, dan kandidat doktor akuntansi."),
 ("Apakah Ananta W. Sasongko pernah bekerja di Big 4?", "Ya. Kariernya dimulai di audit dan assurance salah satu kantor akuntan Big 4."),
 ("Apakah Ananta W. Sasongko seorang CPA?", "Ya. Certified Public Accountant (CPA) dari Institut Akuntan Publik Indonesia (IAPI), juga memegang FMVA, FPAP, dan CTT."),
 ("Apa nilai tambah pendampingan audit?", "Pencairan pendanaan. Laporan yang sudah diaudit KAP independen dengan opini WTP/WTM (wajar tanpa modifikasian, istilah terbaru standar audit) dipakai untuk due diligence bank atau investor sampai dana cair."),
]
FAQ_SITE = {
 "fa": ("Apakah menerima penugasan Komisaris atau Komite Audit?", "Ya. Hubungi lewat WhatsApp atau email di halaman ini."),
 "ca": ("Kantor apa saja yang bisa dipilih lewat CariAkuntan?", "Audit oleh KAP DHN & Rekan yang terdaftar OJK, dan penyusunan laporan keuangan oleh KJA Farhani K.N."),
 "us": ("Apa peran Ananta W. Sasongko di UpdateSAK?", "Meninjau materi standar akuntansi dan standar audit supaya sesuai penerapan di lapangan."),
}
SECTORS = ["Rumah Sakit", "Holding RS", "Klinik", "BPR dan BPRS", "Manufaktur", "Kontraktor", "PT PMA", "Distributor", "Yayasan Pendidikan", "Kargo dan Logistik", "Peternakan", "Calon Emiten"]
FUNDERS = ["Bank BUMN", "Bank Swasta", "Bank Syariah", "BPD", "Sindikasi", "Investor"]

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def wa(text, tag):
    return "https://wa.me/%s?text=%s" % (WA, urllib.parse.quote("Halo Pak Ananta, " + text + " (dari " + tag + ")"))

def build(key, img, draft=False):
    S = SITES[key]; tag = S["src_tag"]; url = "https://%s/ananta-w-sasongko/" % S["domain"]
    faq = FAQ_BASE + [FAQ_SITE[key]]
    sameas = ["https://www.linkedin.com/in/anantawsasongko/", "https://scholar.google.com/citations?user=duZVuXUAAAAJ",
              "https://www.researchgate.net/profile/Ananta-Wahyu-Sasongko", "https://medium.com/@ananta.w.sasongko",
              "https://ca.faindonesia.co.id/ananta-w-sasongko/", "https://us.faindonesia.co.id/ananta-w-sasongko/"]
    person = {"@type": "Person", "@id": PERSON_ID, "name": "Ananta W. Sasongko", "honorificPrefix": "Dr. (C)",
      "honorificSuffix": "S.E., M.S.A., Ak., CPA, CTT, FMVA, FPAP",
      "alternateName": ["Ananta Wahyu Sasongko", "Dr. (C) Ananta W. Sasongko, CPA", FULL, "Ananta Sasongko"],
      "givenName": "Ananta", "additionalName": "Wahyu", "familyName": "Sasongko",
      "url": FA + "/ananta-w-sasongko/", "image": FA + "/img/profil/ananta-w-sasongko-profil.webp",
      "jobTitle": ["Group CFO", "Direktur Keuangan", "Managing Partner, FA Indonesia"],
      "worksFor": {"@type": "Organization", "@id": FA + "/#org", "name": "FA Indonesia", "url": FA + "/"},
      "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Universitas Brawijaya"}, {"@type": "CollegeOrUniversity", "name": "STIE YKPN Business School"}],
      "email": EMAIL, "address": {"@type": "PostalAddress", "addressLocality": "Malang", "addressRegion": "Jawa Timur", "addressCountry": "ID"},
      "description": "Akuntan berlatar audit Big 4, CPA, kandidat doktor akuntansi; mendampingi ratusan klien sampai audit WTP/WTM dan pencairan pendanaan bank serta investor.",
      "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": c[1], "credentialCategory": "Professional certification",
                         "recognizedBy": {"@type": "Organization", "name": c[2]}} for c in CERTS[:5]],
      "knowsAbout": ["Pendampingan audit", "Opini tanpa modifikasian (WTM)", "Opini wajar tanpa pengecualian (WTP/WTM)", "Due diligence bank", "Due diligence investor", "Pendanaan perusahaan",
                     "Kredit sindikasi", "Persiapan IPO", "Merger dan akuisisi rumah sakit", "Keuangan rumah sakit", "PSAK", "Komite audit", "Financial modeling"],
      "knowsLanguage": ["id", "en"], "sameAs": [s for s in sameas if not s.startswith(url)]}
    graph = [{"@type": "ProfilePage", "@id": url, "url": url, "name": S["title"], "inLanguage": "id",
              "mainEntity": {"@id": PERSON_ID}, "dateModified": "2026-11-30T09:00:00+07:00",
              "isPartOf": {"@type": "WebSite", "url": "https://%s/" % S["domain"], "name": S["home"]}}]
    graph.append(person if key == "fa" else {"@type": "Person", "@id": PERSON_ID, "name": "Ananta W. Sasongko", "url": FA + "/ananta-w-sasongko/", "sameAs": [url]})
    graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)

    brand = ('<img src="%swm-dark.png" alt="FA Indonesia" width="120" height="30">' % img) if key == "fa" else '<span class="bn">%s</span>' % S["home"]
    chips = [("Mau diaudit, mulai dari mana?", "perusahaan kami mau diaudit, mulai dari mana?"),
             ("Dampingi pengajuan kredit bank?", "bisa dampingi pengajuan kredit bank?"),
             ("Cari investor, apa disiapkan?", "kami sedang cari investor, apa yang perlu disiapkan?")]
    chip_html = "".join('<a class="chip" href="%s" target="_blank" rel="noopener" data-pf="chip">%s</a>' % (wa(b, tag), esc(a)) for a, b in chips)
    badges = "".join('<span>%s</span>' % b for b in ["Assurance Big 4", "Business-Financial Advisory", "CPA", "FMVA", "FPAP", "CTT"])
    marquee = "".join('<span>%s</span><i>✦</i>' % s for s in SECTORS) * 2
    checks = "".join('<li style="--d:%.2fs"><b>✓</b>%s</li>' % (0.15 * i, c) for i, c in enumerate(["Rekonsiliasi bank", "Piutang dan utang", "Aset tetap", "Pajak", "Konsolidasi", "Kertas kerja"]))
    funders = "".join('<li style="--d:%.2fs"><i></i><span>%s</span></li>' % (0.15 * i, f) for i, f in enumerate(FUNDERS))
    cases = "".join('<a class="case" href="%s"><span class="cl">%s</span><h3>%s</h3><div class="cm">%s</div></a>' % (
        h, esc(l), esc(t), "".join('<div><b>%s</b><small>%s</small></div>' % (esc(a), esc(b)) for a, b in ms)) for l, t, ms, h in CASES)
    works = "".join('<a class="work" href="%s"><div class="ic">%s</div><b>%s</b><p>%s</p></a>' % (h, esc(i), esc(t), esc(d)) for i, t, d, h in WORKS)
    tl = "".join('<li><span>%s</span><b>%s</b></li>' % (esc(a), esc(b)) for a, b in TIMELINE)
    def cert(a, n, o, c, f):
        meta = '<p class="cx">Diterbitkan <span class="bl">0000</span></p><p class="cx">ID kredensial <span class="bl">000000-XXXX</span></p>'
        if f:
            return ('<button type="button" class="cert has" data-img="%ssertifikat-%s.webp" data-cap="%s" aria-label="Lihat sertifikat %s">'
                    '<span class="th"><img src="%ssertifikat-%s-th.webp" alt="Sertifikat %s, Ananta W. Sasongko" width="112" height="80" loading="lazy"><i>Lihat</i></span>'
                    '<span class="ct2"><b>%s</b><p>%s</p>%s<p class="vw">Lihat sertifikat →</p></span></button>') % (
                    img, f, esc(n + " · " + o), esc(a), img, f, esc(n), esc(n), esc(o), meta)
        return '<div class="cert"><div class="cb" style="background:%s">%s</div><div><b>%s</b><p>%s</p>%s</div></div>' % (c, esc(a), esc(n), esc(o), meta)
    certs = "".join(cert(*c) for c in CERTS)
    fq = "".join('<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in faq)
    other = {"fa": [("CariAkuntan", "https://ca.faindonesia.co.id/ananta-w-sasongko/"), ("UpdateSAK", "https://us.faindonesia.co.id/ananta-w-sasongko/")],
             "ca": [("FA Indonesia", FA + "/ananta-w-sasongko/"), ("UpdateSAK", "https://us.faindonesia.co.id/ananta-w-sasongko/")],
             "us": [("FA Indonesia", FA + "/ananta-w-sasongko/"), ("CariAkuntan", "https://ca.faindonesia.co.id/ananta-w-sasongko/")]}[key]
    other_html = " · ".join('<a href="%s">Profil di %s</a>' % (u, n) for n, u in other)
    return TEMPLATE.format(**dict(S, url=url, ld=ld, brand=brand, img=img, chips=chip_html, badges=badges, marquee=marquee,
        funders=funders, checks=checks, cases=cases, works=works, tl=tl, certs=certs, fq=fq, other=other_html, full=FULL,
        cv=wa("boleh minta CV lengkap Bapak?", tag), chat=wa("saya mau konsultasi.", tag),
        mail="mailto:%s?subject=%s" % (EMAIL, urllib.parse.quote("Konsultasi dari " + tag)),
        title_e=esc(S["title"]), desc_e=esc(S["desc"]), homeurl="https://%s/" % S["domain"], tag=esc(tag),
        robots="noindex" if draft else "index,follow,max-image-preview:large"))

TEMPLATE = r'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_e}</title>
<meta name="description" content="{desc_e}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{title_e}">
<meta property="og:description" content="{desc_e}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://faindonesia.co.id/img/og/ananta-w-sasongko-cpa-og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="author" content="Ananta W. Sasongko">
<link rel="icon" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,500;1,6..72,500&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script>
<style>
:root{{--bg:{bg};--ink:#141414;--mut:#5f5f5f;--line:#d9d6cf;--ac:{accent};--ac2:{accent2};--dk:{dark};--dk2:{dark2}}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-behavior:smooth;scroll-padding-top:80px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}}
a{{color:inherit}}img{{max-width:100%;display:block}}
.w{{max-width:1120px;margin:0 auto;padding-inline:24px}}
.sf{{font-family:Newsreader,Georgia,serif;font-weight:500}}
.nav{{position:sticky;top:0;z-index:20;backdrop-filter:blur(10px);background:color-mix(in srgb,var(--bg) 88%,transparent)}}
.nav .w{{display:flex;align-items:center;justify-content:space-between;gap:16px;height:72px}}
.brand{{display:flex;align-items:center;gap:12px;text-decoration:none}}.brand img{{height:26px;width:auto}}.bn{{font-weight:700;font-size:19px;letter-spacing:-.02em}}
.brand small{{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);border-left:1px solid var(--line);padding-left:12px}}
.pill{{display:flex;gap:2px;background:#fff;border:1px solid var(--line);border-radius:99px;padding:4px}}
.pill a{{text-decoration:none;font-size:14px;padding:7px 15px;border-radius:99px;color:#333}}.pill a:hover,.pill a.on{{background:var(--ink);color:#fff}}
.btn{{display:inline-flex;justify-content:center;align-items:center;text-decoration:none;font-weight:600;font-size:15px;border-radius:99px;padding:12px 22px;background:var(--ink);color:#fff;border:1px solid var(--ink);transition:transform .2s}}
.btn:hover{{transform:translateY(-2px)}}.btn.wa{{background:#1f9d55;border-color:#1f9d55}}.btn.gh{{background:transparent;color:#fff;border-color:rgba(255,255,255,.4)}}
.hero{{padding-top:48px;padding-bottom:36px}}
.eye{{display:flex;align-items:flex-start;gap:10px;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}}
.eye:before{{content:"";flex:0 0 8px;height:8px;margin-top:4px;border-radius:50%;background:var(--ac);animation:pu 2s infinite}}
@keyframes pu{{50%{{box-shadow:0 0 0 7px color-mix(in srgb,var(--ac) 18%,transparent)}}}}
h1{{font:500 clamp(52px,9vw,118px)/.95 Newsreader,Georgia,serif;letter-spacing:-.035em;margin:20px 0 0}}
h1 span{{display:inline-block;opacity:0;transform:translateY(24px);animation:up .8s cubic-bezier(.2,.7,.2,1) forwards}}
h1 span:nth-of-type(2){{animation-delay:.1s}}h1 span:nth-of-type(3){{animation-delay:.2s}}h1 span:nth-of-type(4){{animation-delay:.3s}}
h1 em{{color:var(--ac)}}@keyframes up{{to{{opacity:1;transform:none}}}}
.nm{{font-size:19px;color:var(--mut);margin:16px 0 0}}
.rule{{height:1px;background:var(--ink);margin:30px 0 36px;max-width:760px;transform-origin:left;animation:ln 1.2s .3s both}}@keyframes ln{{from{{transform:scaleX(0)}}}}
.hg{{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:start}}
.lead{{font-size:21px;line-height:1.55;color:#4a4a4a;margin:0 0 20px}}.lead b{{color:var(--ink)}}
.badges{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:26px}}
.badges span{{font-size:13px;font-weight:600;padding:7px 14px;border-radius:99px;background:#fff;border:1px solid var(--line)}}.badges span:first-child{{background:var(--ink);color:#fff;border-color:var(--ink)}}
.ask{{background:#fff;border:1px solid var(--line);border-radius:22px;padding:18px}}
.ask label{{display:block;font-size:13px;color:var(--mut);margin-bottom:10px}}
.ask form{{display:flex;gap:8px}}.ask input{{flex:1;font:inherit;font-size:16px;border:1px solid var(--line);border-radius:99px;padding:11px 16px;background:var(--bg)}}
.ask button{{font:inherit;font-weight:600;border:0;border-radius:99px;padding:0 20px;min-height:44px;background:#1f9d55;color:#fff;cursor:pointer}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}}.chip{{font-size:13px;text-decoration:none;padding:6px 12px;border-radius:99px;border:1px solid var(--line);color:#333}}.chip:hover{{border-color:var(--ink)}}
.photo{{position:relative;background:#1f2a26;border-radius:28px;aspect-ratio:4/5;box-shadow:0 30px 60px rgba(0,0,0,.18)}}
.photo img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border-radius:28px}}
.st{{position:absolute;background:var(--dk);color:#fff;border-radius:18px;padding:14px 18px;box-shadow:0 18px 40px rgba(0,0,0,.25)}}
.st b{{display:block;font:500 30px/1 Newsreader,Georgia,serif}}.st small{{font-size:11px;letter-spacing:.1em;text-transform:uppercase;opacity:.75}}
.st.a{{left:-26px;bottom:40px}}.st.b{{right:-18px;top:34px;background:#fff;color:var(--ink);border:1px solid var(--line)}}.st.b b{{color:var(--ac)}}
.mq{{border-block:1px solid var(--line);overflow:hidden;padding:16px 0;margin-top:28px;mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}}
.mq div{{display:flex;gap:28px;width:max-content;animation:mq 40s linear infinite;font:500 21px Newsreader,Georgia,serif;color:#444;white-space:nowrap}}
.mq i{{color:var(--ac);font-style:normal;font-size:13px;align-self:center}}@keyframes mq{{to{{transform:translateX(-50%)}}}}
section{{padding:84px 0}}
h2{{font:500 clamp(34px,4.8vw,56px)/1.03 Newsreader,Georgia,serif;letter-spacing:-.03em;margin:0 0 36px;text-wrap:balance}}h2 em{{color:var(--ac)}}
/* chain diagram */
.chain{{display:grid;grid-template-columns:1fr auto 1fr auto 1fr;align-items:stretch;gap:0}}
.node{{background:#fff;border:1px solid var(--line);border-radius:24px;padding:26px;position:relative;overflow:hidden}}
.node.v{{background:var(--dk);color:#fff;border-color:var(--dk)}}
.node .k{{font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--ac)}}.node.v .k{{color:var(--ac2)}}
.node .big{{display:block;font:500 clamp(40px,5vw,62px)/1 Newsreader,Georgia,serif;letter-spacing:-.03em;margin:12px 0 8px}}
.node p{{margin:0;font-size:14.5px;color:var(--mut)}}.node.v p{{color:rgba(255,255,255,.7)}}
.seal{{position:absolute;right:18px;top:18px;width:64px;height:64px;border-radius:50%;border:2px solid var(--ac);color:var(--ac);display:grid;place-items:center;font:700 15px Inter;transform:rotate(-12deg)}}
.arw{{display:grid;place-items:center;width:56px;position:relative}}.arw:before{{content:"";position:absolute;left:0;right:0;top:50%;height:2px;background:repeating-linear-gradient(90deg,var(--ac) 0 6px,transparent 6px 12px);background-size:24px 2px;animation:dash 1s linear infinite}}
.arw i{{position:relative;width:30px;height:30px;border-radius:50%;background:var(--ac);color:#fff;font-style:normal;display:grid;place-items:center;font-size:14px}}
@keyframes dash{{to{{background-position:24px 0}}}}
.chk{{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:7px}}.chk li{{display:flex;align-items:center;gap:10px;font-size:13.5px;color:#444}}
.chk b{{width:18px;height:18px;border-radius:50%;background:var(--ac);color:#fff;font-size:11px;display:grid;place-items:center;transform:scale(0);transition:transform .4s var(--d)}}.in .chk b{{transform:none}}
.doc{{margin-top:18px;background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:18px 18px 14px;display:grid;gap:9px}}
.doc i{{display:block;height:7px;border-radius:4px;background:#d6d2c8}}.doc i.s{{width:62%}}
.doc span{{margin-top:6px;justify-self:start;font-size:12px;font-weight:700;color:var(--ac);border:2px solid var(--ac);border-radius:8px;padding:5px 10px;transform:rotate(-4deg)}}
.fund{{list-style:none;margin:14px 0 0;padding:0;display:grid;gap:7px}}
.fund li{{display:flex;align-items:center;gap:10px;font-size:13.5px}}.fund i{{flex:0 0 auto;height:8px;border-radius:8px;background:linear-gradient(90deg,var(--ac2),transparent);width:0;transition:width 1.2s var(--d) ease}}
.in .fund i{{width:52px}}
.note{{font-size:13px;color:var(--mut);margin-top:14px}}
/* cases */
.cases{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}
.case{{display:flex;flex-direction:column;text-decoration:none;background:#fff;border:1px solid var(--line);border-radius:22px;padding:22px;transition:transform .25s,box-shadow .25s}}
.case:hover{{transform:translateY(-4px);box-shadow:0 22px 50px rgba(0,0,0,.08)}}
.cl{{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}}
.case h3{{font:500 20px/1.25 Newsreader,Georgia,serif;margin:12px 0 18px}}
.cm{{display:grid;grid-template-columns:1fr 1fr;gap:10px;border-top:1px solid var(--line);padding-top:14px;margin-top:auto}}
.cm b{{display:block;font:500 19px/1.15 Newsreader,Georgia,serif;color:var(--ac)}}.cm small{{font-size:12px;color:var(--mut)}}
.works{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:14px}}
.work{{display:grid;grid-template-columns:auto 1fr;column-gap:14px;text-decoration:none;background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px;transition:border-color .2s}}
.work:hover{{border-color:var(--ink)}}.work .ic{{grid-row:span 2;width:48px;height:48px;border-radius:12px;background:var(--dk);color:var(--ac2);display:grid;place-items:center;font:600 14px Inter}}
.work b{{font-size:15.5px}}.work p{{margin:2px 0 0;font-size:13.5px;color:var(--mut)}}
/* dark band */
.dark{{background:var(--dk);color:#fff}}
.nums{{display:grid;grid-template-columns:repeat(4,1fr);border-block:1px solid rgba(255,255,255,.15)}}
.nums div{{padding:28px 18px 28px 0}}.nums b{{display:block;font:500 clamp(42px,5.6vw,68px)/1 Newsreader,Georgia,serif;letter-spacing:-.03em;color:var(--ac2);white-space:nowrap}}
.nums p{{margin:10px 0 0;font-size:14px;color:rgba(255,255,255,.7)}}
.tl{{list-style:none;margin:40px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);position:relative}}
.tl:before{{content:"";position:absolute;left:0;right:0;top:7px;height:2px;background:linear-gradient(90deg,var(--ac2),rgba(255,255,255,.15))}}
.tl li{{position:relative;padding:28px 18px 0 0}}.tl li:before{{content:"";position:absolute;top:0;left:0;width:16px;height:16px;border-radius:50%;background:var(--dk);border:3px solid var(--ac2)}}
.tl span{{display:block;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--ac2);font-weight:700}}.tl b{{display:block;margin-top:6px;font-size:15.5px;font-weight:500}}
/* certs */
.certs{{display:grid;grid-template-columns:repeat(2,1fr);gap:0;background:#fff;border:1px solid var(--line);border-radius:22px;overflow:hidden}}
.cert{{display:flex;gap:16px;padding:20px 22px;border-bottom:1px solid var(--line)}}.cert:nth-child(odd){{border-right:1px solid var(--line)}}
.cert.has{{font:inherit;color:inherit;text-align:left;background:none;border:0;border-bottom:1px solid var(--line);cursor:pointer;width:100%;transition:background .2s}}.cert.has:nth-child(odd){{border-right:1px solid var(--line)}}.cert:last-child:nth-child(odd){{grid-column:1/-1;border-right:0;border-bottom:0}}.cert.has:hover{{background:color-mix(in srgb,var(--ac) 6%,transparent)}}
.th{{position:relative;flex:0 0 112px;height:80px;border-radius:8px;overflow:hidden;box-shadow:0 6px 16px rgba(0,0,0,.14);background:#eee}}.th img{{width:100%;height:100%;object-fit:cover}}
.th i{{position:absolute;inset:auto 0 0 0;background:rgba(0,0,0,.55);color:#fff;font:600 11px Inter;font-style:normal;text-align:center;padding:3px 0}}
.ct2{{display:block}}.vw{{margin-top:6px!important;font-size:13px!important;font-weight:600;color:var(--ac)!important}}
.lb{{position:fixed;inset:0;z-index:99;background:rgba(10,10,10,.86);display:none;align-items:center;justify-content:center;padding:24px;flex-direction:column;gap:14px}}.lb.on{{display:flex}}
.lb img{{max-width:min(1100px,100%);max-height:80vh;width:auto;height:auto;border-radius:8px;box-shadow:0 30px 80px rgba(0,0,0,.5);background:#fff}}
.lb p{{color:#fff;margin:0;font-size:14px;text-align:center}}.lb button{{position:absolute;top:16px;right:16px;width:44px;height:44px;border-radius:50%;border:0;background:#fff;font-size:22px;cursor:pointer}}
.cb{{flex:0 0 56px;height:56px;border-radius:10px;color:#fff;display:grid;place-items:center;font:700 13px Inter;text-align:center;line-height:1.1;padding:4px}}
.cert b{{display:block;font-size:15.5px;line-height:1.35}}.cert p{{margin:2px 0 0;font-size:13.5px;color:var(--mut)}}
.cx{{font-size:12.5px!important}}.bl{{filter:blur(5px);user-select:none;background:#ddd;border-radius:4px;padding:0 6px;color:#555}}
.fq{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:40px}}
details{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:0 20px}}
summary{{cursor:pointer;padding:16px 0;font-weight:600;list-style:none;display:flex;justify-content:space-between;gap:12px}}summary::-webkit-details-marker{{display:none}}
summary:after{{content:"+";color:var(--ac);font-size:20px;line-height:1}}details[open] summary:after{{content:"−"}}details p{{margin:0 0 16px;color:#444;font-size:15px}}
.cta{{background:linear-gradient(135deg,var(--dk),var(--dk2));color:#fff;border-radius:32px;display:block;overflow:hidden;position:relative}}
.cta .tx{{padding:56px;position:relative}}.cta .k{{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--ac2)}}
.cta h2{{margin:10px 0 22px}}.cb2{{display:flex;flex-wrap:wrap;gap:10px}}
.soc{{display:flex;flex-wrap:wrap;gap:14px;margin-top:18px;font-size:14px}}.soc a{{color:rgba(255,255,255,.75)}}
.cta:before{{content:"";position:absolute;right:40px;top:-80px;width:360px;height:360px;border-radius:50%;background:radial-gradient(var(--ac2),transparent 65%);opacity:.25}}
footer{{padding:28px 0 46px;font-size:13px;color:var(--mut)}}footer .w{{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}}
.rv{{opacity:0;transform:translateY(24px);transition:opacity .8s,transform .8s}}.rv.in{{opacity:1;transform:none}}
@media (max-width:960px){{.pill{{display:none}}.hg{{grid-template-columns:1fr}}.chain{{grid-template-columns:1fr}}.arw{{width:auto;height:46px}}.arw:before{{left:50%;right:auto;top:0;bottom:0;width:2px;height:auto;background:repeating-linear-gradient(180deg,var(--ac) 0 6px,transparent 6px 12px)}}.arw i{{transform:rotate(90deg)}}
.cases{{grid-template-columns:1fr 1fr}}.works{{grid-template-columns:1fr 1fr}}.nums{{grid-template-columns:1fr 1fr}}.tl{{grid-template-columns:1fr 1fr;row-gap:26px}}.tl:before{{display:none}}.photo{{max-width:420px;width:100%;margin:0 auto}}.st.a{{left:12px;bottom:14px}}.st.b{{right:12px;top:auto;bottom:14px}}.st{{padding:10px 14px}}.st b{{font-size:24px}}.cta .tx{{padding:40px 26px}}}}
@media (max-width:600px){{.w{{padding-inline:18px}}.brand small{{display:none}}.nav .btn{{padding:10px 14px;font-size:14px}}.cases,.works,.certs,.fq{{grid-template-columns:1fr}}.cert:nth-child(odd),.cert.has:nth-child(odd){{border-right:0}}.th{{flex-basis:92px;height:66px}}.lead{{font-size:18px}}section{{padding:60px 0}}.ask form{{flex-direction:column}}.tl{{grid-template-columns:1fr}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}h1 span,.rv{{opacity:1;transform:none}}.fund i{{width:52px}}.chk b{{transform:none}}}}
</style>
</head>
<body>
<header class="nav"><div class="w">
<a class="brand" href="{homeurl}">{brand}<small>Profil</small></a>
<nav class="pill" aria-label="Bagian halaman"><a href="#nilai">Nilai Tambah</a><a href="#kasus">Kasus</a><a href="#jejak">Rekam Jejak</a><a href="#sertifikasi">Sertifikasi</a></nav>
<a class="btn wa" href="{chat}" target="_blank" rel="noopener" data-pf="nav">Chat Ananta, CPA</a>
</div></header>
<main>
<div class="hero w" id="profil">
<div class="eye">{eyebrow}</div>
<h1><span>Lancar</span> <span>Audit.</span><br><span>Cair</span> <span><em>Pendanaan.</em></span></h1>
<p class="nm sf">{full}</p>
<div class="rule"></div>
<div class="hg">
<div>
<p class="lead">{intro}</p>
<div class="badges">{badges}</div>
<div class="ask">
<label for="q">Punya pertanyaan? Tulis di sini, terkirim ke WhatsApp.</label>
<form id="askf"><input id="q" name="q" placeholder="Contoh: LK kami belum pernah diaudit" autocomplete="off"><button type="submit">Kirim</button></form>
<div class="chips">{chips}</div>
</div>
</div>
<div class="photo rv"><img src="{img}ananta-w-sasongko-profil.webp" alt="Dr. (C) Ananta W. Sasongko, CPA" width="640" height="800" fetchpriority="high">
<div class="st a"><b>Rp1,1 T</b><small>Pendanaan cair</small></div>
<div class="st b"><b>Ratusan</b><small>Klien audit WTP/WTM</small></div></div>
</div>
</div>
<div class="mq" aria-label="Sektor yang pernah didampingi"><div>{marquee}</div></div>

<section id="nilai"><div class="w">
<h2 class="rv">Nilai tambah pendampingan audit:<br><em>pencairan pendanaan.</em></h2>
<div class="chain rv">
<div class="node"><span class="k">Didampingi</span><span class="big">Audit</span><p>Data dirapikan sampai siap diaudit KAP independen.</p><ul class="chk">{checks}</ul></div>
<div class="arw"><i>→</i></div>
<div class="node"><div class="seal">WTM</div><span class="k">Hasil</span><span class="big">Ratusan</span><p>Klien dengan laporan audit terbit WTP/WTM.</p><div class="doc"><i></i><i></i><i></i><i class="s"></i><i></i><i class="s"></i><span>Opini Tanpa Modifikasian</span></div></div>
<div class="arw"><i>→</i></div>
<div class="node v"><span class="k">Nilai tambah</span><span class="big">Rp1,1 T</span><p>Pendanaan cair, karena DD bank dan investor lancar.</p><ul class="fund">{funders}</ul></div>
</div>
<p class="note">Opini audit diberikan KAP yang independen. Angka kumulatif pembiayaan yang didampingi.</p>
</div></section>

<section id="kasus" style="padding-top:10px"><div class="w">
<h2 class="rv">Kasus yang <em>Cair</em></h2>
<div class="cases">{cases}</div>
<div class="works">{works}</div>
</div></section>

<section class="dark" id="jejak"><div class="w">
<h2 class="rv">Rekam <em>Jejak</em></h2>
<div class="nums rv"><div><b data-n="1.1" data-p="Rp" data-s=" T">Rp1,1 T</b><p>Pendanaan cair</p></div><div><b>Ratusan</b><p>Klien audit WTP/WTM</p></div><div><b data-n="15" data-s="+">15+</b><p>Tahun pengalaman</p></div><div><b data-n="9">9</b><p>Sertifikasi dan gelar</p></div></div>
<ol class="tl rv">{tl}</ol>
</div></section>

<section id="sertifikasi"><div class="w">
<h2 class="rv">Lisensi dan <em>Sertifikasi</em></h2>
<div class="certs rv">{certs}</div>
<div class="fq rv">{fq}</div>
</div></section>

<section style="padding-top:0;padding-bottom:36px" id="kontak"><div class="w"><div class="cta rv">
<div class="tx"><span class="k">Audit · Kredit bank · Investor · IPO</span><h2>Siap diaudit,<br>lalu dana cair?</h2>
<div class="cb2"><a class="btn wa" href="{chat}" target="_blank" rel="noopener" data-pf="cta">Chat Ananta, CPA</a><a class="btn gh" href="{mail}" data-pf="mail">Kirim Email</a></div>
<div class="soc"><a href="https://www.linkedin.com/in/anantawsasongko/" target="_blank" rel="noopener me">LinkedIn</a><a href="https://scholar.google.com/citations?user=duZVuXUAAAAJ" target="_blank" rel="noopener me">Google Scholar</a><a href="https://www.researchgate.net/profile/Ananta-Wahyu-Sasongko" target="_blank" rel="noopener me">ResearchGate</a><a href="{cv}" target="_blank" rel="noopener" data-pf="cv">Minta CV</a></div></div>
</div></div></section>
</main>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Sertifikat"><button type="button" aria-label="Tutup">×</button><img alt=""><p></p></div>
<footer><div class="w"><span>{full}</span><span>{other} · <a href="{homeurl}">{home}</a> · © FA Indonesia, since 2016</span></div></footer>
<script>
{{
const f=document.getElementById('askf');f.addEventListener('submit',e=>{{e.preventDefault();const q=document.getElementById('q').value.trim()||'saya mau konsultasi.';location.href='https://wa.me/__WA__?text='+encodeURIComponent('Halo Pak Ananta, '+q+' (dari {tag})');}});
const run=el=>el.querySelectorAll('[data-n]').forEach(b=>{{const n=+b.dataset.n,p=b.dataset.p||'',s=b.dataset.s||'',dec=n%1?1:0;let t0=null;const st=t=>{{t0=t0||t;const k=Math.min((t-t0)/1500,1),v=n*(1-Math.pow(1-k,3));b.textContent=p+v.toFixed(dec).replace('.',',')+(k==1?s:'');if(k<1)requestAnimationFrame(st);}};requestAnimationFrame(st);}});
const lb=document.getElementById('lb'),li=lb.querySelector('img'),lp=lb.querySelector('p');
document.querySelectorAll('.cert.has').forEach(b=>b.addEventListener('click',()=>{{li.src=b.dataset.img;li.alt=b.dataset.cap;lp.textContent=b.dataset.cap;lb.classList.add('on');document.body.style.overflow='hidden';if(window.gtag)gtag('event','view_item',{{item_name:'sertifikat '+b.getAttribute('aria-label')}});}}));
const cl=()=>{{lb.classList.remove('on');document.body.style.overflow='';}};lb.addEventListener('click',e=>{{if(e.target!==li)cl();}});addEventListener('keydown',e=>{{if(e.key==='Escape')cl();}});
const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');run(e.target);io.unobserve(e.target);}}}}),{{threshold:.15}}):null;
document.querySelectorAll('.rv').forEach(el=>io?io.observe(el):el.classList.add('in'));
const ls=document.querySelectorAll('.pill a');addEventListener('scroll',()=>{{const y=scrollY+130;ls.forEach(a=>{{const s=document.querySelector(a.getAttribute('href'));a.classList.toggle('on',!!s&&s.offsetTop<=y&&s.offsetTop+s.offsetHeight>y);}});}},{{passive:true}});
document.addEventListener('click',e=>{{const a=e.target.closest('[data-pf]');if(a&&window.gtag)gtag('event','generate_lead',{{method:'profil_'+a.dataset.pf}});}});
}}
</script>
</body>
</html>
'''.replace("__WA__", WA)

def images(dst, key):
    os.makedirs(dst, exist_ok=True)
    for src, name, size in [("out/faindonesia/img/ananta-w-sasongko-fcfo-green.jpg", "ananta-w-sasongko-profil.webp", (640, 800))]:
        im = Image.open(os.path.join(ROOT, src)); im = im.convert("RGBA" if im.mode == "RGBA" else "RGB"); im.thumbnail(size)
        im.save(os.path.join(dst, name), "WEBP", quality=84)
    sd = os.path.join(ROOT, "shared/ananta/sertifikat")
    for f in sorted(os.listdir(sd)):
        if not f.endswith(".webp"): continue
        shutil.copy(os.path.join(sd, f), os.path.join(dst, f))
        t = Image.open(os.path.join(sd, f)).convert("RGB"); t.thumbnail((360, 360))
        t.save(os.path.join(dst, f.replace(".webp", "-th.webp")), "WEBP", quality=78)
    for old in ("buku-audit.webp", "ananta-w-sasongko-kursi.webp"):
        if os.path.exists(os.path.join(dst, old)): os.remove(os.path.join(dst, old))
    if key == "fa": shutil.copy(os.path.join(ROOT, "out/faindonesia/img/brand/wm-dark.png"), os.path.join(dst, "wm-dark.png"))

HERO = [  # (file, anchor pattern) tombol Chat Ananta paling atas di beranda tiap situs -> halaman profil
 ("out/faindonesia/index.html", r'<a class="btn red" data-i18n="k10" href="[^"]*"[^>]*>'),
 ("FA-Indonesia_Website_SIAP-UPLOAD-v58/index.html", r'<a class="btn red" data-i18n="k10" href="[^"]*"[^>]*>'),
 ("out/cariakuntan/index.html", r'<a class="rx-link" href="(?:https://wa\.me/[^"]*|/ananta-w-sasongko/)"[^>]*>(?=Chat Ananta, CPA</a>)'),
]
US_WA = "https://wa.me/6282245260121?text=Halo%20Pak%20Ananta%2C%20saya%20baca%20PSAK%20dan%20SAK%20terbaru%20di%20updatesak.com.%20Mau%20tanya%3A%20"
US_LINK = ('<a class="us-pf30" href="/ananta-w-sasongko/" data-pf="hero-profil">Chat Ananta, CPA</a>'
           '<style id="us-pf30">.us-pf30{display:inline-block;margin-top:18px;font-weight:600;font-size:.95rem;color:#fff;text-decoration:underline;text-underline-offset:5px}.us-pf30:hover{opacity:.85}</style>')
NEW = {"k10": '<a class="btn red" data-i18n="k10" href="/ananta-w-sasongko/" data-pf="hero-profil">',
       "rx-link": '<a class="rx-link" href="/ananta-w-sasongko/" data-pf="hero-profil">',
       "btn-sm": '<a class="btn btn-sm" href="/ananta-w-sasongko/" data-pf="hero-profil">'}

def hero_links():
    import re
    for f, pat in HERO:
        fp = os.path.join(ROOT, f)
        if not os.path.exists(fp): continue
        s = open(fp).read()
        key = "k10" if "k10" in pat else ("rx-link" if "rx-link" in pat else "btn-sm")
        s2, n = re.subn(pat, NEW[key], s, count=1)
        if s2 != s: open(fp, "w").write(s2)
        print("hero", f, n)
    # US: tombol header kembali ke WA, link profil masuk ke hero (Bos 30 Nov: "Kasih lah di US ada hero nya")
    fp = os.path.join(ROOT, "out/updatesak/index.html")
    if os.path.exists(fp):
        s = open(fp).read(); o = s
        s = s.replace('<a class="btn btn-sm" href="/ananta-w-sasongko/" data-pf="hero-profil">Chat Ananta, CPA</a>',
                      '<a class="btn btn-sm" href="%s" rel="noopener" target="_blank">Chat Ananta, CPA</a>' % US_WA)
        if 'class="us-pf30"' not in s:
            s = s.replace('Cek PSAK 118</div>\n<!--/us-hero12-->', 'Cek PSAK 118</div>\n' + US_LINK + '\n<!--/us-hero12-->', 1)
        if s != o: open(fp, "w").write(s)
        print("hero US", 'class="us-pf30"' in s, US_WA in s)

def main():
    if "--draft" in sys.argv:
        d = sys.argv[sys.argv.index("--draft") + 1]
        images(os.path.join(d, "img"), "fa")
        for k in SITES:
            os.makedirs(os.path.join(d, k), exist_ok=True)
            open(os.path.join(d, k, "index.html"), "w").write(build(k, "../img/", draft=True))
        open(os.path.join(d, "index.html"), "w").write(build("fa", "img/", draft=True))
        return
    for k, S in SITES.items():
        base = os.path.join(ROOT, S["out"])
        images(os.path.join(base, "img", "profil"), k)
        html = build(k, "/img/profil/")
        for d in [base] + ([os.path.join(ROOT, S["src"])] if S["src"] else []):
            p = os.path.join(d, "ananta-w-sasongko"); os.makedirs(p, exist_ok=True)
            open(os.path.join(p, "index.html"), "w").write(html)
        sm = os.path.join(base, "sitemap.xml")
        if os.path.exists(sm):
            s = open(sm).read(); u = "https://%s/ananta-w-sasongko/" % S["domain"]
            if u not in s:
                s = s.replace("</urlset>", "<url><loc>%s</loc><lastmod>2026-11-30</lastmod></url>\n</urlset>" % u); open(sm, "w").write(s)
        print("ok", k)
    hero_links()

if __name__ == "__main__":
    main()
