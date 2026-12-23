# -*- coding: utf-8 -*-
"""Revize 62 (23.12.2026) — Ürünler › Biyo-dekontaminasyon Sistemleri grubunun üst bandı (.k17-hero). Yalnız bu grup.
Madde 1: bant videosu biyodekon-loop (mobil ≤600: biyodekon-loop-dikey), 1x, sessiz, döngülü; hareketi azalt / veri tasarrufu → poster.
  Video bandın tamamını kaplar (cover, 100% 50%), soldaki beyaza geçiş maskesi kapanır, zemin #0B1F29, yazılar açık renk.
  Grup değişince (k58Grp kancası) video ve görünüm geri döner; diğer gruplar lab-siringa ile aynı.
Madde 2: başlıkta "Biyo-dekontaminasyon" bölünmez (nowrap span, ayrı satır), clamp() ile akışkan boyut."""

JS62 = r"""
/* ===== Revize 62: Biyo-dekontaminasyon bant videosu + bölünmez başlık ===== */
(function(){const g=window.k58Grp;if(!g)return;const B=window.IF_BASE||'';
 const RM=()=>matchMedia('(prefers-reduced-motion: reduce)').matches||!!(navigator.connection&&navigator.connection.saveData);
 const NEW={v:'biyodekon-loop',vm:'biyodekon-loop-dikey',fp:'100% 50%'};
 function vid(on){const hero=document.querySelector('#vUrunler .k17-hero');if(!hero)return false;hero.classList.toggle('k62',on);
  const f=hero.querySelector('.k17-m');if(!f||!f.firstElementChild)return false;const el=f.firstElementChild;
  if(!f.dataset.k62o)f.dataset.k62o=JSON.stringify({src:el.getAttribute('src'),po:el.getAttribute('poster')||'',fp:el.style.getPropertyValue('--fp')});
  const O=JSON.parse(f.dataset.k62o),mob=matchMedia('(max-width:600px)').matches;
  let src,po,fp;if(on){const n=mob?NEW.vm:NEW.v;po=B+'media/video/'+n+'-poster.webp';src=el.tagName==='VIDEO'?B+'media/video/'+n+'.mp4':po;fp=mob?'50% 50%':NEW.fp;}
  else{src=O.src;po=O.po;fp=O.fp;}
  if(el.tagName==='VIDEO'&&on&&RM()){el.pause();}
  if(el.getAttribute('src')!==src){el.setAttribute('src',src);if(el.tagName==='VIDEO'){el.poster=po;el.load();if(!(on&&RM())){const p=el.play();if(p&&p.catch)p.catch(()=>{});}}}
  if(el.tagName==='VIDEO'){if(on){el.defaultPlaybackRate=1;el.playbackRate=1;if(!el.k62){el.k62=1;['loadedmetadata','play','ratechange'].forEach(e=>el.addEventListener(e,()=>{if(hero.classList.contains('k62')&&el.playbackRate!==1)el.playbackRate=1;}));}}}
  el.style.setProperty('--fp',fp);f.classList.toggle('k62-rm',on&&el.tagName==='VIDEO'&&RM());return true;}
 function ttl(on){const h=document.getElementById('ucH');if(!h)return;const sp=h.querySelector('.k62-nw');
  if(on&&!sp){const t=h.textContent.trim(),m=t.match(/^(\S+-\S+)\s+(.+)$/);if(m){h.textContent='';const s=document.createElement('span');s.className='k62-nw';s.textContent=m[1];h.append(s,' '+m[2]);}}
  else if(!on&&sp)h.textContent=h.textContent;}
 let mo=null;function watch(){const h=document.getElementById('ucH');if(!h||mo)return;mo=new MutationObserver(()=>{const on=!!document.querySelector('#vUrunler .k17-hero.k62');if(on&&!h.querySelector('.k62-nw'))ttl(true);});mo.observe(h,{childList:true,characterData:true,subtree:true});}
 function apply(on){watch();ttl(on);setTimeout(()=>ttl(on),0);if(!vid(on)){let n=0;const t=setInterval(()=>{if(vid(on)||++n>20)clearInterval(t);},150);}}
 window.k58Grp=function(on){g(on);apply(!!on);};
})();
"""

CSS62 = r"""
/* Revize 62: Biyo-dekontaminasyon üst bandı */
html body #site #vUrunler .k17-hero.k62{background:#0B1F29!important}
html body #site #vUrunler .k17-hero.k62::before{display:none!important}
html body #site #vUrunler .k17-hero.k62>.k17-m.k17-m.k17-m{left:0!important;right:0!important;width:auto!important;-webkit-mask-image:none!important;mask-image:none!important;background:#0B1F29}
html body #site #vUrunler .k17-hero.k62>.k17-m>:is(video,img){object-fit:cover!important;object-position:var(--fp,100% 50%)!important;width:100%!important;height:100%!important;left:0!important;right:0!important}
html body #site #vUrunler .k17-hero.k62>.k17-m.k62-rm>video{display:none}
html body #site #vUrunler .k17-hero.k62>.k17-m.k62-rm{background:#0B1F29 center/cover no-repeat}
html body #site #vUrunler .k17-hero.k62>.pg-in{z-index:2}
html body #site #vUrunler .k17-hero.k62 #ucH{color:#FFFFFF!important}
html body #site #vUrunler .k17-hero.k62 #ucP{color:#E1EEF2!important}
html body #site #vUrunler .k17-hero.k62 #ucEy{color:#7FD6D3!important}
html body #site #vUrunler .k17-hero.k62 .bc,html body #site #vUrunler .k17-hero.k62 .bc :is(ol,li,a,span){color:#CDE1E8!important}
html body #site #vUrunler .k17-hero.k62 .bc li::before,html body #site #vUrunler .k17-hero.k62 .bc li::after{color:#CDE1E8!important;border-color:#CDE1E8!important}
html body #site #vUrunler .k17-hero.k62 #ucH{font-size:clamp(26px,3.15vw,46px)!important;line-height:1.12!important}
html body #site #vUrunler .k17-hero.k62 #ucH .k62-nw{display:block;white-space:nowrap}
@media (max-width:600px){
 html body #site #vUrunler .k17-hero.k62 #ucH{font-size:28px!important}
 html body #site #vUrunler .k17-hero.k62>.k17-m.k17-m.k17-m{position:absolute!important;top:72px!important;bottom:0!important;left:0!important;right:0!important;height:auto!important;order:0}
 html body #site #vUrunler .k17-hero.k62>.pg-in.pg-in{padding-top:clamp(200px,58vw,260px)!important}
 html body #site #vUrunler>.pg.k17-hero.k17-hero.k62>.k17-m.k17-m::after{display:block!important;content:"";position:absolute;inset:0;pointer-events:none;z-index:1;background:linear-gradient(180deg,rgba(11,31,41,0) 0%,rgba(11,31,41,0) 30%,rgba(11,31,41,.75) 62%,rgba(11,31,41,.75) 100%)}
}
@media (min-width:601px) and (max-width:1100px){
 html body #site #vUrunler>.pg.k17-hero.k17-hero.k62>.k17-m.k17-m::after{display:block!important;content:"";position:absolute;inset:0;pointer-events:none;z-index:1;background:linear-gradient(90deg,rgba(11,31,41,.75) 0%,rgba(11,31,41,.6) 45%,rgba(11,31,41,0) 75%)}
}
"""


def revize62(h):
    k = h.index('const IF=window.IF=')
    h = h[:k] + JS62 + h[k:]
    i = h.rindex('</style>')
    return h[:i] + CSS62 + h[i:]
