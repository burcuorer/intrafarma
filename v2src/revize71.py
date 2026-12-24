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
    return h
