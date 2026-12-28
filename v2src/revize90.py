# -*- coding: utf-8 -*-
# Revize 90 (28.12.2026): ürün görselleri ve 3B modeller kutuların gerçek renkleriyle yenilendi; tarayıcı eskisini göstermesin diye ?v=90
import json as _json90, os as _os90, sys as _sys90

K90 = ["arthroplus-kit", "arthrys-2-mg", "arthrys-5-mg", "arthrys-regain", "atrofit", "collpeak", "collygen-membran", "easy-prp", "inartro", "intra-type-ii", "lipocell-mini-svf", "milliexo", "nemact", "osblass", "plusflex-kit", "regenflex-bio-plus", "regenflex-kit", "regenflex-starter", "regenflex-t-m", "sw-abmc-bmac", "synchro-forte"]
F90 = ["exonish-20-milyar-5-ml", "exonish-nazal-5-milyar-5-ml", "imag", "mezenkimal-kok-hucre", "pext", "vivexo-5-milyar-2-ml", "vivexo-5-milyar-5-ml"]


def _r90(a, b, h):
    n = h.count(a)
    if n != 1:
        _sys90.exit('Revize 90: beklenen 1, bulunan %d: %s' % (n, a[:80]))
    return h.replace(a, b)


def revize90(h):
    l = lambda x: _json90.dumps(x).replace('"', "'")
    h = _r90("'media/urun/3d/'+sl+'.webp'+(", "'media/urun/3d/'+sl+'.webp'+(" + l(K90 + F90) + ".includes(sl)?'?v=90':", h)
    h = _r90("'media/urun/3d/on/'+sl+'.webp'+(", "'media/urun/3d/on/'+sl+'.webp'+(" + l(K90) + ".includes(sl)?'?v=90':", h)
    h = _r90("'media/urun/3d/glb/'+sl+'.glb'+(", "'media/urun/3d/glb/'+sl+'.glb'+(" + l(K90) + ".includes(sl)?'?v=90':", h)
    h = _r90("'media/urun/3d/icerik/'+sl+'.webp?v=86'", "'media/urun/3d/icerik/'+sl+'.webp?v=90'", h)
    return h
