// Accurance: template Word penulis (naskah anonim + title page), tata letak artikel jadi.
// Jalankan: node fa_content/jurnal/templates/build_templates.js  (butuh npm "docx")
// Hasil: accurance-manuscript-template.docx dan accurance-title-page-template.docx di folder ini,
// lalu python3 fa_jurnal_20261217.py menyalinnya ke out/faindonesia/.../templates/.
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, Header, Footer,
  AlignmentType, BorderStyle, WidthType, ShadingType, VerticalAlign, PageNumber,
  TabStopType, FootnoteReferenceRun, LevelFormat, HeightRule, TableLayoutType,
} = require("docx");

const FONT = "Times New Roman";
const GOLD = "8A6D0F", INK = "0C0D10", MUTE = "5E636E", LINE = "BFBFBF", BAND = "F3F1EA";
const W = 9638; // A4 11906 - 2 x 1134
const JOURNAL = "Accurance: Frontiers in Accounting and Assurance";
const HOME = "faindonesia.co.id/frontiers-in-accounting-and-assurance";
const NONE = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const NOB = { top: NONE, bottom: NONE, left: NONE, right: NONE };
const rule = (size, color) => ({ style: BorderStyle.SINGLE, size, color: color || INK, space: 1 });

const r = (text, o = {}) => new TextRun({ text, font: FONT, ...o });
const p = (children, o = {}) => new Paragraph({ children: Array.isArray(children) ? children : [children], ...o });

// ---------- gaya ----------
const styles = {
  default: {
    document: { run: { font: FONT, size: 22, color: INK }, paragraph: { spacing: { line: 276 } } },
    heading1: { run: { font: FONT, size: 22, bold: true, color: INK }, paragraph: { spacing: { before: 320, after: 120 }, keepNext: true } },
    heading2: { run: { font: FONT, size: 22, italics: true, color: INK }, paragraph: { spacing: { before: 240, after: 100 }, keepNext: true } },
    heading3: { run: { font: FONT, size: 22, italics: true, color: INK }, paragraph: { spacing: { before: 200, after: 80 }, keepNext: true } },
  },
  paragraphStyles: [
    { id: "Body", name: "Body Text Accurance", basedOn: "Normal", quickFormat: true,
      paragraph: { alignment: AlignmentType.JUSTIFIED, indent: { firstLine: 284 }, spacing: { line: 276, after: 0 } } },
    { id: "BodyFirst", name: "Body First Paragraph", basedOn: "Normal", next: "Body", quickFormat: true,
      paragraph: { alignment: AlignmentType.JUSTIFIED, spacing: { line: 276, after: 0 } } },
    { id: "BlockQuote", name: "Block Quotation", basedOn: "Normal", next: "Body", quickFormat: true,
      run: { size: 20 }, paragraph: { alignment: AlignmentType.JUSTIFIED, indent: { left: 567, right: 567 }, spacing: { before: 140, after: 140, line: 260 } } },
    { id: "Hypothesis", name: "Hypothesis", basedOn: "Normal", next: "Body", quickFormat: true,
      run: { italics: true }, paragraph: { alignment: AlignmentType.JUSTIFIED, indent: { left: 567, hanging: 567 }, spacing: { before: 120, after: 120 } } },
    { id: "TableLabel", name: "Table Label", basedOn: "Normal", next: "TableTitle", quickFormat: true,
      run: { size: 18, bold: true }, paragraph: { spacing: { before: 280, after: 0 }, keepNext: true } },
    { id: "TableTitle", name: "Table Title", basedOn: "Normal", quickFormat: true,
      run: { size: 18 }, paragraph: { spacing: { before: 0, after: 80 }, keepNext: true } },
    { id: "TableText", name: "Table Text", basedOn: "Normal", quickFormat: true,
      run: { size: 18 }, paragraph: { spacing: { before: 40, after: 40, line: 240 } } },
    { id: "TableNote", name: "Table Note", basedOn: "Normal", next: "Body", quickFormat: true,
      run: { size: 16 }, paragraph: { alignment: AlignmentType.JUSTIFIED, spacing: { before: 60, after: 240, line: 240 } } },
    { id: "FigCaption", name: "Figure Caption", basedOn: "Normal", next: "Body", quickFormat: true,
      run: { size: 18 }, paragraph: { spacing: { before: 100, after: 240, line: 240 } } },
    { id: "Reference", name: "Reference", basedOn: "Normal", quickFormat: true,
      run: { size: 18 }, paragraph: { alignment: AlignmentType.JUSTIFIED, indent: { left: 340, hanging: 340 }, spacing: { line: 250, after: 30 } } },
    { id: "Unnumbered", name: "Heading Unnumbered", basedOn: "Normal", next: "BodyFirst", quickFormat: true,
      run: { size: 22, bold: true }, paragraph: { spacing: { before: 320, after: 120 }, keepNext: true, outlineLevel: 0 } },
    { id: "Small", name: "Small Text", basedOn: "Normal", quickFormat: true,
      run: { size: 16 }, paragraph: { spacing: { line: 240, after: 0 } } },
    { id: "FootnoteText", name: "footnote text", basedOn: "Normal",
      run: { size: 16 }, paragraph: { alignment: AlignmentType.JUSTIFIED, spacing: { line: 230, after: 0 } } },
  ],
};
const numbering = { config: [{ reference: "check", levels: [{ level: 0, format: LevelFormat.BULLET, text: "\u25A1", alignment: AlignmentType.LEFT,
  style: { paragraph: { indent: { left: 400, hanging: 400 } } } }] }] };

// ---------- bagian bersama ----------
const body = (t, first) => p(typeof t === "string" ? r(t) : t, { style: first ? "BodyFirst" : "Body" });
const small = (children, o = {}) => p(children, { style: "Small", ...o });
const cell = (children, width, o = {}) => new TableCell({ children, width: { size: width, type: WidthType.DXA }, borders: NOB,
  margins: { top: 60, bottom: 60, left: 0, right: 0 }, ...o });

function masthead(issueLine) {
  const cw = [1500, 6638, 1500];
  const side = (lines, align) => cell(lines.map((l, i) => p(r(l.t, { size: l.s || 14, bold: !!l.b, color: l.c || MUTE, characterSpacing: l.sp || 0 }),
    { alignment: align, spacing: { line: 220, after: i === lines.length - 1 ? 0 : 20 } })), 1500,
    { verticalAlign: VerticalAlign.CENTER, margins: { top: 120, bottom: 120, left: 60, right: 60 } });
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: cw, layout: TableLayoutType.FIXED,
    borders: { top: rule(4), bottom: rule(24), left: NONE, right: NONE, insideHorizontal: NONE, insideVertical: NONE },
    rows: [new TableRow({ children: [
      cell([p(new ImageRun({ type: "png", data: fs.readFileSync(path.join(__dirname, "fa-mark.png")), transformation: { width: 44, height: 58 },
        altText: { title: "FA Indonesia", description: "Logo FA Indonesia", name: "FA Indonesia" } }), { alignment: AlignmentType.CENTER, spacing: { before: 0, after: 0, line: 240, lineRule: "auto" } })],
        1500, { verticalAlign: VerticalAlign.CENTER, margins: { top: 120, bottom: 120, left: 60, right: 60 } }),
      cell([
        p(r("Open access  \u00B7  Published in January and July by FA Indonesia", { size: 15, color: MUTE }), { alignment: AlignmentType.CENTER, spacing: { after: 90, line: 240 } }),
        p(r(JOURNAL, { size: 30, color: INK }), { alignment: AlignmentType.CENTER, spacing: { after: 90, line: 300 } }),
        p(r(issueLine, { size: 15, color: MUTE }), { alignment: AlignmentType.CENTER, spacing: { after: 0, line: 240 } }),
      ], 6638, { shading: { type: ShadingType.CLEAR, fill: BAND, color: "auto" }, verticalAlign: VerticalAlign.CENTER,
        margins: { top: 200, bottom: 200, left: 120, right: 120 } }),
      side([{ t: "OPEN ACCESS", s: 14, b: true, c: GOLD, sp: 20 }, { t: "CC BY-SA 4.0" }, { t: "Double-anonymous" }, { t: "peer review" }], AlignmentType.CENTER),
    ] })],
  });
}

const firstHeader = new Header({ children: [p(r(JOURNAL + " 1(1) (2027) xxx\u2013xxx", { size: 15, color: MUTE }),
  { alignment: AlignmentType.CENTER, spacing: { after: 120 } })] });
const runHeader = (left) => new Header({ children: [p([
  r(left, { size: 15, italics: true, color: MUTE }), r("\t" + "Accurance 1(1) (2027) xxx\u2013xxx", { size: 15, italics: true, color: MUTE })],
  { tabStops: [{ type: TabStopType.RIGHT, position: W }], border: { bottom: rule(4, LINE) }, spacing: { after: 200 } })] });
const pageFooter = new Footer({ children: [p(new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: MUTE }), { alignment: AlignmentType.CENTER })] });
const firstFooter = (lines) => new Footer({ children: lines.map((l, i) => small(r(l, { size: 14, color: MUTE }),
  i === 0 ? { border: { top: rule(4, LINE) }, spacing: { before: 0, line: 220 } } : { spacing: { line: 220 } })) });

const page = { size: { width: 11906, height: 16838 }, margin: { top: 1360, bottom: 1360, left: 1134, right: 1134, header: 620, footer: 560 } };

// ---------- 1. NASKAH ----------
function infoAbstract() {
  const L = 2750, G = 288, R = W - L - G;
  const head = (t) => p(r(t, { size: 16, characterSpacing: 60 }), { border: { bottom: rule(4) }, spacing: { before: 60, after: 110, line: 240 } });
  const lab = (t) => small(r(t, { italics: true }), { spacing: { before: 90, line: 240 } });
  const li = (t) => small(r(t));
  const ab = (k, t) => p([r(k + " ", { size: 18, italics: true }), r(t, { size: 18 })], { alignment: AlignmentType.JUSTIFIED, spacing: { after: 50, line: 250 } });
  const b = { top: rule(4), bottom: rule(4), left: NONE, right: NONE };
  const mk = (children, width, borders) => cell(children, width, { borders, margins: { top: 40, bottom: 120, left: 0, right: 0 } });
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [L, G, R], layout: TableLayoutType.FIXED,
    rows: [new TableRow({ children: [
      mk([head("ARTICLE INFO"),
        small(r("Article type:", { italics: true })), li("[Research article / Critical essay / Systematic review / Research note or replication]"),
        lab("Article history:"), li("Received [editorial office]"), li("Revised [editorial office]"), li("Accepted [editorial office]"), li("Available online [editorial office]"),
        lab("Keywords:"), li("[Keyword one]"), li("[Keyword two]"), li("[Keyword three]"), li("[Keyword four]"), li("[Four to six keywords, one per line]"),
        lab("JEL classification:"), li("[M41; M42, where relevant]"),
      ], L, b),
      mk([p(r(""))], G, NOB),
      mk([head("ABSTRACT"),
        ab("Purpose:", "[State what the paper does and why it matters, in one or two sentences.]"),
        ab("Design/methodology/approach:", "[Describe the data, the setting and the method or analytic strategy.]"),
        ab("Findings:", "[Report the main results, with the direction and size of the effects where relevant.]"),
        ab("Originality:", "[Say what is new compared with prior work.]"),
        ab("Implications:", "[Spell out what follows for standard setters, auditors, regulators or those charged with governance.] The structured abstract runs to 200 to 250 words in total. A critical essay uses one unstructured paragraph of 150 to 200 words instead. Write the abstract without citations, undefined abbreviations or footnotes."),
      ], R, b),
    ] })],
  });
}

function sampleTable() {
  const cw = [3638, 1200, 1200, 1200, 1200, 1200];
  const rows = [["Variable", "N", "Mean", "Std. dev.", "Min.", "Max."], ["[Variable 1]", "[000]", "[0.000]", "[0.000]", "[0.000]", "[0.000]"],
    ["[Variable 2]", "[000]", "[0.000]", "[0.000]", "[0.000]", "[0.000]"], ["[Variable 3]", "[000]", "[0.000]", "[0.000]", "[0.000]", "[0.000]"]];
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: cw, layout: TableLayoutType.FIXED,
    rows: rows.map((row, i) => new TableRow({ tableHeader: i === 0, children: row.map((t, j) => new TableCell({
      width: { size: cw[j], type: WidthType.DXA }, margins: { top: 50, bottom: 50, left: 60, right: 60 },
      borders: { left: NONE, right: NONE, top: i === 0 ? rule(8) : NONE, bottom: i === 0 ? rule(4) : i === rows.length - 1 ? rule(8) : NONE },
      children: [p(r(t, { size: 18 }), { style: "TableText", alignment: j === 0 ? AlignmentType.LEFT : AlignmentType.RIGHT })] })) })),
  });
}

function figureBox() {
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [W], layout: TableLayoutType.FIXED,
    rows: [new TableRow({ height: { value: 2400, rule: HeightRule.ATLEAST }, children: [new TableCell({
      width: { size: W, type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER,
      borders: { top: rule(4, LINE), bottom: rule(4, LINE), left: rule(4, LINE), right: rule(4, LINE) },
      children: [p(r("[Insert the figure here: 300 dpi or vector, greyscale-safe, text no smaller than 8 pt]", { size: 18, color: MUTE }), { alignment: AlignmentType.CENTER })] })] })],
  });
}

function checklist(items, title, note) {
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: [W], layout: TableLayoutType.FIXED,
    rows: [new TableRow({ children: [new TableCell({
      width: { size: W, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: BAND, color: "auto" },
      borders: { top: rule(12, GOLD), bottom: rule(4, LINE), left: NONE, right: NONE }, margins: { top: 200, bottom: 200, left: 240, right: 240 },
      children: [
        p(r(title, { size: 22, bold: true }), { spacing: { after: 40 } }),
        p(r(note, { size: 18, italics: true, color: MUTE }), { spacing: { after: 140 } }),
        ...items.map((t) => p(r(t, { size: 19 }), { numbering: { reference: "check", level: 0 }, spacing: { after: 70, line: 260 } })),
      ] })] })],
  });
}

function manuscript() {
  const H1 = (t) => p(r(t), { style: "Heading1" });
  const H2 = (t) => p(r(t), { style: "Heading2" });
  const H3 = (t) => p(r(t), { style: "Heading3" });
  const U = (t) => p(r(t), { style: "Unnumbered" });
  const ref = (parts) => p(parts.map((x) => typeof x === "string" ? r(x, { size: 18 }) : r(x.i, { size: 18, italics: true })), { style: "Reference" });
  const children = [
    masthead("Journal homepage: " + HOME),
    p(r("[Article type]", { size: 17, color: MUTE }), { spacing: { before: 300, after: 80 } }),
    p(r("[Title of the manuscript in sentence case: fifteen words at most, no abbreviations]", { size: 34 }), { spacing: { after: 200, line: 400 } }),
    p(r("[Author names withheld for double-anonymous review]", { size: 24 }), { spacing: { after: 60 } }),
    p(r("Names, affiliations, ORCID iDs, acknowledgements and the corresponding author go in the separate Title Page file, not here.", { size: 16, italics: true, color: MUTE }), { spacing: { after: 260, line: 240 } }),
    infoAbstract(),

    H1("1. Introduction"),
    body("Open with the problem and why it matters now. Then state the gap in the literature, the research question and what the paper does about it. Give the contribution in one separate paragraph, so that a reader who stops there still knows what is new.", true),
    body("Body text is 11-point Times New Roman, justified, in a single column on A4. The first paragraph after a heading has no indent; the paragraphs that follow take a first-line indent, as this one does. Use the styles built into this file (Body Text Accurance, Heading 1 to 3, Table Label, Table Title, Figure Caption, Reference) instead of formatting by hand."),
    body([r("Cite in APA 7th edition: one author (Author, 2021), two authors (Author & Author, 2020), three or more (Author et al., 2023), and with a page for a direct quotation (Author, 2021, p. 14). Keep notes short and few"),
      new FootnoteReferenceRun(1), r(". Do not cite your own work in a way that reveals who you are; write \u201CAuthor (2024)\u201D and list it under Author in the references.")]),

    H1("2. Literature review and theoretical framework"),
    body("Engage the work you build on or dispute, and organise it by argument, not by author. Name the theoretical lens and show how it shapes the research question. End the section with hypotheses, propositions or research questions.", true),
    H2("2.1. Second-level heading in italics"),
    body("Second-level headings are numbered 2.1., 2.2. and set in italics. Use sentence case for every heading.", true),
    H3("2.1.1. Third-level heading"),
    body("Avoid going below the third level. A hypothesis is set off from the text as follows.", true),
    p([r("H1.", { italics: true, bold: true }), r("\t[State the hypothesis in one sentence.]", { italics: true })], { style: "Hypothesis", tabStops: [{ type: TabStopType.LEFT, position: 567 }] }),

    H1("3. Research method"),
    body("Describe the setting, data, sample, measures and the identification or analytic strategy in enough detail for the study to be repeated. Qualitative and critical studies explain how the material was gathered and read, and where the author stands in relation to the field. Report ethics here: informed consent and, where a committee exists, the ethics approval number.", true),
    body("A quotation of forty words or more, including interview material, is set as a block:"),
    p(r("[Quoted passage or interview excerpt, without quotation marks, indented on both sides and one size smaller than the body text.] (Interviewee 7, audit partner)"), { style: "BlockQuote" }),

    H1("4. Results"),
    body("Present the findings in the order of the hypotheses or research questions. Refer to every table and figure in the text before it appears, for example \u201CTable 1 reports the descriptive statistics\u201D and \u201CFig. 1 shows the research model\u201D. Tables are typed in Word and remain editable; they are never pasted as pictures.", true),
    p(r("Table 1"), { style: "TableLabel" }),
    p(r("[Descriptive statistics.]"), { style: "TableTitle" }),
    sampleTable(),
    p([r("Notes: ", { size: 16, italics: true }), r("[Define every variable and abbreviation, give the source of the data, and mark significance as *** p < 0.01, ** p < 0.05, * p < 0.10.] Tables carry three horizontal rules and no vertical lines.", { size: 16 })], { style: "TableNote" }),
    figureBox(),
    p([r("Fig. 1. ", { size: 18, bold: true }), r("[Caption in one sentence, with the source if the figure is not the authors\u2019 own.]", { size: 18 })], { style: "FigCaption" }),

    H1("5. Discussion"),
    body("Say what the findings mean for theory and how they compare with prior work. Deal with rival explanations directly and avoid repeating the results section.", true),

    H1("6. Conclusion"),
    body("Close with the implications for standard setters, audit firms, regulators or those charged with governance, then the limitations and the questions left for future research. Say what the findings mean beyond one jurisdiction.", true),

    U("CRediT authorship contribution statement"),
    body("To be added after review. [In the final version: Author A: Conceptualization, Methodology, Writing \u2013 original draft. Author B: Formal analysis, Writing \u2013 review and editing.]", true),
    U("Funding"),
    body("[Name the funder and the grant number, or write: This research received no external funding.]", true),
    U("Declaration of competing interest"),
    body("[State any financial or personal relationship that could be seen to influence the work, or write: The authors declare no competing interests.]", true),
    U("Data availability"),
    body("[Say where the data and code can be obtained, or why they cannot be shared.]", true),
    U("Declaration of generative AI use"),
    body("[Name the tool and the purpose, for example language editing, or write: No generative AI was used. AI must not generate or alter data, results, images or references, and cannot be listed as an author.]", true),
    U("Acknowledgements"),
    body("To be added after review.", true),
    U("Appendix A. [Title, if an appendix is needed]"),
    body("[Supplementary tables, instruments or interview protocols. Number them Table A.1, Fig. A.1.]", true),

    U("References"),
    ref(["Author, A. A., & Author, B. B. (2024). Title of the article in sentence case. ", { i: "Journal Name in Title Case, 12" }, "(3), 45\u201367. https://doi.org/10.xxxx/xxxxx"]),
    ref(["Author, C. C. (2022). ", { i: "Title of the book in sentence case" }, " (2nd ed.). Publisher. https://doi.org/10.xxxx/xxxxx"]),
    ref(["Author, D. D., & Author, E. E. (2021). Title of the chapter. In F. F. Editor (Ed.), ", { i: "Title of the edited book" }, " (pp. 101\u2013125). Publisher."]),
    ref(["International Auditing and Assurance Standards Board. (2024). ", { i: "International Standard on Sustainability Assurance 5000: General requirements for sustainability assurance engagements" }, ". IFAC."]),
    ref(["Ikatan Akuntan Indonesia. (2024). ", { i: "Standar Akuntansi Keuangan Indonesia" }, ". Dewan Standar Akuntansi Keuangan IAI."]),
    ref(["[At least 30 references for a research article, mostly journal articles from the last ten years, each with its DOI where one exists; self-citation below 10%. Cite standards to the issuing body and year. List in alphabetical order.]"]),

    p(r(""), { pageBreakBefore: true, spacing: { after: 0 } }),
    checklist([
      "The file carries no author names, affiliations, acknowledgements, grant numbers or self-identifying citations, and the document properties (File > Info) are cleared.",
      "The title has fifteen words at most and no abbreviations.",
      "The structured abstract has 200 to 250 words (a critical essay: one paragraph of 150 to 200 words), with four to six keywords.",
      "Every table and figure is numbered, titled, mentioned in the text and editable; figures are 300 dpi or vector.",
      "References follow APA 7th edition, each with a DOI where one exists, and every citation in the text appears in the list.",
      "The five declarations are filled in, with author contributions and acknowledgements left as \u201CTo be added after review\u201D.",
      "The separate Title Page file is complete and all bracketed placeholder text in this file has been replaced.",
      "Naskah Bahasa Indonesia: isi naskah ditulis dalam Bahasa Indonesia, tetapi judul, abstrak, dan keywords tetap dalam bahasa Inggris. Judul, abstrak, dan kata kunci versi Indonesia boleh ditambahkan tepat di bawah kotak Abstract.",
    ], "Before you submit", "Delete this page before sending the manuscript."),
  ];
  return new Document({
    creator: "Accurance", title: "Accurance manuscript template", description: "Anonymised manuscript template",
    styles, numbering,
    footnotes: { 1: { children: [p(r("Footnotes are numbered consecutively, set in 8-point type and kept for points that would interrupt the argument. References belong in the reference list, not in notes.", { size: 16 }), { style: "FootnoteText" })] } },
    sections: [{
      properties: { page, titlePage: true },
      headers: { first: firstHeader, default: runHeader("[Short title of fifty characters at most]") },
      footers: { first: firstFooter([
        "https://doi.org/10.xxxxx/accurance.v1i1.xxx (assigned by the editorial office)",
        "\u00A9 2027 The Author(s). Published by FA Indonesia. This is an open access article under the CC BY-SA 4.0 licence (https://creativecommons.org/licenses/by-sa/4.0/).",
      ]), default: pageFooter },
      children,
    }],
  });
}

// ---------- 2. TITLE PAGE ----------
function titlePage() {
  const U = (t) => p(r(t), { style: "Unnumbered" });
  const field = (k, v) => new TableRow({ children: [
    new TableCell({ width: { size: 2750, type: WidthType.DXA }, borders: { ...NOB, bottom: rule(4, LINE) }, margins: { top: 90, bottom: 90, left: 0, right: 120 },
      children: [p(r(k, { size: 19, italics: true }))] }),
    new TableCell({ width: { size: W - 2750, type: WidthType.DXA }, borders: { ...NOB, bottom: rule(4, LINE) }, margins: { top: 90, bottom: 90, left: 0, right: 0 },
      children: (Array.isArray(v) ? v : [v]).map((t) => p(r(t, { size: 19 }), { spacing: { line: 260 } })) }),
  ] });
  const grid = (rows) => new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [2750, W - 2750], layout: TableLayoutType.FIXED,
    borders: { top: rule(4), bottom: NONE, left: NONE, right: NONE, insideHorizontal: NONE, insideVertical: NONE }, rows: rows.map((x) => field(x[0], x[1])) });
  const author = (n, star) => [
    ["Author " + n + (star ? " *" : ""), "[Full name with academic titles]"],
    ["Affiliation", "[Department, Institution, City, Country]"],
    ["Email and ORCID", "[name@institution.ac.id]  \u00B7  https://orcid.org/[0000-0000-0000-0000]"],
  ];
  const children = [
    masthead("Journal homepage: " + HOME),
    p(r("Title page", { size: 17, color: MUTE }), { spacing: { before: 300, after: 80 } }),
    p(r("[Full title, identical to the title in the anonymised manuscript]", { size: 34 }), { spacing: { after: 160, line: 400 } }),
    p(r("Submit this file separately from the anonymised manuscript. It is seen by the editors only and is never sent to reviewers.", { size: 16, italics: true, color: MUTE }), { spacing: { after: 240, line: 240 } }),
    grid([
      ["Article type", "[Research article / Critical essay / Systematic review / Research note or replication]"],
      ["Manuscript language", "[English / Bahasa Indonesia]"],
      ["Short title", "[Running head of fifty characters at most]"],
      ["Word count", "[Main text, excluding abstract, tables and references]"],
    ]),
    U("Authors"),
    p(r("List every author in the order of publication and mark the corresponding author with an asterisk (*). Add rows for further authors.", { size: 18, color: MUTE }), { spacing: { after: 120 } }),
    grid([...author(1, true), ...author(2), ...author(3), ["Corresponding author", "[Name, postal address, email, telephone]"]]),
    U("CRediT authorship contribution statement"),
    body("[Author A: Conceptualization, Methodology, Writing \u2013 original draft. Author B: Formal analysis, Writing \u2013 review and editing.]", true),
    U("Acknowledgements"),
    body("[Name those who helped but do not qualify as authors, or write: None.]", true),
    U("Funding"),
    body("[Name the funder and the grant number, or write: This research received no external funding.]", true),
    U("Declaration of competing interest"),
    body("[State any financial or personal relationship that could be seen to influence the work, or write: The authors declare no competing interests.]", true),
    p(r(""), { spacing: { after: 200 } }),
    checklist([
      "The manuscript is original and is not under review elsewhere.",
      "All authors approve the submission and take responsibility for its content.",
      "Text reused from our own thesis, working paper or preprint is disclosed and cited.",
      "Any use of generative AI is disclosed in the manuscript.",
      "We agree to publication under CC BY-SA 4.0; the authors keep copyright and grant the journal first publication.",
    ], "Author confirmation", "By submitting, the corresponding author confirms on behalf of all authors that:"),
  ];
  return new Document({
    creator: "Accurance", title: "Accurance title page template", description: "Title page template",
    styles, numbering,
    sections: [{
      properties: { page, titlePage: true },
      headers: { first: firstHeader, default: runHeader("Title page") },
      footers: { first: firstFooter([
        "Send the anonymised manuscript and this title page to ananta@faindonesia.co.id until the online submission system opens.",
        "Accurance: Frontiers in Accounting and Assurance is published by FA Indonesia. Open access under the CC BY-SA 4.0 licence.",
      ]), default: pageFooter },
      children,
    }],
  });
}

(async () => {
  for (const [name, doc] of [["accurance-manuscript-template.docx", manuscript()], ["accurance-title-page-template.docx", titlePage()]]) {
    fs.writeFileSync(path.join(__dirname, name), await Packer.toBuffer(doc));
    console.log("ditulis", name);
  }
})();
