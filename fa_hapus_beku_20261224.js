#!/usr/bin/env node
/* FA (24 Des 2026 sore): halaman beku (sudah 301 di _worker.js sejak 12 sampai 16 Des, tidak di sitemap) dihapus fisik dari out/faindonesia,
   sama seperti CA pagi harinya. Pengunjung dan Google tidak melihat perbedaan karena worker menjawab 301 lebih dulu; yang hilang hanya
   file-nya, jadi halaman lama tidak bisa muncul lagi bila worker gagal. Syarat hapus: worker mengalihkan URL itu, URL masuk _routes.json,
   tujuan akhirnya halaman di sitemap. Idempoten, --dry. Batal: git revert. JALANKAN sesudah fa_lipat_halaman_20261224.py. */
const fs = require('fs'), path = require('path'), R = path.join(__dirname, 'out/faindonesia'), DRY = process.argv.includes('--dry');
const w = fs.readFileSync(R + '/_worker.js', 'utf8'), f = new Function(w.slice(w.indexOf('/* LEBUR13:start'), w.indexOf('/* LIPAT24:end */')) + ';return p=>lipat24(p)||prod16(p)||lebur(p)')();
const inc = JSON.parse(fs.readFileSync(R + '/_routes.json')).include.map(x => new RegExp('^' + x.replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*') + '$'));
const sm = new Set([...fs.readFileSync(R + '/sitemap.xml', 'utf8').matchAll(/<loc>https:\/\/[^/]+(\/[^<]*)</g)].map(m => m[1]));
const hapus = [], tahan = [], lain = [];
(function jalan(d) { for (const e of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, e.name); if (e.isDirectory()) jalan(p); else if (e.name === 'index.html') {
  const u = ('/' + path.relative(R, d) + '/').replace('//', '/'); if (sm.has(u)) continue; const r = f(u);
  if (!r) lain.push(u); else if (inc.some(x => x.test(u)) && sm.has(r.split('#')[0])) hapus.push(p); else tahan.push(u + ' -> ' + r); } } })(R);
if (!DRY) for (const p of hapus) { fs.unlinkSync(p); let d = path.dirname(p); while (d !== R && !fs.readdirSync(d).length) { fs.rmdirSync(d); d = path.dirname(d); } }
console.log('dihapus', hapus.length, '| ditahan', tahan.length, tahan.slice(0, 5), '| tidak di sitemap tanpa redirect', lain);
