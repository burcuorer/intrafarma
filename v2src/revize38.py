# -*- coding: utf-8 -*-
"""Revize 38 (17.12.2026) — hekim kartları mobilde yuvarlak (KOMUT-revize-38-hekim-yuvarlak.md).
Referans: Bilim sayfası Danışma Kurulu kartı (≤767 px), olduğu gibi kalır. Ana sayfa "Alanında Öncü Hekimlerle" kartları
mobilde aynı düzene geçer: ortalı yuvarlak renkli foto, ad (kalın), unvan (mavi), kısa açıklama (gri), açık zeminli ince kenarlı
kart. Yatay kaydırma korunur. Veri tek kaynak (IF_HEKIM, k36Dr). Kısa açıklama ana sayfa kartına da yazılır; masaüstünde gizli
(masaüstü değişmez). Pro alanında ve ürün sayfalarında hekim görseli yok."""


def _r38(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 38: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css38(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


_CSS38 = r"""
/* ==== Revize 38 — hekim kartı: mobilde Bilim kurulu kartıyla aynı yuvarlak düzen ==== */
@media (min-width:768px){html body .dr32 figcaption small{display:none!important}}
@media (max-width:767px){
 html body #vHome #kurul-ozet #krG.kr-g>figure:is(.dr32,.kr32-s){flex:0 0 46%!important;width:auto!important;display:flex!important;flex-direction:column!important;align-items:center!important;gap:8px!important;padding:8px 8px 16px!important;margin:0!important;border:1px solid #E1E8EB!important;border-radius:16px!important;background:#fff!important;box-shadow:none!important;text-align:center!important;color:#12365F;overflow:visible!important;box-sizing:border-box!important;height:auto!important;align-self:stretch!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure:is(.dr32,.kr32-s)>.mk-av{position:relative!important;inset:auto!important;width:90px!important;height:90px!important;min-height:0!important;aspect-ratio:1/1!important;margin:10px auto 8px!important;border-radius:50%!important;filter:none!important;background:#E6EEF2!important;overflow:hidden!important;flex:none!important;padding:0!important;border:0!important;box-shadow:none!important;transform:none!important;display:block!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure:is(.dr32,.kr32-s)>.mk-av::before,html body #vHome #kurul-ozet #krG.kr-g>figure:is(.dr32,.kr32-s)>.mk-av::after{display:none!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure.dr32>.mk-av img{position:static!important;display:block!important;width:100%!important;height:100%!important;object-fit:cover!important;filter:none!important;transform:none!important;border-radius:0!important;opacity:1!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure.kr32-s>.mk-av svg{width:100%!important;height:100%!important;margin:0!important;fill:#C9D6DE!important;stroke:none!important;position:static!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure.kr32-s>.mk-av svg :is(circle,path){fill:#C9D6DE!important;stroke:none!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure.kr32-s>.mk-av svg .c{fill:none!important;stroke:#E6EEF2!important;stroke-width:3!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure:is(.dr32,.kr32-s) figcaption{position:static!important;display:flex!important;flex-direction:column!important;gap:4px!important;width:100%!important;padding:0 6px!important;margin:0!important;background:none!important;box-sizing:border-box!important;text-align:center!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure:is(.dr32,.kr32-s) figcaption b{display:block!important;font:700 14.5px/1.25 var(--f-d,inherit)!important;color:#12365F!important;margin:0!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure.dr32 figcaption span{display:block!important;font:500 12.5px/1.45 var(--f-b,inherit)!important;color:#1E5AA6!important;margin:0!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure.dr32 figcaption small{display:block!important;font:400 12.5px/1.5 var(--f-b,inherit)!important;color:#5B6B7A!important;margin:0!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure.kr32-s figcaption b{font-weight:600!important;font-size:12.5px!important;letter-spacing:.06em;text-transform:uppercase;color:#7A8C99!important}
}
"""


def revize38(h):
    h = _css38(h, _CSS38)
    # kısa açıklama ana sayfa kartına da (masaüstünde gizli)
    h = _r38("""+(m==='kur'&&tv(H.d)?'<small data-t="'+H.d+'">'""", """+(tv(H.d)?'<small data-t="'+H.d+'">'""", h)
    return h
