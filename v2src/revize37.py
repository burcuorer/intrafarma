# -*- coding: utf-8 -*-
"""Revize 37 (17.12.2026) — mobil düzeltmeler (KOMUT-revize-37-mobil.md).
Tüm kurallar mobil medya sorgularında; masaüstü değişmez. Hücre animasyonuna ve Pro alanına dokunulmaz.
1) Ana sayfa hero: mobilde tam ekran, video arkada (cover), yazı + buton videonun üstünde altta; alttan lacivert degrade.
   Paragraf en çok 4 satır (kırpma, onaylandı). Diğer sayfa başlarında görsel üstte kalır, geçiş aynı degradeyle.
2) Ürün kartları: ok yazıyla aynı satırda sağda, kategori 2 satır, ad 15 px + doz/hacim alt satırda gri, eşit yükseklik.
3) Ürün grupları menüsü: mobilde tam genişlik liste, uzun ad alt satıra iner (ellipsis yok).
4) Hakkımızda "Dört Adımda": tek sütun, numara solda, aralarda ince çizgi.
5) GMP/CE/ÜTS rozetleri içeriğe göre genişler; Hakkımızda rozet yazısı 12 px.
6) Çerez bandı kompakt (≤120 px, 13 px metin, buton sağda, safe-area payı).
7) 11 px altı yazılar 12 px.
8) Kaydırmayla açılan bloklar mobilde erken açılır; footer altındaki ince şerit kaldırılır."""


def _r37(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 37: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css37(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


_CSS37_1 = r"""
/* ==== Revize 37 madde 1 — mobil ana sayfa hero: yazı videonun üstünde ==== */
@media (max-width:767px){
 html body #vHome #vh.vh{position:relative!important;display:flex!important;flex-direction:column!important;justify-content:flex-end!important;min-height:100svh!important;height:auto!important;padding:calc(var(--hdr,72px) + 40px) 0 22px!important;background:#12365F!important;overflow:hidden!important;box-sizing:border-box!important}
 html body #vHome #vh .vh-media{position:absolute!important;inset:var(--hdr,72px) 0 0 0!important;top:var(--hdr,72px)!important;width:auto!important;height:auto!important;aspect-ratio:auto!important;max-height:none!important;z-index:0!important}
 html body #vHome #vh .vh-media::after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;background:linear-gradient(0deg,rgba(18,54,95,.85) 0%,rgba(18,54,95,.72) 34%,rgba(18,54,95,.32) 60%,rgba(18,54,95,0) 82%)}
 html body #vHome #vh .vh-copy{z-index:2!important;background:transparent!important}
 /* premium kit slaytı: kutular videonun sağ yarısında — video üst bölümde, kutular yazının üstünde ortada görünür */
 html body #vHome #vh .vh-media video.vh-v[data-lv=premium]{inset:0 0 auto 0!important;height:56%!important;object-position:84% 50%!important;-webkit-mask-image:linear-gradient(180deg,#000 78%,transparent 100%);mask-image:linear-gradient(180deg,#000 78%,transparent 100%)}
 html body #vHome #vh .vh-copy .big{font-size:clamp(34px,9.4vw,38px)!important;line-height:1.08!important;text-shadow:0 2px 18px rgba(8,22,36,.35)}
 html body #vHome #vh .vh-copy .lede{display:-webkit-box!important;-webkit-box-orient:vertical;-webkit-line-clamp:4;line-clamp:4;overflow:hidden!important}
 html body #vHome #vh .vh-copy .b-pri .o{display:none!important}
 html body #vHome #vh .vh-ctl{position:relative!important;z-index:2!important;margin:18px 20px 0!important}
 /* diğer sayfa başları (Kurumsal, Ürünler, İletişim, Üretim…): görsel üstte, yazı altta; görselin alt kenarı zemine yumuşak geçer */
 html body .view .pg.k17-hero>:is(.k17-m,.pg-vid){-webkit-mask-image:linear-gradient(180deg,#000 72%,transparent 100%);mask-image:linear-gradient(180deg,#000 72%,transparent 100%)}
}
"""

_CSS37 = r"""
/* ==== Revize 37 madde 2–8 — mobil ==== */
@media (max-width:767px){
 /* madde 2 — ürün kartları */
 html body .uc-g .uc-c{display:flex!important;flex-direction:column!important;height:100%!important;box-sizing:border-box}
 html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c.uc-c .uc-acc{margin-top:auto!important;min-height:34px!important;align-items:center!important;padding-inline:14px 50px!important;font-size:13px!important;white-space:normal!important;box-sizing:border-box;width:100%!important}
 html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c.uc-c .uc-acc .s{white-space:normal!important}
 html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c.uc-c .uc-go{inset:auto 12px 22px auto!important;width:30px!important;height:30px!important;font-size:13px!important}
 html[dir=rtl] body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c.uc-c .uc-go{inset:auto auto 22px 12px!important}
 html body .uc-g .uc-c>b{font-size:15px!important;line-height:1.25!important}
 html body .uc-g .uc-c>b .k37-dz{display:block;margin-top:3px;font:500 12.5px/1.3 var(--f-b);color:var(--k-tx2,#5b6b7a)}
 html body .uc-g .uc-c>b .k37-sep{display:none}
 html[dir=rtl] body .uc-g .uc-c>b .k37-dz{direction:ltr;unicode-bidi:isolate;text-align:right}
 /* madde 3 — ürün grubu adı kesilmez: tam genişlik, alt satıra iner */
 html body .uc-g .uc-c .uc-t,html body .uc-g .uc-c:not(.has-img) .uc-t{display:block!important;width:auto!important;max-width:none!important;white-space:normal!important;overflow:visible!important;text-overflow:clip!important;-webkit-line-clamp:unset!important;font-size:12px!important;line-height:1.35!important}
 /* madde 4 — Hakkımızda dört adım: tek sütun */
 html body #vHakkimizda .k12-steps{display:grid!important;grid-template-columns:1fr!important;gap:0!important}
 html body #vHakkimizda .k12-steps>li{display:grid!important;grid-template-columns:40px 1fr!important;grid-template-rows:auto auto!important;column-gap:14px!important;row-gap:4px!important;align-items:start!important;padding:18px 0!important;margin:0!important;border-top:1px solid rgba(18,54,95,.12)!important;text-align:start!important}
 html body #vHakkimizda .k12-steps>li:first-child{border-top:0!important;padding-top:4px!important}
 html body #vHakkimizda .k12-steps>li>i{grid-column:1!important;grid-row:1 / span 2!important;margin:0!important;position:static!important}
 html body #vHakkimizda .k12-steps>li>h3{grid-column:2!important;grid-row:1!important;margin:5px 0 0!important}
 html body #vHakkimizda .k12-steps>li>p{grid-column:2!important;grid-row:2!important;margin:0!important;padding:0!important}
 html body #vHakkimizda .k12-steps>li::before,html body #vHakkimizda .k12-steps>li::after,html body #vHakkimizda .k12-steps::before,html body #vHakkimizda .k12-steps::after{display:none!important}
 /* madde 5 — kalite rozetleri içeriğe göre */
 html body :is(span.k32-qr,span.k12-cr){min-width:max-content!important;width:auto!important;padding-inline:10px!important;box-sizing:border-box!important;overflow:hidden!important;white-space:nowrap!important}
 html body span.k12-cr{min-width:48px!important;font-size:12px!important}
 html body span.k32-qr{min-width:64px!important}
 /* madde 6 — çerez bandı kompakt */
 html body .ck-bar.ck-simple{flex-direction:row!important;align-items:center!important;gap:12px!important;padding:12px 12px 12px 14px!important;inset-inline:8px!important;bottom:calc(8px + env(safe-area-inset-bottom,0px))!important;max-height:120px;box-sizing:border-box}
 html body .ck-bar.ck-simple p{font-size:13px!important;line-height:1.4!important}
 html body .ck-bar.ck-simple .ck-bt{flex:none!important;width:auto!important;display:block!important}
 html body .ck-bar.ck-simple .ck-b{min-height:36px!important;height:36px!important;padding:0 14px!important;font-size:13px!important}
 /* madde 7 — küçük yazılar 12 px */
 html body .site-foot h4{font-size:12px!important}
 html body .uf-sel span{font-size:12px!important}
 html body :is(.uc-soon em,.soon-c em,.soon-c .soon-l,.k31-soon,[class*=soon] em){font-size:12px!important}
 /* madde 8 — footer altındaki şerit: ekran okuyucu duyuru satırı akışa girmesin */
 html body>p.vh-hid{position:fixed!important;margin:0!important;top:0!important;left:0!important}
}
"""

_JS37 = r"""/* Revize 37 madde 2: ürün adındaki doz/hacim ("Ad · 5 milyar / 5 ml") mobilde alt satırda küçük ve gri; masaüstünde aynı satır */
window.k37Nm=function(n){const e=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));const i=String(n).indexOf(' · ');return i<0?e(n):e(n.slice(0,i))+'<span class="k37-dz"><span class="k37-sep"> · </span>'+e(n.slice(i+3))+'</span>';};
"""


def revize37(h):
    h = _css37(h, _CSS37_1)
    h = _css37(h, _CSS37)
    h = _r37('const IF=window.IF=', _JS37 + 'const IF=window.IF=', h)
    # madde 2 — kart adı
    h = _r37("""+'</span><b>'+esc2(p.n)+'</b><span class="uc-acc'""", """+'</span><b>'+k37Nm(p.n)+'</b><span class="uc-acc'""", h)
    # madde 8 — mobilde reveal: uzun bloklar da açılır (threshold 0, alt %10 pay); masaüstü aynı
    h = _r37("{threshold:.18,rootMargin:'0px 0px -6% 0px'}", "(matchMedia('(max-width:767px)').matches?{threshold:0,rootMargin:'0px 0px -10% 0px'}:{threshold:.18,rootMargin:'0px 0px -6% 0px'})", h)
    h = _r37("{if(es.some(e=>e.isIntersecting)){ob.disconnect();go();}},{threshold:.12})", "{if(es.some(e=>e.isIntersecting)){ob.disconnect();go();}},matchMedia('(max-width:767px)').matches?{threshold:0,rootMargin:'0px 0px -10% 0px'}:{threshold:.12})", h)
    return h
