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


# ---- madde 2: Kurumsal "Biz Kimiz" — başlık + metin solda, film sağda (mobilde metnin altında tam genişlik).
# Lobi/depo fotoğrafları bu bölümden çıkar; Regenyal "Üretim ortağımız" kartı metin sütununa (rakamların altına) geçer.
# Bina videosu bölümü (#tanitim) olduğu gibi kalır. Film ve poster bölüm ekrana yaklaşınca atanır (ilk yükleme ağırlığı artmaz).
_SVG_RE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4.5h4.5"/></svg>'
_SVG_MU = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/>'
           '<path d="M16 9.5l5 5M21 9.5l-5 5"/></svg>')
_SVG_PL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
_FILM35 = ('<figure class="k35-film" data-src="{{BASE}}media/video/acilis.mp4" data-src-m="{{BASE}}media/video/acilis-dikey.mp4"'
           ' data-po="{{BASE}}media/video/acilis-poster.webp" data-po-m="{{BASE}}media/video/acilis-dikey-poster.webp">'
           '<div class="k35-box"><video class="k35-v" muted playsinline disablepictureinpicture preload="none" data-k19v="1" data-tl="k35_film"></video>'
           '<button type="button" class="k35-pl" data-tl="k35_pl">' + _SVG_PL + '</button></div>'
           '<figcaption class="k35-bar"><button type="button" class="k35-re">' + _SVG_RE + '<span data-t="k35_re"></span></button>'
           '<span class="k35-mu" role="img" data-tl="k35_mu">' + _SVG_MU + '</span></figcaption></figure>')

_CSS35 = """
/* Revize 35: Kurumsal "Biz Kimiz" — metin solda, tanıtım filmi sağda (RTL'de ayna); mobilde metnin altında tam genişlik */
html body #vHakkimizda .k12-biz-in.k35-biz{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1.08fr);gap:56px!important;align-items:center}
html body #vHakkimizda .k35-biz .k12-biz-t{max-width:none!important;width:auto!important;margin:0!important}
html body #vHakkimizda .k35-biz .k12-biz-t>.k12-ort{position:static!important;display:inline-flex;margin:4px 0 20px!important;max-width:340px!important}
html body #vHakkimizda .k35-biz .k12-biz-t>.k12-ort+.k12-b{display:flex;width:max-content}
.k35-film{margin:0;min-width:0}
.k35-box{position:relative;aspect-ratio:16/9;border-radius:22px;overflow:hidden;background:#071726;box-shadow:0 10px 30px rgba(18,54,95,.12);border:1px solid rgba(18,54,95,.08)}
.k35-v{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;cursor:pointer}
.k35-pl{position:absolute;left:50%;top:50%;width:68px;height:68px;margin:-34px 0 0 -34px;border:0;border-radius:50%;background:rgba(255,255,255,.92);color:#12365F;display:grid;place-items:center;cursor:pointer;box-shadow:0 8px 24px rgba(7,23,38,.25);opacity:0;visibility:hidden;transition:opacity .25s,visibility .25s,transform .25s}
.k35-pl svg{width:26px;height:26px;fill:currentColor;margin-left:3px}
.k35-film.k35-dur .k35-pl{opacity:1;visibility:visible}
.k35-pl:hover{transform:scale(1.06)}
.k35-bar{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:10px;padding:0 4px}
.k35-re{display:inline-flex;align-items:center;gap:7px;border:0;background:none;padding:6px 2px;color:var(--k-t2,#4a6074);font:500 13px/1 var(--f-b);cursor:pointer}
.k35-re:hover{color:#12365F}
.k35-re svg,.k35-mu svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.k35-mu{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;color:var(--k-t2,#4a6074);background:rgba(18,54,95,.06)}
.k35-mu svg path:first-child{fill:currentColor;stroke:none}
[dir=rtl] .k35-re svg{transform:scaleX(-1)}
@media (max-width:900px){html body #vHakkimizda .k12-biz-in.k35-biz{grid-template-columns:1fr;gap:28px!important}}
@media (max-width:600px){.k35-box{aspect-ratio:9/16;max-height:78svh;margin-inline:auto}}
"""

_JS35 = ("\n/* Revize 35: Kurumsal tanıtım filmi — yaklaşınca yüklenir, görünür olunca sessiz ve bir kez oynar; hareket azaltmada oynamaz */\n"
         "{const F=document.querySelector('#vHakkimizda .k35-film');if(F){const v=F.querySelector('video'),M=matchMedia('(max-width:600px)').matches,"
         "RMf=matchMedia('(prefers-reduced-motion: reduce)').matches;let yk=0,oy=0;"
         "const yukle=()=>{if(yk)return;yk=1;v.poster=M?F.dataset.poM:F.dataset.po;v.src=M?F.dataset.srcM:F.dataset.src;};"
         "const durum=()=>F.classList.toggle('k35-dur',v.paused);"
         "['play','pause','ended'].forEach(e=>v.addEventListener(e,durum));"
         "const oynat=()=>{yukle();const p=v.play();if(p&&p.catch)p.catch(durum);};"
         "F.querySelector('.k35-pl').addEventListener('click',oynat);"
         "F.querySelector('.k35-box').addEventListener('click',e=>{if(e.target.closest('.k35-pl'))return;v.paused?oynat():v.pause();});"
         "F.querySelector('.k35-re').addEventListener('click',()=>{yukle();v.currentTime=0;oynat();});"
         "if('IntersectionObserver' in window){"
         "const o1=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){yukle();o1.disconnect();}},{rootMargin:'0px'});o1.observe(F);"
         "const o2=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){o2.disconnect();if(!RMf&&!oy){oy=1;oynat();}}},{threshold:.5});o2.observe(F);"
         "}else yukle();durum();}}\n")

_K35 = {
    'k35_film': ('Intrafarma tanıtım filmi', 'Intrafarma introductory film', 'فيلم تعريفي عن Intrafarma', 'Film di presentazione Intrafarma',
                 'Презентационный фильм Intrafarma', 'Película de presentación de Intrafarma', 'Film de présentation Intrafarma'),
    'k35_re': ('Tekrar oynat', 'Replay', 'إعادة التشغيل', 'Riproduci di nuovo', 'Смотреть снова', 'Volver a reproducir', 'Revoir'),
    'k35_mu': ('Ses yok', 'No sound', 'بدون صوت', 'Senza audio', 'Без звука', 'Sin sonido', 'Sans son'),
    'k35_pl': ('Filmi oynat', 'Play film', 'تشغيل الفيلم', 'Riproduci il film', 'Воспроизвести фильм', 'Reproducir película', 'Lire le film'),
}


def _biz35(h):
    import json as _j
    i = h.index('<section class="k12-sec k12-biz" id="biz"')
    j = h.index('</section>', i)
    sec = h[i:j]
    a = sec.index('<a class="k12-ort'); b = sec.index('</a>', a) + 4
    ort = sec[a:b]
    f0 = sec.index('<div class="k12-biz-f">'); t0 = sec.index('<div class="k12-biz-t">')
    sec = sec[:f0] + sec[t0:]
    sec = sec.replace('<div class="k12-w k12-biz-in">', '<div class="k12-w k12-biz-in k35-biz">', 1)
    k = sec.index('<a class="k12-b k12-b3"')
    sec = sec[:k] + ort + sec[k:]
    # biz-t'nin kapanışından sonra film
    e = sec.rindex('</div></div>')
    sec = sec[:e] + '</div>' + _FILM35 + '</div>' + sec[e + len('</div></div>'):]
    h = h[:i] + sec + h[j:]
    h = _css35(h, _CSS35)
    h = _r35("if(!window.IFU||IFU.page==='home')go(0);", "if(!window.IFU||IFU.page==='home')go(0);" + _JS35, h)
    L = ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')
    by = {l: {k: v[n] for k, v in _K35.items()} for n, l in enumerate(L)}
    h = _r35('const IF=window.IF=', 'for(const [l,o] of Object.entries(%s))Object.assign(T[l]=T[l]||{},o);\nconst IF=window.IF=' % _j.dumps(by, ensure_ascii=False), h)
    return h


def revize35(h):
    h = _ana35(h)
    h = _css35(h, _CSS_TEST35)
    h = _biz35(h)
    return h
