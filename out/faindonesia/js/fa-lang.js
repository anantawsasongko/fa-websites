/* Bahasa ID / EN / 中文 untuk SEMUA halaman FA. v2, 24 Des 2026 (fa_bahasa_20261224.py).
   1. Tombol bahasa selalu ada di header; dibuat di sini bila halaman tidak memuatnya.
   2. Halaman yang punya versi resmi (hreflang) dibuka versi resminya.
   3. Selain itu dipakai kamus /js/fa-i18n.json (terjemahan tertulis: menu, footer, halaman inti).
   4. Kalimat yang belum ada di kamus diterjemahkan otomatis oleh Google; istilah (KAP, PSAK, dst.) dijaga.
   HTML asli tidak berubah, jadi SEO tidak terpengaruh. */
(function () {
  if (window.__faLang) return; window.__faLang = 1;
  var KEY = 'fa-lang', V = '20261224a', D = document, H = D.documentElement;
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
      var w = D.querySelector('header.top .wrap') || D.querySelector('header.nav .w');
      if (!w) return;
      var hr = w.querySelector('.hright');
      if (!hr) { hr = D.createElement('div'); hr.className = 'hright'; w.appendChild(hr); }
      box = D.createElement('div'); box.className = 'lang'; box.setAttribute('role', 'group');
      box.setAttribute('aria-label', 'Bahasa / Language');
      [['id', 'ID'], ['en', 'EN'], ['zh', '中文']].forEach(function (x) {
        var b = D.createElement('button'); b.type = 'button'; b.dataset.lang = x[0]; b.textContent = x[1]; box.appendChild(b);
      });
      hr.appendChild(box);
      if (D.querySelector('header.nav .w')) {
        var s = D.createElement('style');
        s.textContent = 'header .lang{display:flex;border:1px solid rgba(128,128,128,.45);border-radius:2px;overflow:hidden;flex:none}header .lang button{all:unset;cursor:pointer;font-size:11px;letter-spacing:.06em;padding:6px 9px;opacity:.75}header .lang button[aria-pressed="true"]{background:#111;color:#fff;opacity:1}@media(max-width:520px){header.nav .btn.wa{white-space:nowrap;font-size:12px!important;padding:8px 11px!important}header.nav .w{gap:8px!important}header.nav .brand img{width:96px!important;height:auto!important}header .lang button{padding:6px 6px;white-space:nowrap}}';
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
  function cari(t) {
    var v = (KH && KH[t]) || (K && K[t]);
    if (v) return v[idx];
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
  var ISTILAH = /\b(FA Indonesia|CariAkuntan|UpdateSAK|Update SAK|Accurance|Jupiter|Saturn|Venus|Galaxy|INA-CBG|KJPP|KAP|KJA|SABH|PSAK|SAK EMKM|SAK EP|SAK|SBU|BPRS|BPR|BPJS|OJK|IAPI|DSCR|SPPG|KDMP|WTP)\b/;
  function jaga(n) {
    var s = n.data; if (!ISTILAH.test(s)) return;
    var p = n.parentNode, luar = D.createElement('bdi');
    s.split(new RegExp(ISTILAH.source, 'g')).forEach(function (x, i) {
      if (!x) return;
      if (i % 2) { var b = D.createElement('bdi'); b.className = 'notranslate'; b.setAttribute('translate', 'no'); b.textContent = x; luar.appendChild(b); }
      else luar.appendChild(D.createTextNode(x));
    });
    p.replaceChild(luar, n);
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
  function jalan(kamus) {
    if (kamus) { K = kamus.umum; KH = kamus.halaman[location.pathname] || null; POLA = kamus.pola; }
    [].forEach.call(D.querySelectorAll('.brand,.fx-fig figcaption b,.fcp .nm'), function (e) { e.classList.add('notranslate'); });
    var beda = L !== src, sisa, mesin = false;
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
    if (idx !== undefined) new MutationObserver(function (ms) {
      ms.forEach(function (m) {
        if (m.type === 'characterData') { if (m.target.isConnected) terapkan(m.target, false); return; }
        [].forEach.call(m.addedNodes, function (n) { if (n.isConnected && (n.nodeType === 3 || n.nodeType === 1)) terapkan(n, false); });
      });
    }).observe(D.body, { childList: true, subtree: true, characterData: true });
  }
  if (idx === undefined) { if (L !== src) jalan(null); return; }
  fetch('/js/fa-i18n.json?v=' + V).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(jalan, function () { if (L !== src) jalan(null); });
})();
