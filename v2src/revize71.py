# -*- coding: utf-8 -*-
"""Revize 71 (24.12.2026) — KOMUT-revize-71.md, firmanın sunum dönüşü. Yalnızca Türkçe.
Madde 1: danışman hekimler (8 kişi), başlık "Danışman Hekimlerimiz", 4+4 / 3+3+2 yerleşim.
Madde 2: SYNCHRO FORTE, Lipocell Mini (+ "SVF seçeneği ile" etiketi), SSS "en kısa sürede", 35+ global ortak.
Madde 3: Nuvohla Room + Nuvohla Lift (tek görsel, metin yok).
Madde 4: ürün görselleri (kenar temizliği) ?v=73; Chronohyal Time yeni.
Madde 5: kayıt (docs)."""
import json as _json71


def _r71(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 71: eşleşme %d (beklenen %d): %s' % (c, n, a[:110]))
    return h.replace(a, b)


def _tr71(h, d):
    """Yalnız Türkçe metinler (diğer diller kendi metnini korur; çevirisi olmayan yeni anahtar Türkçe görünür)."""
    k = h.index('const IF=window.IF=')
    return h[:k] + 'for(const [l,o] of Object.entries(' + _json71.dumps({'tr': d}, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + h[k:]


def _css71(h, css):
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


TR71_1 = {
    'k31_dr_r': 'Ortopedi ve Travmatoloji Cerrahı',
    'k36_dr2_r': 'Ortopedi ve Travmatoloji Uzmanı · Spor Hekimliği',
    'k49_dr3_d': 'Kök Hücre Uygulamaları ve Kordon Kanı Bankacılığı',
    'k71_dr6_n': 'Prof. Dr. Gülis Kavadar', 'k71_dr6_r': 'Fiziksel Tıp ve Rehabilitasyon Uzmanı',
    'k71_dr7_n': 'Dr. Öğr. Üyesi Buğra Çetin', 'k71_dr7_r': 'Üroloji ve Androloji',
    'k71_dr8_n': 'Prof. Dr. Gökhan Meriç', 'k71_dr8_r': 'Ortopedi ve Travmatoloji Uzmanı',
    'bk_h': 'Danışman Hekimlerimiz',
    'pgb_p': 'Danışman hekimlerimiz, sık sorulan sorular ve endikasyonlar.',
}

CSS71_1 = r"""
/* ===== Revize 71 madde 1: 6+ hekim — ≥1100 4+4; 761–1099 3+3+2 (son satır ortalı); mobil aynı. Kartlar eşit yükseklikte (grid-auto-rows:1fr).
   Revize 54'ün 5 karta özel kuralı yalnız tam 5 kartta çalışır (nth-child(5):last-child). ===== */
@media (min-width:761px){
 html body #vHome #kurul-ozet #krG.kr-g:has(>:nth-child(6)),html body .soon-kur .soon-g:has(>:nth-child(6)){display:grid!important;grid-auto-rows:1fr;align-items:stretch}
 html body #vHome #kurul-ozet #krG.kr-g:has(>:nth-child(6))>*,html body .soon-kur .soon-g:has(>:nth-child(6))>*{height:auto!important;align-self:stretch;width:auto!important;max-width:none!important;min-width:0!important;margin:0!important;box-sizing:border-box!important}}
@media (min-width:1100px){
 html body #vHome #kurul-ozet #krG.kr-g:has(>:nth-child(6)),html body .soon-kur .soon-g:has(>:nth-child(6)){grid-template-columns:repeat(4,minmax(0,1fr))!important}}
@media (min-width:761px) and (max-width:1099px){
 html body #vHome #kurul-ozet #krG.kr-g:has(>:nth-child(6)),html body .soon-kur .soon-g:has(>:nth-child(6)){grid-template-columns:repeat(6,minmax(0,1fr))!important}
 html body #vHome #kurul-ozet #krG.kr-g:has(>:nth-child(6))>*,html body .soon-kur .soon-g:has(>:nth-child(6))>*{grid-column:span 2!important}
 html body #vHome #kurul-ozet #krG.kr-g:has(>:nth-child(6))>:nth-child(3n+1):nth-last-child(2),html body .soon-kur .soon-g:has(>:nth-child(6))>:nth-child(3n+1):nth-last-child(2){grid-column:2/span 2!important}
 html body #vHome #kurul-ozet #krG.kr-g:has(>:nth-child(6))>:nth-child(3n+1):last-child,html body .soon-kur .soon-g:has(>:nth-child(6))>:nth-child(3n+1):last-child{grid-column:3/span 2!important}}
"""


TR71_2 = {
    'fq_a3': 'Sağlık profesyonelleri alanına girip “Bilgi talebi” formunu doldurmanız yeterlidir. Talebiniz bölge sorumlusuna iletilir ve en kısa sürede sizinle iletişime geçilir. Klinik eğitimler ve atölye çalışmaları için aynı formu kullanabilirsiniz.',
    'k71_svf': 'SVF seçeneği ile',
}

JS71_2 = r"""
/* ===== Revize 71 madde 2: ad yanındaki küçük etiket (ürün kartı, ürün sayfası, Pro kartı ve penceresi) ===== */
window.IF_ETK71=window.IF_ETK71||{"Lipocell Mini":"k71_svf"};
window.k71E=n=>{const k=(window.IF_ETK71||{})[n];if(!k)return '';const v=IF.tr(k);return ' <small class="k71-etk">'+String(v).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c])+'</small>';};
"""

CSS71_2 = r"""
/* Revize 71 madde 2: "SVF seçeneği ile" etiketi */
html body .k71-etk{display:inline-block;vertical-align:middle;margin-inline-start:.45em;padding:3px 9px;border-radius:99px;background:#E3F4F3;color:#1F6E6A;font:600 11px/1.3 var(--f-b);letter-spacing:.01em;white-space:nowrap;text-transform:none}
html body h1.k36-h .k71-etk{font-size:13px;padding:4px 11px;transform:translateY(-.15em)}
html body #zTitle .k71-etk{font-size:12px}
"""


CSS71_3 = r"""
/* Revize 71 madde 3: Nuvohla Room / Lift — tek görsel, zemin Wellisair ile aynı açık turkuaz (--wellis-bg) */
html body #vUrunler#vUrunler#vUrunler a.uc-c:is([href*="urun=nuvohla&"],[href$="urun=nuvohla"],[href*="urun=nuvohla-lift"]) .uc-art,
html body #vUrunler #ucD#ucD#ucD#ucD .uc-vis:is([data-u29="nuvohla"],[data-u29="nuvohla-lift"]),
html body #zoom#zoom#zoom#zoom .pph:is([data-u29="nuvohla"],[data-u29="nuvohla-lift"]){background:var(--wellis-bg)!important;background-color:var(--wellis-bg-dis)!important}
html body #vUrunler#vUrunler#vUrunler a.uc-c:is([href*="urun=nuvohla&"],[href$="urun=nuvohla"],[href*="urun=nuvohla-lift"]) .uc-art::after,
html body #vUrunler #ucD#ucD#ucD#ucD .uc-vis:is([data-u29="nuvohla"],[data-u29="nuvohla-lift"])::before,
html body #vUrunler #ucD#ucD#ucD#ucD .uc-vis:is([data-u29="nuvohla"],[data-u29="nuvohla-lift"])::after,
html body #zoom#zoom#zoom#zoom .pph:is([data-u29="nuvohla"],[data-u29="nuvohla-lift"])::before,
html body #zoom#zoom#zoom#zoom .pph:is([data-u29="nuvohla"],[data-u29="nuvohla-lift"])::after{display:none!important}
html body #ucD .uc-vis:is([data-u29="nuvohla"],[data-u29="nuvohla-lift"])>:is(small,span),html body #zoom .pph:is([data-u29="nuvohla"],[data-u29="nuvohla-lift"]) :is(small,span,p,b){color:#12365F!important}
"""


# Madde 4: revize-71-1..3.zip media/urun/3d/{,on/,glb/} — kenar temizliği; adres eki ?v=73 (Revize 72 önce yayınlandı)
V73 = ['arthroplus-kit', 'arthrys-2-mg', 'arthrys-5-mg', 'arthrys-regain', 'atrofit', 'chronohyal-time', 'chronohyal-volume', 'collpeak',
       'collygen-membran', 'easy-prp', 'inartro', 'intra-type-ii', 'lipocell-mini-svf', 'milliexo', 'nuvohla', 'nuvohla-lift', 'osblass',
       'plusflex-kit', 'regenflex-bio-plus', 'regenflex-kit', 'regenflex-starter', 'regenflex-t-m', 'sw-abmc-bmac', 'synchro-forte']


def revize71(h, madde='12345'):
    if '1' in madde:
        h = _r71("window.IF_HEKIM=window.IF_HEKIM||[{img:'media/hekim/benedetto-pinto.webp',n:'k31_dr_n',r:'k31_dr_r',d:'k31_dr_d'},{img:'assets/img/hekim-capparucci.webp',n:'k36_dr2_n',r:'k36_dr2_r',d:'k36_dr2_d',pos:'50% 18%'},",
                 "window.IF_HEKIM=window.IF_HEKIM||[{img:'media/hekim/benedetto-pinto.webp',n:'k31_dr_n',r:'k31_dr_r'},{img:'assets/img/hekim-capparucci.webp',n:'k36_dr2_n',r:'k36_dr2_r',pos:'50% 18%'},", h)
        h = _r71("{img:'media/hekim/eray-copcu.webp',n:'k54_dr5_n',r:'k54_dr5_r',d:'k54_dr5_d',pos:'50% 30%'}];",
                 "{img:'media/hekim/eray-copcu.webp',n:'k54_dr5_n',r:'k54_dr5_r',d:'k54_dr5_d',pos:'50% 30%'},"
                 "{img:'media/hekim/gulis-kavadar.webp',n:'k71_dr6_n',r:'k71_dr6_r',pos:'50% 22%'},"
                 "{img:'media/hekim/bugra-cetin.webp',n:'k71_dr7_n',r:'k71_dr7_r',pos:'50% 22%'},"
                 "{img:'media/hekim/gokhan-meric.webp',n:'k71_dr8_n',r:'k71_dr8_r',pos:'50% 22%'}];", h)
        h = _tr71(h, TR71_1)
        h = _css71(h, CSS71_1)
    if '2' in madde:
        # SYNCHRO FORTE (adres synchro-forte aynı; eski syncro-forte SLU51 ile çalışır)
        h = _r71('"SYNCRO FORTE"', '"SYNCHRO FORTE"', h, 3)
        # Lipocell Mini: adres ve görseller eski kalır (SLA51 ad → lipocell-mini-svf); yeni ad biçimindeki adres de açılır
        h = _r71('"Lipocell Mini + SVF"', '"Lipocell Mini"', h, 2)
        h = _r71('window.SLA51={"Regenflex BIOPLUS": "regenflex-bio-plus",', 'window.SLA51={"Lipocell Mini": "lipocell-mini-svf","Regenflex BIOPLUS": "regenflex-bio-plus",', h)
        h = _r71('window.SLU51={"regenflex-bioplus": "regenflex-bio-plus",', 'window.SLU51={"lipocell-mini": "lipocell-mini-svf","regenflex-bioplus": "regenflex-bio-plus",', h)
        h = _r71("<b>'+esc(k44N(p.n))+'</b>", "<b>'+esc(k44N(p.n))+k71E(p.n)+'</b>", h)
        h = _r71("<b>'+k37Nm(k44N(p.n))+'</b>", "<b>'+k37Nm(k44N(p.n))+k71E(p.n)+'</b>", h)
        h = _r71('<h1 class="k36-h">\'+esc2(p.n)+\'</h1>', '<h1 class="k36-h">\'+esc2(p.n)+k71E(p.n)+\'</h1>', h)
        h = _r71("$('#zTitle').textContent=n", "$('#zTitle').textContent=n;if(window.k71E&&k71E(n))$('#zTitle').insertAdjacentHTML('beforeend',k71E(n))", h)
        # Biz Kimiz sayacı: 35+ global ortak (ana sayfadaki sayaçla aynı kaynak, IF_RAKAM.ortak); "17 üretici ve iş ortağı" yazısı kalkar
        h = _r71('<b class="k12-n" data-rk="ptn">17</b><small data-t="k12_s3"></small>', '<b class="k12-n" data-rk="ortak">35+</b><small data-t="k12_s3"></small>', h)
        h = _r71('<span class="k12-hn" data-t="k12_pt_n"></span>', '', h)
        h = _r71('const IF=window.IF=', JS71_2 + 'const IF=window.IF=', h)
        h = _tr71(h, TR71_2)
        h = _css71(h, CSS71_2)
    if '3' in madde:
        # Nuvohla → Nuvohla Room (eski nuvohla adresi ve görsel adı aynı) + yeni Nuvohla Lift (aynı grup, klinik alan eşlemesi aynı: grup varsayılanı)
        h = _r71('{"n": "Nuvohla", "a": 6}', '{"n": "Nuvohla Room", "a": 6}, {"n": "Nuvohla Lift", "a": 6}', h)
        h = _r71('window.SLA51={', 'window.SLA51={"Nuvohla Room": "nuvohla",', h)
        h = _r71('window.SLU51={', 'window.SLU51={"nuvohla-room": "nuvohla",', h)
        h = _css71(h, CSS71_3)
    if '4' in madde:
        V = "['" + "','".join(V73) + "']"
        h = _r71("(['pext','imag','regenflex-t-m','mezenkimal-kok-hucre'].includes(sl)?'?v=70':'?v=68')",
                 "(" + V + ".includes(sl)?'?v=73':['pext','imag','mezenkimal-kok-hucre'].includes(sl)?'?v=70':'?v=68')", h, 3)
    return h
