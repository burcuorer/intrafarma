# -*- coding: utf-8 -*-
"""Revize 42 (18.12.2026) — KOMUT-revize-42.md.
2) Taşınabilir Ultrason Cihazı (ürün + ürün grubu, son grup) sitenin her yerinden kalkar; grup sayısı metinleri 9 → 8.
   Biyo-dekontaminasyon grubu şimdilik kalır (Burcu kararı).
3) "Numune talebi" → "Bilgi talebi" (tüm site, 7 dil).
4) Website Çalışması 2–3 maddelerinin eksikleri.
1) Ana sayfa hücre animasyonu (storyboard).
"""
import json as _json42
import re as _re42


def _r42(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 42: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css42(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


L42 = ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')


def _m2(h):
    # ürün grubu listesi: son grup (Taşınabilir Ultrason Cihazı) her dilden çıkar
    m = _re42.search(r'const AX=(\{.*?\});\n', h)
    ax = _json42.loads(m.group(1))
    if ax['tr'][-1] != 'Taşınabilir Ultrason Cihazı':
        raise SystemExit('REVİZE 42: AX son grup beklenmedik')
    for k in ax:
        if len(ax[k]) == 9:
            ax[k].pop()
    h = h[:m.start(1)] + _json42.dumps(ax, ensure_ascii=False) + h[m.end(1):]
    h = _r42(", 'hipsafe', 'tasinabilir-ultrason'];", ", 'hipsafe'];", h)
    h = _r42(', {"n": "Taşınabilir Ultrason Cihazı", "a": 8}]', ']', h)
    # kalan grup açıklaması (ax_p8) metin listelerinden çıkar
    h, n = _re42.subn(r', "ax_p8": "(?:[^"\\]|\\.)*"', '', h)
    if n < 1:
        raise SystemExit('REVİZE 42: ax_p8 yok')
    # grup sayısı metinleri: 9 → 8
    for a, b in [('"hp_h": "A Portfolio in Nine Product Groups"', '"hp_h": "A Portfolio in Eight Product Groups"'),
                 ('"hp_h": "Un portafoglio in nove gruppi"', '"hp_h": "Un portafoglio in otto gruppi"'),
                 ('"hp_h": "Un portefeuille en neuf groupes de produits"', '"hp_h": "Un portefeuille en huit groupes de produits"'),
                 ('"hp_h": "Una cartera en nueve grupos de productos"', '"hp_h": "Una cartera en ocho grupos de productos"'),
                 ('"hp_h": "Портфель из девяти групп"', '"hp_h": "Портфель из восьми групп"'),
                 ('"hp_h": "محفظة من تسع مجموعات"', '"hp_h": "محفظة من ثماني مجموعات"'),
                 ('"k1m": "9 groupes de produits"', '"k1m": "8 groupes de produits"'),
                 ('"k1m": "9 grupos de productos"', '"k1m": "8 grupos de productos"'),
                 ('"k1m": "9 gruppi di prodotti"', '"k1m": "8 gruppi di prodotti"'),
                 ('"k1m": "9 product groups"', '"k1m": "8 product groups"'),
                 ('"k1m": "9 ürün grubu"', '"k1m": "8 ürün grubu"'),
                 ('"k1m": "9 групп продуктов"', '"k1m": "8 групп продуктов"'),
                 ('"k1m": "9 مجموعات منتجات"', '"k1m": "8 مجموعات منتجات"'),
                 ('"k15_n2": "ürün, 9 grupta"', '"k15_n2": "ürün, 8 grupta"'),
                 ('dokuz grupta düzenlenmiş', 'sekiz grupta düzenlenmiş'),
                 ('"uc_p": "A portfolio organised in nine groups', '"uc_p": "A portfolio organised in eight groups'),
                 ('"uc_p": "Un portafoglio organizzato in nove gruppi', '"uc_p": "Un portafoglio organizzato in otto gruppi'),
                 ('"uc_p": "Un portefeuille organisé en neuf groupes', '"uc_p": "Un portefeuille organisé en huit groupes'),
                 ('"uc_p": "Una cartera organizada en nueve grupos', '"uc_p": "Una cartera organizada en ocho grupos'),
                 ('"uc_p": "Портфель из девяти групп', '"uc_p": "Портфель из восьми групп'),
                 ('"uc_p": "محفظة منظّمة في تسع مجموعات', '"uc_p": "محفظة منظّمة في ثماني مجموعات')]:
        h = h.replace(a, b) if h.count(a) else _r42(a, b, h)
    return h


def revize42(h):
    h = _m2(h)
    return h
