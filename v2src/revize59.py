# -*- coding: utf-8 -*-
"""Revize 59 (22.12.2026) — KOMUT-revize-59-film-v6-wellisair-3d.md. Yalnızca Türkçe.
Madde 1: tanıtım filmi v6 (47,6 sn; dosya adı aynı) — film adresinde ?v=6 (poster aynı, ?v=5 kalır). Sayfada elle yazılmış süre yok.
Madde 2: Wellisair — media/urun/3d/wellisair.webp (panel yazısı NIGHT), on/wellisair.webp, glb/wellisair.glb.
  ON / GLB / K3D listeleri klasörden derlenir (Revize 21/29). Yatay dönüş zaten serbest (min/max-camera-orbit theta 'auto'),
  dikey 30–88° (zeminin altına inmez). Wellisair başlangıç açısı '-28deg 80deg auto'. Wellisair açık ürün: 3D onaysız çalışır."""


def _r59(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize59: %r bulundu %d, beklenen %d' % (a[:70], c, n))
    return h.replace(a, b)


def revize59(h):
    f = 'intrafarma-tanitim-filmi.mp4?v=5'
    if h.count(f) < 1:
        raise SystemExit('revize59: film adresi bulunamadı')
    h = h.replace(f, 'intrafarma-tanitim-filmi.mp4?v=6')
    h = _r59("'camera-orbit':'35deg 72deg auto'", "'camera-orbit':(sl==='wellisair'?'-28deg 80deg auto':'35deg 72deg auto')", h)
    return h
