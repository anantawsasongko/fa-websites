# Paket OJS Accurance (siap pasang begitu hosting ada)

Dibuat 17 Des 2026. Isi teks lengkap (scope EN/ID, kebijakan, guidelines) diambil dari halaman live
faindonesia.co.id/frontiers-in-accounting-and-assurance/ dan Claude Doc "paket pendirian jurnal". Di OJS cukup salin dari sana.

## 1. Hosting dan subdomain
- Syarat server: PHP 8.1 sampai 8.3 (ekstensi mbstring, xml, intl, zip, gd, curl), MySQL/MariaDB, cron job, SSL. Shared hosting 1 GB RAM cukup untuk tahap awal.
- Alamat: journal.faindonesia.co.id. DNS di Cloudflare: record A ke IP hosting, Proxy ON, SSL/TLS mode Full. Jangan sentuh record MX/SPF (ImprovMX).
- Versi: rilis LTS OJS terbaru yang stabil saat install (cek pkp.sfu.ca/software/ojs/download). Folder files_dir DI LUAR public_html.

## 2. Install (urutan)
1. Buat database + user di cPanel. 2. Upload paket OJS (tar.gz), extract ke public_html subdomain. 3. Buat folder ~/ojs_files (chmod 755).
4. Buka https://journal.faindonesia.co.id, isi installer: locale English + Bahasa Indonesia, admin user (email ananta.w.sasongko@gmail.com, password diisi Bos sendiri), files_dir ~/ojs_files, database.
5. Cron: `0 * * * * php ~/public_html/tools/runScheduledTasks.php`. 6. config.inc.php: `base_url = "https://journal.faindonesia.co.id"`, `force_ssl = On`, `restful_urls = On`.
7. Administration > Hosted Journals > Create: path `accurance`.

## 3. Isian Settings
| Menu | Field | Isi |
|---|---|---|
| Journal > Masthead | Journal title | Accurance: Frontiers in Accounting and Assurance |
| | Journal initials / Abbreviation | ACC / Accurance |
| | Publisher | FA Indonesia |
| | Online ISSN | kosong sampai ISSN terbit |
| | Journal summary | An open-access, double-blind peer-reviewed journal on accounting, auditing and assurance, in English and Bahasa Indonesia. Published twice a year, January and July, by FA Indonesia. |
| | Editorial Team | Farhani Kautsar Nugraha, S.E., M.S.A., Ak., CA (Editor-in-Chief, ITB Tuban); Dr. (C) Ananta Wahyu Sasongko, S.E., M.S.A., Ak., CPA, ASEAN CPA, CTT, FMVA, FPAP (Co-Editor-in-Chief, Universitas Merdeka Malang); Dr. (C) Dwi Haryadi Nugraha, S.S.T., M.Si., Ak., CA, BKP, ASEAN CPA, CPA, CFI (Co-Editor-in-Chief, ITB STIKOM Bali) |
| | About the Journal | teks halaman /about/ |
| Journal > Contact | Principal contact | Tim Redaksi Accurance, jurnal@faindonesia.co.id (sementara ananta@faindonesia.co.id) |
| Journal > Sections | Sections | Research Articles (ABS required, 250 kata); Critical Essays; Systematic Reviews; Research Notes and Replications |
| Website > Appearance | Theme | Default; Colour #0c0d10; Typography Noto Sans/Noto Serif; Journal style sheet = accurance-ojs.css |
| | Logo / Homepage image / Favicon | sampul SVG Vol. 1 No. 1 (export PNG 600x840), favicon FA |
| | Footer | Accurance is published by FA Indonesia under CC BY-SA 4.0. Contact: jurnal@faindonesia.co.id |
| Website > Setup | Languages | UI + Forms + Submissions: English (primary), Bahasa Indonesia |
| | Navigation | Home, Current, Archives, About (submenu: About the Journal, Editorial Team, Submissions, Policies, Contact), Announcements |
| Website > Plugins | aktifkan | Google Scholar Indexing, Dublin Core, OAI-PMH, Usage Statistics, Custom Block Manager, Static Pages, PDF.js Viewer, Crossref (nanti saat DOI) |
| Workflow > Submission | Author Guidelines | teks halaman /submissions/ + link template Word (faindonesia.co.id/files/accurance/...) |
| | Submission Checklist | 5 butir sama dengan halaman /submissions/ |
| | Metadata | Keywords, Languages, References, Funding, Data availability wajib saat submit |
| Workflow > Review | Default review mode | Anonymous Reviewer/Anonymous Author (double-blind); response 2 minggu, completion 3 minggu |
| | Review form | 6 pertanyaan: contribution, theory, method, evidence, implications, recommendation + alasan |
| Workflow > Emails | Sender | Tim Redaksi Accurance <jurnal@faindonesia.co.id>; signature: Accurance Editorial Office, FA Indonesia |
| Distribution > License | Copyright | Author; License CC BY-SA 4.0 |
| Distribution > Indexing | Description, keywords | accounting, auditing, assurance, sustainability assurance, audit technology |
| Distribution > Access | Open access | Yes |
| Policies (Static Pages) | Peer Review, Publication Ethics, Plagiarism, Generative AI, Open Access | teks halaman /policies/ |

## 4. Peran pengguna
- Journal Manager + Editor: Farhani, Ananta, Dwi. Section editor per section dipilih setelah dewan bertambah. Reviewer: 6 mitra bestari dari kampus lain.

## 5. Setelah OJS live
1. Uji 1 submission dummy end-to-end, lalu hapus.
2. Ganti tombol "Submit a manuscript" di fa_jurnal_20261217.py (MAILTO) ke https://journal.faindonesia.co.id/index.php/accurance/about/submissions, jalankan script, cek live.
3. Arsip: terbitan tetap dari issues.json di FA (SEO) dan di OJS (syarat ISSN/Sinta); canonical artikel di OJS.
4. Daftarkan Google Scholar, Garuda, lalu ISSN dengan URL OJS.
