# -*- coding: utf-8 -*-
"""Revize 64 v2 (23.12.2026) — Ana sayfa açılışı: firma tanıtım slaydı en başa (toplam 4 slayt).
hero-firma-r64-v2.zip (ilk sürüm hero-firma-r64.zip kullanılmadı). Video 15 sn, 1x; VRATE yavaşlatması ve ~9 sn sınırı
bu slayda uygulanmaz, video bitince sıradakine geçer. h1 bu slaytta; eski ilk slaydın başlığı p.big. Mevcut 3 slayt aynı sırada.
Yalnız Türkçe metin (diğer dillerde Türkçesi görünür; CEVIRI-BEKLEYENLER.md)."""
import json as _json64

L64 = ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')
T64 = {
    'k64_s0_h': "2011'den bu yana insan sağlığına değer katıyoruz.",
    'k64_s0_p': 'Uluslararası iş birliklerimizi bilimsel uzmanlığımızla buluşturuyor; bilgiyi sağlık profesyonelleriyle paylaşarak rejeneratif tıbbın gelişimini destekliyoruz.',
    'k64_s0_cta': 'Bizi Tanıyın',
    'v_cap6': 'Kurumsal · Intrafarma',
}

V64 = ('<video class="vh-v on" muted playsinline preload="none" data-po="{{BASE}}media/video/hero-firma-poster.webp" '
       'data-po-m="{{BASE}}media/video/hero-firma-dikey-poster.webp" data-cap="v_cap6" data-lv="firma" data-veil="koyu" '
       'data-src-m="{{BASE}}media/video/hero-firma-dikey.mp4"><source src="{{BASE}}media/video/hero-firma.mp4" type="video/mp4" '
       'media="(min-width:641px)"><source src="{{BASE}}media/video/hero-firma-dikey.mp4" type="video/mp4"></video>\n        ')
C64 = ('<div class="vh-copy k18-c" data-s="0"><h1 class="big" data-t="k64_s0_h"></h1><p class="lede" data-t="k64_s0_p"></p>'
       '<div class="btns"><a class="b-pri" href="hakkimizda.html"><span data-t="k64_s0_cta"></span><span class="o"></span></a></div></div>\n      ')

JS64 = r"""
/* ===== Revize 64/65: firma ve premium slaytları normal hızda (1x), ~9 sn sınırı yok; video bitince sıradaki slayt ===== */
(function(){const run=()=>{document.querySelectorAll('#vh .vh-v[data-lv="firma"],#vh .vh-v[data-lv="premium"]').forEach(v=>{if(v.k64)return;v.k64=1;
  const one=()=>{if(v.defaultPlaybackRate!==1)v.defaultPlaybackRate=1;if(v.playbackRate!==1)v.playbackRate=1;};
  ['ratechange','loadedmetadata','play','playing'].forEach(e=>v.addEventListener(e,one));one();
  /* genel slayt zamanlayıcısının yapay "ended" olayı: video gerçekten bitmediyse yut */
  v.addEventListener('ended',e=>{const d=v.duration;if(!v.ended&&isFinite(d)&&d>0&&v.currentTime<d-.35)e.stopImmediatePropagation();},true);});};
 document.readyState==='loading'?addEventListener('DOMContentLoaded',run):run();})();
"""

CSS64 = r"""
/* Revize 64: 4 slayt — metin blokları data-s 0..3 */
html body .vh[data-s="3"] .vh-copy.k18-c[data-s="3"]{display:block!important;animation:vkIn .7s ease both}
html body .vh .vh-copy.k18-c[data-s="2"]:not(.vh-kit) .big{max-width:19ch;font-size:clamp(34px,4.4vw,60px);line-height:1.06}
html body .vh .vh-copy.k18-c[data-s="0"] .big{max-width:17ch}
html body #vh[data-s="0"] .vh-veil{background:linear-gradient(90deg,rgba(9,28,52,.88) 0%,rgba(9,28,52,.74) 34%,rgba(9,28,52,.34) 60%,rgba(9,28,52,0) 82%)!important;opacity:1!important}
@media (max-width:640px){
 html body .vh .vh-copy.k18-c[data-s="2"]:not(.vh-kit) .big{font-size:32px}
 html body #vh[data-s="0"] .vh-veil{background:linear-gradient(0deg,rgba(9,28,52,.9) 0%,rgba(9,28,52,.78) 40%,rgba(9,28,52,.3) 68%,rgba(9,28,52,0) 88%)!important}
}
"""


def _r64(a, b, h, n=1):
    if h.count(a) != n:
        raise SystemExit('revize64: %d/%d %r' % (h.count(a), n, a[:80]))
    return h.replace(a, b)


def revize64(h):
    a = '<video class="vh-v on" muted playsinline preload="none" data-po="{{BASE}}media/video/hero-mikro-poster.webp"'
    h = _r64(a, V64 + a.replace('vh-v on', 'vh-v'), h)
    # metin blokları: eski 0,1,2 → 1,2,3; eski ilk başlık p.big (sayfada tek h1)
    h = _r64('<div class="vh-copy vh-kit k18-c" data-s="2" aria-hidden="true">', '<div class="vh-copy vh-kit k18-c" data-s="3" aria-hidden="true">', h)
    h = _r64('<div class="vh-copy k18-c" data-s="1" aria-hidden="true">', '<div class="vh-copy k18-c" data-s="2" aria-hidden="true">', h)
    old0 = '<div class="vh-copy k18-c" data-s="0"><h1 class="big" data-t="k18_s1_h"></h1>'
    h = _r64(old0, C64 + '<div class="vh-copy k18-c" data-s="1" aria-hidden="true"><p class="big" data-t="k18_s1_h"></p>', h)
    h = _r64('<a class="b-pri" href="#hucre" data-k18="hucre">', '<a class="b-pri" href="#hucre" data-k18="hucre" tabindex="-1">', h)
    h = _r64('<b id="vhNum">01 / 03</b>', '<b id="vhNum">01 / 04</b>', h)
    # metin boyutu kuralları: eski slayt 0,1 (mikro, şırınga) şimdi 1,2 — yeni slayt 0 aynı biçimde (yukarıdaki 0/1 kuralları + CSS64'te 2)
    d = {l: dict(T64) for l in L64}
    k = h.index('const IF=window.IF=')
    h = h[:k] + 'for(const [l,o] of Object.entries(' + _json64.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + JS64 + h[k:]
    i = h.rindex('</style>')
    return h[:i] + CSS64 + h[i:]
