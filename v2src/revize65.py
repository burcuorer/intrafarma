# -*- coding: utf-8 -*-
"""Revize 65 (23.12.2026)
Madde 1 (v2 paket): Ana sayfa açılışı › Premium Kitler slaydı: yeni premium-loop (10 sn, 1x, ~9 sn sınırı yok — revize64 JS), mobil (≤640) dikey
  video + dikey poster, adreslerde ?v=65b; masaüstünde object-position 100% 50% (kutular sağ %57'de, kırpılmaz).
Madde 2: Ana sayfa › "Bizim Uzmanlığımız. Sizin Markanız." görseli imag-private-label-v2.webp (2400×1350), cover 50% 50%."""

CSS65_1 = r"""
/* Revize 65 madde 1: Premium Kitler slaydı — kutular karenin sağ %57'sinde, kırpılmaz; metin solda, kutulara binmez */
@media (min-width:641px){
 html body #vHome #vh .vh-media video.vh-v[data-lv=premium]{inset:0 auto 0 0!important;width:100vw!important;max-width:100%;object-position:100% 50%!important;--fp:100% 50%}
 html body #vHome #vh[data-s="3"] .vh-media{background:#0B1C34}
}
/* v2: koyulaştırma yalnız solda metnin arkasında; kutuların (sağ %57) üstü karartılmaz */
@media (min-width:641px){html body #vHome #vh[data-s="3"] .vh-veil.vh-veil{background:linear-gradient(90deg,rgba(8,22,36,.62) 0%,rgba(8,22,36,.42) 26%,rgba(8,22,36,0) 41%)!important;opacity:1!important}}
@media (max-width:640px){html body #vHome #vh[data-s="3"] .vh-media::after{background:linear-gradient(0deg,rgba(18,54,95,.85) 0%,rgba(18,54,95,.72) 40%,rgba(18,54,95,.35) 58%,rgba(18,54,95,0) 68%)!important}}
@media (min-width:1101px){html body #vHome #vh .vh-copy.vh-kit{max-width:min(520px,36vw)!important}}
@media (min-width:768px) and (max-width:1100px){
 html body #vHome #vh .vh-media video.vh-v[data-lv=premium]{object-fit:contain!important}
 html body #vHome #vh[data-s="3"] .vh-media.vh-media{background:linear-gradient(90deg,#071C37 0%,#122F50 50%,#122848 100%)}
 html body #vHome #vh .vh-copy.vh-kit{max-width:min(40vw,40%)!important}
}
@media (max-width:640px){html body #vHome #vh .vh-media video.vh-v[data-lv=premium]{inset:0!important;height:100%!important;object-position:50% 50%!important;-webkit-mask-image:none!important;mask-image:none!important}}
"""
CSS65_2 = r"""
/* Revize 65 madde 2: IMAG görseli v2 */
html body .k16-pl-f img[src*="imag-private-label-v2"]{width:100%;height:100%;object-fit:cover!important;object-position:50% 50%!important}
"""


def _r65(a, b, h, n=1):
    if h.count(a) != n:
        raise SystemExit('revize65: %d/%d %r' % (h.count(a), n, a[:80]))
    return h.replace(a, b)


def revize65(h, madde='12'):
    if '1' in madde:
        h = _r65('data-po="{{BASE}}media/video/premium-poster.webp" data-cap="v_cap5" data-lv="premium" data-copy="kit"><source src="{{BASE}}media/video/premium-loop.mp4" type="video/mp4"></video>',
                 'data-po="{{BASE}}media/video/premium-poster.webp?v=65b" data-po-m="{{BASE}}media/video/premium-dikey-poster.webp?v=65b" data-cap="v_cap5" data-lv="premium" data-copy="kit" '
                 'data-src-m="{{BASE}}media/video/premium-loop-dikey.mp4?v=65b"><source src="{{BASE}}media/video/premium-loop.mp4?v=65b" type="video/mp4" media="(min-width:641px)">'
                 '<source src="{{BASE}}media/video/premium-loop-dikey.mp4?v=65b" type="video/mp4"></video>', h)
        i = h.rindex('</style>'); h = h[:i] + CSS65_1 + h[i:]
    if '2' in madde:
        h = _r65('media/genis/imag-private-label.webp" alt="IMAG takviye edici gıda" width="2400" height="1600"',
                 'media/genis/imag-private-label-v2.webp" alt="IMAG takviye edici gıda" width="2400" height="1350"', h)
        i = h.rindex('</style>'); h = h[:i] + CSS65_2 + h[i:]
    return h
