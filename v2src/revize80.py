# -*- coding: utf-8 -*-
"""Revize 80 (25.12.2026) — Drive KOMUT-revize-80.md (+ revize-80.zip). Site incelemesi düzeltmeleri.
R80 ortam değişkeni hangi maddelerin uygulanacağını seçer (varsayılan hepsi). Birebir eşleşme; eşleşmezse durur.
Sayfa bazındaki işler (gizli görünüm görselleri, paylaşım/arama etiketleri) build.py'dedir."""
import json as _json80, os as _os80, re as _re80

R80 = _os80.environ.get('R80', '1234567')


def _r80(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 80: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _ins_js(h, js):
    k = h.index('const IF=window.IF=')
    return h[:k] + js + h[k:]


def _ins_css(h, css):
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


CSS80_1 = r"""
/* ===== Revize 80 madde 1 · üst menü alt çizgisi: 2 px marka çizgisi + yumuşak gölge (her genişlikte, kaydırınca da aynı) ===== */
html body header.site-top.site-top,html body header.site-top.site-top.scrolled{border-bottom:0!important;box-shadow:0 10px 30px -12px rgba(18,54,95,.28)!important}
html body header.site-top.site-top::after{content:""!important;position:absolute!important;left:0;right:0;bottom:0;top:auto!important;height:2px!important;width:auto!important;display:block!important;pointer-events:none;z-index:1;
 background:linear-gradient(90deg,#4CBDB4,#1E5AA8 55%,rgba(30,90,168,0))!important;opacity:1!important;transform:none!important}
html[dir=rtl] body header.site-top.site-top::after{background:linear-gradient(270deg,#4CBDB4,#1E5AA8 55%,rgba(30,90,168,0))!important}
"""


CSS80_3 = r"""
/* ===== Revize 80 madde 3 · Bilimsel Platform açılışı: iç sayfa şablonu (solda yol + başlık + 3 bağlantı, sağda lab-tezgah videosu) ===== */
html body #site #vBilim>.pg.k17-hero.k80-bh{margin:0}
html body #site #vBilim>.pg.k17-hero.k80-bh .k17-sub{margin-top:22px}
html body #site #vBilim .k80-bk{padding:clamp(40px,5vw,64px) 0 clamp(24px,3vw,40px)}
html body #site #vBilim .k80-bk .k15-ph{margin-top:0}
@media (min-width:761px){[dir=rtl] body #site #vBilim>.pg.k17-hero.k17-hero .k17-m{left:0!important;right:auto!important;-webkit-mask-image:linear-gradient(270deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important;mask-image:linear-gradient(270deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important}}
"""

JS80_4 = r"""
/* ===== Revize 80 madde 4 · boş bölümlerde iskelet kutusu yok =====
   Etkinlik / duyuru / haber: tek satırlık not. Bilgilendirme Yazıları: bölüm ve menü bağlantısı gizli.
   İçerik eklenince (.pend-card yerine içerik gelir) bu kurallar devreye girmez. */
window.k80Bos=function(id){const pc=document.querySelector(id+' > .pend-card');if(!pc)return false;
 if(id==='#blog'){const w=document.getElementById('yayinlar')||pc.closest('section');if(w)w.hidden=true;
  document.querySelectorAll('a[href$="#yayinlar"],a[href$="#blog"]').forEach(a=>{a.hidden=true;a.setAttribute('aria-hidden','true');a.tabIndex=-1;});return true;}
 const sp=pc.querySelector('span[data-t]'),k=sp?sp.dataset.t:'';const p=document.createElement('p');p.className='soon-n k80-tek';
 p.innerHTML='<span'+(k?' data-t="'+k+'"':'')+'>'+(sp?sp.innerHTML:'')+'</span>';pc.replaceWith(p);return true;};
"""

CSS80_4 = r"""
/* ===== Revize 80 madde 4 · boş bölüm: tek satır, kutu yok ===== */
html body #site .hs>.soon-n.k80-tek{margin:4px 0 0;max-width:760px;color:var(--k-tx2,#5B6B7B);font:400 16px/1.6 var(--f-b)}
html body #site a.mg-c[hidden]{display:none!important}
"""

V80 = r'(media/video/(?:lab-siringa-dikey|lab-siringa|hero-mikro|lab-tezgah)(?:-poster)?\.(?:mp4|webp))(?![?\w-])'


def revize80(h):
    act = {int(c) for c in R80 if c in '1234567'}
    if not act:
        return h
    if 1 in act:
        h = _ins_css(h, CSS80_1)
    if 2 in act:
        # yenilenen videolar ve posterleri: adres eki ?v=80 (aynı dosya adı, önbellek yenilensin)
        h, n = _re80.subn(V80, r'\1?v=80', h)
        if n < 8:
            raise SystemExit('REVİZE 80: video adresi az bulundu: %d' % n)
        h = _r80("const po=B+'media/video/'+o.v+'-poster.webp';", "const po=B+'media/video/'+o.v+'-poster.webp?v=80';", h)
        h = _r80("v.src=B+'media/video/'+o.v+'.mp4';f.appendChild(v);", "v.src=B+'media/video/'+o.v+'.mp4?v=80';f.appendChild(v);", h)
    if 3 in act:
        a = h.index('<section class="k15-bu" id="bilim-uretim"')
        b = h.index('<div class="k15-w k15-ph">', a)
        e = h.index('</section>', b)
        old = h[a:b]
        for k in ('k15_ey', 'k15_h', 'k15_p', 'nav_cell', 'nav_kurul', 'ft_sss'):
            if k not in old:
                raise SystemExit('REVİZE 80: Bilim açılışında %s yok' % k)
        nav = old[old.index('<nav class="sub k17-sub"'):]
        nav = nav[:nav.index('</nav>') + 6]
        hero = ('<section class="pg band tint k17-hero k80-bh" id="bilim-uretim" aria-labelledby="buH"><div class="pg-in" data-rv="rise">'
                '<p class="eyebrow" data-t="k15_ey"></p><h1 id="buH" data-t="k15_h"></h1><p data-t="k15_p"></p>' + nav + '</div></section>\n    '
                '<section class="k80-bk" aria-label="Bilim ve üretim">' + h[b:e] + '</section>')
        h = h[:a] + hero + h[e + len('</section>'):]
        # sağ yarıda lab-tezgah videosu: Ürünler'deki iç sayfa video düzeneği (aynı solma maskesi, tam opaklık)
        h = _r80("const M={urunler:{v:'lab-siringa',vm:'lab-siringa-dikey',fp:'70% 50%'},",
                 "const M={bilim:{v:'lab-tezgah',fp:'60% 50%'},urunler:{v:'lab-siringa',vm:'lab-siringa-dikey',fp:'70% 50%'},", h)
        # Revize 17 tek iç sayfa hero bileşeni kurallarına Bilim görünümü de dahil
        L17 = ':is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero'
        if h.count(L17) < 25:
            raise SystemExit('REVİZE 80: hero bileşeni kuralları az: %d' % h.count(L17))
        h = h.replace(L17, ':is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel,#vBilim)>.pg.k17-hero')
        h = _ins_css(h, CSS80_3)
    if 4 in act:
        h = _ins_js(h, JS80_4)
        h = _r80("function soonCards(){['#haberler','#etkinlikler','#duyurular','#kurul','#blog'].forEach(id=>{const pc=$(id+' > .pend-card');if(!pc)return;",
                 "function soonCards(){['#haberler','#etkinlikler','#duyurular','#kurul','#blog'].forEach(id=>{if(id!=='#kurul'&&window.k80Bos&&k80Bos(id))return;const pc=$(id+' > .pend-card');if(!pc)return;", h)
        # Danışman Hekimlerimiz altındaki "Danışma kurulu üyeleri bu alanda tanıtılacak." satırı kaldırıldı (hekim kartları kalır)
        h = _r80("+'</div><p class=\"soon-n\"><span'+(k?' data-t=\"'+k+'\"':'')+'>'+esc2(k?tr(k):'')+'</span></p>';\n pc.replaceWith(d);});}",
                 "+'</div>'+(kk&&IF_HEKIM.length?'':'<p class=\"soon-n\"><span'+(k?' data-t=\"'+k+'\"':'')+'>'+esc2(k?tr(k):'')+'</span></p>');\n pc.replaceWith(d);});}", h)
        h = _ins_css(h, CSS80_4)
    # SON (yeni maddeler bu satırın üstüne)
    return h
