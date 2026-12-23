# -*- coding: utf-8 -*-
"""Revize 70 (23.12.2026) — KOMUT-revize-70.md. Yalnızca Türkçe.
Madde 1: revize-70.zip → media/urun/3d/{,on/,glb/}: pext, imag (yenilendi), regenflex-t-m (Revize 69 ile aynı dosya),
  mezenkimal-kok-hucre (yeni). Bu ürünlerin adres eki ?v=70; ON/GLB/K3D listeleri klasörden derlenir (revize21/29).
Madde 2: Mezenkimal Kök Hücre görseli 3B klasöründen (eski sitedeki MKH- fotoğrafı kullanılmaz) — build.py IF_IMG.
Madde 3: Uygulama videoları: geçerli YouTube bağlantısı yoksa bölüm hiç görünmez (revize20 VL boş liste)."""

V70 = ['pext', 'imag', 'regenflex-t-m', 'mezenkimal-kok-hucre']


def _r70(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 70: eşleşme %d (beklenen %d): %s' % (c, n, a[:100]))
    return h.replace(a, b)


def revize70(h, madde='123'):
    if '1' in madde:
        V = "['" + "','".join(V70) + "']"
        h = _r70("'media/urun/3d/'+sl+'.webp'+(sl==='regenflex-t-m'?'?v=68b':'?v=68'):''",
                 "'media/urun/3d/'+sl+'.webp'+(" + V + ".includes(sl)?'?v=70':'?v=68'):''", h)
        h = _r70("'media/urun/3d/on/'+sl+'.webp?v=68'", "'media/urun/3d/on/'+sl+'.webp'+(" + V + ".includes(sl)?'?v=70':'?v=68')", h)
        h = _r70("'media/urun/3d/glb/'+sl+'.glb?v=68'", "'media/urun/3d/glb/'+sl+'.glb'+(" + V + ".includes(sl)?'?v=70':'?v=68')", h)
    return h
