# -*- coding: utf-8 -*-
"""Revize 80 (25.12.2026) — Drive KOMUT-revize-80.md (+ revize-80.zip). Site incelemesi düzeltmeleri.
R80 ortam değişkeni hangi maddelerin uygulanacağını seçer (varsayılan hepsi). Birebir eşleşme; eşleşmezse durur.
Sayfa bazındaki işler (gizli görünüm görselleri, paylaşım/arama etiketleri) build.py'dedir."""
import json as _json80, os as _os80, re as _re80

R80 = _os80.environ.get('R80', '1234567')


def _r80(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 80: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _ins_js(h, js):
    k = h.index('const IF=window.IF=')
    return h[:k] + js + h[k:]


def _ins_css(h, css):
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


CSS80_1 = r"""
/* ===== Revize 80 madde 1 · üst menü alt çizgisi: 2 px marka çizgisi + yumuşak gölge (her genişlikte, kaydırınca da aynı) ===== */
html body header.site-top.site-top,html body header.site-top.site-top.scrolled{border-bottom:0!important;box-shadow:0 10px 30px -12px rgba(18,54,95,.28)!important}
html body header.site-top.site-top::after{content:""!important;position:absolute!important;left:0;right:0;bottom:0;top:auto!important;height:2px!important;width:auto!important;display:block!important;pointer-events:none;z-index:1;
 background:linear-gradient(90deg,#4CBDB4,#1E5AA8 55%,rgba(30,90,168,0))!important;opacity:1!important;transform:none!important}
html[dir=rtl] body header.site-top.site-top::after{background:linear-gradient(270deg,#4CBDB4,#1E5AA8 55%,rgba(30,90,168,0))!important}
"""


V80 = r'(media/video/(?:lab-siringa-dikey|lab-siringa|hero-mikro|lab-tezgah)(?:-poster)?\.(?:mp4|webp))(?![?\w-])'


def revize80(h):
    act = {int(c) for c in R80 if c in '1234567'}
    if not act:
        return h
    if 1 in act:
        h = _ins_css(h, CSS80_1)
    if 2 in act:
        # yenilenen videolar ve posterleri: adres eki ?v=80 (aynı dosya adı, önbellek yenilensin)
        h, n = _re80.subn(V80, r'\1?v=80', h)
        if n < 8:
            raise SystemExit('REVİZE 80: video adresi az bulundu: %d' % n)
        h = _r80("const po=B+'media/video/'+o.v+'-poster.webp';", "const po=B+'media/video/'+o.v+'-poster.webp?v=80';", h)
        h = _r80("v.src=B+'media/video/'+o.v+'.mp4';f.appendChild(v);", "v.src=B+'media/video/'+o.v+'.mp4?v=80';f.appendChild(v);", h)
    return h
