# -*- coding: utf-8 -*-
"""Revize 43b (18.12.2026) — KOMUT-revize-43b-hucre-buton.md: hücre düğmesi boşta ve akış sırasında hep "keşfedin" cümlesi."""


def _r43b(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 43b: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css43b(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


def revize43b(h):
    # madde 1: yazı yalnız bitişte "Baştan izle"; oynarken yalnız ikon değişir, düğme soluklaşmaz
    h = _r43b("go.lastChild.textContent=gs==='idle'?String(tr('k18_tip')||'').replace(/[.。]\\s*$/,''):tr(gs==='play'?'k42_play':'k42_again');",
              "go.lastChild.textContent=gs==='again'?tr('k42_again'):String(tr('k18_tip')||'').replace(/[.。]\\s*$/,'');", h)
    # kullanılmayan k42_play anahtarı tüm dillerden kalkar
    h = _r43b('"k42_play": "Keşif oynuyor", ', '', h, 7)
    return _css43b(h, '\n/* Revize 43b — düğme oynarken de aynı görünüm (yalnız ikon değişir) */\n'
                      'html body #hucre .k42-go.play{background:rgba(76,189,180,.08);border-color:var(--k-aq,#4CBDB4);color:#fff}\n')
