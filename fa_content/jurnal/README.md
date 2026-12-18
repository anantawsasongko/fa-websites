# Menerbitkan artikel Accurance (tanpa OJS, di faindonesia.co.id) supaya terbaca Google Scholar

Syarat Google Scholar (scholar.google.com/intl/en/scholar/inclusion.html, dibaca 19 Des 2026): tiap artikel punya URL sendiri, abstrak lengkap tampil tanpa klik,
meta citation_* lengkap, PDF satu folder dengan halaman abstrak, PDF bisa dicari teksnya dan maksimal 5 MB. Tidak ada formulir pendaftaran: Scholar merayapi sendiri
(artikel baru biasanya beberapa minggu). Masalah indeks: scholar-support@google.com dengan contoh URL.

1. Simpan PDF final di out/faindonesia/frontiers-in-accounting-and-assurance/article/<slug>/<slug>.pdf (export dari Word, bukan scan; maks 5 MB).
2. Isi fa_content/jurnal/issues.json:
   [{"vol":1,"no":1,"year":2027,"month":"January","articles":[{
     "slug":"...","title":"...","type":"Research article","lang":"en",
     "authors":[{"name":"Nama Lengkap TANPA gelar","aff":"Institusi","orcid":"https://orcid.org/..."}],
     "abstract":"abstrak lengkap","keywords":["..."],"pages":"1-18","date":"2027/1/31",
     "doi":"(opsional)","references":["(opsional) satu string per referensi"]}]}]
3. python3 fa_jurnal_20261217.py --artikel   (HANYA halaman artikel + Archives + sitemap; script berhenti kalau ada syarat Scholar yang belum dipenuhi)
   JANGAN jalankan tanpa --artikel lalu commit: menimpa halaman jurnal lain dan membuang menu 5 tab.
4. commit, push, cek live, lalu request indexing URL artikel di Search Console (maks 8 per hari).
5. Setelah SK ISSN terbit: isi ISSN = "...." di fa_jurnal_20261217.py supaya meta citation_issn ikut tertulis.

Lisensi: CC BY-SA 4.0 (sejak 19 Des 2026). Badge: fa_content/jurnal/cc-by-sa.svg (resmi dari github.com/creativecommons/cc-assets).
Jangan menulis nomor ISSN sebelum SK ISSN terbit. Jangan menulis "terindeks Google Scholar" sebelum artikel benar-benar muncul di Scholar. Jangan memuat artikel yang belum lolos review.
