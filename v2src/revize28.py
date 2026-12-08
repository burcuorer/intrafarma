# -*- coding: utf-8 -*-
"""Revize 28 (08.12.2026): mobil düzeltmeler — docs/revize-28-mobil-duzeltmeler.md
Yalnız < 768 px. Masaüstü ve Pro (html.stage-full) değişmez.
1) İç sayfalarda ana sayfa hero'su gizli (Revize 26 mobil hero kuralı yalnız ana sayfa görünümünde).
2) Hücre bölümü sadeleşir: ipucu satırı ve "…tıklandığında" listesi kalkar, kısa giriş, kare 300 px hücre,
   organel kartları yalnız daireye dokununca açılır, eksozom kartı alt sayfa (en fazla %60 ekran, ✕).
3) "Yukarı çık": 44 px, sağdan 12 px, alttan 12 px, yarı saydam beyaz zemin; ilk ekranda gizli.
4) Danışma Kurulu: yatay kaydırmalı tek satır (kart %62, scroll-snap).
5) Ürünler: boşluk ve görsel alanı sıkışır; metinler aynı.
Birebir eşleşme; eşleşmezse durur."""


def _r28(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 28: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


_JS28 = r"""
/* ===== Revize 28 · mobil: organel kartı yalnız daireye dokununca açılır (varsayılan kapalı) ===== */
(function(){
 const sec=document.getElementById('hucre'),tabs=document.getElementById('ocTabs'),st=document.getElementById('stage');
 if(!sec||!tabs)return;
 const mq=matchMedia('(max-width:767px)');let cur=null;
 const sync=()=>{[...tabs.children].forEach(b=>b.setAttribute('aria-expanded',String(mq.matches?(sec.classList.contains('r28-oc')&&b.dataset.o===cur):true)));};
 tabs.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!mq.matches)return;
  if(sec.classList.contains('r28-oc')&&cur===b.dataset.o){sec.classList.remove('r28-oc');cur=null;e.stopPropagation();sync();return;}
  sec.classList.add('r28-oc');cur=b.dataset.o;sync();},true);
 if(st)st.addEventListener('click',e=>{const m=mq.matches&&e.target.closest&&e.target.closest('.mk');if(m){sec.classList.add('r28-oc');cur=m.dataset.o;sync();}},true);
 setTimeout(sync,0);
})();
/* ===== Revize 28 · mobil: eksozom kartı alt sayfa (body'de; Pro'da ve masaüstünde sahnede kalır) ===== */
(function(){
 const st=document.getElementById('stage');if(!st)return;
 const mq=matchMedia('(max-width:767px)'),de=document.documentElement;
 const fit=()=>{const xi=document.querySelector('aside.x-info');if(!xi)return;
  const sheet=mq.matches&&!de.classList.contains('stage-full')&&de.dataset.page==='home';
  if(sheet&&xi.parentNode!==document.body){document.body.appendChild(xi);xi.classList.add('r28-sheet');}
  else if(!sheet&&xi.parentNode!==st){st.appendChild(xi);xi.classList.remove('r28-sheet');}};
 new MutationObserver(fit).observe(st,{attributes:true,attributeFilter:['class']});
 new MutationObserver(fit).observe(de,{attributes:true,attributeFilter:['class']});
 (mq.addEventListener?mq.addEventListener('change',fit):mq.addListener(fit));
 addEventListener('load',fit);fit();
})();
"""

_CSS28 = r"""
/* ===== Revize 28 · mobil düzeltmeler (< 768 px) ===== */
@media (max-width:767px){
 /* 1 · iç sayfalarda ana sayfa hero'su gizli */
 html body .site.on-view #vHome #vh.vh{display:none!important}

 /* 2 · hücre bölümü: tek ekran */
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 .hs-h{padding-top:28px!important;margin-bottom:12px!important}
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 .hs-h>p:not(.eyebrow){font-size:15px!important;line-height:1.5!important;margin-top:10px!important}
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 .hs-h{row-gap:0!important;gap:0!important}
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 .hs-h h2{margin-bottom:0!important}
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 .cell-tip,
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 ol.k18-steps{display:none!important}
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 .cw{gap:10px!important;margin:0!important}
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 .cw .stage.stage.stage.stage,
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 .cw .stage.stage.stage.stage.x-open{width:300px!important;max-width:100%!important;height:300px!important;margin:0 auto!important}
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 #ocTabs{margin:4px 0 0!important}
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25:not(.r28-oc) #ocs{display:none!important}
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25.r28-oc #ocs{margin-top:4px!important}
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 .k25-btns{margin-top:12px!important}
 html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25{padding-bottom:24px!important}
 /* eksozom kartı: alt sayfa (mobilde body'ye taşınır, bkz. JS) */
 html:not(.stage-full) body>aside.x-info.r28-sheet{position:fixed!important;left:8px!important;right:8px!important;top:auto!important;bottom:calc(8px + env(safe-area-inset-bottom,0px))!important;width:auto!important;max-width:none!important;max-height:60vh!important;max-height:60dvh!important;overflow-y:auto!important;overscroll-behavior:contain;z-index:1200!important;padding:18px 18px 16px!important;box-sizing:border-box;background:rgba(255,255,255,.96)!important;-webkit-backdrop-filter:blur(14px)!important;backdrop-filter:blur(14px)!important;border-radius:18px!important;color:var(--k-tx)!important;border:1px solid rgba(255,255,255,.9)!important;box-shadow:0 -6px 40px rgba(8,22,36,.3)!important}
 html:not(.stage-full) body>aside.x-info.r28-sheet::before{display:none!important}
 html:not(.stage-full) body>aside.x-info.r28-sheet h3{color:var(--k-d)!important;font-family:var(--f-d);margin:0 52px 4px 0!important}
 html[dir=rtl]:not(.stage-full) body>aside.x-info.r28-sheet h3{margin:0 0 4px 52px!important}
 html:not(.stage-full) body>aside.x-info.r28-sheet .x-size{color:var(--k-t2)!important;font-family:var(--f-m)}
 html:not(.stage-full) body>aside.x-info.r28-sheet .x-t{color:var(--k-tx)!important;font-size:14px!important;line-height:1.55!important}
 html:not(.stage-full) body>aside.x-info.r28-sheet .x-cargo{display:flex!important;flex-wrap:wrap!important;gap:6px!important;padding:0!important;margin:10px 0 14px!important;list-style:none!important}
 html:not(.stage-full) body>aside.x-info.r28-sheet .x-cargo li{margin:0!important;padding:5px 10px!important;border-radius:999px!important;background:var(--k-ice)!important;color:var(--k-d)!important;font:600 12px/1.2 var(--f-b)!important;border:0!important}
 html:not(.stage-full) body>aside.x-info.r28-sheet .x-cargo li::before{display:none!important}
 html:not(.stage-full) body>aside.x-info.r28-sheet .x-x{position:absolute!important;top:8px!important;right:8px!important;left:auto!important;width:44px!important;height:44px!important;display:grid!important;place-items:center!important;border-radius:50%!important;background:var(--k-ice,#eef4f8)!important;color:var(--k-d,#12365F)!important;border:0!important;font-size:22px!important;line-height:1!important;z-index:2}
 html[dir=rtl]:not(.stage-full) body>aside.x-info.r28-sheet .x-x{right:auto!important;left:8px!important}

 /* 3 · yukarı çık */
 html body #totop.totop{width:44px!important;height:44px!important;right:12px!important;left:auto!important;bottom:calc(88px + env(safe-area-inset-bottom,0px))!important;background:rgba(255,255,255,.78)!important;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border:1px solid rgba(18,54,95,.14);box-shadow:0 4px 14px rgba(8,22,36,.14)!important}
 html[dir=rtl] body #totop.totop{right:auto!important;left:12px!important}
 html body #totop.totop svg{stroke:var(--cobalt,#1E5AA8)!important}

 /* 4 · danışma kurulu: yatay kaydırma */
 html body #vHome #kurul-ozet #krG.kr-g{display:flex!important;grid-template-columns:none!important;flex-wrap:nowrap!important;gap:12px!important;overflow-x:auto!important;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none;margin-inline:-20px!important;padding:2px 20px 6px!important;scroll-padding-inline:20px}
 html body #vHome #kurul-ozet #krG.kr-g::-webkit-scrollbar{display:none}
 html body #vHome #kurul-ozet #krG.kr-g>figure{flex:0 0 62%!important;width:62%!important;max-width:none!important;margin:0!important;scroll-snap-align:start}
 html body #vHome #kurul-ozet #krG.kr-g>figure .mk-av{width:100%!important;height:auto!important;aspect-ratio:4/3!important}
 html body #vHome #kurul-ozet .kr-cta{margin-top:14px!important}
 html body #vHome #kurul-ozet .pt.st-pt{margin-top:28px!important;padding-top:20px!important}
 html body #vHome #kurul-ozet .pt-head{margin-top:0!important}

 /* 5 · ürünler: görsel alanı ve boşluklar */
 html body #vHome #urunler .hp-f{margin-bottom:0!important;height:236px!important;min-height:0!important;aspect-ratio:auto!important}
 html body #vHome #urunler .hp-f .kb-c{height:100%!important;min-height:0!important}
 html body #vHome #urunler .hp-f .kb-c img{max-height:132px!important;width:auto!important;object-fit:contain}
 html body #vHome #urunler.hp{row-gap:0!important}
 html body #vHome #urunler .hp-t{margin-top:22px!important}
 html body #vHome #urunler .hp-p{margin-bottom:6px!important}
}
"""


def revize28(h):
    h = _r28('/* Revize 3 · görsel odak noktası:', _JS28 + '/* Revize 3 · görsel odak noktası:', h)
    k = h.rindex('</style>')
    return h[:k] + _CSS28 + h[k:]
