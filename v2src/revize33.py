# -*- coding: utf-8 -*-
"""Revize 33 (15.12.2026): ana sayfa açılış filmi (Revize 30 madde 4).
Film #vh dizisinin 1. slaytı: bir kez oynar (loop yok), bitince 2. slayta geçer. Filmde yazı ve logo var:
bu slaytta HTML başlık/metin/düğme görünmez, yalnız oklar, noktalar ve durdur düğmesi. ≤600px dikey dosya + dikey poster
(Revize 31 madde 12 düzeni; masaüstü dikey dosyayı istemez). Hareket azaltmada film oynamaz, dizi 2. slayttan başlar.
Birebir eşleşme; eşleşmezse durur."""


def _r33(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 33: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css33(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


# filmdeki yazının birebir karşılığı; film Türkçe olduğu için tüm dillerde aynı (çeviri turunda gözden geçirilecek)
_T33 = 'Intrafarma — Bilimin en küçük yapı taşından, yaşamın en büyük değerine.'
K33 = {'k33_film_h': {l: _T33 for l in ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')}}


def revize33(h):
    import json as _j
    # 1 · film yeni 1. slayt; "on" sınıfı filme geçer
    h = _r33('<video class="vh-v on" muted playsinline preload="none" data-po="{{BASE}}media/video/hero-mikro-poster.webp"',
             '<video class="vh-v on k33-film" muted playsinline preload="metadata" poster="{{BASE}}media/video/acilis-poster.webp"'
             ' data-po="{{BASE}}media/video/acilis-poster.webp" data-po-m="{{BASE}}media/video/acilis-dikey-poster.webp"'
             ' data-cap="k33_film_h" data-lv="acilis" data-veil="film">'
             '<source src="{{BASE}}media/video/acilis.mp4" type="video/mp4" media="(min-width:601px)">'
             '<source src="{{BASE}}media/video/acilis-dikey.mp4" type="video/mp4"></video>\n        '
             '<video class="vh-v" muted playsinline preload="none" data-po="{{BASE}}media/video/hero-mikro-poster.webp"', h)
    # metin blokları 2-3-4'e kayar; 1. slayt için yalnız ekran okuyucuya başlık
    for a, b in (('data-s="2" aria-hidden="true"><p class="eyebrow" data-t="vk_ey">', 'data-s="3" aria-hidden="true"><p class="eyebrow" data-t="vk_ey">'),
                 ('data-s="1" aria-hidden="true"><p class="big" data-t="k18_s2_h">', 'data-s="2" aria-hidden="true"><p class="big" data-t="k18_s2_h">')):
        h = _r33(a, b, h)
    h = _r33('<div class="vh-copy k18-c" data-s="0"><h1 class="big" data-t="k18_s1_h"></h1>',
             '<div class="vh-copy k18-c k33-copy" data-s="0"><h2 class="k33-sr" data-t="k33_film_h"></h2></div>'
             '<div class="vh-copy k18-c" data-s="1" aria-hidden="true"><h1 class="big" data-t="k18_s1_h"></h1>', h)
    # 2 · ilk açılış: hareket azaltmada film oynamaz, dizi 2. slayttan başlar
    h = _r33("if(!window.IFU||IFU.page==='home')go(0);", "if(!window.IFU||IFU.page==='home')go(RM?1:0);", h)
    # 6 · yazılar kesilmesin: kutu oranı filmden çok farklıysa (görünür alan < %90) cover yerine contain + film zemini
    h = _r33("if(!window.IFU||IFU.page==='home')go(RM?1:0);",
             "if(!window.IFU||IFU.page==='home')go(RM?1:0);\n"
             "{const f=$('#vh .k33-film');if(f){const fit=()=>{const r=f.getBoundingClientRect();if(!r.width||!r.height)return;"
             "const va=f.videoWidth&&f.videoHeight?f.videoWidth/f.videoHeight:(matchMedia('(max-width:600px)').matches?9/16:16/9),ba=r.width/r.height;"
             "f.classList.toggle('k33-fit',Math.min(ba/va,va/ba)<.86);};"
             "f.addEventListener('loadedmetadata',fit);addEventListener('resize',fit,{passive:true});new MutationObserver(fit).observe($('#vh'),{attributes:true,attributeFilter:['data-s']});fit();}}", h)
    h = _css33(h, '''
/* Revize 33: açılış filmi (1. slayt) — HTML metni görünmez; yalnız oklar, noktalar, durdur */
.k33-sr{position:absolute!important;width:1px!important;height:1px!important;margin:-1px!important;padding:0!important;overflow:hidden!important;clip:rect(0 0 0 0)!important;white-space:nowrap!important;border:0!important}
html body #vh .vh-copy.k33-copy{display:none!important}
html body #vh[data-s="0"] .vh-copy{opacity:0!important;visibility:hidden!important;pointer-events:none!important}
/* Revize 18'in slayt numarasına bağlı kuralları bir kaydı: metin blokları artık 1-2-3 */
html body .vh[data-s="3"] .vh-copy.k18-c[data-s="3"]{display:block!important;animation:vkIn .7s ease both}
html body .vh .vh-copy.k18-c[data-s="2"] .big{max-width:19ch;font-size:clamp(34px,4.4vw,60px);line-height:1.06}
@media (max-width:760px){html body .vh .vh-copy.k18-c[data-s="2"] .big{font-size:32px}}
html body #vh[data-veil="film"] .vh-veil{opacity:0!important;background:none!important}
html body #vh .vh-media .k33-film{object-fit:cover;object-position:50% 50%;background:#071726}
html body #vh .vh-media .k33-film.k33-fit{object-fit:contain!important}
html body #vh .vh-media:has(.k33-film.on){background:#071726}
/* masaüstü: video alanı 16:9'a yakın olsun diye hero = menü + genişliğin 9/16'sı (en fazla ekran yüksekliği); tüm slaytlarda aynı, sayfa zıplamaz */
@media (min-width:768px){html body #vHome #vh.vh{aspect-ratio:auto!important;height:min(calc(var(--hdr) + 56.25vw),100svh)!important;min-height:540px!important}}
/* telefon/tablet şeridi: film slaytında alan filmin oranına açılır (≤600 dikey, 601–767 yatay) */
@media (max-width:767px){html body #vHome #vh[data-s="0"] .vh-media{aspect-ratio:16/9!important;max-height:none!important}}
@media (max-width:600px){html body #vHome #vh[data-s="0"] .vh-media{aspect-ratio:auto!important;height:min(177.78vw,calc(100svh - var(--hdr) - 150px))!important}}
''')
    # erişilebilir başlık metni (7 dil anahtarı)
    by_lang = {l: {k: v[l] for k, v in K33.items()} for l in ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')}
    h = _r33('const IF=window.IF=', 'for(const [l,o] of Object.entries(%s))Object.assign(T[l]=T[l]||{},o);\nconst IF=window.IF=' % _j.dumps(by_lang, ensure_ascii=False), h)
    return h
