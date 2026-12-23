# -*- coding: utf-8 -*-
"""Revize 61 (23.12.2026) — Ürünler › Biyolojik Dekontaminasyon grubu yerleşimi (yalnız bu grup).
Başlık + slogan üstte tam genişlik; altında iki sütun: solda ürünler (%45, Wellisair üstte, Nuvohla altta, tek kolon,
4:3 büyük görsel, ürün alan yüksekliğinin ~%85'i), sağda üç açıklama bloğu (%55, alt alta); alt slogan tam genişlik.
1024 px altında tek sütun. Revize 58'in k58Grp'ı sarılır: kartlar ve bloklar #ucG içinde iki sütuna dizilir
(#ucG her çizimde yeniden yazıldığı için diğer gruplara iz kalmaz). Görsel dosyasına dokunulmaz: wellisair.webp 1200×900,
ürün gövdesi y 100–800 px (%77,8, ortada) → %85 için 1,09 ölçek (kırpılmaz, yalnız şeffaf kenar)."""

JS61 = r"""
/* ===== Revize 61: Biyolojik Dekontaminasyon grubu — iki sütun (ürünler | açıklama) ===== */
(function(){const g58=window.k58Grp;if(!g58)return;
 window.k58Grp=function(on){g58(on);const G=document.getElementById('ucG');if(!G)return;G.classList.remove('k61');if(!on)return;
  queueMicrotask(()=>{const gi=document.querySelector('.k58-gi'),bdg=gi&&gi.querySelector('.k58-bdg');if(!bdg||G.querySelector('.k61-l'))return;
   const cards=[...G.querySelectorAll(':scope>a.uc-c')];if(!cards.length)return;
   const rk=a=>/urun=wellisair/.test(a.getAttribute('href')||'')?0:/urun=nuvohla/.test(a.getAttribute('href')||'')?1:2;
   cards.sort((a,b)=>rk(a)-rk(b));
   const L=document.createElement('div');L.className='k61-l';cards.forEach(c=>L.appendChild(c));
   const R=document.createElement('div');R.className='k61-r';R.appendChild(bdg);
   G.append(L,R);G.classList.add('k61');gi.classList.add('k61-h');});};
})();
"""

CSS61 = r"""
/* Revize 61: Biyolojik Dekontaminasyon grubu — iki sütun */
html body .k58-gi.k61-h{padding:0;background:none;border:0;border-radius:0;margin:0 0 28px}
html body .k58-gi.k61-h .k58-bdh{margin:0}
html body #vUrunler #ucG.k61{display:grid!important;grid-template-columns:minmax(0,45fr) minmax(0,55fr)!important;column-gap:36px!important;row-gap:28px;align-items:stretch}
html body #ucG.k61>.k61-l{display:flex;flex-direction:column;gap:24px;min-width:0}
html body #ucG.k61>.k61-l>a.uc-c{width:100%!important;max-width:none!important;margin:0!important;height:auto!important}
html body #ucG.k61 .uc-c .uc-art{aspect-ratio:4/3!important;height:auto!important;width:100%!important;min-height:0!important;max-height:none!important}
html body #vUrunler #ucG.k61 .uc-c .uc-art img.u3d{inset:0!important;width:100%!important;height:100%!important;padding:0!important;object-fit:contain!important;transform:scale(1.09)!important}
html body #vUrunler#vUrunler #ucG#ucG.k61 a.uc-c>b{font-size:clamp(21px,1.75vw,25px)!important;line-height:1.2!important}
html body #ucG.k61>.k61-r{min-width:0;display:flex;flex-direction:column}
html body #ucG.k61 .k58-bdg{display:flex!important;flex-direction:column;justify-content:space-between;gap:24px;flex:1;margin:0!important}
html body #ucG.k61 .k58-bdc{flex:0 0 auto;padding:38px 40px;border-radius:18px;background:linear-gradient(160deg,#F4F9FC 0%,#EAF3F8 100%);border:1px solid rgba(18,54,95,.08)}
html body #ucG.k61 .k58-bdc h3{font-size:clamp(19px,1.6vw,23px);margin-bottom:16px}
html body #ucG.k61 .k58-bdc p,html body #ucG.k61 .k58-ins li{font-size:clamp(15px,1.25vw,18px);line-height:1.85}
html body #ucG.k61 .k58-ins ol{gap:18px}
html body #ucG.k61 .k58-ins li::before{top:3px}
html body .k58-gf{margin-top:44px}
@media (max-width:1023px){
 html body #vUrunler #ucG.k61{grid-template-columns:minmax(0,1fr)!important}
 html body #ucG.k61 .k58-bdg{justify-content:flex-start}
 html body #ucG.k61 .k58-bdc{padding:22px 20px}
}
"""


def revize61(h):
    k = h.index('const IF=window.IF=')
    h = h[:k] + JS61 + h[k:]
    i = h.rindex('</style>')
    return h[:i] + CSS61 + h[i:]
