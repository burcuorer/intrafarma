# -*- coding: utf-8 -*-
"""Revize 35 (16.12.2026): açılış filmi ana sayfadan kalkar, Kurumsal "Biz Kimiz"e taşınır.
1) Ana sayfa hero dizisi Revize 33 öncesi 3 slayta döner (mikro video · laboratuvar · premium kitler — premium Revize 34 videosuyla).
   Revize 33'ün tüm ana sayfa eklemeleri (film videosu, film metin bloğu, slayt numarası kaydırmaları, contain JS'i, CSS bloğu) geri alınır.
   Yeni açılış videosu için yer tutucu eklenmez. Hücre animasyonuna dokunulmaz. Birebir eşleşme; eşleşmezse durur."""


def _r35(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 35: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css35(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


def _ana35(h):
    # film videosu çıkar; "on" sınıfı mikro videoya döner
    i = h.index('<video class="vh-v on k33-film"')
    j = h.index('</video>', i) + len('</video>\n        ')
    h = h[:i] + h[j:]
    h = _r35('<video class="vh-v" muted playsinline preload="none" data-po="{{BASE}}media/video/hero-mikro-poster.webp"',
             '<video class="vh-v on" muted playsinline preload="none" data-po="{{BASE}}media/video/hero-mikro-poster.webp"', h)
    # film metin bloğu kalkar, metin blokları eski numaralarına döner (0-1-2)
    h = _r35('<div class="vh-copy k18-c k33-copy" data-s="0"><h2 class="k33-sr" data-t="k33_film_h"></h2></div>'
             '<div class="vh-copy k18-c" data-s="1" aria-hidden="true"><h1 class="big" data-t="k18_s1_h"></h1>',
             '<div class="vh-copy k18-c" data-s="0"><h1 class="big" data-t="k18_s1_h"></h1>', h)
    for a, b in (('data-s="2" aria-hidden="true"><p class="big" data-t="k18_s2_h">', 'data-s="1" aria-hidden="true"><p class="big" data-t="k18_s2_h">'),
                 ('data-s="3" aria-hidden="true"><p class="eyebrow" data-t="vk_ey">', 'data-s="2" aria-hidden="true"><p class="eyebrow" data-t="vk_ey">')):
        h = _r35(a, b, h)
    # contain JS'i ve RM'de 2. slayttan başlama kalkar
    i = h.index("\n{const f=$('#vh .k33-film');")
    j = h.index('fit();}}', i) + len('fit();}}')
    h = h[:i] + h[j:]
    h = _r35("if(!window.IFU||IFU.page==='home')go(RM?1:0);", "if(!window.IFU||IFU.page==='home')go(0);", h)
    # Revize 33 CSS bloğu (film, slayt numarası kaydırması, film için hero yüksekliği) kalkar
    a = '\n/* Revize 33: açılış filmi (1. slayt)'
    i = h.index(a)
    e = 'height:min(177.78vw,calc(100svh - var(--hdr) - 150px))!important}}\n'
    j = h.index(e, i) + len(e)
    h = h[:i] + h[j:]
    return h


# Revize 34 madde 6 düzeltmesi: telefonda sağ alttaki "TEST" etiketi ana sayfada slayt okunun üstüne biniyordu →
# telefonda menü şeridinin hemen altına, sağ üste (yalnız sayfa başında görünür; yukarı ok düğmesi o sırada gizli)
_CSS_TEST35 = """
/* Revize 35: telefonda "TEST" etiketi sağ üstte, menünün altında (hero okları ve alt menüyle çakışmaz) */
@media (max-width:640px){
 html body #draftChip.draft-chip{top:calc(var(--hdr,64px) + 8px)!important;bottom:auto!important;right:10px!important;left:auto!important}
 html[dir=rtl] body #draftChip.draft-chip{right:auto!important;left:10px!important}
 html body #draftChip.draft-chip.dc-hide{transform:translateY(-8px)!important}
}
"""


# (Revize 35 madde 2 — filmin "Biz Kimiz"e eklenmesi — Revize 35b ile geri alındı: film Kurumsal / Tanıtım Filmi bölümünde, bkz. revize35b.py)


def revize35(h):
    h = _ana35(h)
    h = _css35(h, _CSS_TEST35)
    return h
