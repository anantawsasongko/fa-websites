# Menerbitkan artikel FAA (tanpa OJS, di faindonesia.co.id)
1. Simpan PDF artikel di out/faindonesia/frontiers-in-accounting-and-assurance/pdf/<slug>.pdf
2. Isi fa_content/jurnal/issues.json:
   [{"vol":1,"no":1,"year":2027,"month":"June","articles":[{"slug":"...","title":"...","authors":[{"name":"...","aff":"..."}],
     "abstract":"...","keywords":["..."],"pages":"1-18","pdf":"/frontiers-in-accounting-and-assurance/pdf/<slug>.pdf","date":"2027/06/30"}]}]
3. python3 fa_jurnal_20261217.py, commit, push. Halaman Archives dan halaman artikel (dengan meta citation_* untuk Google Scholar) terbentuk otomatis.
Jangan menulis nomor ISSN sebelum SK ISSN terbit. Jangan memuat artikel yang belum lolos review.
