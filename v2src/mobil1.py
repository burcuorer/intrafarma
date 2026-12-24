# -*- coding: utf-8 -*-
"""Mobil analiz düzeltmeleri (24.12.2026) — mobil tarama bulguları, Burcu onayı: "Düzeltmeleri uygula".
Madde 1: telefonda (<=760) sabit alt çubuk (.mb-bar) footer'ın son satırlarını (sosyal düğmeler, ©) örtmesin.
Madde 2: Pro ürün penceresi "Belgeleri e-postanıza gönderelim" (.mailbox) içeriği kutuya sığsın (tüm genişlikler).
Madde 3: Pro kütüphane/belgeler/talepler penceresi (#cat) telefonda tek parça kayar; başlık ve filtreler listeyle
         birlikte yukarı gider, "Kapat" yapışkan kalır. Filtre değişince liste başına dönülür."""


def _m1(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('MOBİL 1: eşleşme %d (beklenen %d): %s' % (c, n, a[:100]))
    return h.replace(a, b)


def _cssm1(h, css):
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


CSSM1_1 = r"""
/* Mobil 1 madde 1: alt çubuk (64 px + 10 px alt boşluk) footer'ı örtmez; koyu footer zemini çubuğun arkasında sürer */
@media (max-width:760px){html:not(.stage-full) body #site-foot.site-foot{padding-bottom:calc(12px + 80px + env(safe-area-inset-bottom,0px))!important}}
"""

CSSM1_2 = r"""
/* Mobil 1 madde 2: e-posta kutusu ızgarası içerik genişliğine göre büyümez; alan ve onay satırları kutuya sığar */
html body .mailbox{grid-template-columns:minmax(0,1fr);overflow:hidden;overflow:clip}  /* clip: süs ::before yatay kaydırma yaratmaz, odaklanınca içerik sola kaymaz */
html body .mailbox>*{min-width:0;max-width:100%}
html body .mailbox .mrow input{width:auto;min-width:0;max-width:100%}
html body .mailbox .chk{min-width:0;white-space:normal}
html body .mailbox .chk>:not(input){min-width:0;overflow-wrap:anywhere;white-space:normal}
"""

CSSM1_3 = r"""
/* Mobil 1 madde 3: telefonda Pro penceresi (#cat) bütün olarak kayar; liste ekranın yarısına sıkışmaz */
@media (max-width:760px){
html body #cat.cat{overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}
html body #cat.cat>#catHead,html body #cat.cat>#catBody{flex:none}
html body #cat.cat>#catBody{overflow:visible;min-height:0}
html body #cat.cat>#catBody .dbar{bottom:0}  /* belge gönderim çubuğu artık #cat kaydırma alanına yapışır */
html body #cat.cat>#catClose{position:sticky;inset:8px auto auto auto;flex:none;align-self:flex-end;margin:8px 8px -48px 0;z-index:6}
}
"""

JSM1_3 = r"""
/* Mobil 1 madde 3: telefonda liste içeriği değişince (filtre, arama, görünüm) #cat liste başına kayar (catBody.scrollTop yerine) */
(function(){const mq=matchMedia('(max-width:760px)');const go=()=>{const c=document.getElementById('cat'),b=document.getElementById('catBody'),hd=document.getElementById('catHead');if(!c||!b||!hd)return;
 new MutationObserver(()=>{if(!mq.matches||c.hidden)return;const y=hd.offsetHeight;if(c.scrollTop>y)c.scrollTop=y;}).observe(b,{childList:true});
 new MutationObserver(()=>{if(!c.hidden)c.scrollTop=0;}).observe(c,{attributes:true,attributeFilter:['hidden']});};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();})();
"""


def mobil1(h, madde='123'):
    if '1' in madde:
        h = _cssm1(h, CSSM1_1)
    if '2' in madde:
        h = _cssm1(h, CSSM1_2)
    if '3' in madde:
        h = _cssm1(h, CSSM1_3)
        h = _m1('const IF=window.IF=', JSM1_3 + 'const IF=window.IF=', h)
    return h
