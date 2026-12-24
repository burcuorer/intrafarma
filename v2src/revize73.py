# -*- coding: utf-8 -*-
"""Revize 73 (24.12.2026) — KOMUT-revize-73.md. Kontrol sonrası üç küçük düzeltme. Yalnız TR, yeni metin yok.
Madde 1: ana sayfa "Global İş Birliklerimiz" satırındaki "17 ortak" (.k13-pt-n) kalktı; çizgi satır sonuna uzar.
Madde 2: hücre bölümü 1024–1279 px: üç düğme yazısı tek satır (14 px, iç boşluk dar); 52 px ve ızgara düzeni aynı.
Madde 3: ürün kartlarında (kurumsal + Pro) ad ilk satırda bütün, doz bölünmeden alt satırda."""


def _r73(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 73: eşleşme %d (beklenen %d): %s' % (c, n, a[:100]))
    return h.replace(a, b)


def _css73(h, css):
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


CSS73_1 = r"""
/* Revize 73 madde 1: "17 ortak" yazısı yok; .pt-head::after çizgisi (flex:1) satır sonuna uzar */
html body #kurul-ozet .k13-pt-n{display:none!important}
"""

CSS73_2 = r"""
/* Revize 73 madde 2: 1024–1279 px düğme yazıları tek satır. 14 px yazı, dar iç boşluk; 1024'te 14 px'lik yazı 422 px sütuna
   sığmadığından düğme ızgarası sola hizalı kalarak en çok 48 px genişler (sahnenin yumuşak maskeli kenarına, hücrelere değmez). */
@media (min-width:1024px) and (max-width:1279px){
html[data-page=home] body #hucre.cell-sec.k25>.k25-btns.k25-btns{width:min(506px,calc(100% + 48px));max-width:none!important}
html[data-page=home] body #hucre .k25-btns>.k42-go.k42-go,html[data-page=home] body #hucre .k25-btns .b-pri.b-pri{white-space:nowrap;font-size:14px;line-height:1.2}
html[data-page=home] body #hucre .k25-btns>.k42-go.k42-go{padding-inline:10px 12px;gap:10px}
html[data-page=home] body #hucre .k25-btns .b-pri.b-pri{padding-inline:14px 6px;gap:6px}
html[data-page=home] body #hucre .k25-btns :is(.k42-go,.b-pri) span{font-size:14px;white-space:nowrap}
}
"""

CSS73_3 = r"""
/* Revize 73 madde 3: kart adında doz alt satırda bütün (kurumsal ürün kartı + Pro kartı, her genişlik) */
html body :is(.uc-g .uc-c,#cat .pcard)>b .k73-ad{white-space:nowrap}
html body :is(.uc-g .uc-c,#cat .pcard)>b .k37-sep{display:none}
html body :is(.uc-g .uc-c,#cat .pcard)>b .k37-dz{display:block;margin-top:3px;font:500 13.5px/1.3 var(--f-b);color:var(--k-tx2,#5b6b7a);white-space:nowrap;letter-spacing:0}
@media (max-width:760px){html body :is(.uc-g .uc-c,#cat .pcard)>b .k37-dz{font-size:12.5px}}
html[dir=rtl] body :is(.uc-g .uc-c,#cat .pcard)>b .k37-dz{direction:ltr;unicode-bidi:isolate;text-align:right}
"""


def revize73(h, madde='123'):
    if '1' in madde:
        h = _r73("{const h=$('#kurul-ozet .pt-head');if(h&&!h.querySelector('.k13-pt-n')){const s=document.createElement('span');s.className='k13-pt-n';s.dataset.t='k13_pt_n';s.innerHTML=tr('k13_pt_n');h.appendChild(s);}}",
                 "/* Revize 73 madde 1: .k13-pt-n (17 ortak) eklenmez */", h)
        h = _css73(h, CSS73_1)
    if '2' in madde:
        h = _css73(h, CSS73_2)
    if '3' in madde:
        h = _r73("return i<0?e(n):e(n.slice(0,i))+'<span class=\"k37-dz\">", "return i<0?e(n):'<span class=\"k73-ad\">'+e(n.slice(0,i))+'</span><span class=\"k37-dz\">", h)
        h = _r73("<b>'+esc(k44N(p.n))+k71E(p.n)+'</b>", "<b>'+k37Nm(k44N(p.n))+k71E(p.n)+'</b>", h)
        h = _css73(h, CSS73_3)
    return h
