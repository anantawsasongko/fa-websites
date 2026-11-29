#!/usr/bin/env python3
"""29 Nov 2026: baris "Klien lainnya" di /layanan/ FA jadi anonim (tanpa nama klien).
Bos: "List klien ini sensor lah, kalau logo doang gapapa. Jangan tulisan. Dan masih banyak lagi klien.
BPR di Jateng ada 5, klien klien FA yang WA itu, jadi atau gak jadi."
- Nama PT tanpa logo (dulu gambar teks kb22) dicabut; logo klien dan bank tetap.
- Diganti deskripsi sektor dan wilayah, tanpa nama. Label "Klien dan konsultasi lainnya" karena sebagian
  berasal dari konsultasi WA yang belum tentu jadi klien (jujur, tetap terlihat ramai).
- i18n EN/ZH ikut (k294 + k294a..k294j di kamus halaman).
- Gambar teks lama img/clients/x/ dihapus manual (git rm) supaya nama tidak bisa dibuka lewat URL.
JALANKAN SESUDAH fa_klien_bank_20261122.py. Idempoten, --dry. Penanda <!--kb22--> (blok sama), CSS id kb29-css.
"""
import sys, re
DRY = '--dry' in sys.argv
LABEL = ("Klien dan konsultasi lainnya:", "Other clients and consultations:", "其他客户与咨询：")
ITEMS = [
    ("5 BPR di Jawa Tengah", "5 rural banks (BPR) in Central Java", "中爪哇5家农村银行（BPR）"),
    ("Investor akuisisi BPR dan BPRS", "BPR and BPRS acquisition investors", "BPR及BPRS收购投资者"),
    ("Peternakan di Jawa Barat", "Livestock company in West Java", "西爪哇畜牧企业"),
    ("Rumah sakit swasta di Jawa Barat dan Banten (seller side)", "Private hospitals in West Java and Banten (sell side)", "西爪哇及万丹私立医院（卖方）"),
    ("RSUD dan RSIA di Sumatera, Banten, dan NTT", "Public and mother-and-child hospitals in Sumatra, Banten and NTT", "苏门答腊、万丹及东努沙登加拉的公立及妇幼医院"),
    ("PT PMA di Bali", "Foreign-owned companies (PT PMA) in Bali", "巴厘岛外资企业（PT PMA）"),
    ("Vendor BUMN dan migas", "SOE and oil and gas vendors", "国企及油气供应商"),
    ("Kontraktor dan developer properti", "Contractors and property developers", "承包商及房地产开发商"),
    ("Kargo dan logistik", "Cargo and logistics", "货运与物流"),
    ("UMKM kuliner", "Culinary SMEs", "餐饮中小企业"),
]
KEYS = ['k294' + chr(97 + i) for i in range(len(ITEMS))]
CSS = ('<style id="kb29-css">.kb22.kb29 .it{font-family:var(--body);font-size:13.5px;color:#a8a8a8;'
       'letter-spacing:.04em}.kb22.kb29{gap:6px 12px}</style>')


def block():
    its = '<span class="kb22d">·</span>'.join(
        f'<span class="it" data-i18n="{k}">{it[0]}</span>' for k, it in zip(KEYS, ITEMS))
    return (f'<!--kb22--><div class="kb22 kb29"><span class="lb" data-i18n="k294">{LABEL[0]}</span>'
            + its + '</div><!--/kb22-->')


def dict_fix(s, lang):
    # lang 1 = EN, 2 = ZH; ganti nilai k294 dan sisipkan k294a.. setelahnya (sekali saja)
    old = {1: ["Other clients:", LABEL[1]], 2: ["其他客户：", LABEL[2]]}[lang]
    for o in old:
        pat = f'"k294": "{o}"'
        if pat in s:
            add = ''.join(f', "{k}": "{it[lang]}"' for k, it in zip(KEYS, ITEMS))
            s = re.sub(r'"k294": "' + re.escape(o) + r'"(, "k294[a-z]": "[^"]*")*',
                       lambda m: f'"k294": "{LABEL[lang]}"' + add, s, count=1)
            break
    return s


def apply(p):
    s = open(p, encoding='utf-8').read(); o = s
    s = re.sub(r'<!--kb22-->.*?<!--/kb22-->', block(), s, count=1, flags=re.S)
    s = dict_fix(s, 1); s = dict_fix(s, 2)
    s = re.sub(r'<style id="kb29-css">.*?</style>', '', s, flags=re.S)
    s = s.replace('</head>', CSS + '</head>', 1)
    assert 'clients/x/' not in s, p
    if s != o:
        print('ubah', p)
        if not DRY: open(p, 'w', encoding='utf-8').write(s)
    else:
        print('sama', p)


for p in ['out/faindonesia/layanan/index.html', 'FA-Indonesia_Website_SIAP-UPLOAD-v58/layanan/index.html']:
    apply(p)
