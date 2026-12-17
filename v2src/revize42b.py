# -*- coding: utf-8 -*-
"""Revize 42b (18.12.2026) — Klinik Alanlar kart başlığı düzeltmesi + KOMUT-revize-42b-hekimler.md."""


def _r42b(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 42b: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css42b(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


def _d1(h):
    # Burcu: Klinik Alanlar kartlarında başlığın iki satırı da aynı kalınlık, boyut ve renkte (alt başlık fontu değil)
    return _css42b(h, '\n/* Revize 42b · Klinik Alanlar kartları: ikinci satır birinci satırla aynı */\n'
                      'html body :is(#uaG,#uzG) .ua-c .ua-tt b .ca2{font:inherit!important;color:inherit!important;opacity:1!important;margin-top:0!important}\n')


import json as _json42b

# Madde 1 · Capparucci kart metni: EN komuttaki metin; diğer diller şimdilik TR (çeviriler en son)
_DR2_TR = {'k36_dr2_r': 'Ortopedi ve Travmatoloji Uzmanı · Spor Hekimliği', 'k36_dr2_d': 'Spor yaralanmaları ve artroskopik cerrahi · Rejeneratif tıp'}
_DR2_EN = {'k36_dr2_r': 'Orthopaedic and Trauma Specialist · Sports Medicine', 'k36_dr2_d': 'Sports injuries and arthroscopic surgery · Regenerative medicine'}


def _m1(h):
    d = {l: (_DR2_EN if l == 'en' else _DR2_TR) for l in ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')}
    js = 'for(const [l,o] of Object.entries(' + _json42b.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n'
    return _r42b('const IF=window.IF=', js + 'const IF=window.IF=', h)


# Madde 2 · hekim kartı her ekran boyutunda yuvarlak (Revize 38'deki ≤767 px ayrımı kalkar)
_CSS42B_2 = r"""
/* ==== Revize 42b madde 2 — hekim kartı tüm boyutlarda yuvarlak, renkli; ince turkuaz halka ==== */
html body #vHome #kurul-ozet #krG.kr-g>figure.dr32>.mk-av,html body .soon-kur .dr31-ph{box-shadow:0 0 0 3px #fff,0 0 0 4.5px #4CBDB4!important}
@media (min-width:768px){
 html body #vHome #kurul-ozet #krG.kr-g{align-items:stretch!important;justify-content:center!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure:is(.dr32,.kr32-s){gap:8px!important;padding:14px 16px 24px!important;min-height:0!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure:is(.dr32,.kr32-s)>.mk-av{width:150px!important;height:150px!important;margin:16px auto 12px!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure:is(.dr32,.kr32-s) figcaption b{font-size:16px!important;line-height:1.3!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure.dr32 figcaption span{font-size:13.5px!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure.dr32 figcaption small{font-size:13px!important}
 html body .soon-kur .dr31-ph{width:150px!important;max-width:150px!important;margin:16px auto 12px!important}
}
"""


def _m2(h):
    h = _r42b('@media (min-width:768px){html body .dr32 figcaption small{display:none!important}}\n@media (max-width:767px){\n html body #vHome #kurul-ozet',
              '@media all{\n html body #vHome #kurul-ozet', h)
    return _css42b(h, _CSS42B_2)


def revize42b(h):
    h = _d1(h)
    h = _m1(h)
    h = _m2(h)
    return h
