# -*- coding: utf-8 -*-
"""Revize 60 (23.12.2026) — Wellisair zemini turkuaz-yeşil: radial-gradient(circle at 50% 42%, #EDF9F8 0%, #8CD6D4 100%).
Renkler tek yerde: --wellis-bg-ic (iç) / --wellis-bg-dis (dış). Yalnız Wellisair: ürün kartı (Ürünler + Benzer Ürünler),
kurumsal ürün sayfası görsel alanı, Pro ürün penceresi görsel alanı; 3D görüntüleyici şeffaf olduğu için aynı zemini gösterir.
Görsel dosyasına dokunulmaz; zemindeki beyaz perde/doku katmanları yalnız Wellisair'de kapatılır. Üstteki metin lacivert."""

CSS60 = r"""
/* Revize 60: Wellisair zemini (tek değişken çifti) */
:root{--wellis-bg-ic:#EDF9F8;--wellis-bg-dis:#8CD6D4;--wellis-bg:radial-gradient(circle at 50% 42%,var(--wellis-bg-ic) 0%,var(--wellis-bg-dis) 100%)}
html body #vUrunler#vUrunler#vUrunler a.uc-c[href*="urun=wellisair"] .uc-art,
html body #vUrunler #ucD#ucD#ucD#ucD .uc-vis[data-u29="wellisair"],
html body #zoom#zoom#zoom#zoom .pph[data-u29="wellisair"]{background:var(--wellis-bg)!important;background-color:var(--wellis-bg-dis)!important}
html body #vUrunler#vUrunler#vUrunler a.uc-c[href*="urun=wellisair"] .uc-art::after,
html body #vUrunler #ucD#ucD#ucD#ucD .uc-vis[data-u29="wellisair"]::before,
html body #vUrunler #ucD#ucD#ucD#ucD .uc-vis[data-u29="wellisair"]::after,
html body #zoom#zoom#zoom#zoom .pph[data-u29="wellisair"]::before,
html body #zoom#zoom#zoom#zoom .pph[data-u29="wellisair"]::after{display:none!important}
html body #ucD .uc-vis[data-u29="wellisair"] model-viewer,html body #zoom .pph[data-u29="wellisair"] model-viewer{background:transparent!important}
html body #ucD .uc-vis[data-u29="wellisair"]>:is(small,span),html body #zoom .pph[data-u29="wellisair"] :is(small,span,p,b){color:#12365F!important}
"""


def revize60(h):
    i = h.rindex('</style>')
    return h[:i] + CSS60 + h[i:]
