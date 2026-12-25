# -*- coding: utf-8 -*-
"""Revize 63 (23.12.2026)
Madde 1: Biyo-dekontaminasyon açıklama blokları (grup sayfası sağ sütunu #ucG.k61 ve ürün sayfası #ucD) kutusuz düz metin:
  başlık 23 px lacivert kalın, metin 16.5/1.65, bölümler arası 38 px + 1 px açık gri çizgi (ilk üstte/son altta yok),
  3. bölüm turkuaz noktalı sade liste, satır ≤66ch, esnetme/space-between yok; grup sayfasında ilk başlık Wellisair görseliyle hizalı.
Madde 2: TÜM ürün sayfalarında görsel üste hizalı (etiketle aynı hiza), ≥1024 px'te sticky (menü altı +24 px), 1024 altı tek sütun.
Pro (#zoom) ve metinler değişmez."""

CSS63 = r"""
/* Revize 63 · madde 1: Biyo-dekontaminasyon açıklamaları kutusuz */
html body #site #vUrunler :is(#ucG .k61-r,#ucD .k58-bd) .k58-bdg.k58-bdg{display:block!important;gap:0!important;flex:none!important;justify-content:flex-start!important;margin:0!important}
html body #site #vUrunler :is(#ucG .k61-r,#ucD .k58-bd) .k58-bdg .k58-bdc.k58-bdc{background:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;padding:0!important;margin:0!important;flex:none!important}
html body #site #vUrunler :is(#ucG .k61-r,#ucD .k58-bd) .k58-bdg .k58-bdc.k58-bdc+.k58-bdc{margin-top:38px!important;padding-top:38px!important;border-top:1px solid #E1E8EE!important}
html body #site #vUrunler :is(#ucG .k61-r,#ucD .k58-bd) .k58-bdc.k58-bdc h3{font:700 23px/1.25 var(--f-d)!important;color:#12365F!important;margin:0 0 9px!important;letter-spacing:-.01em!important;text-transform:none!important;max-width:34em}
html body #site #vUrunler :is(#ucG .k61-r,#ucD .k58-bd) .k58-bdc.k58-bdc p,html body #site #vUrunler :is(#ucG .k61-r,#ucD .k58-bd) .k58-ins.k58-ins li{font:400 16.5px/1.65 var(--f-b)!important;color:#43566A!important;max-width:34em}
html body #site #vUrunler :is(#ucG .k61-r,#ucD .k58-bd) .k58-ins.k58-ins ol{display:grid!important;gap:8px!important;margin:0!important;padding:0!important;list-style:none!important}
html body #site #vUrunler :is(#ucG .k61-r,#ucD .k58-bd) .k58-ins.k58-ins li{padding-inline-start:20px!important}
html body #site #vUrunler :is(#ucG .k61-r,#ucD .k58-bd) .k58-ins.k58-ins li::before{content:""!important;width:7px!important;height:7px!important;border-radius:50%!important;background:#2AA9A6!important;top:10px!important;inset-inline-start:2px!important;font-size:0!important}
html body #site #vUrunler :is(#ucG .k61-r,#ucD .k58-bd) .k58-ins.k58-ins li b{color:#12365F!important;font-weight:600!important}
/* grup sayfası (Revize 81 madde 3): açıklamalar ürünlerin altında iki sütun, aralarında çizgi yok; telefonda alt alta (çizgili) */
html body #ucG.k61>.k61-r.k61-r{display:block!important;padding-top:0}
@media (min-width:761px){
 html body #site #vUrunler #ucG .k61-r .k58-bdg.k58-bdg{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:56px!important;align-items:start}
 html body #site #vUrunler #ucG .k61-r .k58-bdg .k58-bdc.k58-bdc+.k58-bdc{margin-top:0!important;padding-top:0!important;border-top:0!important}
}

/* Revize 63 · madde 2: ürün sayfası görseli üste hizalı + sticky (tüm ürünler) */
html body #site #vUrunler #ucD .uc-dg.uc-dg{align-items:start!important}
html body #site #vUrunler #ucD .uc-dg>.uc-vis.uc-vis{align-self:start!important;margin-top:0!important}
@media (min-width:1024px){
 html body #site #vUrunler #ucD .uc-dg>.uc-vis.uc-vis{position:sticky!important;top:calc(var(--k63-hd,92px) + 24px)!important;z-index:1}
}
"""

JS63 = r"""
/* ===== Revize 63: sticky görsel için üst menü yüksekliği ===== */
(function(){const set=()=>{const h=document.querySelector('.site-top');if(h)document.documentElement.style.setProperty('--k63-hd',h.offsetHeight+'px');};
 addEventListener('resize',set);addEventListener('load',set);const go=()=>{set();const h=document.querySelector('.site-top');if(h&&'ResizeObserver' in window)new ResizeObserver(set).observe(h);};document.readyState!=='loading'?go():addEventListener('DOMContentLoaded',go);})();
"""


def revize63(h):
    k = h.index('const IF=window.IF=')
    h = h[:k] + JS63 + h[k:]
    i = h.rindex('</style>')
    return h[:i] + CSS63 + h[i:]
