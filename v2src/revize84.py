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


CSS84_5 = r"""
/* Revize 84 madde 5: Pro'da görseli olmayan ürün — kurumsal sitedeki "Görsel yakında" yer tutucusu (kart, arama, ürün penceresi) */
html body #cat .pthumb.k84-soon{background:#f1f7f8!important;display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:8px}
html body #cat .pthumb.k84-soon::before,html body #cat .pthumb.k84-soon::after{display:none!important}
html body .pthumb.k84-soon .uc-soon,html body .pph.k84-soon .uc-soon{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px}
html body .pph.k84-soon{align-items:center;justify-content:center;background:#f1f7f8}
html body .pph.k84-soon .uc-soon i{width:56px;height:56px}
html body #cat .pthumb.k84-soon .uc-soon i{position:static!important;inset:auto!important;transform:none!important;width:44px;height:44px;flex:none}
html body #zoom .pph.k84-soon{background:#f1f7f8!important}
/* genel arama: görselsiz üründe aynı kesikli "Görsel yakında" simgesi (48 px kutuya yazı sığmaz) */
html body .srch-p1 a>i{box-sizing:border-box;border:1.5px dashed #c3d1d8;background:#f3f6f8}
"""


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
        # 3B olmayan görsele geçen kartta u3d temizliği: tembel yüklemede adres data-k80s'te durur (src boş) → yanlışlıkla silinmesin
        h = _r84("if(i.classList.contains('u3d')&&!/\\/3d\\//.test(i.getAttribute('src')||''))",
                 "if(i.classList.contains('u3d')&&!/\\/3d\\//.test(i.getAttribute('src')||i.getAttribute('data-k80s')||''))", h)
        h = _r84("b.innerHTML='<span class=\"pthumb'+(p.img?' has-img':'')+'\">'+art",
                 "b.innerHTML='<span class=\"pthumb'+(p.img?' has-img':'')+(p.img&&/\\/urun\\/3d\\//.test(p.img)?' has-u3d':'')+'\">'+art", h)
    if 5 in act:
        # Pro kütüphanesi kartı ve arama sonucu: görseli olmayan üründe kurumsal sitedeki "Görsel yakında" yer tutucusu
        h = _r84("const art=p.img&&", "const art=!p.img?'<span class=\"uc-soon\" aria-hidden=\"true\"><i></i><em>'+esc(IF.tr('img_soon'))+'</em></span>':p.img&&", h)
        h = _r84("(p.img&&/\\/urun\\/3d\\//.test(p.img)?' has-u3d':'')+'\">'+art",
                 "(p.img&&/\\/urun\\/3d\\//.test(p.img)?' has-u3d':'')+(p.img?'':' k84-soon')+'\">'+art", h)
        # Pro ürün penceresi: temsili 3B sahne yerine aynı yer tutucu
        h = _r84("st.appendChild(ph);st.classList.add('has-ph');}else st.classList.remove('has-ph');",
                 "st.appendChild(ph);st.classList.add('has-ph');}else{const ph=document.createElement('div');ph.className='pph k84-soon';"
                 "ph.innerHTML='<span class=\"uc-soon\" aria-hidden=\"true\"><i></i><em>'+esc2(IF.tr('img_soon'))+'</em></span>';st.appendChild(ph);st.classList.add('has-ph');}", h)
        i = h.rindex('</style>')
        h = h[:i] + CSS84_5 + h[i:]
    # SON (yeni maddeler bu satırın üstüne)
    return h
