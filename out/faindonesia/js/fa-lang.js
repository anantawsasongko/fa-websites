/* Bahasa ID / EN / 中文 untuk SEMUA halaman FA. v2, 24 Des 2026 (fa_bahasa_20261224.py).
   1. Tombol bahasa selalu ada di header; dibuat di sini bila halaman tidak memuatnya.
   2. Halaman yang punya versi resmi (hreflang) dibuka versi resminya.
   3. Selain itu dipakai kamus /js/fa-i18n.json (terjemahan tertulis: menu, footer, halaman inti).
   4. Kalimat yang belum ada di kamus diterjemahkan otomatis oleh Google; istilah (KAP, PSAK, dst.) dijaga.
   HTML asli tidak berubah, jadi SEO tidak terpengaruh. */
(function () {
  if (window.__faLang) return; window.__faLang = 1;
  var KEY = 'fa-lang', V = '20261226a', D = document, H = D.documentElement;
  var GT = { id: 'id', en: 'en', zh: 'zh-CN' };
  var src = (H.lang || 'id').slice(0, 2).toLowerCase(), pick = null;
  try { pick = localStorage.getItem(KEY); } catch (e) {}
  if (!GT[pick]) pick = null;

  function alt(l) {
    var a = D.querySelector('link[rel="alternate"][hreflang="' + l + '"]') ||
            (l === 'zh' && D.querySelector('link[rel="alternate"][hreflang^="zh"]'));
    if (!a) return null;
    try { var u = new URL(a.href, location.href); return u.pathname === location.pathname ? null : u.pathname; } catch (e) { return null; }
  }
  function cookie(v) {
    var host = location.hostname, exp = v ? '' : ';expires=Thu, 01 Jan 1970 00:00:00 GMT';
    ['', ';domain=' + host, ';domain=.' + host.replace(/^www\./, '')].forEach(function (d) {
      D.cookie = 'googtrans=' + (v || '') + ';path=/' + d + exp;
    });
  }
  function go(l) {
    try { localStorage.setItem(KEY, l); } catch (e) {}
    if (l === src) cookie(null);
    var a = alt(l); if (a) location.href = a; else location.reload();
  }

  /* tombol */
  function tombol() {
    var box = D.querySelector('header .lang');
    if (!box) {
      var w = D.querySelector('header.top .wrap') || D.querySelector('header.bar .wrap') || D.querySelector('header.nav .w');
      if (!w) return;
      var hr = w.querySelector('.hright');
      if (!hr) { hr = D.createElement('div'); hr.className = 'hright'; w.appendChild(hr); }
      box = D.createElement('div'); box.className = 'lang'; box.setAttribute('role', 'group');
      box.setAttribute('aria-label', 'Bahasa / Language');
      [['id', 'ID'], ['en', 'EN'], ['zh', '中文']].forEach(function (x) {
        var b = D.createElement('button'); b.type = 'button'; b.dataset.lang = x[0]; b.textContent = x[1]; box.appendChild(b);
      });
      hr.appendChild(box);
      if (getComputedStyle(box).display !== 'flex') {
        var s = D.createElement('style');
        s.textContent = 'header .lang button{white-space:nowrap}header.nav .btn.wa,header.nav .pill a{white-space:nowrap}@media(max-width:1100px){header.nav .pill{display:none}}header.bar .hright{margin-left:auto;padding-left:14px;flex:none}@media(max-width:820px){header.bar .wrap>:first-child{order:-2}header.bar .wrap>.hright{order:-1;margin-left:auto}}header .lang{display:flex;border:1px solid rgba(128,128,128,.45);border-radius:2px;overflow:hidden;flex:none}header .lang button{all:unset;cursor:pointer;font-size:11px;letter-spacing:.06em;padding:6px 9px;opacity:.75}header .lang button[aria-pressed="true"]{background:#111;color:#fff;opacity:1}@media(max-width:520px){header.nav .btn.wa{white-space:nowrap;font-size:12px!important;padding:8px 11px!important}header.nav .w{gap:8px!important}header.nav .brand img{width:96px!important;height:auto!important}header .lang button{padding:6px 6px;white-space:nowrap}}';
        D.head.appendChild(s);
      }
    }
    box.classList.add('notranslate'); box.setAttribute('translate', 'no');
    [].forEach.call(box.querySelectorAll('button'), function (b) {
      b.setAttribute('aria-pressed', b.dataset.lang === (pick || src) ? 'true' : 'false');
      b.addEventListener('click', function () { go(b.dataset.lang); });
    });
  }

  /* pindah ke versi resmi, kecuali pengunjung baru saja memilih link dari versi itu */
  var a = pick && pick !== src ? alt(pick) : null;
  if (a) {
    var dari = ''; try { var r = new URL(D.referrer); if (r.host === location.host) dari = r.pathname; } catch (e) {}
    if (dari !== a) { location.replace(a); return; }
    pick = src in GT ? src : null;
  }
  tombol();
  var L = pick || src;
  if (L === 'id' && src === 'id') { if (/googtrans=/.test(D.cookie)) cookie(null); return; }

  /* kamus */
  var K = null, KH = null, POLA = [], idx = { en: 0, zh: 1, ja: 0, ko: 0 }[L];
  var LEWAT = 'script,style,noscript,template,textarea,svg,font,.notranslate,[translate="no"]';
  function rapi(t) { return t.replace(/\s+/g, ' ').trim(); }
  var BLN = { Jan: 1, Januari: 1, Feb: 2, Februari: 2, Mar: 3, Maret: 3, Apr: 4, April: 4, Mei: 5, Jun: 6, Juni: 6, Jul: 7, Juli: 7, Agu: 8, Agt: 8, Agustus: 8, Sep: 9, September: 9, Okt: 10, Oktober: 10, Nov: 11, November: 11, Des: 12, Desember: 12 };
  var MON = ['', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  function tanggal(t) {
    var m = /^(· )?(\d{1,2}) ([A-Z][a-z]+) (\d{4})(?: · (\d+) menit baca)?$/.exec(t); if (!m || !BLN[m[3]]) return null;
    var b = BLN[m[3]], d = idx ? m[4] + ' 年 ' + b + ' 月 ' + m[2] + ' 日' : m[2] + ' ' + MON[b] + ' ' + m[4];
    return (m[1] || '') + d + (m[5] ? (idx ? ' · 阅读 ' + m[5] + ' 分钟' : ' · ' + m[5] + ' min read') : '');
  }
  function cari(t) {
    var v = (KH && KH[t]) || (K && K[t]);
    if (v) return v[idx];
    if ((v = tanggal(t))) return v;
    for (var i = 0; i < POLA.length; i++) { var re = new RegExp(POLA[i][0]); if (re.test(t)) return t.replace(re, POLA[i][1 + idx]); }
    return null;
  }
  function simpul(akar) {
    var o = [], n;
    if (akar.nodeType === 3) return [akar];
    var w = D.createTreeWalker(akar, NodeFilter.SHOW_TEXT);
    while ((n = w.nextNode())) o.push(n);
    return o;
  }
  function kunci(n) {            // hasil kamus tidak boleh diterjemahkan lagi oleh Google
    var p = n.parentNode, b = D.createElement('bdi');
    b.className = 'notranslate'; b.setAttribute('translate', 'no');
    p.insertBefore(b, n); b.appendChild(n);
  }
  function terapkan(akar, mesin) {
    var sisa = [];
    simpul(akar).forEach(function (n) {
      var p = n.parentElement; if (!p || p.closest(LEWAT)) return;
      var t = rapi(n.data); if (!/[A-Za-z]{2}/.test(t)) return;
      var v = idx === undefined ? null : cari(t);
      if (v === null) { sisa.push(n); return; }
      if (v !== t) {
        if (p.closest('#cek-siap')) p.setAttribute('data-idn', t);
        n.data = (/^\s/.test(n.data) ? ' ' : '') + v + (/\s$/.test(n.data) ? ' ' : '');
      }
      if (mesin) kunci(n);
    });
    return sisa;
  }
  /* Istilah yang berdiri sendiri (sel tabel, tombol, label) dikunci: tanpa konteks, Google mengubah KAP jadi "hood".
     Di dalam kalimat dibiarkan utuh supaya susunan dan spasinya benar. */
  var ISTILAH = /^(?:(?:by|FA Indonesia|FA Apps|FA|CariAkuntan|UpdateSAK|Update SAK|Accurance|Jupiter|Saturn|Venus|Galaxy|INA-CBG|KJPP|KAP|KJA|SABH|PSAK|SAK EMKM|SAK EP|SAK|SBU|BPRS|BPR|BPJS|OJK|IAPI|DSCR|SPPG|KDMP|WTP|[\d()]+)[\s,.:\/·&]*)+$/;
  /* Singkatan dan istilah yang selalu salah diterjemahkan ditulis lengkap dulu sebelum diserahkan ke Google. */
  var GANTI = [
    ['Tim FA Indonesia', 'Tim dari FA Indonesia'], ['tim FA Indonesia', 'tim dari FA Indonesia'],
    ['RM (?:Bank|bank)', 'relationship manager bank'], ['KAP', 'kantor akuntan publik'], ['KJA', 'kantor jasa akuntansi'], ['KJPP', 'kantor jasa penilai publik'],
    ['KKP', 'kantor konsultan pajak'], ['KMK', 'kredit modal kerja'], ['LK', 'laporan keuangan'], ['CALK', 'catatan atas laporan keuangan'], ['RS', 'rumah sakit'], ['[Ww]alkthrough SCOT', 'uji penelusuran transaksi signifikan'], ['SCOT', 'transaksi signifikan'], ['SIM', 'sistem informasi manajemen'], ['LAI', 'laporan auditor independen'], ['RUPS', 'rapat umum pemegang saham'],
    ['WTP', 'wajar tanpa pengecualian'], ['WDP', 'wajar dengan pengecualian'],
    ['[Pp]lafon kredit', 'batas kredit'], ['[Pp]lafon', 'batas kredit'], ['[Dd]ana cair', 'dana dicairkan'], ['[Kk]redit cair', 'kredit dicairkan'], ['cair', 'dicairkan'], ['Cair', 'Dicairkan'],
    ['[Pp]erapian', 'penataan'], ['peredaran usaha', 'omzet'], ['[Tt]erima beres', 'dikerjakan lengkap'], ['chip in', 'penyertaan modal'], ['akad', 'penandatanganan perjanjian']
  ].map(function (x) { return [new RegExp('(^|[^A-Za-z(-])' + '(?:' + x[0] + ')(?![A-Za-z-])', 'g'), '$1' + x[1]]; });
  /* Mandarin: tanpa ini Google menerjemahkan nama aplikasi menjadi nama planet. */
  var PRODUK = /\b((?:Saturn|Jupiter|Venus|Galaxy)(?: by FA Indonesia)?|FA Indonesia)\b/;
  function pecah(n) {
    var luar = D.createElement('bdi');
    n.data.split(new RegExp(PRODUK.source, 'g')).forEach(function (x, i) {
      if (!x) return;
      if (i % 2) { var b = D.createElement('bdi'); b.className = 'notranslate'; b.setAttribute('translate', 'no'); b.textContent = '\u00a0' + x + '\u00a0'; luar.appendChild(b); }
      else { var t = D.createTextNode(x); luar.appendChild(t); if (rapi(x)) ganti(t); }
    });
    n.parentNode.replaceChild(luar, n);
  }
  function jaga(n) {
    if (ISTILAH.test(rapi(n.data))) { kunci(n); return; }
    if (src !== 'id') return;
    if (L === 'zh' && PRODUK.test(n.data)) { pecah(n); return; }
    ganti(n);
  }
  function ganti(n) {
    var s = n.data; GANTI.forEach(function (g) { s = s.replace(g[0], g[1]); });
    if (s !== n.data) n.data = /^\s*[A-Z]/.test(n.data) ? s.replace(/^(\s*)([a-z])/, function (_, a, b) { return a + b.toUpperCase(); }) : s;
  }
  function google() {
    cookie('/' + src + '/' + GT[L]);
    var st = D.createElement('style');
    st.textContent = '.goog-te-banner-frame,.skiptranslate>iframe,iframe.skiptranslate,#goog-gt-tt,.goog-te-balloon-frame,.VIpgJd-ZVi9od-ORHb-OEVmcd,.VIpgJd-ZVi9od-aZ2wEe-wOHMyf{display:none!important;visibility:hidden!important}' +
      'body{top:0!important;position:static!important}.goog-text-highlight{background:none!important;box-shadow:none!important}#fa-gt{display:none}';
    D.head.appendChild(st);
    var d = D.createElement('div'); d.id = 'fa-gt'; D.body.appendChild(d);
    window.faGtInit = function () {
      try { new window.google.translate.TranslateElement({ pageLanguage: src, autoDisplay: false }, 'fa-gt'); } catch (e) {}
    };
    var s = D.createElement('script'); s.id = 'fa-gt-js'; s.async = true;
    s.src = 'https://translate.google.com/translate_a/element.js?cb=faGtInit';
    D.body.appendChild(s);
  }
  function nilaiOpsi(r) {
    var f = function (o) { o.setAttribute('value', rapi(o.textContent)); };
    if (r.matches && r.matches('option:not([value])')) f(r);
    [].forEach.call(r.querySelectorAll('option:not([value])'), f);
  }
  function jalan(kamus) {
    if (kamus) { K = kamus.umum; KH = kamus.halaman[location.pathname] || null; POLA = kamus.pola; }
    [].forEach.call(D.querySelectorAll('.brand,.fx-fig figcaption b,.fcp .nm'), function (e) { e.classList.add('notranslate'); });
    var beda = L !== src, sisa, mesin = false;
    /* nilai form tetap bahasa asli: tanpa ini pilihan dropdown terkirim ke WhatsApp dan email dalam bahasa terjemahan */
    nilaiOpsi(D);
    if (idx !== undefined) [].forEach.call(D.querySelectorAll('[placeholder]'), function (e) { var v = cari(rapi(e.placeholder)); if (v) e.placeholder = v; });
    if (beda) {                   // hitung dulu: perlu mesin atau kamus sudah lengkap?
      mesin = simpul(D.body).some(function (n) {
        var p = n.parentElement; if (!p || p.closest(LEWAT) || p.closest('#faai,#faai-b,[hidden]')) return false;
        var t = rapi(n.data); return /[A-Za-z]{2}/.test(t) && (idx === undefined || cari(t) === null);
      });
    }
    if (L === 'id') [].forEach.call(D.querySelectorAll('header nav,footer'), function (e) { e.classList.add('notranslate'); });
    sisa = terapkan(D.body, mesin);
    if (mesin) {
      [].forEach.call(D.querySelectorAll('.fx17>summary'), function (e) { e.classList.add('notranslate'); });
      sisa.forEach(jaga); google();
    } else {
      if (beda) { H.lang = L; if (KH && KH['#title']) D.title = KH['#title'][idx]; }
      cookie(null);
    }
    new MutationObserver(function (ms) {
      ms.forEach(function (m) {
        if (m.type === 'characterData') { if (m.target.isConnected) terapkan(m.target, false); return; }
        [].forEach.call(m.addedNodes, function (n) { if (n.nodeType === 1) nilaiOpsi(n); if (n.isConnected && (n.nodeType === 3 || n.nodeType === 1)) terapkan(n, false); });
      });
    }).observe(D.body, { childList: true, subtree: true, characterData: true });
  }
  if (idx === undefined) { if (L !== src) jalan(null); return; }
  fetch('/js/fa-i18n.json?v=' + V).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(jalan, function () { if (L !== src) jalan(null); });
})();
