# -*- coding: utf-8 -*-
"""Revize 57 (22.12.2026) — Komut: KOMUT-revize-57-toplu.md (Burcu onaylı).
Madde 1) media/urun/3d/ görselleri yenilendi (urun-gorselleri-r57.zip): Easy PRP + PEXT yeni, puslu beyazlar temiz beyaza çekildi.
   K3D listesi derlemede klasörden üretilir (revize21) → easy-prp, pext otomatik. Kart "Görsel yakında" durumundan çıksın diye
   build.py IF_IMG eşlemesine ana görseli olmayan ürünler için 3D görsel eklendi. Dosya adları aynı kaldığı için 3D / ön / glb adreslerine ?v=57.
Madde 2) Tanıtım filmi v5 + poster: adreslere ?v=5.
Madde 3) Revize 52 ayrı dosyada (revize52.py)."""


def _r57(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize57: %r bulundu %d, beklenen %d' % (a[:80], c, n))
    return h.replace(a, b)


def revize57(h):
    h = _r57("(window.IF_BASE||'')+'media/urun/3d/'+sl+'.webp':''", "(window.IF_BASE||'')+'media/urun/3d/'+sl+'.webp?v=57':''", h)
    h = _r57("'media/urun/3d/on/'+sl+'.webp'", "'media/urun/3d/on/'+sl+'.webp?v=57'", h)
    h = _r57("'media/urun/3d/glb/'+sl+'.glb'", "'media/urun/3d/glb/'+sl+'.glb?v=57'", h)
    # 3D render'ı olan ürünlerde 3D görsel önceliklidir (Easy PRP'nin eski canlı site görseli yerine)
    h = _r57("const u=IF_IMG[p.k||IFU.slug(p.n)]||IF_IMG[IFU.slug(p.n)];",
             "const s3=IFU.slug(p.n),u=(/\\/3d\\//.test(IF_IMG[s3]||'')&&IF_IMG[s3])||IF_IMG[p.k||s3]||IF_IMG[s3];", h)
    # Madde 2: tanıtım filmi v5 + poster — dosya adları aynı, önbellek için ?v=5
    for f in ('intrafarma-tanitim-filmi.mp4', 'intrafarma-tanitim-filmi-poster.webp'):
        if h.count(f) < 1 or h.count(f + '?') > 0:
            raise SystemExit('revize57: film adresi beklenmedik: ' + f)
        h = h.replace(f, f + '?v=5')
    return h
