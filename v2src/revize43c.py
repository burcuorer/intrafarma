# -*- coding: utf-8 -*-
"""Revize 43c (18.12.2026) — KOMUT-revize-43c-eksozom-buton.md: hücre bölümünün altına "Eksozom ürünlerini keşfet" düğmesi.
Hedef: mevcut katalog yönlendirmesi (Allojenik Kök Hücre ve Eksozom Ürünleri › Eksozom Formları). Liste herkese açık;
ürün detayı yine sağlık profesyoneli onayı ister (Burcu'nun seçimi, 18.12)."""

import json as _json43c


def _r43c(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 43c: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css43c(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


_CTA = {'tr': 'Eksozom ürünlerini keşfet', 'en': 'Discover exosome products', 'es': 'Descubra los productos de exosomas',
        'fr': "Découvrez les produits à base d'exosomes", 'it': 'Scopri i prodotti a base di esosomi',
        'ru': 'Узнайте о продуктах на основе экзосом', 'ar': 'اكتشف منتجات الإكسوسومات'}

_JS = ('for(const [l,v] of Object.entries(' + _json43c.dumps(_CTA, ensure_ascii=False) + '))(T[l]=T[l]||{}).k43_exo_cta=v;\n')

_UI = r"""
/* ===== Revize 43c: hücre bölümünün altında "Eksozom ürünlerini keşfet" (katalog › Eksozom Formları) ===== */
{const sec=document.getElementById('hucre');
 if(sec&&!sec.querySelector('.k43-cta')){const d=document.createElement('div');d.className='k43-cta';
  d.innerHTML='<a class="b-pri" href="urunler.html?eksen=hucresel-tedaviler&amp;alt=eksozom-formlari"><span></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>';
  sec.appendChild(d);const f=()=>{d.querySelector('span').textContent=IF.tr('k43_exo_cta');};f();(IF.onLang=IF.onLang||[]).push(f);}}
"""

_CSS = r"""
/* ==== Revize 43c — Eksozom ürünlerini keşfet düğmesi (bölümün en altı, ortalı) ==== */
html body #hucre .k43-cta{position:relative;z-index:4;display:flex;justify-content:center;margin:28px 0 0}
html body #hucre .k43-cta .b-pri{display:inline-flex;align-items:center;gap:10px}
html body #hucre .k43-cta svg{flex:none;width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
html[dir=rtl] body #hucre .k43-cta svg{transform:scaleX(-1)}
@media (min-width:1024px){
 html[data-page=home] body #hucre.cell-sec.k25{grid-template-rows:1fr auto auto auto auto 1fr auto;grid-template-areas:". s" "h s" "t s" "b s" "p s" ". s" "x x"}
 html[data-page=home] body #hucre.cell-sec.k25>.k43-cta{grid-area:x;margin:20px 0 0}}
"""


def revize43c(h):
    h = _r43c('const IF=window.IF=', _JS + 'const IF=window.IF=', h)
    h = _r43c('</script>\n\n<script type="importmap">', _UI + '</script>\n\n<script type="importmap">', h)
    return _css43c(h, _CSS)
