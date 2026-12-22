# -*- coding: utf-8 -*-
"""Revize 56 (22.12.2026) — Burcu: "Medya Merkezi başlığı altında sadece Kongre ve Etkinlikler ve Duyurular kısmı yer alacak"
("haberler çıkarılacak, duyurular konulacak yerine").
Revize 54'teki IF_MEDYA_GIZLI bayrağı: Duyurular açılır, Haberler gizlenir → ['basin','haber','video'].
Menü (masaüstü + mobil): Kongre ve Etkinlikler + Duyurular. İletişim › Medya bloğu: Kongre ve Etkinlikler + Duyurular kartı (k56_dy_p, 7 dil).
Haberler bölümü, kartı ve metinleri silinmedi; bayraktan çıkarınca geri gelir."""
import json as _json56

L56 = ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')
T56 = {'k56_dy_p': ('Duyurularımız yakında burada.', 'Our announcements will be here soon.', 'Nuestros anuncios estarán aquí pronto.',
                    'Nos annonces seront bientôt présentées ici.', 'I nostri annunci saranno presto qui.',
                    'Наши объявления скоро появятся здесь.', 'ستتوفر إعلاناتنا هنا قريباً.')}


def _r56(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize56: %r bulundu %d, beklenen %d' % (a[:70], c, n))
    return h.replace(a, b)


def revize56(h):
    h = _r56("window.IF_MEDYA_GIZLI=window.IF_MEDYA_GIZLI||['basin','duyuru','video'];",
             "window.IF_MEDYA_GIZLI=window.IF_MEDYA_GIZLI||['basin','haber','video'];/* Revize 56: Haberler gizli, Duyurular açık */", h)
    h = _r56("const M={basin:'basinda-biz',duyuru:'duyurular',video:'videolar'}",
             "const M={basin:'basinda-biz',duyuru:'duyurular',video:'videolar',haber:'haberler'}", h)
    # menü: Kongre ve Etkinlikler + Duyurular; Haberler işaretli
    h = _r56('<a class="mg-l" href="guncel.html#etkinlikler" data-t="nv_kon"></a>',
             '<a class="mg-l" href="guncel.html#etkinlikler" data-t="nv_kon"></a><a class="mg-l" href="guncel.html#duyurular" data-t="nv_duy" data-mk="duyuru"></a>', h)
    h = _r56('<a class="mg-l" href="guncel.html#haberler" data-t="nv_hab"></a>',
             '<a class="mg-l" href="guncel.html#haberler" data-t="nv_hab" data-mk="haber"></a>', h)
    h = _r56('<section class="hs hb" id="haberler"', '<section class="hs hb" id="haberler" data-mk="haber"', h)
    # Medya bloğu kartları
    dy = ('<a class="k24-c" href="guncel.html#duyurular" data-k24="duyurular" data-mk="duyuru"><span class="k24-im"><svg class="k24-ic" viewBox="0 0 40 40" aria-hidden="true">'
          '<path d="M20 6a9 9 0 0 0-9 9v7l-3 5h24l-3-5v-7a9 9 0 0 0-9-9z"/><path d="M16 31a4 4 0 0 0 8 0"/></svg></span>'
          '<span class="k24-b"><small class="k24-lab" data-t="nv_duy"></small><b class="k24-t" data-t="nv_duy"></b><time class="k24-d"></time>'
          '<span class="k24-p" data-t="k56_dy_p"></span><span class="k24-m"><span data-t="k24_more"></span> →</span></span></a>')
    a = '<a class="k24-c" href="guncel.html#basinda-biz" data-k24="basinda-biz" data-mk="basin">'
    h = _r56(a, dy + a, h)
    h = _r56('<a class="k24-c" href="guncel.html#haberler" data-k24="haberler">',
             '<a class="k24-c" href="guncel.html#haberler" data-k24="haberler" data-mk="haber">', h)
    d = {l: {k: v[i] for k, v in T56.items()} for i, l in enumerate(L56)}
    k = h.index('const IF=window.IF=')
    h = h[:k] + 'for(const [l,o] of Object.entries(' + _json56.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + h[k:]
    css = ('\n/* ===== Revize 56: Haberler bayrakla gizli ===== */\nhtml[data-mgz~="haber"] [data-mk="haber"]{display:none!important}\n')
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]
