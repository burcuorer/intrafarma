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


def revize42b(h):
    h = _d1(h)
    return h
