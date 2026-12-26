# -*- coding: utf-8 -*-
"""Revize 85 (26.12.2026): eksozom 3B modelleri ve "karşıdan" görseller (KOMUT-revize-85.md).
  1  Vivexo 5 ml, Vivexo 2 ml, Exonish 20 milyar: yeni GLB (cam alphaMode BLEND, transmission yok) ?v=85
  2  Nuvohla Room / Lift: yeni karşıdan görsel (kısa ortak gölge) ?v=85
  3  üç eksozom şişesinde ikinci küçük görsel (3d/on) gösterilmez ve istenmez; dosyalar repoda kalır
R85 ortam değişkeni derlenecek maddeleri seçer (madde bazlı commit)."""
import json as _json85, os as _os85

R85 = _os85.environ.get('R85', '123')
G85 = ["exonish-20-milyar-5-ml", "vivexo-5-milyar-2-ml", "vivexo-5-milyar-5-ml"]
O85 = ["nuvohla", "nuvohla-lift"]
X85 = ["exonish-20-milyar-5-ml", "vivexo-5-milyar-2-ml", "vivexo-5-milyar-5-ml"]  # madde 3: on/ görseli kullanılmaz


def _r85(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 85: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _l85(L):
    return _json85.dumps(L).replace('"', "'")


def revize85(h):
    act = {int(c) for c in R85 if c in '123'}
    if 1 in act:
        h = _r85("'media/urun/3d/glb/'+sl+'.glb'+(", "'media/urun/3d/glb/'+sl+'.glb'+(" + _l85(G85) + ".includes(sl)?'?v=85':", h)
    if 2 in act:
        h = _r85("'media/urun/3d/on/'+sl+'.webp'+(", "'media/urun/3d/on/'+sl+'.webp'+(" + _l85(O85) + ".includes(sl)?'?v=85':", h)
    if 3 in act:
        on = _ls29(['on'], '.webp')
        h = _r85('const ON=' + _json85.dumps(on) + ',', 'const ON=' + _json85.dumps([s for s in on if s not in X85]) + ',', h)
    # SON (yeni maddeler bu satırın üstüne)
    return h
