#!/usr/bin/env python3
"""Halaman profil Dr. (C) Ananta W. Sasongko, CPA (30 Nov 2026).
Satu desain, tiga versi (FA, CA, US) dengan sudut dan warna masing-masing.
Tanpa tab menu; ditemukan lewat Google (title, JSON-LD Person, sitemap, footer link).
Pakai: python3 profil_ananta_20261130.py [--draft DIR]  (idempoten)
"""
import os, sys, json, shutil, urllib.parse, re
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
WA = "6282245260121"
EMAIL = "ananta@faindonesia.co.id"
PERSON_ID = "https://faindonesia.co.id/ananta-w-sasongko/#person"
FULL = "Dr. (C) Ananta W. Sasongko, S.E., M.S.A., Ak., CPA, CTT, FMVA, FPAP"

SITES = {
 "fa": dict(domain="faindonesia.co.id", out="out/faindonesia", src="FA-Indonesia_Website_SIAP-UPLOAD-v58",
   home="FA Indonesia", logo="/img/brand/wm-dark.png",
   accent="#A97C0E", accent2="#E9B949", dark="#101010", dark2="#1d1a14", bg="#F3F1EC",
   title="Dr. (C) Ananta W. Sasongko, CPA | Big 4, Audit, Pendanaan",
   desc="Profil Dr. (C) Ananta W. Sasongko, CPA: berlatar audit Big 4, kandidat doktor akuntansi, mendampingi perusahaan dari siap diaudit sampai mendapat pendanaan.",
   eyebrow="Sekarang · Group CFO dan Direktur di Perusahaan Pre IPO · Managing Partner FA Indonesia",
   intro="Saya <b>Ananta</b>. Memulai karier di audit dan assurance <b>Big 4</b>, lalu menjadi direktur keuangan dan group CFO di rumah sakit dan perusahaan, dari Indonesia sampai Singapura. Kini tersertifikasi <b>CPA</b> dan <b>kandidat doktor</b> akuntansi. Pekerjaannya tetap sama: laporan keuangan yang siap diaudit, lalu dibawa sampai menghasilkan pendanaan dari bank atau investor.",
   src_tag="profil FA Indonesia"),
 "ca": dict(domain="cariakuntan.com", out="out/cariakuntan", src=None,
   home="CariAkuntan", logo=None,
   accent="#1F5BFF", accent2="#7FA2FF", dark="#0B1F33", dark2="#10294a", bg="#F1F3F7",
   title="Dr. (C) Ananta W. Sasongko, CPA | Konsultan CariAkuntan",
   desc="Kenali konsultan di balik CariAkuntan: Dr. (C) Ananta W. Sasongko, CPA, berlatar audit Big 4, membantu memilih KAP dan KJA rekanan sampai pendanaan.",
   eyebrow="Konsultan CariAkuntan · CPA · Kandidat Doktor Akuntansi",
   intro="Saya <b>Ananta</b>, konsultan di balik CariAkuntan. Berlatar audit dan assurance <b>Big 4</b>, tersertifikasi <b>CPA</b>, dan <b>kandidat doktor</b> akuntansi. Memilih kantor akuntan yang tepat hanya awal: tujuannya laporan keuangan yang siap diaudit kantor independen, lalu dipakai untuk mendapat kredit bank atau investor.",
   src_tag="profil CariAkuntan"),
 "us": dict(domain="updatesak.com", out="out/updatesak", src=None,
   home="UpdateSAK", logo=None,
   accent="#0E8A82", accent2="#4FD1C5", dark="#0E2A24", dark2="#123830", bg="#F1F4F2",
   title="Dr. (C) Ananta W. Sasongko, CPA | Peninjau Materi UpdateSAK",
   desc="Peninjau materi UpdateSAK: Dr. (C) Ananta W. Sasongko, CPA, berlatar audit Big 4, kandidat doktor akuntansi, penulis buku audit, praktisi pendanaan perusahaan.",
   eyebrow="Peninjau Materi UpdateSAK · Penulis Buku Audit · Kandidat Doktor Akuntansi",
   intro="Saya <b>Ananta</b>, peninjau materi di UpdateSAK. Belajar standar dari meja audit <b>Big 4</b>, lalu memakainya sebagai direktur keuangan dan group CFO. Kini tersertifikasi <b>CPA</b> dan <b>kandidat doktor</b> akuntansi. Standar akuntansi yang diterapkan dengan benar membuat audit lancar, dan laporan yang lancar diaudit lebih mudah didanai.",
   src_tag="profil UpdateSAK"),
}

def wa(text, tag):
    return "https://wa.me/%s?text=%s" % (WA, urllib.parse.quote("Halo Pak Ananta, " + text + " (dari " + tag + ")"))

FA = "https://faindonesia.co.id"
CASES = [
 ("01", "Holding Rumah Sakit", "Akuisisi tiga rumah sakit di Jawa Tengah, lalu ekspansinya dibiayai bank dan investor",
  [("3 RS", "diakuisisi end to end"), ("Kelas D ke B", "lintas kelas rumah sakit"), ("Bank + investor", "pendanaan ekspansi")], FA + "/pendanaan-rumah-sakit/"),
 ("02", "Perbankan", "Laporan keuangan yang dibaca analis kredit dengan tenang, sampai kredit sindikasi",
  [("4 jenis bank", "BUMN, syariah, swasta, BPD"), ("Sindikasi", "kredit bersama beberapa bank"), ("Kovenan", "DSCR dan DER terjaga")], FA + "/cfo-paruh-waktu/"),
 ("03", "Calon Emiten", "Perusahaan swasta nasional dibawa ke standar perusahaan terbuka menuju IPO",
  [("PSAK 115", "pengakuan pendapatan"), ("GCG", "organ perseroan dan komite"), ("Data room", "financial model siap investor")], FA + "/cfo-direktur-keuangan-ipo/"),
 ("04", "BPR dan Usaha Menengah", "Dari laporan keuangan pertama yang siap diaudit sampai kredit pertama cair",
  [("5 BPR", "di Jawa Tengah"), ("Sejak 2016", "klien FA Indonesia"), ("SAK EMKM", "sampai SAK EP")], FA + "/jasa-audit-laporan-keuangan/"),
]
WORKS = [
 ("Buku", "Audit untuk Auditee UMKM", "Panduan menghadapi audit dari sisi perusahaan, ditulis bersama tim. Juga penulis Prosedur Audit Substantif Primer (2024).", FA + "/buku/"),
 ("Aplikasi", "FA Jupiter", "Merapikan laporan keuangan sampai siap diaudit, dari data yang berantakan.", FA + "/apps/jupiter/"),
 ("Aplikasi", "FA Saturn", "Alur dan kertas kerja audit berstandar KAP.", FA + "/apps/saturn/"),
 ("Aplikasi", "FA Venus", "Akuntansi manajemen, valuasi, dan kesiapan pendanaan.", FA + "/apps/venus/"),
 ("Rumah Sakit", "Konsultan Keuangan RS", "Unit cost, klaim BPJS, kredit dan pendanaan rumah sakit.", FA + "/konsultan-rumah-sakit/"),
 ("PT PMA", "Fractional CFO", "CFO paruh waktu untuk PT PMA di Bali, NTB, dan NTT.", FA + "/fractional-cfo-pt-pma-bali/"),
 ("Tata Kelola", "Komite Audit dan Komisaris", "Latar CPA dan audit untuk kebutuhan komite audit perusahaan terbuka.", FA + "/komite-audit-komisaris-independen/"),
 ("Riset", "Kandidat Doktor Akuntansi", "Artikel ilmiah dan disertasi di bidang akuntansi.", "https://scholar.google.com/citations?user=duZVuXUAAAAJ"),
]
TIMELINE = [
 ("Awal karier", "Audit dan assurance di Big 4", "Belajar membaca laporan keuangan dari sisi auditor."),
 ("Direksi", "Direktur Keuangan dan Group CFO", "Rumah sakit butik sampai holding rumah sakit dan perusahaan, Indonesia sampai Singapura."),
 ("2016", "FA Indonesia", "Klien pertama, lalu laporan tahunan, sistem akuntansi, dan pendanaan."),
 ("2024", "Penulis buku audit", "Prosedur Audit Substantif Primer."),
 ("2026", "CPA (IAPI), FMVA, FPAP", "Lulus ujian CPA Institut Akuntan Publik Indonesia, Agustus 2026."),
 ("Sekarang", "Group CFO dan Direktur di Perusahaan Pre IPO", "Sambil menyelesaikan program doktor akuntansi."),
]
CREDS = [
 ("Certified Public Accountant (CPA)", "Institut Akuntan Publik Indonesia (IAPI)", "2026"),
 ("Financial Modeling & Valuation Analyst (FMVA)", "Corporate Finance Institute (CFI)", "2026"),
 ("Financial Planning & Analysis Professional (FPAP)", "Corporate Finance Institute (CFI)", "2026"),
 ("Certified Tax Technician (CTT)", "Asosiasi Teknisi Perpajakan Indonesia (ATPI)", "2025"),
 ("Akuntan (Ak.), S.E., M.S.A.", "Pendidikan akuntansi", ""),
 ("Kandidat Doktor Ilmu Akuntansi", "Program doktor", "berjalan"),
]
FAQ_BASE = [
 ("Siapa Ananta W. Sasongko?", "Dr. (C) Ananta W. Sasongko, CPA adalah akuntan berlatar audit Big 4, mantan direktur keuangan dan group CFO, Managing Partner FA Indonesia, dan kandidat doktor akuntansi."),
 ("Apakah Ananta W. Sasongko pernah bekerja di Big 4?", "Ya. Kariernya dimulai di audit dan assurance salah satu kantor akuntan Big 4 sebelum menjabat direktur keuangan dan group CFO."),
 ("Apakah Ananta W. Sasongko sudah CPA?", "Ya. Lulus ujian Certified Public Accountant (CPA) Institut Akuntan Publik Indonesia (IAPI) pada Agustus 2026, dan memegang FMVA serta FPAP dari Corporate Finance Institute."),
 ("Apakah bisa didampingi sampai pendanaan, bukan hanya audit?", "Bisa. Perusahaan didampingi sampai laporan keuangannya siap diaudit oleh KAP yang independen, lalu laporan itu dipakai untuk pengajuan kredit bank, investor, atau persiapan IPO."),
]
FAQ_SITE = {
 "fa": ("Apakah menerima penugasan Komisaris atau Komite Audit?", "Ya. Silakan hubungi lewat WhatsApp atau email di halaman ini untuk diskusi awal."),
 "ca": ("Kantor apa saja yang bisa dipilih lewat CariAkuntan?", "Konsultasi untuk memilih kantor, audit oleh KAP DHN & Rekan yang terdaftar OJK, dan penyusunan laporan keuangan oleh KJA Farhani K.N."),
 "us": ("Apa peran Ananta W. Sasongko di UpdateSAK?", "Meninjau materi standar akuntansi dan standar audit di UpdateSAK supaya tetap sesuai penerapan di lapangan."),
}
SECTORS = ["Rumah Sakit", "Holding RS", "Klinik", "BPR dan BPRS", "Manufaktur", "Kontraktor", "PT PMA", "Distributor", "Yayasan Pendidikan", "Kargo dan Logistik", "Peternakan", "Calon Emiten"]

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def build(key, imgbase, draft=False):
    S = SITES[key]; tag = S["src_tag"]; url = "https://%s/ananta-w-sasongko/" % S["domain"]
    faq = FAQ_BASE + [FAQ_SITE[key]]
    sameas = ["https://www.linkedin.com/in/anantawsasongko/", "https://scholar.google.com/citations?user=duZVuXUAAAAJ",
              "https://www.researchgate.net/profile/Ananta-Wahyu-Sasongko", "https://medium.com/@ananta.w.sasongko",
              "https://cariakuntan.com/ananta-w-sasongko/", "https://updatesak.com/ananta-w-sasongko/"]
    person = {"@type": "Person", "@id": PERSON_ID, "name": "Ananta W. Sasongko", "honorificPrefix": "Dr. (C)",
      "honorificSuffix": "S.E., M.S.A., Ak., CPA, CTT, FMVA, FPAP",
      "alternateName": ["Ananta Wahyu Sasongko", "Dr. (C) Ananta W. Sasongko, CPA", FULL, "Ananta Sasongko"],
      "givenName": "Ananta", "additionalName": "Wahyu", "familyName": "Sasongko",
      "url": "https://faindonesia.co.id/ananta-w-sasongko/", "image": "https://faindonesia.co.id/img/profil/ananta-w-sasongko-profil.webp",
      "jobTitle": ["Group CFO", "Direktur Keuangan", "Managing Partner, FA Indonesia"],
      "worksFor": {"@type": "Organization", "@id": "https://faindonesia.co.id/#org", "name": "FA Indonesia", "url": "https://faindonesia.co.id/"},
      "email": EMAIL, "address": {"@type": "PostalAddress", "addressLocality": "Malang", "addressRegion": "Jawa Timur", "addressCountry": "ID"},
      "description": "Akuntan berlatar audit Big 4, CPA, kandidat doktor akuntansi, mendampingi perusahaan dari siap diaudit sampai mendapat pendanaan.",
      "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": c[0], "credentialCategory": "Professional certification",
                         "recognizedBy": {"@type": "Organization", "name": c[1]}} for c in CREDS[:4]],
      "knowsAbout": ["Audit laporan keuangan", "Pendampingan audit", "Penyusunan laporan keuangan", "Pendanaan perusahaan", "Kredit bank",
                     "Kredit sindikasi", "Investor dan private equity", "Persiapan IPO", "Merger dan akuisisi rumah sakit", "Keuangan rumah sakit",
                     "PSAK", "Standar audit", "Komite audit", "Financial modeling"],
      "knowsLanguage": ["id", "en"], "sameAs": [s for s in sameas if not s.startswith(url)]}
    person["hasCredential"][0]["identifier"] = "000719-PCPA-VIII/2026"
    graph = [{"@type": "ProfilePage", "@id": url, "url": url, "name": S["title"], "inLanguage": "id",
              "mainEntity": {"@id": PERSON_ID}, "dateModified": "2026-11-30T09:00:00+07:00",
              "isPartOf": {"@type": "WebSite", "url": "https://%s/" % S["domain"], "name": S["home"]}}]
    graph.append(person if key == "fa" else {"@type": "Person", "@id": PERSON_ID, "name": "Ananta W. Sasongko",
                 "url": "https://faindonesia.co.id/ananta-w-sasongko/", "sameAs": [url]})
    graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)

    brand = ('<img src="%swm-dark.png" alt="FA Indonesia" width="120" height="30">' % imgbase) if key == "fa" else \
            '<span class="bn">%s</span>' % S["home"]
    chips = [("Perusahaan kami mau diaudit, mulai dari mana?", "perusahaan kami mau diaudit, mulai dari mana?"),
             ("Bisa dampingi pengajuan kredit bank?", "bisa dampingi pengajuan kredit bank?"),
             ("Kami cari investor, apa yang disiapkan?", "kami sedang cari investor, apa yang perlu disiapkan?")]
    chip_html = "".join('<a class="chip" href="%s" target="_blank" rel="noopener" data-pf="chip">%s</a>' % (wa(b, tag), esc(a)) for a, b in chips)
    cred_badges = "".join('<span>%s</span>' % b for b in ["Audit dan Assurance Big 4", "CPA (IAPI)", "Kandidat Doktor Akuntansi", "FMVA · FPAP · CTT"])
    marquee = "".join('<span>%s</span><i>✦</i>' % s for s in SECTORS)
    cases = ""
    for n, lab, h, ms, href in CASES:
        m = "".join('<div><b>%s</b><small>%s</small></div>' % (esc(a), esc(b)) for a, b in ms)
        cases += '<a class="case" href="%s"><div class="ct"><span>Kasus %s</span><span>%s</span></div><h3>%s</h3><div class="cm">%s</div><span class="more">Lihat layanannya →</span></a>' % (href, n, esc(lab), esc(h), m)
    works = ""
    for i, (lab, t, d, href) in enumerate(WORKS):
        cover = '<img src="%sbuku-audit.webp" alt="Buku Audit untuk Auditee UMKM" width="72" height="115" loading="lazy">' % imgbase if i == 0 else '<div class="ic">%s</div>' % ("ABCDEFGH"[i] if False else ["", "J", "S", "V", "RS", "CFO", "KA", "Dr"][i])
        ext = ' target="_blank" rel="noopener"' if href.startswith("https://scholar") else ""
        works += '<a class="work" href="%s"%s>%s<div><span class="wl">%s</span><b>%s</b><p>%s</p></div></a>' % (href, ext, cover, esc(lab), esc(t), esc(d))
    tl = "".join('<li><span class="ty">%s</span><div><b>%s</b><p>%s</p></div></li>' % (esc(a), esc(b), esc(c)) for a, b, c in TIMELINE)
    cr = "".join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (esc(a), esc(b), esc(c)) for a, b, c in CREDS)
    fq = "".join('<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in faq)
    other = {"fa": [("CariAkuntan", "https://cariakuntan.com/ananta-w-sasongko/"), ("UpdateSAK", "https://updatesak.com/ananta-w-sasongko/")],
             "ca": [("FA Indonesia", "https://faindonesia.co.id/ananta-w-sasongko/"), ("UpdateSAK", "https://updatesak.com/ananta-w-sasongko/")],
             "us": [("FA Indonesia", "https://faindonesia.co.id/ananta-w-sasongko/"), ("CariAkuntan", "https://cariakuntan.com/ananta-w-sasongko/")]}[key]
    other_html = " · ".join('<a href="%s">Profil di %s</a>' % (u, n) for n, u in other)
    flow = [("01", "Rapi", "Laporan keuangan disusun sesuai SAK, data dirapikan, rekonsiliasi tuntas."),
            ("02", "Siap Diaudit", "Didampingi sampai audit oleh KAP yang independen. Opini tetap milik auditor."),
            ("03", "Cair", "Laporan yang sama dipakai untuk kredit bank, sindikasi, investor, atau IPO.")]
    flow_html = "".join('<div class="fs"><span>%s</span><b>%s</b><p>%s</p></div>' % x for x in flow)
    cv = wa("boleh minta CV lengkap Bapak?", tag)
    chat = wa("saya mau konsultasi.", tag)
    mail = "mailto:%s?subject=%s" % (EMAIL, urllib.parse.quote("Konsultasi dari " + tag))

    return TEMPLATE.format(**dict(S, url=url, ld=ld, brand=brand, img=imgbase, chips=chip_html, creds=cred_badges, marquee=marquee * 2,
        cases=cases, works=works, tl=tl, cr=cr, fq=fq, other=other_html, flow=flow_html, cv=cv, chat=chat, mail=mail, full=FULL,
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
<meta property="profile:first_name" content="Ananta"><meta property="profile:last_name" content="Sasongko">
<meta name="twitter:card" content="summary_large_image">
<meta name="author" content="Ananta W. Sasongko">
<link rel="icon" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script>
<style>
:root{{--bg:{bg};--ink:#141414;--mut:#5f5f5f;--line:#d9d6cf;--ac:{accent};--ac2:{accent2};--dk:{dark};--dk2:{dark2};--card:#fff}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}img{{max-width:100%;display:block}}
.w{{max-width:1120px;margin:0 auto;padding:0 24px}}
.serif{{font-family:Newsreader,Georgia,serif}}
/* nav */
.nav{{position:sticky;top:0;z-index:20;backdrop-filter:blur(10px);background:color-mix(in srgb,var(--bg) 86%,transparent);border-bottom:1px solid transparent}}
.nav .w{{display:flex;align-items:center;justify-content:space-between;gap:16px;height:72px}}
.brand{{display:flex;align-items:center;gap:12px;text-decoration:none}}.brand img{{height:26px;width:auto}}
.bn{{font-weight:700;letter-spacing:-.02em;font-size:19px}}
.brand small{{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--mut);border-left:1px solid var(--line);padding-left:12px}}
.pill{{display:flex;gap:2px;background:#fff;border:1px solid var(--line);border-radius:99px;padding:4px}}
.pill a{{text-decoration:none;font-size:14px;padding:7px 16px;border-radius:99px;color:#333}}
.pill a:hover,.pill a.on{{background:var(--ink);color:#fff}}
.btn{{display:inline-flex;align-items:center;gap:8px;text-decoration:none;font-weight:600;font-size:15px;border-radius:99px;padding:12px 22px;background:var(--ink);color:#fff;border:1px solid var(--ink);transition:transform .2s}}
.btn:hover{{transform:translateY(-2px)}}.btn.ghost{{background:transparent;color:inherit;border-color:currentColor}}
.btn.wa{{background:#1f9d55;border-color:#1f9d55}}
/* hero */
.hero{{padding-top:56px;padding-bottom:40px}}
.eye{{display:flex;align-items:center;gap:10px;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}}
.eye:before{{content:"";flex:0 0 8px;width:8px;height:8px;border-radius:50%;background:var(--ac);box-shadow:0 0 0 4px color-mix(in srgb,var(--ac) 22%,transparent);animation:pu 2s infinite}}
@keyframes pu{{50%{{box-shadow:0 0 0 8px transparent}}}}
h1{{font-family:Newsreader,Georgia,serif;font-weight:500;font-size:clamp(52px,9.4vw,124px);line-height:.95;letter-spacing:-.035em;margin:22px 0 0}}
h1 span{{display:inline-block;opacity:0;transform:translateY(24px);animation:up .8s cubic-bezier(.2,.7,.2,1) forwards}}
h1 span:nth-child(2){{animation-delay:.08s}}h1 span:nth-child(4){{animation-delay:.16s}}h1 span:nth-child(5){{animation-delay:.24s}}
h1 em{{font-style:italic;color:var(--ac)}}
@keyframes up{{to{{opacity:1;transform:none}}}}
.rule{{height:1px;background:var(--ink);margin:34px 0 40px;max-width:760px;transform-origin:left;animation:ln 1.2s .3s both}}
@keyframes ln{{from{{transform:scaleX(0)}}}}
.hg{{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:start}}
.lead{{font-size:20px;line-height:1.6;color:#4a4a4a;margin:0 0 22px}}.lead b{{color:var(--ink)}}
.badges{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:28px}}
.badges span{{font-size:13px;font-weight:600;padding:7px 13px;border-radius:99px;background:#fff;border:1px solid var(--line)}}
.badges span:first-child{{background:var(--ink);color:#fff;border-color:var(--ink)}}
.ask{{background:#fff;border:1px solid var(--line);border-radius:22px;padding:18px}}
.ask label{{display:block;font-size:13px;color:var(--mut);margin-bottom:10px}}
.ask form{{display:flex;gap:8px}}.ask input{{flex:1;min-width:0;font:inherit;font-size:15px;border:1px solid var(--line);border-radius:99px;padding:11px 16px;background:var(--bg)}}
.ask button{{font:inherit;font-weight:600;border:0;border-radius:99px;padding:0 18px;background:#1f9d55;color:#fff;cursor:pointer}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}}
.chip{{font-size:13px;text-decoration:none;padding:6px 12px;border-radius:99px;border:1px solid var(--line);color:#333}}.chip:hover{{border-color:var(--ink)}}
.photo{{position:relative;background:linear-gradient(160deg,#fff,#e8e6e0);border-radius:28px;overflow:visible;aspect-ratio:4/5}}
.photo img{{position:absolute;inset:auto 0 0 0;margin:auto;height:96%;width:auto;left:50%;transform:translateX(-50%);border-radius:0 0 28px 28px}}
.stat{{position:absolute;left:-26px;bottom:44px;background:var(--dk);color:#fff;border-radius:18px;padding:16px 20px;box-shadow:0 18px 40px rgba(0,0,0,.25)}}
.stat b{{display:block;font:600 34px/1 Newsreader,Georgia,serif;letter-spacing:-.02em}}.stat small{{font-size:11px;letter-spacing:.12em;text-transform:uppercase;opacity:.75}}
.stat2{{position:absolute;right:-14px;top:30px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 14px;font-size:12px;font-weight:600}}
.stat2 i{{color:var(--ac);font-style:normal}}
/* marquee */
.mq{{border-block:1px solid var(--line);overflow:hidden;padding:18px 0;margin-top:30px;mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}}
.mq div{{display:flex;gap:28px;width:max-content;animation:mq 38s linear infinite;font:500 22px Newsreader,Georgia,serif;color:#444;white-space:nowrap}}
.mq i{{color:var(--ac);font-style:normal;font-size:14px;align-self:center}}
@keyframes mq{{to{{transform:translateX(-50%)}}}}
/* sections */
section{{padding:88px 0}}
.sh{{display:flex;justify-content:space-between;align-items:end;gap:24px;margin-bottom:40px}}
h2{{font:500 clamp(36px,5vw,60px)/1.02 Newsreader,Georgia,serif;letter-spacing:-.03em;margin:0}}
h2 em{{color:var(--ac)}}
.sh p{{max-width:380px;color:var(--mut);margin:0}}
.flow{{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border:1px solid var(--line);border-radius:24px;overflow:hidden;background:#fff;position:relative}}
.fs{{padding:28px;border-right:1px solid var(--line);position:relative}}.fs:last-child{{border-right:0;background:var(--dk);color:#fff}}
.fs span{{font-size:12px;letter-spacing:.12em;color:var(--ac);font-weight:700}}.fs:last-child span{{color:var(--ac2)}}
.fs b{{display:block;font:500 34px Newsreader,Georgia,serif;margin:8px 0 6px}}.fs p{{margin:0;font-size:15px;opacity:.8}}
.fs:not(:last-child):after{{content:"→";position:absolute;right:-14px;top:50%;width:28px;height:28px;margin-top:-14px;border-radius:50%;background:var(--ac);color:#fff;display:grid;place-items:center;z-index:2;font-size:14px}}
.bar{{height:4px;background:var(--line);border-radius:4px;margin-top:22px;overflow:hidden}}.bar i{{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--ac),var(--ac2));transition:width 2.2s ease}}.in .bar i{{width:100%}}
.cases{{display:grid;grid-template-columns:1fr 1fr;gap:18px}}
.case{{display:flex;flex-direction:column;text-decoration:none;background:#fff;border:1px solid var(--line);border-radius:24px;padding:28px;transition:transform .25s,box-shadow .25s}}
.case:hover{{transform:translateY(-4px);box-shadow:0 22px 50px rgba(0,0,0,.08)}}
.ct{{display:flex;justify-content:space-between;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}}
.case h3{{font:500 25px/1.2 Newsreader,Georgia,serif;margin:16px 0 22px;letter-spacing:-.01em}}
.cm{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;border-top:1px solid var(--line);padding-top:18px;margin-top:auto}}
.cm b{{display:block;font:600 21px/1.15 Newsreader,Georgia,serif;color:var(--ac)}}.cm small{{font-size:12.5px;color:var(--mut);line-height:1.35;display:block;margin-top:4px}}
.more{{margin-top:18px;font-size:14px;font-weight:600}}
.works{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}
.work{{display:flex;flex-direction:column;gap:14px;text-decoration:none;background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px;transition:border-color .2s,transform .2s}}
.work:hover{{border-color:var(--ink);transform:translateY(-3px)}}
.work img{{width:72px;height:auto;border-radius:6px;box-shadow:0 8px 18px rgba(0,0,0,.2)}}
.ic{{width:46px;height:46px;border-radius:12px;background:var(--dk);color:var(--ac2);display:grid;place-items:center;font:600 16px Newsreader,Georgia,serif}}
.wl{{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--ac);font-weight:700}}
.work b{{display:block;font-size:16px;margin:2px 0 4px}}.work p{{margin:0;font-size:14px;color:var(--mut);line-height:1.5}}
.dark{{background:var(--dk);color:#fff}}
.dark .sh p{{color:rgba(255,255,255,.65)}}
.nums{{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid rgba(255,255,255,.15);border-bottom:1px solid rgba(255,255,255,.15)}}
.nums div{{padding:30px 20px 30px 0}}.nums b{{display:block;font:500 clamp(44px,6vw,72px)/1 Newsreader,Georgia,serif;letter-spacing:-.03em;color:var(--ac2)}}
.nums p{{margin:10px 0 0;font-size:14px;color:rgba(255,255,255,.7)}}
.tl{{list-style:none;margin:48px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:0 28px}}
.tl li{{display:flex;gap:16px;padding:22px 0;border-bottom:1px solid rgba(255,255,255,.12)}}
.ty{{flex:0 0 92px;font-size:13px;font-weight:700;color:var(--ac2);letter-spacing:.04em;padding-top:2px}}
.tl b{{display:block;font-size:16px}}.tl p{{margin:4px 0 0;font-size:14px;color:rgba(255,255,255,.65)}}
.cg{{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:start}}
table{{width:100%;border-collapse:collapse;background:#fff;border-radius:18px;overflow:hidden;border:1px solid var(--line);font-size:14.5px}}
th,td{{text-align:left;padding:13px 16px;border-bottom:1px solid var(--line);vertical-align:top}}th{{background:var(--dk);color:#fff;font-weight:600;font-size:13px}}
td:first-child{{font-weight:600}}td:last-child{{color:var(--ac);font-weight:600;white-space:nowrap}}tr:last-child td{{border-bottom:0}}
details{{background:#fff;border:1px solid var(--line);border-radius:16px;padding:0 20px;margin-bottom:10px}}
summary{{cursor:pointer;padding:16px 0;font-weight:600;list-style:none;display:flex;justify-content:space-between;gap:12px}}summary::-webkit-details-marker{{display:none}}
summary:after{{content:"+";color:var(--ac);font-size:20px;line-height:1}}details[open] summary:after{{content:"–"}}
details p{{margin:0 0 18px;color:#444}}
.cta{{background:linear-gradient(135deg,var(--dk),var(--dk2));color:#fff;border-radius:32px;padding:64px 56px;display:grid;grid-template-columns:1.3fr 1fr;gap:40px;align-items:end;position:relative;overflow:hidden}}
.cta:before{{content:"";position:absolute;right:-120px;top:-120px;width:380px;height:380px;border-radius:50%;background:radial-gradient(var(--ac2),transparent 65%);opacity:.22}}
.cta .k{{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--ac2)}}.cta h2{{margin:10px 0 14px}}.cta p{{color:rgba(255,255,255,.72);margin:0}}
.ctab{{display:flex;flex-direction:column;gap:10px;position:relative}}
.ctab .btn.ghost{{color:#fff;border-color:rgba(255,255,255,.4)}}
.soc{{display:flex;flex-wrap:wrap;gap:14px;margin-top:8px;font-size:14px}}.soc a{{color:rgba(255,255,255,.8)}}
footer{{padding:30px 0 50px;font-size:13px;color:var(--mut)}}footer .w{{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}}
.rv{{opacity:0;transform:translateY(26px);transition:opacity .8s ease,transform .8s ease}}.rv.in{{opacity:1;transform:none}}
@media (max-width:900px){{.pill{{display:none}}.hg,.cg,.cta{{grid-template-columns:1fr}}.cases{{grid-template-columns:1fr}}.works{{grid-template-columns:1fr 1fr}}.tl{{grid-template-columns:1fr}}.nums{{grid-template-columns:1fr 1fr}}.flow{{grid-template-columns:1fr}}.fs{{border-right:0;border-bottom:1px solid var(--line)}}.fs:not(:last-child):after{{content:"↓";right:auto;left:28px;top:auto;bottom:-14px;margin:0}}.photo{{max-width:420px;width:100%;margin:0 auto}}.stat{{left:12px}}.stat2{{right:10px}}.cta{{padding:44px 26px}}}}
@media (max-width:560px){{.w{{padding:0 18px}}.brand small,.nav .btn span{{display:none}}.nav .btn{{padding:10px 14px}}.works{{grid-template-columns:1fr}}.cm{{grid-template-columns:1fr 1fr}}.lead{{font-size:18px}}section{{padding:64px 0}}.ty{{flex-basis:76px}}.sh{{display:block}}.sh p{{margin-top:12px}}th:nth-child(2),td:nth-child(2){{display:none}}.ask form{{flex-direction:column}}.ask button{{padding:11px}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}h1 span,.rv{{opacity:1;transform:none}}}}
</style>
</head>
<body>
<header class="nav"><div class="w">
<a class="brand" href="{homeurl}">{brand}<small>Profil</small></a>
<nav class="pill" aria-label="Bagian halaman"><a href="#alur">Alur</a><a href="#kasus">Kasus</a><a href="#jejak">Rekam Jejak</a><a href="#kredensial">Kredensial</a></nav>
<a class="btn wa" href="{chat}" target="_blank" rel="noopener" data-pf="nav">Chat Ananta, CPA</a>
</div></header>
<main>
<div class="hero w" id="profil">
<div class="eye">{eyebrow}</div>
<h1><span>Lancar</span> <span>Audit.</span><br><span>Cair</span> <span><em>Pendanaan.</em></span></h1>
<p class="serif" style="font-size:20px;margin:18px 0 0;color:var(--mut)">{full}</p>
<div class="rule"></div>
<div class="hg">
<div>
<p class="lead">{intro}</p>
<div class="badges">{creds}</div>
<div class="ask">
<label for="q">Punya pertanyaan? Tulis di sini, terkirim ke WhatsApp.</label>
<form id="askf"><input id="q" name="q" placeholder="Contoh: LK kami belum pernah diaudit, bisa dibantu?" autocomplete="off"><button type="submit">Kirim</button></form>
<div class="chips">{chips}</div>
</div>
</div>
<div class="photo rv"><img src="{img}ananta-w-sasongko-profil.webp" alt="Dr. (C) Ananta W. Sasongko, CPA" width="640" height="800" fetchpriority="high">
<div class="stat"><b>15+ tahun</b><small>Audit, CFO, pendanaan</small></div>
<div class="stat2"><i>●</i> CPA · Kandidat Doktor</div></div>
</div>
</div>
<div class="mq" aria-label="Sektor yang pernah didampingi"><div>{marquee}</div></div>

<section id="alur"><div class="w">
<div class="sh rv"><h2>Bukan Berhenti di Opini.<br><em>Sampai Pendanaan.</em></h2><p>Banyak perusahaan selesai diaudit, lalu laporannya hanya disimpan. Di sini laporan yang sudah siap diaudit dibawa sampai menghasilkan uang.</p></div>
<div class="flow rv">{flow}</div>
<div class="bar rv"><i></i></div>
</div></section>

<section id="kasus" style="padding-top:20px"><div class="w">
<div class="sh rv"><h2>Kasus yang<br><em>Menggerakkan Angka</em></h2><p>Empat contoh nyata, nama perusahaan disamarkan.</p></div>
<div class="cases">{cases}</div>
</div></section>

<section style="padding-top:20px"><div class="w">
<div class="sh rv"><h2>Yang Pernah Dibangun</h2><p>Buku, aplikasi, dan layanan yang lahir dari pekerjaan sehari-hari.</p></div>
<div class="works">{works}</div>
</div></section>

<section class="dark" id="jejak"><div class="w">
<div class="sh rv"><h2>Rekam <em>Jejak</em></h2><p>Dari meja audit Big 4 ke kursi CFO, lalu ke ruang kelas doktoral.</p></div>
<div class="nums rv"><div><b data-n="15" data-s="+">15+</b><p>Tahun di audit, keuangan, dan pendanaan</p></div><div><b data-n="2016">2016</b><p>Klien pertama FA Indonesia</p></div><div><b data-n="4">4</b><p>Sertifikasi profesional</p></div><div><b data-n="3">3</b><p>Aplikasi FA: Jupiter, Saturn, Venus</p></div></div>
<ol class="tl rv">{tl}</ol>
</div></section>

<section id="kredensial"><div class="w cg">
<div class="rv"><h2 style="margin-bottom:24px">Kredensial</h2><table><thead><tr><th>Sertifikasi dan Pendidikan</th><th>Lembaga</th><th>Tahun</th></tr></thead><tbody>{cr}</tbody></table></div>
<div class="rv"><h2 style="margin-bottom:24px">Pertanyaan Umum</h2>{fq}</div>
</div></section>

<section style="padding-top:0;padding-bottom:40px" id="kontak"><div class="w"><div class="cta rv">
<div><span class="k">Pendampingan audit · Kredit bank · Investor · IPO</span><h2>Siap diaudit,<br>lalu siap didanai?</h2><p>Ceritakan kondisi laporan keuangan perusahaan Anda. Diskusi awal tanpa biaya.</p></div>
<div class="ctab"><a class="btn wa" href="{chat}" target="_blank" rel="noopener" data-pf="cta">Chat Ananta, CPA</a><a class="btn ghost" href="{mail}" data-pf="mail">Kirim Email</a>
<div class="soc"><a href="https://www.linkedin.com/in/anantawsasongko/" target="_blank" rel="noopener me">LinkedIn</a><a href="https://scholar.google.com/citations?user=duZVuXUAAAAJ" target="_blank" rel="noopener me">Google Scholar</a><a href="https://www.researchgate.net/profile/Ananta-Wahyu-Sasongko" target="_blank" rel="noopener me">ResearchGate</a><a href="https://medium.com/@ananta.w.sasongko" target="_blank" rel="noopener me">Medium</a><a href="{cv}" target="_blank" rel="noopener" data-pf="cv">Minta CV</a></div></div>
</div></div></section>
</main>
<footer><div class="w"><span>{full} · Malang, melayani seluruh Indonesia</span><span>{other} · <a href="{homeurl}">{home}</a> · © FA Indonesia, since 2016</span></div></footer>
<script>
(function(){{
var f=document.getElementById('askf');f&&f.addEventListener('submit',function(e){{e.preventDefault();var q=document.getElementById('q').value.trim()||'saya mau konsultasi.';window.open('https://wa.me/{wa}?text='+encodeURIComponent('Halo Pak Ananta, '+q+' (dari {tag})'),'_blank','noopener');}});
var io=('IntersectionObserver' in window)?new IntersectionObserver(function(es){{es.forEach(function(e){{if(!e.isIntersecting)return;e.target.classList.add('in');io.unobserve(e.target);
e.target.querySelectorAll('[data-n]').forEach(function(el){{var n=+el.dataset.n,s=el.dataset.s||'',st=n>1000?n-10:0,t0=null;function step(t){{t0=t0||t;var p=Math.min((t-t0)/1400,1);el.textContent=Math.round(st+(n-st)*(1-Math.pow(1-p,3)))+(p==1?s:'');if(p<1)requestAnimationFrame(step);}}requestAnimationFrame(step);}});}});}},{{threshold:.18}}):null;
document.querySelectorAll('.rv').forEach(function(el){{io?io.observe(el):el.classList.add('in');}});
var links=document.querySelectorAll('.pill a');window.addEventListener('scroll',function(){{var y=scrollY+120;links.forEach(function(a){{var s=document.querySelector(a.getAttribute('href'));a.classList.toggle('on',s&&s.offsetTop<=y&&s.offsetTop+s.offsetHeight>y);}});}},{{passive:true}});
document.addEventListener('click',function(e){{var a=e.target.closest('[data-pf]');if(a&&window.gtag)gtag('event','generate_lead',{{method:'profil_'+a.dataset.pf}});}});
}})();
</script>
</body>
</html>
'''
TEMPLATE = TEMPLATE.replace("{wa}", WA)

def main():
    if "--draft" in sys.argv:
        d = sys.argv[sys.argv.index("--draft") + 1]
        for k in SITES:
            os.makedirs(os.path.join(d, k), exist_ok=True)
            open(os.path.join(d, k, "index.html"), "w").write(build(k, "../img/", draft=True))
        open(os.path.join(d, "index.html"), "w").write(build("fa", "img/", draft=True))
        return
    for k, S in SITES.items():
        base = os.path.join(ROOT, S["out"])
        imgd = os.path.join(base, "img", "profil"); os.makedirs(imgd, exist_ok=True)
        im = Image.open(os.path.join(ROOT, "shared/ananta/ananta-navy.png")).convert("RGBA"); im.thumbnail((640, 800))
        im.save(os.path.join(imgd, "ananta-w-sasongko-profil.webp"), "WEBP", quality=84)
        b = Image.open(os.path.join(ROOT, "out/faindonesia/img/brand/buku-audit.jpg")).convert("RGB"); b.thumbnail((360, 480))
        b.save(os.path.join(imgd, "buku-audit.webp"), "WEBP", quality=82)
        if k == "fa": shutil.copy(os.path.join(ROOT, "out/faindonesia/img/brand/wm-dark.png"), os.path.join(imgd, "wm-dark.png"))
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

if __name__ == "__main__":
    main()
