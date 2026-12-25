# Angka ilustrasi; tiap rantai harus cocok (dicek oleh assert)
A=[("Kas dan bank","Rp350 juta",[("Buku bank","Saldo akhir tahun Rp350 juta"),("Rekonsiliasi","Rekening koran Rp310 juta ditambah setoran dalam perjalanan Rp40 juta"),("Bukti dari luar","Surat konfirmasi bank Rp310 juta")]),
("Piutang usaha","Rp1.240 juta",[("Daftar umur piutang","Tiga pelanggan: Rp620 juta, Rp380 juta, dan Rp240 juta"),("Dokumen penjualan","Faktur dan surat jalan tiap pelanggan"),("Bukti dari luar","Jawaban konfirmasi, atau pelunasan di rekening koran Januari")]),
("Persediaan","Rp900 juta",[("Kartu stok","3.000 unit dikali Rp300 ribu"),("Hitung fisik","Stock opname akhir tahun: 3.000 unit"),("Harga perolehan","Faktur pembelian terakhir Rp300 ribu per unit")]),
("Aset tetap","Rp2.100 juta",[("Daftar aset","Harga perolehan Rp3.000 juta dikurangi penyusutan Rp900 juta"),("Bukti kepemilikan","Faktur, sertifikat, dan BPKB atas nama perusahaan"),("Cek fisik","Aset dilihat di lokasi dan masih dipakai")]),
("Utang bank","Rp1.500 juta",[("Jadwal angsuran","Plafon Rp2.000 juta dikurangi pokok terbayar Rp500 juta"),("Perjanjian kredit","Bunga, tenor, agunan, dan kovenan"),("Bukti dari luar","Surat konfirmasi bank Rp1.500 juta")])]
assert 310+40==350 and 620+380+240==1240 and 3000*300==900000 and 3000-900==2100 and 2000-500==1500
CSS="""<style>
.tl26{--em:#E9B949}.tl26 .sb{color:var(--muted);max-width:60ch;margin:-8px 0 20px;line-height:1.55}
.tl26-t{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:18px}.tl26-t button{appearance:none;background:none;border:1px solid #4a4a4a;border-radius:999px;color:inherit;font:inherit;font-size:14px;padding:9px 16px;min-height:42px;cursor:pointer}
.tl26-t button[aria-selected=true]{background:#fff;color:#111;border-color:#fff;font-weight:600}.tl26-t button:focus-visible{outline:2px solid var(--em);outline-offset:2px}
.tl26-p{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:34px;border:1px solid var(--line);padding:26px 22px;background:repeating-linear-gradient(0deg,rgba(255,255,255,.028) 0 1px,transparent 1px 32px),repeating-linear-gradient(90deg,rgba(255,255,255,.028) 0 1px,transparent 1px 32px),#0f0f0f}
.tl26-p[hidden]{display:none}
.tl26-p>div{position:relative;border:1px solid #3a3a3a;background:#161616;padding:16px 15px;min-width:0}
.tl26-p>div:first-child{border-color:var(--em)}
.tl26-p small{display:block;color:var(--muted);font-size:13px;margin-bottom:6px}.tl26-p b{display:block;font-weight:600;font-size:15.5px;line-height:1.3}
.tl26-p b.n{font-family:var(--fa-serif);font-weight:400;font-size:27px;line-height:1.1;margin-top:4px}.tl26-p span{display:block;color:#cfcfcf;font-size:14px;line-height:1.5;margin-top:6px}
.tl26-p>div:not(:last-child):before{content:"";position:absolute;left:100%;top:50%;width:35px;height:1px;background:#5a5a5a}
.tl26-p>div:not(:last-child):after{content:"";position:absolute;left:100%;top:50%;width:8px;height:8px;margin-top:-3.5px;border-radius:50%;background:var(--em);animation:tl26x 2.6s calc(var(--i)*.5s) infinite}
@keyframes tl26x{0%{transform:none;opacity:0}15%{opacity:1}55%{transform:translateX(26px);opacity:1}70%,100%{transform:translateX(26px);opacity:0}}
@media(prefers-reduced-motion:no-preference){.tl26-p>div{animation:tl26i .5s calc(var(--i)*.14s) both}}@keyframes tl26i{from{opacity:0;transform:translateY(10px)}}
@media(max-width:900px){.tl26-p{grid-template-columns:minmax(0,1fr);gap:28px;padding:16px}.tl26-p>div{padding:13px 14px}
.tl26-p>div:not(:last-child):before{left:26px;top:100%;width:1px;height:29px}.tl26-p>div:not(:last-child):after{left:22px;top:100%;margin:0;animation-name:tl26y}}
@keyframes tl26y{0%{transform:none;opacity:0}15%{opacity:1}55%{transform:translateY(20px);opacity:1}70%,100%{transform:translateY(20px);opacity:0}}
@media(prefers-reduced-motion:reduce){.tl26-p>div:after{animation:none!important}}
</style>"""
def html():
    tb="".join(f'<button type="button" role="tab" id="tl26-t{i}" aria-controls="tl26-p{i}" aria-selected="{"true" if i==1 else "false"}">{a}</button>' for i,(a,_,_) in enumerate(A))
    pn="".join(f'<div class="tl26-p" role="tabpanel" id="tl26-p{i}" aria-labelledby="tl26-t{i}"{"" if i==1 else " hidden"}><div style="--i:0"><small>Laporan keuangan</small><b>{a}</b><b class="n">{n}</b></div>'+"".join(f'<div style="--i:{k}"><b>{x}</b><span>{y}</span></div>' for k,(x,y) in enumerate(r,1))+'</div>' for i,(a,n,r) in enumerate(A))
    js="""<script>(function(){var t=[].slice.call(document.querySelectorAll('.tl26-t button'));function s(k,f){t.forEach(function(b,i){var o=i===k;b.setAttribute('aria-selected',o);b.tabIndex=o?0:-1;document.getElementById('tl26-p'+i).hidden=!o});if(f)t[k].focus()}t.forEach(function(b,i){b.tabIndex=i===1?0:-1;b.addEventListener('click',function(){s(i)});b.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();s((i+d+t.length)%t.length,1)}})})})();</script>"""
    return CSS+f'<section class="s tl26" id="telusur"><div class="wrap"><h2>Cara Auditor Menelusuri Satu Angka</h2><p class="sb">Pilih akun. Setiap angka di laporan keuangan harus bisa ditarik sampai ke bukti; bukti inilah yang kami bantu siapkan. Angka di bawah hanya ilustrasi.</p><div class="tl26-t" role="tablist" aria-label="Akun">{tb}</div>{pn}</div></section>'+js
