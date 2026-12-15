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


def revize34(h):
    h = _css34(h, _CSS1)
    return h
