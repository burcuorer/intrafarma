# -*- coding: utf-8 -*-
"""Revize 66 (23.12.2026) — küçük düzeltmeler (yalnız Türkçe kontrol)
1: Ürün sayfası bilgi kutusu (.uc-box.k36-lk, ör. "Bu ürünün bilgileri herkese açık"): zemin #E3F4F3, başlık ve metin lacivert (AA).
2: Biyo-dekontaminasyon grubu: görseli olmayan kart (Nuvohla) alçak görsel alanı ~160 px, "Görsel yakında" ortada;
   görsel eklenince kart .has-img olur ve Revize 61'in 4:3 alanına kendiliğinden döner."""

CSS66 = r"""
/* Revize 66 madde 1: ürün sayfası bilgi kutusu açık turkuaz */
html body #site #vUrunler #ucD .uc-box.k36-lk.k36-lk{background:#E3F4F3!important;background-image:none!important;border-color:rgba(18,54,95,.08)!important}
html body #site #vUrunler #ucD .uc-box.k36-lk.k36-lk :is(h2,h3,b,strong){color:#12365F!important}
html body #site #vUrunler #ucD .uc-box.k36-lk.k36-lk p{color:#1F3F63!important}
/* Revize 66 madde 2: görseli henüz olmayan kart alçak (görsel gelince 4:3) */
html body #vUrunler #ucG.k61 .k61-l>a.uc-c.no-img .uc-art.uc-art{aspect-ratio:auto!important;height:160px!important;min-height:0!important;display:flex!important;align-items:center;justify-content:center}
"""


def revize66(h):
    i = h.rindex('</style>')
    return h[:i] + CSS66 + h[i:]
