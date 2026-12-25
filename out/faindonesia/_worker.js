/* Pembayaran online FA Indonesia lewat Midtrans Snap (27 Okt 2026).
   Hanya route /api/* yang masuk ke sini (lihat _routes.json); halaman statis dilayani langsung oleh Pages,
   jadi _headers dan _redirects tetap berlaku.

   Environment variables di Cloudflare Pages project faindonesia-web (Settings > Variables and Secrets):
     MIDTRANS_SERVER_KEY   (Secret)  Server Key dari dashboard Midtrans
     MIDTRANS_CLIENT_KEY   (Text)    Client Key dari dashboard Midtrans
     MIDTRANS_PRODUCTION   (Text)    "true" untuk live, kosong/"false" untuk sandbox
   Selama MIDTRANS_SERVER_KEY belum diisi, tombol Bayar Online tidak tampil dan /bayar/ tetap pakai transfer manual.

   Endpoint:
     GET  /api/pay/config          -> {enabled, production, clientKey}
     POST /api/pay/create          -> {token, redirect_url, order_id}   (harga dihitung di server)
     GET  /api/pay/status?order_id -> status + akses (kode Audit Ready / info e-book) bila lunas
     POST /api/pay/notify          -> webhook Midtrans (Payment Notification URL), cek signature, log ke Google Sheet
*/
const PRODUCTS = {
  "ar-day":     { name: "FA Jupiter Audit Ready Day Pass", price: 39000,  kind: "lic", lic: "D" },
  "ar-year":    { name: "FA Jupiter Audit Ready Tahunan",  price: 249000, kind: "lic", lic: "Y" },
  "eb-psp":     { name: "E-book Prosedur Audit Substantif Primer", price: 129000, kind: "ebook" },
  "eb-auditee": { name: "E-book Audit untuk Auditee UMKM", price: 59000, kind: "ebook" },
  "eb-lkumkm":  { name: "E-book Menyusun Laporan Keuangan UMKM", price: 69000, kind: "ebook" },
  "eb-akmen":   { name: "E-book Akuntansi Manajemen untuk UMKM", price: 49000, kind: "ebook" },
  "eb-iso":     { name: "E-book Panduan ISO 22000", price: 59000, kind: "ebook" },
  "eb-makacua": { name: "E-book Social Responsibility Makacua", price: 39000, kind: "ebook" },
  "eb-paket":   { name: "Paket 6 E-book Penerbit FA", price: 299000, kind: "ebook" },
  "ai-50":      { name: "Paket Asisten AI 50 Pertanyaan", price: 25000, kind: "ai", credits: 50 },
  "ai-300":     { name: "Paket Asisten AI 300 Pertanyaan", price: 99000, kind: "ai", credits: 300 },
  /* PAID13:start (fa_semua_berbayar_20261113.py) */
  "kk-118": {"name": "Kertas Kerja PSAK 118 (Excel) + Konsultasi WhatsApp", "price": 25000, "kind": "file", "files": [["Kertas Kerja PSAK 118 (Excel)", "kertas-kerja-psak-118-updatesak.xlsx"]]},
  "kk-116": {"name": "Kertas Kerja PSAK 116 (Excel) + Konsultasi WhatsApp", "price": 25000, "kind": "file", "files": [["Kertas Kerja PSAK 116 (Excel)", "kertas-kerja-psak-116-updatesak.xlsx"]]},
  "kk-109": {"name": "Kertas Kerja PSAK 109 (Excel) + Konsultasi WhatsApp", "price": 25000, "kind": "file", "files": [["Kertas Kerja PSAK 109 (Excel)", "kertas-kerja-psak-109-updatesak.xlsx"]]},
  "kk-115": {"name": "Kertas Kerja PSAK 115 (Excel) + Konsultasi WhatsApp", "price": 25000, "kind": "file", "files": [["Kertas Kerja PSAK 115 (Excel)", "kertas-kerja-psak-115-updatesak.xlsx"]]},
  "kk-paket": {"name": "Paket 4 Kertas Kerja PSAK (Excel) + Konsultasi WhatsApp", "price": 75000, "kind": "file", "files": [["Kertas Kerja PSAK 118 (Excel)", "kertas-kerja-psak-118-updatesak.xlsx"], ["Kertas Kerja PSAK 116 (Excel)", "kertas-kerja-psak-116-updatesak.xlsx"], ["Kertas Kerja PSAK 109 (Excel)", "kertas-kerja-psak-109-updatesak.xlsx"], ["Kertas Kerja PSAK 115 (Excel)", "kertas-kerja-psak-115-updatesak.xlsx"]]},
  "tpl-sabh": {"name": "Template Laporan Tahunan PT untuk SABH (Word, PDF, Excel) + Konsultasi WhatsApp", "price": 49000, "kind": "file", "files": [["Template Word", "sabh/template-laporan-tahunan-pt-sabh-fa-indonesia.docx"], ["Contoh PDF", "sabh/template-laporan-tahunan-pt-sabh-fa-indonesia.pdf"], ["Excel Format FA Jupiter", "sabh/template-data-laporan-tahunan-sabh-fa-jupiter.xlsx"]]},
  "psak118-kit": {"name": "PSAK 118 Studio (Aplikasi) + Toolkit Excel + Panduan PDF + Konsultasi WhatsApp", "price": 49000, "kind": "file", "files": [["PSAK 118 Studio (aplikasi, buka di browser)", "psak118/fa-psak118-studio.html"], ["Toolkit Excel PSAK 118", "psak118/fa-psak118-implementation-toolkit.xlsx"], ["Panduan Implementasi (PDF)", "psak118/fa-psak118-panduan-implementasi.pdf"]]},
  "us-materi": {"name": "Paket Materi Studi Kasus UpdateSAK (PDF) + Konsultasi WhatsApp", "price": 99000, "kind": "file", "files": [["Paket Materi (ZIP)", "zip/paket-materi-studi-kasus-updatesak.zip"]], "prefix": "us-materi/"},
  "us-dosen": {"name": "Paket Materi Ajar Dosen UpdateSAK (PDF) + Konsultasi WhatsApp", "price": 99000, "kind": "file", "files": [["Paket Materi Ajar (ZIP)", "zip/paket-materi-ajar-dosen-updatesak.zip"]], "prefix": "us-dosen/"},
  "saturn-kk": {"name": "Pustaka Kertas Kerja FA Saturn (Excel, 6 industri) + Konsultasi WhatsApp", "price": 199000, "kind": "file", "files": [["Pustaka Kertas Kerja (ZIP)", "zip/pustaka-kertas-kerja-fa-saturn.zip"]], "prefix": "saturn/", "back": "/saturn/"},
  "tpl-jupiter": {"name": "Template Excel FA Jupiter + Konsultasi WhatsApp", "price": 25000, "kind": "unlock", "back": "/audit-ready/"},
  "tpl-rs-abc": {"name": "Template Excel Unit Cost RS (FA Venus) + Konsultasi WhatsApp", "price": 25000, "kind": "unlock", "back": "/kalkulator-unit-cost-rumah-sakit/"},
  "tpl-rs-obat": {"name": "Template Excel ABC-VEN Obat RS (FA Venus) + Konsultasi WhatsApp", "price": 25000, "kind": "unlock", "back": "/analisis-abc-ven-obat-rumah-sakit/"},
  "tpl-rs-coding": {"name": "Template Excel Cek Koding BPJS (FA Venus) + Konsultasi WhatsApp", "price": 25000, "kind": "unlock", "back": "/cek-koding-bpjs-ina-cbg/"},
  "tpl-rs-ai": {"name": "Template Excel Analis AI RS (FA Venus) + Konsultasi WhatsApp", "price": 25000, "kind": "unlock", "back": "/analis-ai-rumah-sakit/"},
  /* PAID13:end */
  "rekon-edc": { name: "Jupiter Rekonsiliasi EDC dan QRIS", price: 24900, kind: "unlock", back: "/audit-ready/rekonsiliasi-edc-qris/" }, /* fa_rekon_edc_20261225.py */
  "custom":     { name: "Layanan FA Indonesia", price: 0, kind: "service" }
};
const SITE = "https://faindonesia.co.id";
const SHEET = "https://script.google.com/macros/s/AKfycbzBAfPUXS1F9zcnRBz_Xg7-IhKRrLtyOtoNY9342G2gsXwgThcXwxcwq-VE3ywgK8Dniw/exec";
/* Sama persis dengan app Audit Ready (FA Jupiter): kode FAC-<D|Y><YYMMDD>-<4>-<cek4>. */
const LIC_SECRET = "fa-ar-7Qm2x9Lr-2026", ALPH = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
const PAID = ["settlement", "capture"];

const enc = new TextEncoder();
const hex = (buf) => Array.from(new Uint8Array(buf), (b) => b.toString(16).padStart(2, "0")).join("");
async function sha(alg, s) { return crypto.subtle.digest(alg, enc.encode(s)); }
function json(obj, status = 200) {
  return new Response(JSON.stringify(obj), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex" } });
}
function api(env) { return env.MIDTRANS_PRODUCTION === "true" ? "https://api.midtrans.com" : "https://api.sandbox.midtrans.com"; }
function snapApi(env) { return env.MIDTRANS_PRODUCTION === "true" ? "https://app.midtrans.com" : "https://app.sandbox.midtrans.com"; }
function sk(env) { return String(env.MIDTRANS_SERVER_KEY || "").trim(); } /* 24 Nov 2026: trim, paste dari dashboard sering membawa spasi atau baris baru */
function skKind(env) { const k = sk(env); return /^SB-Mid-server-/.test(k) ? "sandbox" : /^Mid-server-/.test(k) ? "production" : "tidak dikenal"; }
function auth(env) { return "Basic " + btoa(sk(env) + ":"); }
function clean(s, n) { return String(s == null ? "" : s).replace(/[\u0000-\u001f<>]/g, " ").trim().slice(0, n); }
function rid(n) { const a = new Uint8Array(n); crypto.getRandomValues(a); return Array.from(a, (x) => ALPH[x % 32]).join(""); }
function jktDate(ms) { return new Date(ms + 7 * 36e5); }
function yymmdd(d) { return d.toISOString().slice(2, 10).replace(/-/g, ""); }

/* Kode akses Audit Ready, deterministik per order (refresh halaman = kode sama). */
async function licCode(orderId, type, paidAtMs) {
  const d = jktDate(paidAtMs);
  if (type === "Y") d.setUTCFullYear(d.getUTCFullYear() + 1); else d.setUTCDate(d.getUTCDate() + 1);
  const exp = yymmdd(d);
  const h = new Uint8Array(await sha("SHA-256", LIC_SECRET + "|order|" + orderId));
  const mid = Array.from(h.slice(0, 4), (x) => ALPH[x % 32]).join("");
  const body = type + exp + "-" + mid;
  const c = new Uint8Array(await sha("SHA-256", LIC_SECRET + "|" + body));
  const chk = Array.from(c.slice(0, 4), (x) => ALPH[x % 32]).join("");
  return { code: "FAC-" + body + "-" + chk, exp: exp.slice(4, 6) + "/" + exp.slice(2, 4) + "/20" + exp.slice(0, 2) };
}
/* order_id: FA-<YYMMDD>-<produk>-<acak>; produk dibaca balik dari order_id. */
function prodFromOrder(id) { const m = /^FA-\d{6}-([a-z0-9-]+?)-[A-Z2-9]{8}$/.exec(id || ""); return m && PRODUCTS[m[1]] ? m[1] : null; }
function paidMs(st) {
  const t = st.settlement_time || st.transaction_time;
  const ms = t ? Date.parse(t.replace(" ", "T") + "+07:00") : NaN;
  return isNaN(ms) ? Date.now() : ms;
}
async function access(st, env) {
  const key = prodFromOrder(st.order_id); if (!key) return null;
  const p = PRODUCTS[key];
  /* Sandbox: transaksi uji, kode lisensi asli tidak pernah diterbitkan */
  if (env && env.MIDTRANS_PRODUCTION !== "true") return { kind: "test", product: p.name, code: "MODE UJI: KODE TIDAK BERLAKU", exp: "" };
  if (p.kind === "lic") { const l = await licCode(st.order_id, p.lic, paidMs(st)); return { kind: "lic", product: p.name, code: l.code, exp: l.exp }; }
  if (p.kind === "ai") { const c = await aiCodeForOrder(env, st.order_id, p.credits); return { kind: "ai", product: p.name, code: c || "Kode AI dikirim via WhatsApp", exp: "" }; }
  if (p.kind === "file") return { kind: "file", product: p.name, files: p.files.map(function (x, i) { return { l: x[0], i: i }; }) };
  if (p.kind === "unlock") return { kind: "unlock", product: p.name, prod: key, back: p.back };
  return { kind: p.kind, product: p.name };
}
async function logSheet(st, acc, extra) {
  try {
    const p = new URLSearchParams();
    p.append("pt", extra.company || "-");
    p.append("email", st.customer_details && st.customer_details.email || extra.email || "");
    p.append("nama", st.customer_details && st.customer_details.first_name || extra.name || "");
    p.append("wa", extra.phone ? "'" + extra.phone : "");
    p.append("goal", "FA Pembayaran Midtrans: " + st.transaction_status + " | " + (acc ? acc.product : st.order_id));
    p.append("unit", "Rp " + st.gross_amount);
    p.append("lang", "id");
    p.append("page", "faindonesia.co.id/bayar/ (" + st.payment_type + ")");
    p.append("summary", ["Order " + st.order_id, "Status " + st.transaction_status + (st.fraud_status ? " / fraud " + st.fraud_status : ""),
      "Metode " + st.payment_type, "Nominal Rp " + st.gross_amount, "Waktu " + (st.settlement_time || st.transaction_time || "-"),
      acc && acc.kind === "ai" ? "Kode Asisten AI: " + acc.code : acc && acc.code ? "Kode Audit Ready: " + acc.code + " (s.d. " + acc.exp + ")" : acc && (acc.kind === "file" || acc.kind === "unlock") ? "File/template: pembeli download sendiri di halaman status, termasuk konsultasi WA" : acc && acc.kind === "ebook" ? "Kirim PDF + password e-book ke pembeli" : "Layanan: tindak lanjut manual"].join("\n"));
    await fetch(SHEET, { method: "POST", body: p, redirect: "manual" });
  } catch (e) {}
}
async function midStatus(env, id) {
  const r = await fetch(api(env) + "/v2/" + encodeURIComponent(id) + "/status", { headers: { authorization: auth(env), accept: "application/json" } });
  return r.json();
}

async function create(req, env) {
  let b; try { b = await req.json(); } catch (e) { return json({ error: "Data tidak terbaca" }, 400); }
  const key = String(b.prod || ""); const p = PRODUCTS[key];
  if (!p) return json({ error: "Produk tidak dikenal" }, 400);
  if (!b.agree) return json({ error: "Centang persetujuan Syarat & Ketentuan dulu" }, 400);
  const nm = clean(b.nm, 60), em = clean(b.em, 80), ph = clean(b.ph, 20).replace(/[^\d+]/g, ""), co = clean(b.co, 80), nt = clean(b.nt, 200);
  if (!nm || !/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(em)) return json({ error: "Isi nama dan email yang valid" }, 400);
  let qty = Math.max(1, Math.min(p.kind === "lic" ? 1 : 20, parseInt(b.qty, 10) || 1));
  let price = p.price, name = p.name;
  if (key === "custom") {
    price = Math.round(Number(String(b.amt || "").replace(/\D/g, "")));
    name = clean(b.desc, 50) || p.name; qty = 1;
    if (!(price >= 10000 && price <= 500000000)) return json({ error: "Nominal layanan Rp10.000 sampai Rp500 juta" }, 400);
  }
  const id = "FA-" + yymmdd(jktDate(Date.now())) + "-" + key + "-" + rid(8);
  const payload = {
    transaction_details: { order_id: id, gross_amount: price * qty },
    item_details: [{ id: key, price, quantity: qty, name: name.slice(0, 50), merchant_name: "CV FA Indonesia" }],
    customer_details: { first_name: nm, email: em, phone: ph || undefined, billing_address: co ? { first_name: nm, address: co.slice(0, 200) } : undefined },
    custom_field1: co.slice(0, 255), custom_field2: nt.slice(0, 255), custom_field3: clean(b.src, 60),
    callbacks: { finish: SITE + "/bayar/selesai/" },
    expiry: { unit: "hours", duration: 24 }
  };
  const r = await fetch(snapApi(env) + "/snap/v1/transactions", {
    method: "POST", headers: { authorization: auth(env), "content-type": "application/json", accept: "application/json" }, body: JSON.stringify(payload)
  });
  const raw = await r.text(); let out = {}; try { out = JSON.parse(raw); } catch (e) {}
  if (!r.ok || !out.token) return json({ error: "Gateway menolak: " + r.status + " " + ((out.error_messages || []).join("; ") || out.status_message || out.message || raw.replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").slice(0, 160)) }, 422); /* 24 Nov 2026: bukan 502, karena Cloudflare mengganti body 502 dengan halaman error sendiri sehingga pesan gateway hilang */
  return json({ token: out.token, redirect_url: out.redirect_url, order_id: id, amount: price * qty });
}

async function status(url, env) {
  const id = url.searchParams.get("order_id") || "";
  if (!/^FA-\d{6}-[a-z0-9-]+-[A-Z2-9]{8}$/.test(id)) return json({ error: "Nomor order tidak valid" }, 400);
  const st = await midStatus(env, id);
  if (!st || !st.transaction_status) return json({ order_id: id, transaction_status: "not_found" });
  const out = { order_id: id, transaction_status: st.transaction_status, payment_type: st.payment_type, gross_amount: st.gross_amount, expiry_time: st.expiry_time || null };
  const paid = PAID.indexOf(st.transaction_status) >= 0 && st.fraud_status !== "deny" && st.fraud_status !== "challenge";
  out.paid = paid;
  if (paid) out.access = await access(st, env);
  return json(out);
}

/* PAIDFN13:start File berbayar dan buka template aplikasi (fa_semua_berbayar_20261113.py). */
const FILE_TYPES = { xlsx: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", docx: "application/vnd.openxmlformats-officedocument.wordprocessingml.document", pdf: "application/pdf", zip: "application/zip" };
async function paidOrder(env, id, kind) {
  if (!/^FA-\d{6}-[a-z0-9-]+-[A-Z2-9]{8}$/.test(id)) return { err: json({ error: "Nomor order tidak valid" }, 400) };
  const key = prodFromOrder(id), p = key && PRODUCTS[key];
  if (!p || p.kind !== kind) return { err: json({ error: "Order ini bukan untuk produk tersebut" }, 403) };
  if (env.MIDTRANS_PRODUCTION !== "true") return { err: json({ error: "Mode uji: tidak diterbitkan" }, 403) };
  const st = await midStatus(env, id);
  const paid = st && PAID.indexOf(st.transaction_status) >= 0 && st.fraud_status !== "deny" && st.fraud_status !== "challenge";
  if (!paid) return { err: json({ error: "Pembayaran belum lunas" }, 402) };
  return { key, p };
}
async function paidFile(url, env) {
  const r0 = await paidOrder(env, url.searchParams.get("order_id") || "", "file"); if (r0.err) return r0.err;
  const p = r0.p, f = url.searchParams.get("f") || "";
  let path = null;
  if (/^\d+$/.test(f) && p.files[+f]) path = p.files[+f][1];
  else if (p.prefix && f.startsWith(p.prefix) && !f.includes("..") && /^[A-Za-z0-9._\/-]+\.(xlsx|pdf|docx)$/.test(f)) path = f;
  if (!path) return json({ error: "File tidak termasuk order ini" }, 403);
  const r = await env.ASSETS.fetch(new Request(new URL("/kkx/" + path, url).toString()));
  if (!r.ok) return json({ error: "File tidak ditemukan" }, 404);
  const name = path.split("/").pop(), ext = name.split(".").pop();
  return new Response(r.body, { headers: { "content-type": FILE_TYPES[ext] || "application/octet-stream",
    "content-disposition": 'attachment; filename="' + name + '"', "cache-control": "no-store", "x-robots-tag": "noindex" } });
}
async function paidCheck(url, env) {
  const r0 = await paidOrder(env, url.searchParams.get("order_id") || "", "unlock"); if (r0.err) return r0.err;
  if (r0.key !== (url.searchParams.get("prod") || "")) return json({ ok: false, error: "Order ini untuk aplikasi lain" }, 403);
  return json({ ok: true, prod: r0.key });
}
/* PAIDFN13:end */

async function notify(req, env, ctx) {
  let b; try { b = await req.json(); } catch (e) { return json({ ok: false }, 400); }
  const sig = hex(await sha("SHA-512", String(b.order_id) + String(b.status_code) + String(b.gross_amount) + env.MIDTRANS_SERVER_KEY));
  if (sig !== b.signature_key) return json({ ok: false, error: "signature" }, 403);
  /* Jangan percaya isi webhook mentah: ambil status resmi dari API. */
  const st = await midStatus(env, b.order_id);
  const paid = PAID.indexOf(st.transaction_status) >= 0 && st.fraud_status !== "deny";
  const acc = paid ? await access(st, env) : null;
  if (paid || ["expire", "cancel", "deny", "refund"].indexOf(st.transaction_status) >= 0) ctx.waitUntil(logSheet(st, acc, { company: st.custom_field1 }));
  return json({ ok: true });
}

/* ===================== Asisten AI (2 Nov 2026) =====================
   Aktif hanya bila kedua hal ini ada di Cloudflare Pages project faindonesia-web:
     ANTHROPIC_API_KEY  (Secret)  API key dari console.anthropic.com
     AI_ADMIN_KEY       (Secret)  kata sandi bebas untuk halaman /ai-admin/ (menerbitkan kode kredit dari pembayaran QRIS)
     AI_MODEL           (Text, opsional) default claude-haiku-5-5
     KV binding FA_AI   (Settings > Bindings > KV namespace) untuk saldo kredit dan kuota gratis
   Endpoint:
     GET  /api/ai/status            -> {enabled}
     GET  /api/ai/credit?code=      -> {credits}
     POST /api/ai/ask               -> {answer, credits|free}
     POST /api/ai/admin/new         -> {code}     (header x-admin: AI_ADMIN_KEY)
   Kuota gratis: 3 pertanyaan per perangkat dan 10 per IP per hari. Setelah itu wajib kode kredit (Paket AI). */
const AI_ORIGINS = ["https://ca.faindonesia.co.id", "https://us.faindonesia.co.id", "https://faindonesia.co.id", "https://cariakuntan.com", "https://updatesak.com", "https://www.faindonesia.co.id", "https://www.cariakuntan.com", "https://www.updatesak.com", "https://faindonesia-jupiter.pages.dev", "https://faindonesia-web.pages.dev"];

/* ---------- Lisensi FA Jupiter via Mayar (4 Nov 2026) ----------
   Toko Mayar (fa-indonesia-14404.myr.id) menjual produk "Lisensi Software"; Mayar membuat kode lisensi otomatis
   setelah bayar dan menampilkannya ke pembeli. App Audit Ready mengirim kode ke sini, worker memverifikasi ke API Mayar.
   Variabel Cloudflare: MAYAR_API_KEY (Secret) dari web.mayar.id > Integrasi > API Key.
   Endpoint: POST /api/lic/verify {code} -> {ok, type, exp:"YYMMDD"} atau {ok:false, error}. */
const MAYAR_LIC = [
  { id: "2c4bf378-18fe-4126-8fef-91c6a7ea9606", type: "Day pass" },
  { id: "88cf6ba4-96a9-4a8c-a529-c4dffb3fc802", type: "Tahunan" }
];
async function licVerify(req, env) {
  if (!env.MAYAR_API_KEY) return aj(req, { ok: false, error: "Verifikasi kode Mayar belum aktif. Hubungi kami via WhatsApp." }, 503);
  let b; try { b = await req.json(); } catch (e) { b = {}; }
  const code = clean(b.code, 64).replace(/\s+/g, "");
  if (!/^[A-Za-z0-9-]{6,64}$/.test(code)) return aj(req, { ok: false, error: "Format kode tidak dikenali." }, 400);
  const cacheKey = "lic:" + code.toUpperCase();
  if (env.FA_AI) { const c = await env.FA_AI.get(cacheKey); if (c) { const r = JSON.parse(c); if (r.ok && r.exp >= yymmdd(jktDate(Date.now()))) return aj(req, r); } }
  let last = "Kode lisensi tidak ditemukan.";
  for (const p of MAYAR_LIC) {
    try {
      const r = await fetch("https://api.mayar.id/software/v2/license/verify", {
        method: "POST", headers: { authorization: "Bearer " + env.MAYAR_API_KEY, "content-type": "application/json" },
        body: JSON.stringify({ licenseCode: code, productId: p.id })
      });
      const j = await r.json().catch(() => ({}));
      if (r.status === 404) continue;
      if (r.ok && j.isLicenseActive) {
        const ex = j.licenseCode && j.licenseCode.expiredAt, ms = ex && !isNaN(Date.parse(ex)) ? Date.parse(ex) : NaN;
        const exp = isNaN(ms) ? yymmdd(jktDate(Date.now() + (p.type === "Tahunan" ? 366 : 1) * 864e5)) : yymmdd(jktDate(ms));
        const out = { ok: true, type: p.type, exp };
        if (env.FA_AI) await env.FA_AI.put(cacheKey, JSON.stringify(out), { expirationTtl: 3600 });
        return aj(req, out);
      }
      const st = j.licenseCode && j.licenseCode.status;
      /* Pesan mentah Mayar tidak diteruskan (memuat email akun). */
      last = st === "EXPIRED" ? "Kode lisensi sudah berakhir." : st ? "Kode lisensi tidak aktif (" + st + ")." : "Kode lisensi tidak ditemukan. Salin kode persis seperti di halaman pembayaran Mayar.";
    } catch (e) { last = "Gangguan sementara saat memeriksa kode. Coba lagi."; }
  }
  return aj(req, { ok: false, error: last }, 402);
}
const AI_FREE_DEVICE = 3, AI_FREE_IP_DAY = 10, AI_MAX_CTX = 7000, AI_MAX_Q = 600;
const AI_APPS = {
  "beranda-fa": "Beranda FA Indonesia: konsultan kredit bank, laporan keuangan, audit (lewat KAP rekanan), valuasi, M&A, CFO paruh waktu, rumah sakit. Bantu pengunjung memahami layanan dan arahkan ke WhatsApp tim FA untuk tindak lanjut.",
  "beranda-ca": "Beranda CariAkuntan: membantu pemilik usaha memahami jenis jasa akuntan, KAP, KJA, KJPP yang dibutuhkan dan cek izin praktik. Arahkan ke Cek Kebutuhan atau WhatsApp tim FA.",
  "beranda-us": "Beranda UpdateSAK: edukasi standar akuntansi (PSAK) dan standar audit (SA), kalkulator, dan kertas kerja. Jelaskan konsep dengan sederhana.",
  "kalkulator-pph-21": "Kalkulator PPh 21 TER (PP 58/2023, PMK 168/2023): tarif efektif rata-rata kategori A/B/C, perhitungan Desember pakai tarif Pasal 17, BPJS, gross-up.",
  "kalkulator-pph-badan": "Kalkulator PPh Badan: tarif umum 22%, fasilitas Pasal 31E, PPh final UMKM 0,5% (PP 55/2022), angsuran PPh 25.",
  "kalkulator-potput-ppn": "Kalkulator PPh potong pungut (23, 4 ayat 2, 26, 22 impor) dan PPN 12% dengan DPP nilai lain 11/12.",
  "kalkulator-penyusutan-fiskal": "Penyusutan fiskal (PMK 72/2023) vs komersial, beda temporer, pajak tangguhan PSAK 212.",
  "kalkulator-cicilan-pinjaman": "Simulasi cicilan pinjaman anuitas/efektif/flat, bunga efektif, DSCR, plafon maksimal.",
  "kalkulator-valuasi-dcf": "Valuasi DCF 5 tahun, WACC dengan CAPM, nilai terminal, sensitivitas.",
  "kalkulator-rasio-keuangan": "Rasio keuangan, siklus konversi kas, Altman Z'' untuk perusahaan privat.",
  "venus-kredit": "Cek kapasitas kredit dan pendanaan: DSCR, utang/EBITDA, DER, plafon indikatif, jalur IPO indikatif. Batas umum praktik bank (bukan regulasi): DSCR minimal sekitar 1,25x, utang/EBITDA sekitar 3,5x.",
  "cek-psak-118": "Konversi laba rugi ke format PSAK 118 (berlaku 1 Januari 2027): kategori operasi, investasi, pendanaan, pajak, operasi dihentikan; subtotal laba operasi dan laba sebelum pendanaan dan pajak.",
  "audit-ready": "FA Jupiter: penyusunan laporan keuangan dan CALK siap audit dari buku besar.",
  "saturn": "FA Saturn: kertas kerja audit KAP (materialitas, walkthrough, uji substantif, temuan).",
  "venus-rs-abc": "FA Venus Unit Cost Rumah Sakit berbasis Activity Based Costing: biaya langsung per layanan, pool overhead dengan cost driver (luas, FTE, berkas, kg linen dan steril), unit cost ABC vs alokasi tradisional, margin per layanan terhadap tarif, rugi tersembunyi.",
  "venus-rs-obat": "FA Venus Drug Management RS: analisis ABC-VEN, matriks kategori I/II/III, EOQ, titik pesan ulang, safety stock, ITOR, stok berlebih, risiko kedaluwarsa, FEFO, formularium dan negosiasi distributor.",
  "venus-rs-coding": "FA Venus Cek Koding BPJS INA-CBG: under-coding dan over-coding diagnosis sekunder, severity level, LOS, klaim pending dan dispute, kas tertahan. Jangan pernah menyarankan upcoding; koding harus sesuai resume medis dan pedoman INA-CBG, kode final ditetapkan koder dan DPJP.",
  "venus-rs-ai": "AI Analis Keuangan dan Operasional Rumah Sakit Indonesia: margin EBITDA, rasio SDM dan obat terhadap pendapatan, hari piutang BPJS, ketahanan kas, DSCR, utang/EBITDA, indikator Barber-Johnson (acuan BOR 60-85%, ALOS 6-9 hari, TOI 1-3 hari, BTO 40-50 kali). Jawab sebagai analis keuangan RS yang praktis, hitung dampak skenario dengan angka dari data.",
  "us-kalkulator":"Kalkulator UpdateSAK: menentukan kerangka SAK (SAK Indonesia, SAK EP, SAK EMKM, SAK Syariah), daftar PSAK per akun, kewajiban audit, dan penyusunan CALK."
};
function aiSystem(app) {
  return "Anda adalah Asisten AI FA Indonesia untuk akuntansi, perpajakan, kredit, dan standar akuntansi Indonesia. " +
    "Konteks aplikasi: " + (AI_APPS[app] || "aplikasi keuangan FA Indonesia.") + "\n" +
    "Aturan: jawab dalam Bahasa Indonesia yang mudah dipahami pemilik usaha, maksimal sekitar 250 kata. " +
    "Gunakan angka dari DATA HALAMAN bila ada dan sebutkan asumsi yang Anda pakai. " +
    "Jangan mengarang nomor peraturan, tarif, atau angka yang tidak ada di data; bila tidak yakin, katakan perlu dicek ke peraturan terbaru atau konsultan. " +
    "Jangan memakai tanda pisah panjang. Tutup dengan 1 sampai 3 langkah praktis. " +
    "Ini bukan pendapat profesional resmi; untuk keputusan penting sarankan diskusi dengan tim FA Indonesia.";
}
function aiHeaders(req) {
  const o = req.headers.get("origin") || "";
  const h = { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex", "vary": "origin" };
  if (AI_ORIGINS.indexOf(o) >= 0) { h["access-control-allow-origin"] = o; h["access-control-allow-headers"] = "content-type, x-admin"; h["access-control-allow-methods"] = "GET, POST, OPTIONS"; }
  return h;
}
function aj(req, obj, status = 200) { return new Response(JSON.stringify(obj), { status, headers: aiHeaders(req) }); }
function aiOn(env) { return !!(env.ANTHROPIC_API_KEY && env.FA_AI); }
function aiNewCode() { return "FAI-" + rid(4) + "-" + rid(4) + "-" + rid(4); }
async function aiCodeForOrder(env, orderId, credits) {
  if (!env.FA_AI) return null;
  const k = "order:" + orderId; let c = await env.FA_AI.get(k);
  if (c) return c;
  c = aiNewCode(); await env.FA_AI.put("c:" + c, JSON.stringify({ credits, total: credits, order: orderId, at: Date.now() }));
  await env.FA_AI.put(k, c); return c;
}
async function aiAsk(req, env) {
  let b; try { b = await req.json(); } catch (e) { return aj(req, { error: "Data tidak terbaca" }, 400); }
  const app = clean(b.app, 60), device = clean(b.device, 64), code = clean(b.code, 30).toUpperCase();
  const q = clean(b.question, AI_MAX_Q), ctx = String(b.context == null ? "" : b.context).replace(/[\u0000-\u0008\u000b-\u001f]/g, " ").slice(0, AI_MAX_CTX);
  if (!q) return aj(req, { error: "Pertanyaan kosong" }, 400);
  if (!/^[A-Za-z0-9_-]{8,64}$/.test(device)) return aj(req, { error: "Perangkat tidak dikenali" }, 400);
  const ip = req.headers.get("cf-connecting-ip") || "0", day = new Date().toISOString().slice(0, 10);
  let rec = null, freeLeft = null;
  if (code) {
    rec = JSON.parse(await env.FA_AI.get("c:" + code) || "null");
    if (!rec) return aj(req, { error: "Kode kredit AI tidak dikenal", need: "code" }, 402);
    if (rec.credits <= 0) return aj(req, { error: "Kredit AI habis. Silakan beli paket baru.", need: "buy", credits: 0 }, 402);
  } else {
    const fd = +(await env.FA_AI.get("f:" + device) || 0), fi = +(await env.FA_AI.get("fi:" + ip + ":" + day) || 0);
    if (fd >= AI_FREE_DEVICE || fi >= AI_FREE_IP_DAY) return aj(req, { error: "Pertanyaan gratis sudah terpakai. Masukkan kode kredit AI atau beli paket.", need: "buy", free: 0 }, 402);
    freeLeft = AI_FREE_DEVICE - fd - 1;
    rec = null; b._fd = fd; b._fi = fi;
  }
  const r = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: { "x-api-key": env.ANTHROPIC_API_KEY, "anthropic-version": "2023-06-01", "content-type": "application/json" },
    body: JSON.stringify({ model: env.AI_MODEL || "claude-haiku-5-5", max_tokens: 2500, system: aiSystem(app),
      messages: [{ role: "user", content: "DATA HALAMAN (" + clean(b.page, 120) + "):\n" + (ctx || "(tidak ada)") + "\n\nPERTANYAAN:\n" + q }] })
  });
  const out = await r.json().catch(() => ({}));
  if (!r.ok) return aj(req, { error: "Asisten AI sedang tidak tersedia. Silakan diskusikan pertanyaan Anda dengan tim kami via WhatsApp." }, 200); /* 200: hindari halaman error Cloudflare; kredit API habis = AI berhenti, tidak ada tagihan */
  const answer = (out.content || []).filter((x) => x.type === "text").map((x) => x.text).join("\n").trim();
  /* 8 Nov 2026: kuota hanya dipotong kalau jawaban benar-benar ada (sebelumnya jawaban kosong tetap memotong kuota gratis) */
  if (!answer) return aj(req, { error: "AI belum berhasil menyusun jawaban. Kuota Anda tidak terpakai, silakan coba lagi.", stop: clean(out.stop_reason, 30) }, 200);
  if (!rec) { await env.FA_AI.put("f:" + device, String(b._fd + 1)); await env.FA_AI.put("fi:" + ip + ":" + day, String(b._fi + 1), { expirationTtl: 172800 }); }
  if (rec) { rec.credits -= 1; rec.last = Date.now(); await env.FA_AI.put("c:" + code, JSON.stringify(rec)); return aj(req, { answer, credits: rec.credits }); }
  return aj(req, { answer, free: Math.max(0, freeLeft) });
}
async function aiRoute(req, env, url) {
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: aiHeaders(req) });
  try {
    if (url.pathname === "/api/ai/status") return aj(req, { enabled: aiOn(env), free: AI_FREE_DEVICE });
    if (!aiOn(env)) return aj(req, { error: "Asisten AI belum aktif" }, 503);
    if (url.pathname === "/api/ai/credit") {
      const rec = JSON.parse(await env.FA_AI.get("c:" + clean(url.searchParams.get("code"), 30).toUpperCase()) || "null");
      return rec ? aj(req, { credits: rec.credits, total: rec.total }) : aj(req, { error: "Kode tidak dikenal" }, 404);
    }
    if (url.pathname === "/api/ai/ask" && req.method === "POST") return await aiAsk(req, env);
    if (url.pathname === "/api/ai/admin/new" && req.method === "POST") {
      if (!env.AI_ADMIN_KEY || req.headers.get("x-admin") !== env.AI_ADMIN_KEY) return aj(req, { error: "Tidak diizinkan" }, 403);
      let b; try { b = await req.json(); } catch (e) { b = {}; }
      const credits = Math.max(1, Math.min(5000, parseInt(b.credits, 10) || 50)), c = aiNewCode();
      await env.FA_AI.put("c:" + c, JSON.stringify({ credits, total: credits, note: clean(b.note, 200), at: Date.now() }));
      return aj(req, { code: c, credits });
    }
    return aj(req, { error: "Tidak ditemukan" }, 404);
  } catch (e) { return aj(req, { error: "Gangguan sementara" }, 500); }
}

/* LEBUR13:start (fa_lebur_20261213.py; jangan diedit manual) */
const LBW = new Set(["balikpapan", "banjarbaru", "banjarmasin", "bekasi", "denpasar", "jakarta", "jayapura", "kendari", "kupang", "labuan-bajo", "makassar", "manado", "mataram", "palu", "samarinda", "sukabumi"]);
const LBD = new Set(["ambon", "badung", "banda-aceh", "bandar-lampung", "bandung", "banjarnegara", "bantul", "banyuwangi", "batam", "batu", "baubau", "bengkulu", "biak", "bima", "bitung", "blitar", "bogor", "bojonegoro", "bontang", "brebes", "bukittinggi", "cilacap", "cilegon", "cimahi", "cirebon", "depok", "dumai", "fakfak", "gorontalo", "gresik", "jambi", "jember", "jepara", "karawang", "kebumen", "kediri", "klaten", "kolaka", "kudus", "lamongan", "lhokseumawe", "lumajang", "luwuk", "madiun", "magelang", "malang", "mamuju", "manokwari", "maumere", "medan", "merauke", "mojokerto", "morowali", "nabire", "padang", "palangka-raya", "palembang", "palopo", "pangkalpinang", "parepare", "pasuruan", "pati", "pekalongan", "pekanbaru", "pematangsiantar", "ponorogo", "pontianak", "probolinggo", "purbalingga", "purwakarta", "purwokerto", "purworejo", "salatiga", "semarang", "serang", "sidoarjo", "singaraja", "singkawang", "sleman", "sorong", "sumbawa-besar", "surabaya", "surakarta", "tangerang", "tangerang-selatan", "tanjungpinang", "tarakan", "tasikmalaya", "tegal", "ternate", "timika", "tual", "tuban", "tulungagung", "weda", "wonosobo", "yogyakarta"]);
const LBA = new Set(["balikpapan", "denpasar", "jayapura", "kendari", "kupang", "labuan-bajo", "makassar", "manado", "mataram", "palu", "samarinda"]);
const LBX = {"balikpapan": "jasa-audit-laporan-keuangan-di-balikpapan", "banjarbaru": "jasa-audit-laporan-keuangan-di-banjarbaru", "banjarmasin": "jasa-audit-laporan-keuangan-di-banjarmasin", "bekasi": "jasa-audit-laporan-keuangan-di-bekasi", "denpasar": "jasa-audit-laporan-keuangan-di-denpasar", "jakarta": "jasa-audit-laporan-keuangan-di-jakarta", "jayapura": "jasa-audit-laporan-keuangan-di-jayapura", "kendari": "jasa-audit-laporan-keuangan-di-kendari", "kupang": "jasa-audit-laporan-keuangan-di-kupang", "labuan-bajo": "jasa-audit-laporan-keuangan-di-labuan-bajo", "makassar": "jasa-audit-laporan-keuangan-di-makassar", "manado": "jasa-audit-laporan-keuangan-di-manado", "mataram": "jasa-audit-laporan-keuangan-di-mataram", "palu": "jasa-audit-laporan-keuangan-di-palu", "samarinda": "jasa-audit-laporan-keuangan-di-samarinda", "sukabumi": "jasa-audit-laporan-keuangan-di-sukabumi"};
const LB_FAM = /^\/(pendanaan-rumah-sakit|konsultan-unit-cost-rumah-sakit|konsultan-simrs|konsultan-rumah-sakit|konsultan-klinik|konsultan-klinik-bpjs|konsultan-farmasi-rumah-sakit|konsultan-bpjs-rumah-sakit|konsultan-akreditasi-rumah-sakit|jasa-penyusunan-laporan-keuangan|jasa-audit-laporan-keuangan|akuntan-forensik|menjual-rumah-sakit|laporan-tahunan-pt|konsultan-penerapan-psak|jasa-pendampingan-audit|jasa-buku-besar|direktur-rumah-sakit|fractional-cfo|laporan-keuangan-[a-z0-9-]+|audit-laporan-keuangan-[a-z0-9-]+|jasa-penyusunan-laporan-keuangan-bpr|jasa-audit-laporan-keuangan-bpr)\/([^\/]+)\/(.*)$/;
const LB_AUD = /^(jasa-audit-laporan-keuangan|jasa-pendampingan-audit|audit-laporan-keuangan-[a-z0-9-]+|jasa-audit-laporan-keuangan-bpr)$/;
function lebur(p) {
  if (/\.[a-z0-9]{2,5}$/i.test(p)) return null;
  if (!p.endsWith("/")) p += "/";
  let m = p.match(/^\/wilayah\/([^\/]+)\/(.*)$/);
  if (m) {
    if (m[2]) return LBW.has(m[1]) ? "/wilayah/" + m[1] + "/" : "/wilayah/";
    return LBD.has(m[1]) ? "/wilayah/" : null;
  }
  m = p.match(LB_FAM);
  if (m) {
    if (m[1] === "jasa-audit-laporan-keuangan" && !m[3] && LBA.has(m[2])) return null;
    if (LBW.has(m[2])) return "/wilayah/" + m[2] + "/" + (LB_AUD.test(m[1]) && LBX[m[2]] ? "#" + LBX[m[2]] : "");
    return "/" + m[1] + "/";
  }
  return null;
}
/* LEBUR13:end */
/* PROD16:start (fa_produk_20261216.py; jangan diedit manual) */
const P16 = {"/akuntan-terdekat/": "/jasa-pendampingan-audit/", "/audit-dana-kampanye/": "/jasa-pendampingan-audit/", "/audit-koperasi-desa-merah-putih/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-agribisnis/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-bumd/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-data-center/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-developer-properti/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-distributor/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-e-commerce/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-farmasi-pbf/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-hotel/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-koperasi/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-logistik/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-manufaktur/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-per-industri/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-perkebunan-sawit/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-pertambangan/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-pma/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-restoran-cafe/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-retail/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-spbu/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-startup-teknologi/": "/jasa-pendampingan-audit/", "/audit-laporan-keuangan-travel-umrah/": "/jasa-pendampingan-audit/", "/bpr-dijual/": "/pendampingan-pendanaan/", "/cfo-paruh-waktu/": "/konsultan-manajemen/", "/direktur-rumah-sakit/": "/konsultan-manajemen/", "/fractional-cfo/": "/konsultan-manajemen/", "/jasa-audit-laporan-keuangan-bpr/": "/jasa-pendampingan-audit/", "/jasa-audit-laporan-keuangan/": "/jasa-pendampingan-audit/", "/jasa-valuasi-usaha/": "/pendampingan-pendanaan/", "/konsultan-akreditasi-rumah-sakit/": "/konsultan-manajemen/", "/konsultan-bpjs-rumah-sakit/": "/konsultan-manajemen/", "/konsultan-farmasi-rumah-sakit/": "/konsultan-manajemen/", "/konsultan-keuangan/": "/konsultan-manajemen/", "/konsultan-klinik-bpjs/": "/konsultan-manajemen/", "/konsultan-klinik/": "/konsultan-manajemen/", "/konsultan-kredit-bank/": "/pendampingan-pendanaan/", "/konsultan-kredit-distributor-importir/": "/pendampingan-pendanaan/", "/konsultan-persiapan-ipo/": "/pendampingan-pendanaan/", "/konsultan-rumah-sakit/": "/konsultan-manajemen/", "/konsultan-simrs/": "/konsultan-manajemen/", "/konsultan-unit-cost-rumah-sakit/": "/konsultan-manajemen/", "/laporan-keuangan-audit-sppg/": "/jasa-pendampingan-audit/", "/menjual-rumah-sakit/": "/pendampingan-pendanaan/", "/pendampingan-gcg/": "/konsultan-manajemen/", "/pendanaan-rumah-sakit/": "/pendampingan-pendanaan/", "/rumah-sakit-dijual/": "/pendampingan-pendanaan/", "/wilayah/": "/indonesia-timur/", "/wilayah/bekasi/": "/jasa-pendampingan-audit/", "/wilayah/jakarta/": "/jasa-pendampingan-audit/", "/wilayah/sukabumi/": "/jasa-pendampingan-audit/"};
const P16P = ["/audit-laporan-keuangan-developer-properti/", "/audit-laporan-keuangan-startup-teknologi/", "/audit-laporan-keuangan-perkebunan-sawit/", "/konsultan-kredit-distributor-importir/", "/audit-laporan-keuangan-restoran-cafe/", "/audit-laporan-keuangan-per-industri/", "/audit-laporan-keuangan-pertambangan/", "/audit-laporan-keuangan-travel-umrah/", "/audit-laporan-keuangan-data-center/", "/audit-laporan-keuangan-distributor/", "/audit-laporan-keuangan-farmasi-pbf/", "/audit-laporan-keuangan-agribisnis/", "/audit-laporan-keuangan-e-commerce/", "/audit-laporan-keuangan-manufaktur/", "/konsultan-akreditasi-rumah-sakit/", "/audit-koperasi-desa-merah-putih/", "/audit-laporan-keuangan-koperasi/", "/audit-laporan-keuangan-logistik/", "/jasa-audit-laporan-keuangan-bpr/", "/konsultan-unit-cost-rumah-sakit/", "/audit-laporan-keuangan-retail/", "/konsultan-farmasi-rumah-sakit/", "/audit-laporan-keuangan-hotel/", "/audit-laporan-keuangan-bumd/", "/audit-laporan-keuangan-spbu/", "/jasa-audit-laporan-keuangan/", "/laporan-keuangan-audit-sppg/", "/audit-laporan-keuangan-pma/", "/konsultan-bpjs-rumah-sakit/", "/konsultan-persiapan-ipo/", "/konsultan-klinik-bpjs/", "/konsultan-kredit-bank/", "/konsultan-rumah-sakit/", "/pendanaan-rumah-sakit/", "/direktur-rumah-sakit/", "/audit-dana-kampanye/", "/menjual-rumah-sakit/", "/jasa-valuasi-usaha/", "/konsultan-keuangan/", "/rumah-sakit-dijual/", "/akuntan-terdekat/", "/konsultan-klinik/", "/pendampingan-gcg/", "/wilayah/sukabumi/", "/cfo-paruh-waktu/", "/konsultan-simrs/", "/wilayah/jakarta/", "/fractional-cfo/", "/wilayah/bekasi/", "/bpr-dijual/", "/wilayah/"];
function prod16(p) {
  if (/\.[a-z0-9]{2,5}$/i.test(p)) return null;
  if (!p.endsWith("/")) p += "/";
  const t = lebur(p); const b = (t || p).split("#")[0];
  if (P16[b]) return P16[b];
  for (const x of P16P) if (b.startsWith(x)) return P16[x];
  return null;
}
/* PROD16:end */
/* LIPAT24:start (fa_lipat_halaman_20261224.py; jangan diedit manual) */
const L24 = {"/audit-laporan-keuangan-rumah-sakit/": "/jasa-pendampingan-audit/#audit-rumah-sakit", "/audit-laporan-keuangan-klinik/": "/jasa-pendampingan-audit/#audit-klinik", "/audit-laporan-keuangan-kontraktor/": "/jasa-pendampingan-audit/#audit-kontraktor", "/audit-laporan-keuangan-yayasan/": "/jasa-pendampingan-audit/#audit-yayasan", "/laporan-keuangan-perusahaan/": "/jasa-penyusunan-laporan-keuangan/#lk-perusahaan", "/laporan-keuangan-manufaktur/": "/jasa-penyusunan-laporan-keuangan/#lk-manufaktur", "/laporan-keuangan-kontraktor/": "/jasa-penyusunan-laporan-keuangan/#lk-kontraktor", "/laporan-keuangan-toko-distributor/": "/jasa-penyusunan-laporan-keuangan/#lk-toko-distributor", "/laporan-keuangan-cafe-restoran/": "/jasa-penyusunan-laporan-keuangan/#lk-cafe-restoran", "/laporan-keuangan-hotel/": "/jasa-penyusunan-laporan-keuangan/#lk-hotel", "/laporan-keuangan-rumah-sakit/": "/jasa-penyusunan-laporan-keuangan/#lk-rumah-sakit", "/laporan-keuangan-klinik/": "/jasa-penyusunan-laporan-keuangan/#lk-klinik", "/laporan-keuangan-developer-properti/": "/jasa-penyusunan-laporan-keuangan/#lk-developer-properti", "/laporan-keuangan-pertambangan/": "/jasa-penyusunan-laporan-keuangan/#lk-pertambangan", "/laporan-keuangan-perkebunan-sawit/": "/jasa-penyusunan-laporan-keuangan/#lk-perkebunan-sawit", "/laporan-keuangan-agribisnis/": "/jasa-penyusunan-laporan-keuangan/#lk-agribisnis", "/laporan-keuangan-logistik/": "/jasa-penyusunan-laporan-keuangan/#lk-logistik", "/laporan-keuangan-data-center/": "/jasa-penyusunan-laporan-keuangan/#lk-data-center", "/laporan-keuangan-startup-teknologi/": "/jasa-penyusunan-laporan-keuangan/#lk-startup-teknologi", "/laporan-keuangan-e-commerce/": "/jasa-penyusunan-laporan-keuangan/#lk-e-commerce", "/laporan-keuangan-pma/": "/jasa-penyusunan-laporan-keuangan/#lk-pma", "/laporan-keuangan-spbu/": "/jasa-penyusunan-laporan-keuangan/#lk-spbu", "/laporan-keuangan-travel-umrah/": "/jasa-penyusunan-laporan-keuangan/#lk-travel-umrah", "/laporan-keuangan-farmasi-pbf/": "/jasa-penyusunan-laporan-keuangan/#lk-farmasi-pbf", "/laporan-keuangan-koperasi/": "/jasa-penyusunan-laporan-keuangan/#lk-koperasi", "/laporan-keuangan-yayasan-sekolah/": "/jasa-penyusunan-laporan-keuangan/#lk-yayasan-sekolah", "/laporan-keuangan-bumd/": "/jasa-penyusunan-laporan-keuangan/#lk-bumd", "/indonesia-timur/": "/jasa-pendampingan-audit/#kota"};
const K24 = new Set(["ambon", "badung", "balikpapan", "banda-aceh", "bandar-lampung", "bandung", "banjarbaru", "banjarmasin", "banjarnegara", "bantul", "banyuwangi", "batam", "batu", "baubau", "bekasi", "bengkulu", "biak", "bima", "bitung", "blitar", "bogor", "bojonegoro", "bontang", "brebes", "bukittinggi", "cilacap", "cilegon", "cimahi", "cirebon", "denpasar", "depok", "dumai", "fakfak", "gorontalo", "gresik", "jakarta", "jambi", "jayapura", "jember", "jepara", "karawang", "kebumen", "kediri", "kendari", "klaten", "kolaka", "kudus", "kupang", "labuan-bajo", "lamongan", "lhokseumawe", "lumajang", "luwuk", "madiun", "magelang", "makassar", "malang", "mamuju", "manado", "manokwari", "mataram", "maumere", "medan", "merauke", "mojokerto", "morowali", "nabire", "padang", "palangka-raya", "palembang", "palopo", "palu", "pangkalpinang", "parepare", "pasuruan", "pati", "pekalongan", "pekanbaru", "pematangsiantar", "ponorogo", "pontianak", "probolinggo", "purbalingga", "purwakarta", "purwokerto", "purworejo", "salatiga", "samarinda", "semarang", "serang", "sidoarjo", "singaraja", "singkawang", "sleman", "sorong", "sukabumi", "sumbawa-besar", "surabaya", "surakarta", "tangerang", "tangerang-selatan", "tanjungpinang", "tarakan", "tasikmalaya", "tegal", "ternate", "timika", "tual", "tuban", "tulungagung", "weda", "wonosobo", "yogyakarta"]);
function lipat24(p) {
  if (/\.[a-z0-9]{2,5}$/i.test(p)) return null;
  if (!p.endsWith("/")) p += "/";
  if (L24[p]) return L24[p];
  const s = p.split("/"), A = "/jasa-pendampingan-audit/";
  const k = (s[2] || "").replace(/^(kota|kabupaten)-/, ""), h = K24.has(k) ? "#" + k : "#kota";
  if (s[1] === "wilayah") return A + h;
  if (!s[2] || !(LB_FAM.test(p) || P16["/" + s[1] + "/"])) return null;
  if (LB_AUD.test(s[1])) return A + h;
  const f = "/" + s[1] + "/", t = P16[f] || f;
  return L24[t] || t;
}
/* LIPAT24:end */
export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    const lp24 = lipat24(url.pathname); if (lp24) return new Response(null, { status: 301, headers: { location: lp24, "cache-control": "public, max-age=3600" } }); /* LIPAT24:hook */
    const pr16 = prod16(url.pathname); if (pr16) return new Response(null, { status: 301, headers: { location: pr16, "cache-control": "public, max-age=3600" } }); /* PROD16:hook */
    const lb13 = lebur(url.pathname); if (lb13) return new Response(null, { status: 301, headers: { location: lb13, "cache-control": "public, max-age=3600" } }); /* LEBUR13:hook */
    if (url.pathname.startsWith("/api/ai/")) return aiRoute(req, env, url);
    if (url.pathname === "/api/lic/verify") {
      if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: aiHeaders(req) });
      if (req.method !== "POST") return aj(req, { ok: false, error: "Tidak ditemukan" }, 404);
      try { return await licVerify(req, env); } catch (e) { return aj(req, { ok: false, error: "Gangguan sementara" }, 500); }
    }
    if (url.pathname.startsWith("/files/fa-psak118-")) return new Response("Tidak ditemukan", { status: 404, headers: { "x-robots-tag": "noindex" } });
    if (url.pathname.startsWith("/kkx/")) return new Response("Tidak ditemukan", { status: 404, headers: { "x-robots-tag": "noindex" } });
    if (!url.pathname.startsWith("/api/pay/")) return env.ASSETS.fetch(req);
    const ck = env.MIDTRANS_CLIENT_KEY || "";
    /* Pengaman: jangan pernah kirim Server Key ke browser walau salah diisi di variabel Client Key. */
    const ckOk = !!ck && ck !== env.MIDTRANS_SERVER_KEY && !/server/i.test(ck);
    const on = !!env.MIDTRANS_SERVER_KEY && !/client/i.test(env.MIDTRANS_SERVER_KEY);
    try {
      if (url.pathname === "/api/pay/config") return json({ enabled: on && ckOk, production: env.MIDTRANS_PRODUCTION === "true", clientKey: on && ckOk ? ck : "", serverKeyKind: skKind(env), serverKeyRaw: String(env.MIDTRANS_SERVER_KEY || "").length - sk(env).length, ...(on && !ckOk ? { note: "Client Key belum benar" } : {}) });
      if (!on) return json({ error: "Pembayaran online belum aktif. Silakan pakai transfer bank." }, 503);
      if (url.pathname === "/api/pay/create" && req.method === "POST") return await create(req, env);
      if (url.pathname === "/api/pay/status" && req.method === "GET") return await status(url, env);
      if (url.pathname === "/api/pay/file" && req.method === "GET") return await paidFile(url, env);
      if (url.pathname === "/api/pay/check" && req.method === "GET") return await paidCheck(url, env);
      if (url.pathname === "/api/pay/notify" && req.method === "POST") return await notify(req, env, ctx);
      return json({ error: "Tidak ditemukan" }, 404);
    } catch (e) {
      return json({ error: "Gangguan sementara, coba lagi atau pakai transfer bank." }, 500);
    }
  }
};
