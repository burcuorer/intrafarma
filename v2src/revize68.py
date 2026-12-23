# -*- coding: utf-8 -*-
"""Revize 68 (23.12.2026) — KOMUT-revize-68.md. Yalnızca Türkçe.
Madde 1: 25 üründe yan (3/4) + karşıdan (on) görsel ve 3D (glb). Dosyalar revize-68-1..4.zip'ten media/urun/3d/{,on/,glb/}.
  ON / GLB / K3D listeleri derlemede klasörden okunur (revize21/29); burada yalnız sürüm ?v=68 yapılır.
  Imag: media/urun/3d/imag.webp (build.py IF_IMG). model-viewer ışık ayarları ve Wellisair açı/zemin ayarları değişmez."""


def _r68(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 68: eşleşme %d (beklenen %d): %s' % (c, n, a[:100]))
    return h.replace(a, b)


def revize68(h, madde='1234'):
    if '1' in madde:
        h = _r68("'media/urun/3d/'+sl+'.webp'+(sl==='sw-abmc-bmac'?'?v=67':'?v=57'):''", "'media/urun/3d/'+sl+'.webp?v=68':''", h)
        h = _r68("'media/urun/3d/on/'+sl+'.webp?v=57'", "'media/urun/3d/on/'+sl+'.webp?v=68'", h)
        h = _r68("'media/urun/3d/glb/'+sl+'.glb?v=57'", "'media/urun/3d/glb/'+sl+'.glb?v=68'", h)
    return h
