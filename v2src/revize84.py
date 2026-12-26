# -*- coding: utf-8 -*-
"""Revize 84 (26.12.2026): ürün görsellerinde sis, tarih/parti bilgisi ve Pro kütüphanesi (KOMUT-revize-84.md).
  1  yenilenen 3B görseller (media/urun/3d/*.webp, on/*.webp) ?v=84
  2  tarih/parti no silinmiş 3B modeller (media/urun/3d/glb/*.glb) ?v=84
  3  görselin üstünde filtre/gölge katmanı yok (gölge görselin içinde)
  4  Pro ürün kütüphanesinin zemini tam opak
  5  Pro'da görseli olmayan ürünlerde "Görsel yakında" yer tutucusu
  6  3B görseli olan üründe eski kesim (media/urun/*.webp) hiçbir ekranda istenmez
R84 ortam değişkeni derlenecek maddeleri seçer (madde bazlı commit)."""
import json as _json84, os as _os84

R84 = _os84.environ.get('R84', '123456')
K84 = ["arthroplus-kit", "arthrys-2-mg", "arthrys-5-mg", "arthrys-regain", "atrofit", "chronohyal-time", "chronohyal-volume", "collpeak", "collygen-membran", "easy-prp", "exonish-20-milyar-5-ml", "exonish-nazal-5-milyar-5-ml", "hipsafe-kapali", "hipsafe", "imag", "inartro", "intra-type-ii", "lipocell-mini-svf", "mezenkimal-kok-hucre", "milliexo", "nemact", "nuvohla-lift", "nuvohla", "osblass", "pext-kutu", "pext", "plusflex-kit", "regenflex-bio-plus", "regenflex-kit", "regenflex-starter", "regenflex-t-m", "sw-abmc-bmac", "synchro-forte", "vivexo-5-milyar-2-ml", "vivexo-5-milyar-5-ml", "wellisair"]
O84 = ["arthroplus-kit", "arthrys-2-mg", "arthrys-5-mg", "arthrys-regain", "atrofit", "chronohyal-time", "chronohyal-volume", "collpeak", "collygen-membran", "easy-prp", "hipsafe", "imag", "inartro", "intra-type-ii", "lipocell-mini-svf", "mezenkimal-kok-hucre", "milliexo", "nemact", "osblass", "pext", "plusflex-kit", "regenflex-bio-plus", "regenflex-kit", "regenflex-starter", "regenflex-t-m", "sw-abmc-bmac", "synchro-forte"]
G84 = ["arthrys-2-mg", "arthrys-5-mg", "arthrys-regain", "atrofit", "collpeak", "collygen-membran", "easy-prp", "intra-type-ii", "lipocell-mini-svf", "milliexo", "osblass-sase", "osblass", "sw-abmc-bmac", "synchro-forte"]


def _r84(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 84: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _l84(L):
    return _json84.dumps(L).replace('"', "'")


def revize84(h):
    act = {int(c) for c in R84 if c in '123456'}
    if 1 in act:
        h = _r84("'media/urun/3d/'+sl+'.webp'+(", "'media/urun/3d/'+sl+'.webp'+(" + _l84(K84) + ".includes(sl)?'?v=84':", h)
        h = _r84("'media/urun/3d/on/'+sl+'.webp'+(", "'media/urun/3d/on/'+sl+'.webp'+(" + _l84(O84) + ".includes(sl)?'?v=84':", h)
        h = _r84("fr:['media/urun/3d/hipsafe-kapali.webp?v=79','media/urun/3d/on/hipsafe.webp?v=68']",
                 "fr:['media/urun/3d/hipsafe-kapali.webp?v=84','media/urun/3d/on/hipsafe.webp?v=84']", h)
    if 2 in act:
        h = _r84("'media/urun/3d/glb/'+sl+'.glb'+(", "'media/urun/3d/glb/'+sl+'.glb'+(" + _l84(G84) + ".includes(sl)?'?v=84':", h)
    if 3 in act:
        # Pro kütüphanesi: 3B görselde bulanık kopya (pack-haze) ve maske (pack-focus) üretilmez; görsel doğrudan u3d
        a = "const art=p.img?'<img class=\"pack-haze\""
        h = _r84(a, "const art=p.img&&/\\/urun\\/3d\\//.test(p.img)?'<img class=\"pack-focus u3d\" src=\"'+esc(p.img)+'\" alt=\"\" loading=\"lazy\" decoding=\"async\">':p.img?'<img class=\"pack-haze\"", h)
        h = _r84("b.innerHTML='<span class=\"pthumb'+(p.img?' has-img':'')+'\">'+art",
                 "b.innerHTML='<span class=\"pthumb'+(p.img?' has-img':'')+(p.img&&/\\/urun\\/3d\\//.test(p.img)?' has-u3d':'')+'\">'+art", h)
    # SON (yeni maddeler bu satırın üstüne)
    return h
