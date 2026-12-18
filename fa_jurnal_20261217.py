# -*- coding: utf-8 -*-
"""Frontiers in Accounting and Assurance (FAA), 17 Des 2026: halaman jurnal di FA (rumah jurnal) dan US (call for papers + panduan penulis).
  faindonesia.co.id/frontiers-in-accounting-and-assurance/
  updatesak.com/frontiers-in-accounting-and-assurance/
Idempoten, --dry. Jalankan sesudah fa_keluarga_20261216.py. ISSN BELUM ADA: jangan tulis nomor ISSN atau klaim indeksasi sebelum terbit.
Afiliasi editor sesuai PDDikti 17 Des 2026 (Ko Dwi: ITB STIKOM Bali, menunggu konfirmasi).
"""
import os, re, sys, json
import fa_keluarga_20261216 as K
P = K.P
FA, US, SITE, E = P.FA, P.US, P.SITE, P.E
USU = "https://us.faindonesia.co.id"
SLUG = "/frontiers-in-accounting-and-assurance/"
DRY = "--dry" in sys.argv
P.DRY = DRY
C = "#c9a227"
MAIL = "ananta@faindonesia.co.id"
MAILTO = "mailto:%s?subject=Submission%%20to%%20Frontiers%%20in%%20Accounting%%20and%%20Assurance" % MAIL

EXTRA = """<style id="jf17-css">
.kf .jed{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.kf .jed>div{border:1px solid var(--ln);border-radius:14px;padding:18px;background:linear-gradient(160deg,rgba(255,255,255,.05),rgba(255,255,255,.01))}
.kf .jed i{display:flex;width:52px;height:52px;border-radius:50%;align-items:center;justify-content:center;font-style:normal;font-family:Georgia,serif;font-size:20px;border:1.5px solid var(--c);color:var(--c);margin-bottom:10px}
.kf .jed small{display:block;color:var(--c);font-size:11.5px;letter-spacing:.1em;text-transform:uppercase}
.kf .jed b{display:block;font-weight:500;font-size:15.5px;line-height:1.35;margin:4px 0}.kf .jed span{display:block;color:var(--mu);font-size:13px;line-height:1.45}
.kf .jtl{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;position:relative}
.kf .jtl:before{content:"";position:absolute;left:5%;right:5%;top:21px;height:2px;background:var(--c);transform:scaleX(0);transform-origin:left;transition:transform 1.5s}
.kf .jtl.on:before{transform:scaleX(1)}
.kf .jtl div{text-align:center;position:relative}.kf .jtl i{display:flex;width:42px;height:42px;margin:0 auto 8px;border-radius:50%;background:#0c0d10;border:1.5px solid var(--c);align-items:center;justify-content:center;font-style:normal;font-size:13px}
.kf .jtl b{display:block;font-size:13.5px;font-weight:500}.kf .jtl span{display:block;color:var(--mu);font-size:12px}
.kf .jtag{font-family:Georgia,serif;font-style:italic;font-size:clamp(18px,2.2vw,24px);color:var(--c);margin:0 0 12px}
.kf .jst{display:inline-block;font-size:12px;border:1px solid var(--c);color:var(--c);border-radius:999px;padding:4px 10px;margin:0 6px 6px 0}
.kf details .kin ul,.kf details .kin ol{margin:6px 0 6px 18px;padding:0}.kf details .kin li{margin:3px 0}
@media(max-width:860px){.kf .jed{grid-template-columns:minmax(0,1fr)}.kf .jtl{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:16px}.kf .jtl:before{display:none}}
</style>"""
JS = K.JS.replace(".kf .ksteps')", ".kf .ksteps,.kf .jtl')")

TOPICS = ["Critical perspectives on accounting", "Financial reporting and standard setting", "Audit quality and auditor judgement",
          "Risk-based audit and IT general controls", "Sustainability and climate assurance", "Audit technology and AI",
          "Governance and audit committees", "Small audit practices and ISQM", "Fraud and forensic accounting", "Public sector, healthcare, Islamic and non-profit"]
EDS = [("FN", "Editor-in-Chief", "Farhani Kautsar Nugraha, S.E., M.S.A., Ak., CA", "Institut Teknologi dan Bisnis Tuban, Indonesia"),
       ("AS", "Co-Editor-in-Chief", "Dr. (C) Ananta Wahyu Sasongko, S.E., M.S.A., Ak., CPA, ASEAN CPA, CTT, FMVA, FPAP", "Universitas Merdeka Malang, Indonesia"),
       ("DN", "Co-Editor-in-Chief", "Dr. (C) Dwi Haryadi Nugraha, S.S.T., M.Si., Ak., CA, BKP, ASEAN CPA, CPA, CFI", "Institut Teknologi dan Bisnis STIKOM Bali, Indonesia")]
TYPES = [["Research article", "6,000 to 10,000 words", "IMRAD"], ["Critical essay", "5,000 to 8,000 words", "Argument-led"],
         ["Systematic review", "7,000 to 12,000 words", "PRISMA or equivalent"], ["Research note or replication", "3,000 to 5,000 words", "IMRAD, condensed"]]
TL = [("10 d", "Desk decision", "working days"), ("2+", "Double-blind review", "independent reviewers"), ("8 wk", "First decision", "from submission"),
      ("4-8 wk", "Revision", "minor or major"), ("4 wk", "Online", "after acceptance")]


def hero(us=False):
    hub = K.hub_svg([("Accounting", "Reporting", C, 90, 90), ("Auditing", "Quality", "#4f8cff", 430, 90), ("Assurance", "Sustainability", "#19b5a5", 90, 330), ("Technology", "AI · Data", "#e86fb0", 430, 330)])
    hub = hub.replace(">FA</text>", ">ACCURANCE</text>").replace('font-size="20" text-anchor="middle" font-family="Georgia,serif">ACCURANCE','font-size="13" text-anchor="middle" font-family="Georgia,serif">ACCURANCE').replace(">INDONESIA</text>", ">JOURNAL</text>").replace("FA Indonesia dan keluarga situsnya", "Frontiers in Accounting and Assurance: scope")
    acts = ('<a class="p" style="--c:%s" href="%s">Submit a manuscript</a>' % (C, MAILTO)) + (
        '<a href="%s%s" rel="noopener">Journal home</a>' % (SITE, SLUG) if us else '<a href="#policies">Policies</a><a href="#editors">Editorial team</a>')
    return ('<div class="kpw"><div class="khero"><div><p class="key">%s</p><h1>Accurance</h1><p class="key" style="letter-spacing:.08em;font-size:14px;text-transform:none">Frontiers in Accounting and Assurance</p>'
            '<p class="jtag">Where accounting is questioned, and assurance is earned.</p>'
            '<p class="kld">An open-access, double-blind peer-reviewed journal on accounting, auditing and assurance, in English and Bahasa Indonesia. Published by FA Indonesia.</p>'
            '<div class="kact">%s</div><p style="margin-top:16px"><span class="jst">First issue: January 2027</span><span class="jst">ISSN: to be applied for after the first issue</span></p></div>%s</div></div>'
            % ("Call for papers" if us else "Accurance · A journal by FA Indonesia", acts, hub))


def facts():
    return ('<div class="kpw" style="padding-top:0">%s</div>' % K.table(["", "Journal at a glance"], [
        ["Short title", "FA - Frontiers in Accurance (Accounting and Assurance)"], ["Publisher", "FA Indonesia"], ["Language", "English and Indonesian (Bahasa Indonesia)"], ["Frequency", "Two issues a year: January and July"],
        ["Access", "Open access, CC BY-SA 4.0, authors keep copyright"], ["Article processing charge", "None for Volumes 1 and 2"],
        ["Peer review", "Double-blind, at least two reviewers"], ["Indexing", "Not yet indexed. Targets: Sinta, DOAJ, Scopus"]]))


def scope():
    return ('<div class="kpw" style="padding-top:0"><h2 class="krv">Focus and Scope</h2><div class="kch krv">%s</div>%s</div>'
            % ("".join("<span>%s</span>" % E(t) for t in TOPICS),
               K.fold("Read the full scope", "<p>Accurance publishes original research on how accounting, auditing and assurance are designed, practised, regulated and contested. The journal is open to every research tradition that can defend its method: archival and experimental studies, qualitative fieldwork, critical and interpretive essays, design-science work on audit methodology, and systematic reviews. Replication studies and well-argued null results are welcome.</p><p>Priority goes to work that moves a frontier: a new assurance subject matter, a standard under revision, a technology that changes audit evidence, or a setting existing theory has not reached. Evidence from emerging and developing economies is central, and every paper states its implications for standard setters, audit firms, regulators or those charged with governance.</p>")))


def timeline():
    return ('<div class="kpw" style="padding-top:0"><h2 class="krv">Peer Review Timeline</h2><div class="jtl" style="--c:%s">%s</div></div>'
            % (C, "".join("<div><i>%s</i><b>%s</b><span>%s</span></div>" % (E(a), E(b), E(c)) for a, b, c in TL)))


def editors():
    return ('<div class="kpw" style="padding-top:0" id="editors"><h2 class="krv">Founding Editorial Team</h2><div class="jed krv" style="--c:%s">%s</div>'
            '<p class="kld" style="font-size:13.5px;margin-top:12px">Affiliations as recorded on PDDikti, 17 December 2026. The board is being extended with editors and reviewers from other institutions and countries.</p></div>'
            % (C, "".join("<div><i>%s</i><small>%s</small><b>%s</b><span>%s</span></div>" % (i, E(r), E(n), E(a)) for i, r, n, a in EDS)))


TPLU = SITE + SLUG + "templates/"  # file Word di fa_content/jurnal/templates, disalin ke out oleh main()
TPL = ('<div class="kact" style="margin:0 0 16px"><a class="p" style="--c:%s" href="%saccurance-manuscript-template.docx" download>Manuscript template (Word)</a>'
       '<a href="%saccurance-title-page-template.docx" download>Title page template (Word)</a></div>' % (C, TPLU, TPLU))


def guide():
    return ('<div class="kpw" style="padding-top:0"><h2 class="krv">Author Guidelines</h2>%s%s%s%s</div>' % (
        TPL, K.table(["Article type", "Length", "Structure"], TYPES),
        K.fold("Manuscript structure and format", "<ol><li>Title, 15 words at most.</li><li>Structured abstract, 200 to 250 words: Purpose; Design/methodology/approach; Findings; Originality; Implications.</li><li>Four to six keywords.</li><li>Introduction; literature and theory; method; results; discussion; conclusion with implications and limitations.</li><li>Declarations: CRediT contributions, funding, conflicts of interest, data availability, generative AI use.</li><li>References in APA 7th edition with DOIs.</li></ol><p>English or Indonesian (Bahasa Indonesia); Indonesian manuscripts carry an English title, abstract and keywords. Use the journal's Word templates (A4, single column, 11-point Times New Roman, styles built in): an anonymised manuscript plus a separate title page. Critical essays state a thesis and argue it in titled sections of the author's choosing.</p>"),
        K.fold("How to submit", '<p>Until the online submission system opens, send the anonymised manuscript and title page (use the Word templates above) to <a href="mailto:%s">%s</a>.</p>' % (MAIL, MAIL))))


def policies():
    return ('<div class="kpw" style="padding-top:0" id="policies"><h2 class="krv">Policies</h2>%s%s%s%s</div>' % (
        K.fold("Publication ethics (COPE)", "<p>The journal follows the COPE Core Practices and the Principles of Transparency and Best Practice in Scholarly Publishing.</p><ul><li>Authorship by contribution; CRediT statement in every article.</li><li>Conflicts of interest and funding are declared by authors, reviewers and editors.</li><li>Human-participant research needs informed consent and ethics approval where a committee exists.</li><li>Fabrication, falsification, redundant submission and citation manipulation lead to rejection or retraction.</li><li>Corrections and retractions follow the COPE Retraction Guidelines.</li><li>Manuscripts by editors are handled by an editor from another institution, capped at one per issue and disclosed.</li></ul>"),
        K.fold("Plagiarism", "<ul><li>Every submission is screened with similarity-detection software before review and before acceptance.</li><li>Overall similarity must not exceed 20%, and any single source 3%, excluding references and quoted material.</li><li>The percentage is a trigger, not a verdict: copied ideas or results are plagiarism at any percentage.</li></ul>"),
        K.fold("Use of generative AI", "<ul><li>AI tools cannot be authors; authors are accountable for every statement, citation and number.</li><li>AI may assist language, coding and literature search, and its use is disclosed in a declaration before the references.</li><li>AI must not generate or alter data, results, images or references.</li><li>Reviewers and editors must not upload manuscripts to public AI tools.</li></ul>"),
        K.fold("Open access and copyright", "<p>Articles are free to read, share and adapt under CC BY-SA 4.0, with credit to the authors and adaptations shared under the same licence. Authors keep copyright and grant the journal the right of first publication.</p>")))

SUBS = [("", "Home"), ("about/", "About"), ("editorial-team/", "Editorial Team"), ("submissions/", "Submissions"), ("policies/", "Policies"), ("archives/", "Archives")]


def jnav(cur):
    return ('<div class="kpw" style="padding:14px 0 0"><nav aria-label="Journal" class="jn">%s</nav></div>'
            % "".join('<a href="%s%s"%s>%s</a>' % (SLUG, u, ' aria-current="page"' if u == cur else "", t) for u, t in SUBS))


COVER = ('<svg viewBox="0 0 300 420" role="img" aria-label="Cover: Frontiers in Accounting and Assurance" style="width:100%;max-width:260px;border-radius:6px;box-shadow:0 20px 50px rgba(0,0,0,.5)">'
         '<rect width="300" height="420" fill="#0f1114"/><rect x="14" y="14" width="272" height="392" fill="none" stroke="#c9a227"/>'
         '<circle cx="150" cy="250" r="70" fill="none" stroke="#c9a227" stroke-width="1"/><ellipse cx="150" cy="250" rx="110" ry="26" fill="none" stroke="#c9a227" stroke-width="1" transform="rotate(-18 150 250)"/>'
         '<circle cx="150" cy="250" r="34" fill="none" stroke="#fff" stroke-width=".8" opacity=".6"/>'
         '<text x="30" y="62" fill="#c9a227" font-size="11" letter-spacing="3" font-family="Poppins,sans-serif">ACCURANCE</text>'
         '<text x="30" y="112" fill="#fff" font-size="40" font-family="Georgia,serif">Accurance</text><text x="30" y="140" fill="#c9a227" font-size="12.5" font-family="Georgia,serif" font-style="italic">Frontiers in Accounting and Assurance</text>'
         '<text x="30" y="362" fill="#ddd" font-size="11" font-family="Poppins,sans-serif">Volume 1 · Number 1 · January 2027</text><text x="30" y="382" fill="#c9a227" font-size="10" letter-spacing="2" font-family="Poppins,sans-serif">FA INDONESIA</text></svg>')
NAVCSS = """<style id="jf17-nav">.kf .jn{display:flex;gap:6px;overflow-x:auto;border-bottom:1px solid var(--ln);padding-bottom:10px}
.kf .jn a{white-space:nowrap;padding:8px 14px;border-radius:999px;text-decoration:none;color:#ddd;font-size:14px;border:1px solid transparent}
.kf .jn a:hover{border-color:var(--ln)}.kf .jn a[aria-current]{background:#c9a227;color:#111;font-weight:600}
.kf .jiss{display:grid;grid-template-columns:260px minmax(0,1fr);gap:28px;align-items:start}.kf .jart{border-top:1px solid var(--ln);padding:14px 0}
.kf .jart b{display:block;font-size:16.5px;font-weight:500}.kf .jart span{display:block;color:var(--mu);font-size:13.5px;margin-top:3px}
@media(max-width:860px){.kf .jiss{grid-template-columns:minmax(0,1fr)}}</style>"""


def issues():
    """Terbitan dibaca dari fa_content/jurnal/issues.json: [{vol,no,year,month,articles:[{slug,title,authors:[{name,aff}],abstract,keywords,pages,pdf,date}]}]. Kosong = belum terbit."""
    f = os.path.join(P.ROOT, "fa_content", "jurnal", "issues.json")
    return json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []


LICBLK = ('<!--cc19--><div class="kpw" style="padding-top:6px;padding-bottom:26px"><p style="display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin:0;font-size:14px;line-height:1.5;color:var(--mu)">'
          '<a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="license noopener" target="_blank" style="flex:none;line-height:0"><img src="/frontiers-in-accounting-and-assurance/cc-by-sa.svg" width="88" height="31" alt="Creative Commons Attribution-ShareAlike 4.0 International licence" loading="lazy"/></a>'
          '<span style="flex:1 1 260px;min-width:0">Articles in Accurance are licensed under a <a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="license noopener" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International</a> licence.</span></p></div><!--/cc19-->')


def sub_main(cur, h1, lead, body):
    return ('<main id="top" class="kf" lang="en">%s%s%s%s<div class="kpw" style="padding-bottom:10px"><p class="key">Accurance · Frontiers in Accounting and Assurance</p><h1>%s</h1><p class="kld">%s</p></div>%s%s%s</main>'
            % (K.CSS, EXTRA, NAVCSS, jnav(cur), E(h1), E(lead), body, LICBLK, JS))


def archives_body():
    L = issues()
    if not L:
        return ('<div class="kpw" style="padding-top:10px"><div class="jiss"><div>%s</div><div><h2>Vol. 1 No. 1 (January 2027)</h2><p class="kld">In preparation. Submissions for the inaugural issue are open.</p>'
                '<div class="kact"><a class="p" style="--c:%s" href="%s">Submit a manuscript</a><a href="%ssubmissions/">Author guidelines</a></div>%s</div></div></div>'
                % (COVER, C, MAILTO, SLUG, K.table(["Issue", "Submission deadline", "Publication"], [["Vol. 1 No. 1", "31 December 2026", "January 2027"], ["Vol. 1 No. 2", "30 April 2027", "July 2027"]])))
    out = []
    for it in L:
        arts = "".join('<div class="jart"><a href="%sarticle/%s/"><b>%s</b></a><span>%s</span><span>pp. %s · <a href="%s">PDF</a></span></div>'
                       % (SLUG, a["slug"], E(a["title"]), E("; ".join(x["name"] for x in a["authors"])), E(a.get("pages", "")), E(art_pdf(a))) for a in it["articles"])
        out.append('<div class="kpw" style="padding-top:10px"><h2>Vol. %s No. %s (%s %s)</h2>%s</div>' % (it["vol"], it["no"], E(it["month"]), it["year"], arts))
    return "".join(out)


ISSN = ""  # isi setelah SK ISSN terbit (contoh "3090-1234"); kosong = meta citation_issn tidak ditulis
LIC_NAME, LIC_URL = "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"


def art_pdf(a):
    """Google Scholar: PDF harus satu folder dengan halaman abstrak. Default /article/<slug>/<slug>.pdf."""
    return a.get("pdf") or (SLUG + "article/%s/%s.pdf" % (a["slug"], a["slug"]))


def art_check(it, a):
    """Syarat Google Scholar (scholar.google.com/intl/en/scholar/inclusion.html). Gagal = berhenti, jangan terbit setengah."""
    pdf = art_pdf(a)
    assert pdf.startswith(SLUG + "article/%s/" % a["slug"]), "PDF harus di folder artikel yang sama: " + pdf
    assert re.match(r"^\d{4}/\d{1,2}/\d{1,2}$", a["date"]), "date harus YYYY/M/D: " + a["date"]
    assert a["authors"] and len(a["abstract"]) > 200, "penulis dan abstrak lengkap wajib: " + a["slug"]
    for x in a["authors"]:
        assert not re.search(r"\b(Dr|Prof|S\.E|M\.S|Ak|CA|CPA|Ph\.?D)\b\.?,?", x["name"]) or x.get("ok_name"), "nama penulis tanpa gelar: " + x["name"]
    p = os.path.join(FA, pdf.strip("/"))
    assert os.path.exists(p), "PDF belum ada: " + p
    assert os.path.getsize(p) <= 5 * 1024 * 1024, "PDF di atas 5 MB (batas Google Scholar): " + p


def art_meta(it, a, url):
    pg = re.split(r"\s*[-\u2013]\s*", str(a.get("pages", "")).strip())
    L = [("citation_journal_title", "Accurance: Frontiers in Accounting and Assurance"), ("citation_journal_abbrev", "Accurance"), ("citation_publisher", "FA Indonesia")]
    if ISSN: L.append(("citation_issn", ISSN))
    L += [("citation_title", a["title"])]
    for x in a["authors"]:
        L.append(("citation_author", x["name"]))
        if x.get("aff"): L.append(("citation_author_institution", x["aff"]))
        if x.get("orcid"): L.append(("citation_author_orcid", x["orcid"]))
    L += [("citation_publication_date", a["date"]), ("citation_online_date", a["date"]), ("citation_volume", it["vol"]), ("citation_issue", it["no"])]
    if pg and pg[0]: L.append(("citation_firstpage", pg[0]))
    if len(pg) > 1: L.append(("citation_lastpage", pg[1]))
    if a.get("doi"): L.append(("citation_doi", a["doi"]))
    L += [("citation_abstract_html_url", url), ("citation_pdf_url", SITE + art_pdf(a)), ("citation_language", a.get("lang", "en")),
          ("citation_keywords", "; ".join(a["keywords"])), ("citation_abstract", a["abstract"])]
    L += [("citation_reference", r) for r in a.get("references", [])]
    L += [("DC.title", a["title"]), ("DC.date", a["date"].replace("/", "-")), ("DC.publisher", "FA Indonesia"), ("DC.rights", LIC_URL), ("DC.language", a.get("lang", "en")),
          ("DC.identifier", a.get("doi") or url), ("DC.source", "Accurance: Frontiers in Accounting and Assurance")]
    L += [("DC.creator", x["name"]) for x in a["authors"]]
    return "".join('<meta name="%s" content="%s"/>' % (k, E(str(v))) for k, v in L) + '<link rel="license" href="%s"/>' % LIC_URL


def art_ld(it, a, url):
    g = [{"@type": "ScholarlyArticle", "@id": url, "url": url, "headline": a["title"], "name": a["title"], "abstract": a["abstract"], "inLanguage": a.get("lang", "en"),
          "datePublished": a["date"].replace("/", "-"), "keywords": a["keywords"], "pagination": str(a.get("pages", "")), "license": LIC_URL, "isAccessibleForFree": True,
          "author": [{"@type": "Person", "name": x["name"], "affiliation": {"@type": "Organization", "name": x.get("aff", "")}} for x in a["authors"]],
          "publisher": {"@type": "Organization", "name": "FA Indonesia", "url": SITE + "/"},
          "isPartOf": {"@type": "PublicationIssue", "issueNumber": str(it["no"]), "datePublished": str(it["year"]),
                       "isPartOf": {"@type": "PublicationVolume", "volumeNumber": str(it["vol"]), "isPartOf": {"@id": SITE + SLUG + "#journal"}}},
          "encoding": {"@type": "MediaObject", "encodingFormat": "application/pdf", "contentUrl": SITE + art_pdf(a)}}]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)


def article_pages(tpl):
    urls = []
    for it in issues():
        for a in it["articles"]:
            art_check(it, a)
            path = SLUG + "article/%s/" % a["slug"]
            url = SITE + path
            cite = "%s (%s). %s. Accurance: Frontiers in Accounting and Assurance, %s(%s), %s." % (
                "; ".join(x["name"] for x in a["authors"]), it["year"], a["title"], it["vol"], it["no"], a.get("pages", ""))
            refs = a.get("references", [])
            body = ('<div class="kpw" style="padding-top:10px"><p class="kld">%s</p><p style="margin:14px 0"><span class="jst">Vol. %s No. %s (%s %s)</span><span class="jst">pp. %s</span>%s</p>'
                    '<div class="kact"><a class="p" style="--c:%s" href="%s">Download PDF</a></div>'
                    '<h2>Abstract</h2><p style="line-height:1.7;max-width:75ch">%s</p><p class="kld" style="font-size:14px">Keywords: %s</p>'
                    '<h2>How to cite</h2><p style="line-height:1.7;max-width:75ch">%s %s</p>%s'
                    '<p class="kld" style="font-size:14px">\u00a9 %s The Author(s). Published by FA Indonesia under the <a href="%s" rel="license">%s</a> licence.</p></div>'
                    % (E("; ".join("%s (%s)" % (x["name"], x["aff"]) for x in a["authors"])), it["vol"], it["no"], E(it["month"]), it["year"], E(a.get("pages", "")),
                       ('<span class="jst">%s</span>' % E(a["doi"])) if a.get("doi") else "", C, E(art_pdf(a)),
                       E(a["abstract"]), E("; ".join(a["keywords"])), E(cite), E(("https://doi.org/" + a["doi"]) if a.get("doi") else url),
                       (K.fold("References", "<ol>%s</ol>" % "".join("<li>%s</li>" % E(r) for r in refs)) if refs else ""),
                       it["year"], LIC_URL, LIC_NAME))
            h = P.page(tpl, a["title"] + " | Accurance", a["abstract"][:155], path, art_ld(it, a, url),
                       sub_main("archives/", a["title"], a.get("type", "Research article"), body))
            h = h.replace("</head>", art_meta(it, a, url) + "\n</head>", 1)
            P.wr(os.path.join(FA, SLUG.strip("/"), "article", a["slug"], "index.html"), h)
            urls.append(path)
    return urls


def terbit():
    """--artikel: HANYA halaman artikel, halaman Archives, dan sitemap. Tidak menyentuh halaman jurnal lain
    (menjalankan script tanpa --artikel menimpa 9 halaman dan membuang menu 5 tab; lihat README-DEPLOY 19 Des)."""
    ap = os.path.join(FA, SLUG.strip("/"), "archives", "index.html")
    tpl = P.rd(ap)
    urls = article_pages(tpl)
    if not urls:
        print("issues.json kosong: tidak ada yang diterbitkan"); return
    P.wr(ap, P.page(tpl, "Archives | Accurance", "Current issue and archives of Accurance: Frontiers in Accounting and Assurance.", SLUG + "archives/",
                    ld(SITE + SLUG + "archives/", SITE), sub_main("archives/", "Current Issue and Archives", "All issues of the journal.", archives_body())))
    sm = os.path.join(FA, "sitemap.xml")
    h = P.rd(sm)
    import datetime
    for u in urls:
        if SITE + u + "<" not in h:
            h = h.replace("</urlset>", "<url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n</urlset>" % (SITE, u, datetime.date.today().isoformat()))
    P.wr(sm, h)
    print("artikel:", len(urls), "| file berubah:", len(P.CHANGED), "| dry" if DRY else "")


CRIT = ("<ul><li>Editors: doctorate or recognised professional qualification with a peer-reviewed record; at least three indexed articles in five years; ORCID and a Scopus, Google Scholar or Sinta profile.</li>"
        "<li>Board: at least five institutions, no institution above 30% of seats, at least 40% from outside Indonesia within four issues.</li>"
        "<li>Reviewers: doctorate or doctoral candidacy with a publication on the topic; no conflict of interest; reports within three weeks.</li></ul>")
CHECK = ("<ul><li>Original, not under review elsewhere.</li><li>Anonymised Word file plus a separate title page, using the journal templates.</li><li>APA 7th edition references with DOIs.</li>"
         "<li>Similarity within 20% overall and 3% per source.</li><li>Declarations: CRediT, funding, conflicts, data availability, generative AI use.</li></ul>")


def subpages(tpl):
    S = [("about/", "About the Journal", "Aims, scope and key facts.", facts() + scope(), "About Accurance: Aims and Scope | Frontiers in Accounting and Assurance",
          "Aims, scope, frequency, licence and publisher of Accurance: Frontiers in Accounting and Assurance."),
         ("editorial-team/", "Editorial Team", "Founding editors and the criteria for joining the board.", editors() + '<div class="kpw" style="padding-top:0">%s</div>' % K.fold("Criteria for editors and reviewers", CRIT),
          "Editorial Team | Frontiers in Accounting and Assurance", "Editors-in-Chief and board criteria of Accurance."),
         ("submissions/", "Submissions", "What to send, how long, and in what form.", guide() + '<div class="kpw" style="padding-top:0">%s</div>' % K.fold("Submission checklist", CHECK),
          "Submissions and Author Guidelines | Frontiers in Accounting and Assurance", "Article types, word limits, structure, APA 7th style and submission checklist for Accurance."),
         ("policies/", "Editorial Policies", "Peer review, ethics, plagiarism, generative AI, open access.", timeline() + policies(),
          "Peer Review and Publication Ethics | Frontiers in Accounting and Assurance", "Double-blind peer review, COPE-based ethics, plagiarism limits and AI policy of Accurance."),
         ("archives/", "Current Issue and Archives", "All issues of the journal.", archives_body(),
          "Archives | Accurance", "Current issue and archives of Accurance: Frontiers in Accounting and Assurance.")]
    for u, h1, lead, body, title, desc in S:
        P.wr(os.path.join(FA, SLUG.strip("/"), u.strip("/"), "index.html"),
             P.page(tpl, title, desc, SLUG + u, ld(SITE + SLUG + u, SITE), sub_main(u, h1, lead, body)))
    article_pages(tpl)
    return [SLUG + u for u, *_ in S]


def fa_main():
    return '<main id="top" class="kf" lang="en">%s%s%s%s%s%s%s%s%s%s%s%s%s</main>' % (K.CSS, EXTRA, NAVCSS, jnav(''), hero(), facts(), scope(), timeline(), editors(), guide(), policies(), LICBLK, JS)


def us_main():
    return '<main class="kf" lang="en">%s%s%s%s%s%s%s%s</main>' % (K.CSS, EXTRA, hero(True), scope(), guide(), timeline(), LICBLK, JS)


def ld(url, pub_url):
    g = [{"@type": "Periodical", "@id": SITE + SLUG + "#journal", "name": "Accurance: Frontiers in Accounting and Assurance", "alternateName": ["Accurance", "Frontiers in Accounting and Assurance"], "url": SITE + SLUG, "inLanguage": ["en", "id"],
          "publisher": {"@type": "Organization", "name": "FA Indonesia", "url": SITE + "/"},
          "editor": {"@type": "Person", "name": "Farhani Kautsar Nugraha", "affiliation": {"@type": "CollegeOrUniversity", "name": "Institut Teknologi dan Bisnis Tuban"}},
          "about": ["Accounting", "Auditing", "Assurance"], "isAccessibleForFree": True, "license": "https://creativecommons.org/licenses/by-sa/4.0/"},
         {"@type": "WebPage", "@id": url, "url": url, "name": "Accurance: Frontiers in Accounting and Assurance", "inLanguage": ["en", "id"], "about": {"@id": SITE + SLUG + "#journal"}}]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)


def us_page(tpl, title, desc, url, main):
    h = tpl
    t, d = E(title), E(desc)
    h = re.sub(r"<title>.*?</title>", "<title>%s</title>" % t, h, count=1, flags=re.S)
    for pat, rep in [(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % d),
                     (r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url),
                     (r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % t),
                     (r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % d),
                     (r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url)]:
        assert re.search(pat, h), pat
        h = re.sub(pat, lambda m: rep, h, count=1)
    hd, rest = h[:h.find("<body")], h[h.find("<body"):]
    hd = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", hd, flags=re.S)
    hd = re.sub(r'<meta name="robots" content="[^"]*">\s*', "", hd)
    hd = hd.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % ld(url, USU), 1)
    h = hd + rest
    i, j = h.find("<main"), h.find("<footer")
    assert 0 < i < j
    return h[:i] + main + "\n" + h[j:]


def link_block(h, mark, html, anchor):
    return P.put(h, mark, html, lambda s: s.find(anchor))


def main():
    title = "Accurance: Frontiers in Accounting and Assurance | Journal of Accounting, Auditing and Assurance"
    P.wr(os.path.join(FA, SLUG.strip("/"), "index.html"), P.page(
        P.rd(os.path.join(FA, "metode", "index.html")), title,
        "Accurance is an open-access, double-blind peer-reviewed journal on accounting, auditing and assurance, in English and Bahasa Indonesia, published by FA Indonesia. Call for papers for the first issue, January 2027.",
        SLUG, ld(SITE + SLUG, SITE), fa_main()))
    import shutil
    td = os.path.join(FA, SLUG.strip("/"), "templates")
    os.makedirs(td, exist_ok=True)
    for f in ("accurance-manuscript-template.docx", "accurance-title-page-template.docx"):
        src, dst = os.path.join(P.ROOT, "fa_content", "jurnal", "templates", f), os.path.join(td, f)
        if not os.path.exists(dst) or open(src, "rb").read() != open(dst, "rb").read():
            if not DRY: shutil.copyfile(src, dst)
            P.CHANGED.append(dst)
    for site in (FA, US):
        dst = os.path.join(site, SLUG.strip("/"), "cc-by-sa.svg")
        srcb = open(os.path.join(P.ROOT, "fa_content", "jurnal", "cc-by-sa.svg"), "rb").read()
        if not os.path.exists(dst) or open(dst, "rb").read() != srcb:
            if not DRY: open(dst, "wb").write(srcb)
            P.CHANGED.append(dst)
    extra_urls = subpages(P.rd(os.path.join(FA, "metode", "index.html")))
    P.wr(os.path.join(US, SLUG.strip("/"), "index.html"), us_page(
        P.rd(os.path.join(US, "dosen", "index.html")), "Call for Papers: Accurance, Frontiers in Accounting and Assurance",
        "Call for papers and author guidelines for Frontiers in Accounting and Assurance, an open-access journal on accounting, auditing and assurance. First issue January 2027.",
        USU + SLUG, us_main()))
    # link masuk (tanpa tab): halaman keluarga FA, Ruang Dosen US
    btn = '<a href="%s">Jurnal Accurance</a>' % SLUG
    for rel in ("cariakuntan-dan-updatesak", "penerbit-fa"):
        p = os.path.join(FA, rel, "index.html")
        h = P.rd(p)
        if SLUG not in h:
            i = h.rfind('<div class="kact">')
            j = h.find("</div>", i)
            h = h[:j] + btn + h[j:]
            P.wr(p, h)
    p = os.path.join(US, "dosen", "index.html")
    h = P.rd(p)
    blk = ('<div style="margin:22px 0;padding:18px 20px;border:1px solid #c9a227;border-radius:10px;background:#fffbea"><b>Call for Papers: Accurance, Frontiers in Accounting and Assurance</b>'
           '<p style="margin:6px 0 10px">Jurnal open access berbahasa Inggris dan Indonesia tentang akuntansi, audit, dan asurans. Edisi pertama Januari 2027, tanpa biaya publikasi untuk Volume 1 dan 2.</p>'
           '<a href="%s" style="font-weight:600">Lihat panduan penulis</a></div>' % SLUG)
    h = link_block(h, "jf17", blk, "</main>")
    P.wr(p, h)
    for site, base in ((FA, SITE), (US, USU)):
        sm = os.path.join(site, "sitemap.xml")
        h = P.rd(sm)
        for u in [SLUG] + (extra_urls if site == FA else []):
            if base + u + "<" not in h:
                h = h.replace("</urlset>", "<url><loc>%s%s</loc><lastmod>2026-12-17</lastmod></url>\n</urlset>" % (base, u))
        P.wr(sm, h)
    ll = os.path.join(FA, "llms.txt")
    h = P.rd(ll)
    blk = "<!--jf17-->\n## Jurnal\n- Accurance: Frontiers in Accounting and Assurance, jurnal open access akuntansi, audit, asurans; penerbit FA Indonesia; edisi pertama Januari 2027; ISSN belum ada: %s%s\n<!--/jf17-->\n" % (SITE, SLUG)
    h = re.sub(r"<!--jf17-->.*?<!--/jf17-->\n", lambda m: blk, h, flags=re.S) if "<!--jf17-->" in h else h.rstrip("\n") + "\n\n" + blk
    P.wr(ll, h)
    print("file berubah:", len(P.CHANGED), "| dry" if DRY else "")


if __name__ == "__main__":
    terbit() if "--artikel" in sys.argv else main()
