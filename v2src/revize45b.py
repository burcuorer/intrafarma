# -*- coding: utf-8 -*-
"""Revize 45b (19.12.2026) — madde 1: hücre düğmesi boşta, oynarken ve akış bitince hep aynı:
k18_tip cümlesi (sondaki nokta kırpılmış) + boştaki ikon. Bitişte basınca akış baştan başlar (davranış Revize 45'teki gibi).
k42_again artık kullanılmıyor; çeviri tablolarından silindi (revize44.py'den de çıkarıldı)."""


def _r45b(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize45b: %r bulundu %d, beklenen %d' % (a[:60], c, n))
    return h.replace(a, b)


def revize45b(h):
    h = _r45b("go.querySelector('svg').innerHTML=ICO[gs];go.lastChild.textContent=gs==='again'?tr('k42_again'):String(tr('k18_tip')||'').replace(/[.。]\\s*$/,'');",
              "go.querySelector('svg').innerHTML=ICO.idle;go.lastChild.textContent=String(tr('k18_tip')||'').replace(/[.。]\\s*$/,'');", h)
    h = _r45b("go.classList.toggle('again',gs==='again');", "go.classList.remove('again');", h)
    h = _r45b('"k42_again": "Baştan izle", ', '', h, 7)
    if 'k42_again' in h:
        raise SystemExit('revize45b: k42_again hâlâ var')
    return h
