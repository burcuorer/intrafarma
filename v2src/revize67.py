# -*- coding: utf-8 -*-
"""Revize 67 (23.12.2026)
Madde 2: Biyo-dekontaminasyon — "Bir dezenfeksiyon & hava temizleme cihazı yerine;" bloğu (k58_bd_lh, k58_bd_l1–l4)
izin netleşene kadar herkese açık sayfalarda DOM'a hiç eklenmez; yalnız Pro penceresinde çizilir.
Açmak için: IF_BD_IDDIA_ACIK = true. Çeviri anahtarları silinmez.
Madde 3: SW-ABMC (BMAC) görseli: media/urun/3d/sw-abmc-bmac.webp?v=67, eski uzak sw-900x600.jpg hiçbir yerde kullanılmaz."""

IF_BD_IDDIA_ACIK = False


def revize67(h, madde='23'):
    if '2' in madde:
        a = "const BD=(hx,ft)=>'<div class=\"k58-bdh\">"
        assert h.count(a) == 1, 'k58 BD bulunamadı'
        h = h.replace(a, "const BD=(hx,ft,pro)=>'<div class=\"k58-bdh\">", 1)
        b = "+'<div class=\"k58-bdc k58-ins\"><h3>'+esc(tr('k58_bd_lh'))+'</h3><ol>'+[1,2,3,4].map(i=>'<li>'+rt('k58_bd_l'+i)+'</li>').join('')+'</ol></div></div>'"
        assert h.count(b) == 1, 'k58 iddia bloğu bulunamadı'
        h = h.replace(b, "+((window.IF_BD_IDDIA_ACIK||pro)?'<div class=\"k58-bdc k58-ins\"><h3>'+esc(tr('k58_bd_lh'))+'</h3><ol>'+[1,2,3,4].map(i=>'<li>'+rt('k58_bd_l'+i)+'</li>').join('')+'</ol></div>':'')+'</div>'", 1)
        c = "const h='<div class=\"k58 k58-bd k58-in\">'+BD('h4',1)+'</div>'"
        assert h.count(c) == 1, 'Pro BD çağrısı bulunamadı'
        h = h.replace(c, "const h='<div class=\"k58 k58-bd k58-in\">'+BD('h4',1,1)+'</div>'", 1)
        d = 'const IF=window.IF='
        h = h.replace(d, 'window.IF_BD_IDDIA_ACIK=%s; /* Revize 67: iddialı biyo-dekontaminasyon bloğu herkese açık sayfalarda (müşteri onayı gelince true) */\n' % ('true' if IF_BD_IDDIA_ACIK else 'false') + d, 1)
    if '3' in madde:
        # SW-ABMC görseli 3B sisteminden; yeni dosya olduğu için adresinde ?v=67 (diğer 3B kutular ?v=57 kalır)
        a = "(window.IF_BASE||'')+'media/urun/3d/'+sl+'.webp?v=57':''"
        assert h.count(a) == 1, 'K3D adresi bulunamadı'
        h = h.replace(a, "(window.IF_BASE||'')+'media/urun/3d/'+sl+'.webp'+(sl==='sw-abmc-bmac'?'?v=67':'?v=57'):''", 1)
    return h
