# -*- coding: utf-8 -*-
"""Revize 21 (05.12.2026): CSS 3D kutu kaldırıldı — docs/revize-21-css-kutuyu-kapat.md
1) Revize 18 madde 3 geri alınır: .box3d katmanları üretilmez, CSS'i çıkarılır; ürün görselleri Revize 17 sonundaki hâlinde
2) ürün verisindeki kutu / kutu3d alanları kalır
3) geçiş kuralı: kutu3d doluysa ya da media/urun/3d/<slug>.webp varsa o görsel normal ürün görseli gibi gösterilir
Birebir eşleşme; eşleşmezse durur."""
import os as _os21, glob as _glob21, json as _json21


def _r21(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 21: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def revize21(h):
    # derleme anı: media/urun/3d/ altındaki gerçek 3D render'lar (slug listesi)
    k3d = sorted(_os21.path.basename(f)[:-5] for f in _glob21.glob(_os21.path.join(HERE, '..', 'media', 'urun', '3d', '*.webp')))
    # 1) CSS kutu üretimi kapalı; 3) geçiş kuralı
    h = _r21("if(p.kutu3d){if(img.getAttribute('src')!==p.kutu3d)img.src=p.kutu3d;return;}",
             "{const K3D=" + _json21.dumps(k3d) + ",sl=window.IFU&&IFU.slug?IFU.slug(p.n):'',k3=p.kutu3d||(sl&&K3D.includes(sl)?(window.IF_BASE||'')+'media/urun/3d/'+sl+'.webp':'');"
             "if(k3){if(img.getAttribute('src')!==k3)img.src=k3;return;}}", h)
    h = _r21("   if(!isBox(p))return;", "   return; /* Revize 21: CSS 3D kutu kaldırıldı (gerçek render gelene kadar düz fotoğraf) */", h)
    # 1) CSS 3D kutu kuralları çıkarılır
    i = h.index('/* 3 · CSS 3D kutu */')
    e = '@media (prefers-reduced-motion:reduce){.box3d .b3-r{transition:none}}'
    j = h.index(e, i) + len(e)
    if j - i > 6000:
        raise SystemExit('REVİZE 21: kutu CSS bloğu beklenenden uzun')
    h = h[:i] + '/* 3 · CSS 3D kutu: Revize 21 ile kaldırıldı */' + h[j:]
    return h
