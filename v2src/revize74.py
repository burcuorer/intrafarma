# -*- coding: utf-8 -*-
"""Revize 74 (24.12.2026) — KOMUT-revize-74.md. Ana sayfa hekim bölümü (#kurul-ozet): IF_HEKIM listesinin ilk 4 kaydı.
n_kurul varsayılanı 4, en fazla 4; hekim sayısıyla büyümez. ≥1100 tek sıra 4 kart, 761–1099 2+2, telefonda yatay kaydırma.
"Kurulun tamamı" her genişlikte görünür, bilim.html#kurul'a gider. Bilimsel Platform › Kurul değişmez (8 hekim, 4+4)."""


def _r74(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 74: eşleşme %d (beklenen %d): %s' % (c, n, a[:100]))
    return h.replace(a, b)


def _css74(h, css):
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


CSS74 = r"""
/* Revize 74: ana sayfa hekimleri 761–1099 px 2 + 2 (≥1100 tek sıra 4, telefonda yatay kaydırma aynı) */
@media (min-width:761px) and (max-width:1099px){html body #vHome #kurul-ozet #krG.kr-g{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
@media (min-width:1100px){html body #vHome #kurul-ozet #krG.kr-g{grid-template-columns:repeat(4,minmax(0,1fr))!important}}
"""


def revize74(h):
    h = _r74("HN=Math.max(4,(window.IF_HEKIM||[]).length),N=isNaN(v)?HN:Math.max(0,Math.min(HN,v));",
             "HN=Math.max(4,(window.IF_HEKIM||[]).length),N=Math.min(4,isNaN(v)?4:Math.max(0,v));/* Revize 74: ana sayfada en fazla 4 hekim (n_kurul) */", h)
    h = _css74(h, CSS74)
    return h
