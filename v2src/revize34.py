# -*- coding: utf-8 -*-
"""Revize 34 (15.12.2026): tasarım düzeltmeleri — satır aralığı, hero üst boşluğu, üst menü ölçüsü, mega menüler,
kalite bandı, Klinik Alanlar kartları, yeni premium kit videosu. Hücre/eksozom animasyonuna dokunulmaz; Pro alanı
(html.stage-full) bu kuralların dışında. Birebir eşleşme; eşleşmezse durur."""
import json as _j34


def _r34(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 34: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css34(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


L34 = ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')
K34 = {}


def _k(key, *vals):
    if len(vals) != len(L34):
        raise SystemExit('REVİZE 34: %s için 7 dil gerekli' % key)
    K34[key] = dict(zip(L34, vals))


# ---- madde 1: satır aralığı. Poppins'te İ/Ü/Ğ noktaları üst satıra değiyordu.
# Büyük başlıklar (masaüstünde 40 px ve üstü) 1.18; 18–36 px başlıklar ve kart başlıkları 1.25; gövde metni değişmez.
# Başlığın içindeki parçalar (span/em/b, kelime animasyonu) başlığın oranını alır. Hücre bölümü ve Pro alanı hariç.
_BIG34 = 'h1,h2,.big,.k12-h2,.k13-h2'
_MID34 = ('h3,h4,h5,.k12-n,.k15-gl b,.st-g b,.kb-tx b,.kb-sl,.uc-c b,.mg-tx,.k32-qx b,.k12-ce b,.k12-val-g h3,'
          '.ua-c b,.ua-c h3,.hp-l b,figcaption b')
_CSS1 = '''
/* Revize 34 madde 1: satır aralığı (Poppins aksanları üst satıra değmesin) */
html:not(.stage-full) body :is(%(big)s):not(#hucre *):not(.k17-hd h2){line-height:1.18!important}
html:not(.stage-full) body :is(%(big)s):not(#hucre *) :is(span,em,b,i,strong,a){line-height:inherit!important}
html:not(.stage-full) body :is(%(mid)s):not(#hucre *):not(.k15-f figcaption b):not(ol.hk-steps h3):not(ol.k12-steps h3){line-height:1.25!important}
@media (max-width:767px){html:not(.stage-full) body :is(%(big)s):not(#hucre *):not(.k17-hd h2){line-height:1.25!important}}
/* Arapça ve Kiril: aksan/harf yüksekliği daha fazla */
html[lang="ar"]:not(.stage-full) body :is(%(big)s):not(#hucre *):not(.k17-hd h2){line-height:1.35!important}
html[lang="ru"]:not(.stage-full) body :is(%(big)s):not(#hucre *):not(.k17-hd h2){line-height:1.2!important}
''' % {'big': _BIG34, 'mid': _MID34}


# ---- madde 3: üst menü — yazı 16 px (600), logo ~168×40, şerit 92 px. Sığmazsa sıra (JS html.nv-c1…c5 aynı):
# c1 boşluk → c2 "Pro" kısaltması → c3 ok işaretleri gizli → c4 yazı 15 px, logo 36 → c5 yazı 14 px, logo 32. Mobil menü (≤1100) değişmez.
_P34 = 'html.nv-c%d:root body .site-top .pub-nav .nv-t,html.nv-c%d:root body .site-top .pub-nav>a.nv-ct'
_CSS3 = """
/* Revize 34 madde 3: üst menü büyür — yazı 16 px, logo 40 px, şerit 92 px */
@media (min-width:1101px){
 html:root{--hdr:92px}
 html body .site-top .pub-nav .nv-t,html body .site-top .pub-nav>a.nv-ct{font-size:16px!important;font-weight:600!important;-webkit-text-stroke:0}
 html body .site-top>.logo-a .logo{height:40px!important;width:auto!important;transform:none}
 html body .site-top.scrolled>.logo-a .logo{height:34px!important}
 %(c1)s,%(c2)s,%(c3)s{font-size:16px!important}
 html.nv-c2:root body .site-top>.hcp{font-size:0!important;padding:0 18px!important;min-width:0}
 html.nv-c2:root body .site-top>.hcp::after{content:"Pro"!important;position:static!important;inset:auto!important;width:auto!important;height:auto!important;background:none!important;box-shadow:none!important;border:0!important;opacity:1!important;transform:none!important;color:inherit;font:600 15px/1 var(--f-b)}
 html.nv-c3:root body .site-top .nv-t::after{display:none!important}
 html.nv-c3:root body .site-top .nv-t{gap:0!important}
 %(c4)s{font-size:15px!important}
 html.nv-c4:root body .site-top>.logo-a .logo{height:36px!important}
 %(c5)s{font-size:14px!important}
 html.nv-c5:root body .site-top>.logo-a .logo{height:32px!important}
}
""" % {'c1': _P34 % (1, 1), 'c2': _P34 % (2, 2), 'c3': _P34 % (3, 3), 'c4': _P34 % (4, 4), 'c5': _P34 % (5, 5)}


# ---- madde 2: hero — metin menünün 104 px altından başlar (96–112 aralığı; hero Revize 33 ile ekran boyunda olduğu için üstten hizalı), oklarla çakışmaz (tüm slaytlar, premium dahil).
# Kısa ekranda (ör. 1280×600) metin kesilmesin diye hero en az 740 px; alt 112 px oklar/noktalar için boş.
_CSS2 = """
/* Revize 34 madde 2: hero üst boşluğu */
@media (min-width:768px){
 html body #vHome #vh.vh{align-items:flex-start!important;padding-top:calc(var(--hdr) + 104px)!important;padding-bottom:112px!important;min-height:740px!important;box-sizing:border-box!important}
 html body #vHome #vh .vh-copy.k18-c{margin-top:0!important;margin-bottom:0!important;align-self:flex-start!important}
}
"""


def revize34(h):
    h = _css34(h, _CSS1)
    h = _css34(h, _CSS3)
    h = _css34(h, _CSS2)
    return h
