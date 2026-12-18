#!/usr/bin/env python3
"""19 Des 2026: "Cek Kesiapan Audit, 2 Menit" di /jasa-pendampingan-audit/ (tanpa halaman atau URL baru).

Bos 19 Des 00.21: jalankan strategi online yang menghadirkan lead; apps jadi penangkap lead.
Halaman ini adalah tujuan iklan Meta "FA Audit WA Des26" dan link sosmed. Pengunjung menjawab
delapan pertanyaan Sudah/Belum, hasil langsung tampil, lalu tombol WhatsApp membawa hasilnya
(jumlah yang sudah ada, daftar yang belum, keperluan audit). Kode [ref: ...] tetap ditambahkan
/js/lead.js saat diklik, dan event GA4 generate_lead tetap jalan lewat script itu.

Pagar: tanpa harga, tanpa janji opini atau waktu, tanpa nama orang, WA hanya tombol.
Bekerja di out/ (lihat PERINGATAN BUILD di README-DEPLOY). Blok dibungkus <!--csa19-->...<!--/csa19-->.
Idempoten. JALANKAN SESUDAH fa_produk_20261216.py dan fa_tab_lainnya_20261217.py.

Pakai: python3 fa_cek_siap_20261219.py [--dry] [--buka]
"""
import os, re, sys

DRY = '--dry' in sys.argv
UNDO = '--buka' in sys.argv
ROOT = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(ROOT, 'out', 'faindonesia', 'jasa-pendampingan-audit', 'index.html')
M0, M1 = '<!--csa19-->', '<!--/csa19-->'
B0, B1 = '<!--csa19b-->', '<!--/csa19b-->'
ANCHOR = '<section class="s" id="tim">'
HERO_BTN = '<a class="btn line" href="/unduh/checklist-dokumen-audit-sabh.pdf">Download Checklist Dokumen (PDF)</a>'

Q = [
    ('lk', 'Neraca saldo atau laporan keuangan tahun berjalan'),
    ('rk', 'Rekening koran semua rekening, 12 bulan'),
    ('kas', 'Saldo kas dan bank cocok dengan rekening koran'),
    ('ar', 'Daftar piutang dan utang per nama'),
    ('at', 'Daftar persediaan dan aset tetap'),
    ('bkt', 'Bukti transaksi besar dan kontrak'),
    ('leg', 'Akta, NIB, NPWP, dan SPT tahunan'),
    ('ly', 'Laporan keuangan tahun sebelumnya'),
]
TUJUAN = ['Bank', 'Tender atau SBU', 'SABH atau RUPS', 'Investor', 'Lainnya']

CSS = """<style>
#cek-siap{scroll-margin-top:96px}
.csa-sub{color:var(--muted);max-width:60ch;margin:-8px 0 26px;line-height:1.55}
.csa-g{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:28px;align-items:start}
.csa-q{border:1px solid var(--line);background:linear-gradient(160deg,#1f1f1f,#151515)}
.csa-r{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:13px 16px;border-top:1px solid var(--line)}
.csa-r:first-child{border-top:0}
.csa-r>span{font-size:15px;line-height:1.4}
.csa-sw{display:flex;flex:none;border:1px solid #4a4a4a;border-radius:999px;overflow:hidden}
.csa-sw button{appearance:none;border:0;background:transparent;color:var(--muted);font:inherit;font-size:13px;padding:7px 14px;cursor:pointer;min-width:66px}
.csa-sw button+button{border-left:1px solid #4a4a4a}
.csa-sw button.on{background:#fff;color:#111;font-weight:600}
.csa-sw button[data-v="0"].on{background:#E9B949;color:#111}
.csa-sw button:focus-visible,.csa-tj button:focus-visible{outline:2px solid #E9B949;outline-offset:2px}
.csa-o{border:1px solid var(--line);padding:22px 20px;position:sticky;top:84px}
.csa-top{display:flex;align-items:center;gap:18px}
.csa-ring{flex:none;width:92px;height:92px;position:relative}
.csa-ring svg{width:92px;height:92px;transform:rotate(-90deg)}
.csa-ring circle{fill:none;stroke-width:6}
.csa-ring .bg{stroke:#2f2f2f}
.csa-ring .fg{stroke:#E9B949;stroke-linecap:round;stroke-dasharray:251.3;stroke-dashoffset:251.3;transition:stroke-dashoffset .5s ease}
.csa-ring b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:var(--fa-serif);font-weight:400;font-size:26px}
.csa-lv{font-family:var(--fa-serif);font-size:22px;line-height:1.2;margin:0 0 4px}
.csa-ds{color:var(--muted);font-size:14px;line-height:1.5;margin:0}
.csa-bl{margin:18px 0 0;padding:14px 0 0;border-top:1px solid var(--line);font-size:14px;line-height:1.5}
.csa-bl b{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:500;margin-bottom:6px}
.csa-bl ul{margin:0;padding-left:18px}
.csa-bl li{margin:2px 0}
.csa-tj{margin-top:18px}
.csa-tj>b{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:500;margin-bottom:8px}
.csa-tj div{display:flex;flex-wrap:wrap;gap:6px}
.csa-tj button{appearance:none;border:1px solid #4a4a4a;border-radius:999px;background:transparent;color:var(--muted);font:inherit;font-size:13px;padding:6px 12px;cursor:pointer}
.csa-tj button.on{background:#fff;color:#111;border-color:#fff;font-weight:600}
.csa-go{display:block;margin-top:20px;text-align:center;background:#25D366;color:#0b1f12;font-weight:700;padding:14px 16px;text-decoration:none;border-radius:2px}
.csa-go:hover{filter:brightness(1.06)}
.csa-nt{font-size:12.5px;color:var(--muted);margin:10px 0 0;line-height:1.5}
@media(max-width:860px){.csa-g{grid-template-columns:1fr;gap:18px}.csa-o{position:static}}
@media(max-width:480px){.csa-r{padding:12px}.csa-r>span{font-size:14px}.csa-sw button{min-width:58px;padding:7px 10px}}
</style>"""

JS = """<script>(function(){
var W=document.getElementById('cek-siap');if(!W)return;
var N=__N__,ans={},tj='',done=false;
var fg=W.querySelector('.csa-ring .fg'),num=W.querySelector('.csa-ring b'),lv=W.querySelector('.csa-lv'),ds=W.querySelector('.csa-ds'),bl=W.querySelector('.csa-bl'),ul=bl.querySelector('ul'),go=W.querySelector('.csa-go');
var BASE='https://wa.me/6282245260121?text=';
function rows(){return [].slice.call(W.querySelectorAll('.csa-r'))}
function draw(){
  var r=rows(),n=0,a=0,miss=[];
  r.forEach(function(x){var k=x.getAttribute('data-k');if(k in ans){a++;if(ans[k]===1)n++;else miss.push(x.querySelector('span').textContent)}});
  fg.style.strokeDashoffset=(251.3*(1-n/N)).toFixed(1);num.textContent=n+'/'+N;
  if(a<N){lv.textContent=a?'Terisi '+a+' dari '+N:'Belum Diisi';ds.textContent='Pilih Sudah atau Belum di tiap baris. Hasil muncul di sini.'}
  else if(n>=7){lv.textContent='Data Hampir Siap Diperiksa';ds.textContent='Tinggal dicek kecocokan angka dan kelengkapan bukti sebelum masuk ke auditor.'}
  else if(n>=4){lv.textContent='Sebagian Perlu Dirapikan Dulu';ds.textContent='Bagian yang belum ada bisa disusun sambil berjalan, mulai dari data yang sudah tersedia.'}
  else{lv.textContent='Mulai dari Merapikan Data';ds.textContent='Wajar untuk audit pertama. Titik mulainya rekening koran dan bukti yang ada.'}
  ul.innerHTML='';miss.forEach(function(t){var li=document.createElement('li');li.textContent=t;ul.appendChild(li)});
  bl.hidden=!miss.length;
  var m='Halo, saya sudah mengisi Cek Kesiapan Audit di website.';
  if(a){m+='\\nSudah ada: '+n+' dari '+N+'.';if(miss.length)m+='\\nBelum ada: '+miss.join('; ')+'.'}
  if(tj)m+='\\nKeperluan audit: '+tj+'.';
  go.setAttribute('href',BASE+encodeURIComponent(m));delete go.dataset.refd;
  if(a===N&&!done){done=true;try{if(window.gtag)gtag('event','cek_siap_audit_selesai',{skor:n})}catch(e){}}
}
W.addEventListener('click',function(e){
  var b=e.target.closest&&e.target.closest('button');if(!b||!W.contains(b))return;
  var r=b.closest('.csa-r');
  if(r){var k=r.getAttribute('data-k');ans[k]=+b.getAttribute('data-v');
    [].forEach.call(r.querySelectorAll('button'),function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});draw();return}
  if(b.closest('.csa-tj')){tj=b.classList.contains('on')?'':b.textContent;
    [].forEach.call(W.querySelectorAll('.csa-tj button'),function(x){var on=x===b&&tj;x.classList.toggle('on',!!on);x.setAttribute('aria-pressed',on?'true':'false')});draw()}
});
draw();
})();</script>""".replace('__N__', str(len(Q)))


def blok():
    rows = ''.join(
        '<div class="csa-r" data-k="%s"><span>%s</span><div class="csa-sw" role="group" aria-label="%s">'
        '<button type="button" data-v="1" aria-pressed="false">Sudah</button>'
        '<button type="button" data-v="0" aria-pressed="false">Belum</button></div></div>' % (k, t, t)
        for k, t in Q)
    tj = ''.join('<button type="button" aria-pressed="false">%s</button>' % t for t in TUJUAN)
    wa0 = ('https://wa.me/6282245260121?text=Halo%2C%20saya%20sudah%20mengisi%20Cek%20Kesiapan%20Audit%20di%20website.')
    return (M0 + CSS + '<section class="s csa" id="cek-siap"><div class="wrap">'
            '<h2>Cek Kesiapan Audit, 2 Menit</h2>'
            '<p class="csa-sub">Delapan pertanyaan tentang data yang biasa diminta auditor. Hasilnya langsung tampil dan bisa dikirim ke tim kami lewat WhatsApp.</p>'
            '<div class="csa-g"><div class="csa-q">' + rows + '</div>'
            '<div class="csa-o"><div class="csa-top"><div class="csa-ring" aria-hidden="true">'
            '<svg viewBox="0 0 92 92"><circle class="bg" cx="46" cy="46" r="40"/><circle class="fg" cx="46" cy="46" r="40"/></svg><b>0/' + str(len(Q)) + '</b></div>'
            '<div aria-live="polite"><p class="csa-lv">Belum Diisi</p><p class="csa-ds">Pilih Sudah atau Belum di tiap baris. Hasil muncul di sini.</p></div></div>'
            '<div class="csa-bl" hidden><b>Yang belum ada</b><ul></ul></div>'
            '<div class="csa-tj"><b>Audit untuk keperluan</b><div role="group" aria-label="Keperluan audit">' + tj + '</div></div>'
            '<a class="csa-go" href="' + wa0 + '" rel="noopener" target="_blank">Kirim Hasil via WhatsApp</a>'
            '<p class="csa-nt">Hasil ini gambaran awal kelengkapan data, bukan penilaian auditor. Audit dilakukan KAP terdaftar OJK secara independen.</p>'
            '</div></div></div></section>' + JS + M1)


BTN = B0 + '<a class="btn line" href="#cek-siap">Cek Kesiapan Audit, 2 Menit</a>' + B1


def strip(s):
    s = re.sub(re.escape(M0) + r'.*?' + re.escape(M1), '', s, flags=re.S)
    s = re.sub(re.escape(B0) + r'.*?' + re.escape(B1), '', s, flags=re.S)
    return s


def main():
    s0 = open(PAGE, encoding='utf-8').read()
    s = strip(s0)
    if not UNDO:
        if s.count(ANCHOR) != 1 or s.count(HERO_BTN) != 1:
            sys.exit('BERHENTI: jangkar halaman berubah (tim=%d, tombol hero=%d)' % (s.count(ANCHOR), s.count(HERO_BTN)))
        s = s.replace(ANCHOR, blok() + ANCHOR, 1)
        s = s.replace(HERO_BTN, HERO_BTN + BTN, 1)
    if s == s0:
        print('tidak berubah')
        return
    print(('akan mengubah' if DRY else 'mengubah'), os.path.relpath(PAGE, ROOT), len(s0), '->', len(s))
    if not DRY:
        open(PAGE, 'w', encoding='utf-8').write(s)


if __name__ == '__main__':
    main()
