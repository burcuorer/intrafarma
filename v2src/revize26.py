# -*- coding: utf-8 -*-
"""Revize 26 (07.12.2026): mobil yoğunluk, menü paneli, video ikonu, Regenyal bağlantısı, hücre ilk boyama, Pro mobil hücre
docs/revize-26-mobil.md · Burcu tercihleri: Kalite belgeleri 2×2 hap, Değerler 2×2 küçük kart, TEST etiketi yalnız ilk ekranda.
Kapsam: < 768 px (menü paneli hamburgerin göründüğü ≤ 1100 px). Masaüstü yerleşimi değişmez.
Birebir eşleşme; eşleşmezse durur."""


def _r26(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 26: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


_JS26 = r"""
/* ===== Revize 26 · mobil: kaydırma durumları, menü paneli, film ikonu, Regenyal bağlantısı, Pro mobil hücre ===== */
(function(){
 const D=document,de=D.documentElement,mq=matchMedia('(max-width:767px)'),mqN=matchMedia('(max-width:1100px)');
 /* 1 · kaydırma durumu: TEST etiketi yalnız ilk ekranda, "yukarı çık" bir ekran kaydırınca */
 let tk=0;const sc=()=>{tk=0;const y=scrollY,h=innerHeight;de.classList.toggle('k26-s0',y>h*.35);de.classList.toggle('k26-s1',y>h*.9);};
 addEventListener('scroll',()=>{if(!tk){tk=1;requestAnimationFrame(sc);}},{passive:true});addEventListener('resize',sc);sc();

 /* 2 · hamburger: soldan açılan panel — arka perde, odak tuzağı, sola sürükleyerek kapatma */
 const site=D.querySelector('.site'),nav=D.getElementById('pubNav'),bg=D.getElementById('nvBurger');
 if(site&&nav&&bg){
  const scr=D.createElement('div');scr.className='k26-scr';scr.setAttribute('aria-hidden','true');(nav.parentElement||D.body).insertBefore(scr,nav);
  const open=()=>site.classList.contains('nav-open');const close=()=>{if(open())bg.click();};
  scr.addEventListener('click',close);
  new MutationObserver(()=>{const o=open();de.classList.toggle('k26-nv',o&&mqN.matches);if(o&&mqN.matches){const f=nav.querySelector('a,button');if(f)setTimeout(()=>f.focus({preventScroll:true}),60);}}).observe(site,{attributes:true,attributeFilter:['class']});
  D.addEventListener('keydown',e=>{if(e.key!=='Tab'||!open()||!mqN.matches)return;
   const L=[bg,...nav.querySelectorAll('a[href],button,input,[tabindex]:not([tabindex="-1"])')].filter(x=>x.offsetParent&&!x.disabled);if(!L.length)return;
   const i=L.indexOf(D.activeElement),n=e.shiftKey?(i<=0?L.length-1:i-1):(i<0||i>=L.length-1?0:i+1);e.preventDefault();L[n].focus();});
  let sx=0,sy=0,dx=0,dr=false;const rtl=()=>de.dir==='rtl';
  nav.addEventListener('touchstart',e=>{const t=e.touches[0];sx=t.clientX;sy=t.clientY;dx=0;dr=false;},{passive:true});
  nav.addEventListener('touchmove',e=>{const t=e.touches[0];dx=(t.clientX-sx)*(rtl()?-1:1);const dy=t.clientY-sy;
   if(!dr&&Math.abs(dx)>12&&Math.abs(dx)>Math.abs(dy)*1.4)dr=true;if(dr&&dx<0)nav.style.transform='translateX('+(rtl()?-dx:dx)+'px)';},{passive:true});
  nav.addEventListener('touchend',()=>{nav.style.transform='';if(dr&&dx<-70)close();dr=false;});
 }

 /* 3 · tanıtım filmi: sessiz önizleme oynarken ▶ köşeye küçülür ("Filmi sesli izle"); poster dururken ortada */
 const fc=()=>D.querySelectorAll('.k19-fc');
 const bind=f=>{if(f.k26)return;const v=f.querySelector('video.k22-pv');if(!v)return;f.k26=1;const b=f.querySelector(':scope>button');
  const a0=b?b.getAttribute('aria-label'):null;
  const st=()=>{const on=!v.paused&&!v.ended&&v.readyState>2&&v.isConnected;f.classList.toggle('k26-pv',on);
   if(b){if(on)b.setAttribute('aria-label','Filmi sesli izle');else if(a0!==null)b.setAttribute('aria-label',a0);else b.removeAttribute('aria-label');}};
  ['playing','pause','ended','emptied','waiting'].forEach(x=>v.addEventListener(x,st));st();};
 const scan=()=>fc().forEach(f=>{bind(f);if(f.k26&&!f.querySelector('video.k22-pv'))f.classList.remove('k26-pv');});
 new MutationObserver(scan).observe(D.body,{childList:true,subtree:true});scan();

 /* 4 · Regenyal hapı: adres panelden (IF_CMS.orn.ortakUrl) */
 const ou=window.IF_CMS&&IF_CMS.orn&&IF_CMS.orn.ortakUrl;if(ou)D.querySelectorAll('a.k26-ort').forEach(a=>a.href=ou);

 /* 6 · Pro genel bakış (telefon): hücre aramanın / Ürün kataloğu kartının altında, yer tutucuyu kaydırmayla izler */
 const pro=D.getElementById('pro');
 window.k26Ph=function(){const hero=pro&&pro.querySelector('.pro-hero');if(!hero)return null;let ph=pro.querySelector('.k26-ph');
  if(!ph){ph=D.createElement('div');ph.className='k26-ph';ph.setAttribute('aria-hidden','true');}
  if(ph.previousElementSibling!==hero)hero.after(ph);return ph;};
 if(pro){let raf=0;
  const upd=()=>{raf=0;if(!(window.IF&&IF.k26Pro))return;
   if(innerWidth>=760||!de.classList.contains('stage-full')){if(IF.k26P){IF.k26P=null;}return;}
   const ph=pro.querySelector('.k26-ph');if(!ph||!ph.offsetParent)return;const st=D.getElementById('stage');
   const r=ph.getBoundingClientRect(),s=st?st.getBoundingClientRect():{top:0,height:innerHeight},H=s.height||innerHeight;
   const pu=ph.closest('.pro-ui'),sy=pu?pu.scrollTop:0;/* hücre zaten IF.proSY ile içerikle birlikte kayar: konum kaydırma 0'a göre */
   const K={fy:(r.top+sy+r.height/2-s.top)/H,rf:(r.height*.35)/H},P=IF.k26P;if(!P||Math.abs(P.fy-K.fy)>.001||Math.abs(P.rf-K.rf)>.001){IF.k26P=K;IF.k26Pro();}};
  const q=()=>{if(!raf)raf=requestAnimationFrame(upd);};
  addEventListener('resize',q);
  new MutationObserver(q).observe(de,{attributes:true,attributeFilter:['class']});
  setTimeout(()=>{dispatchEvent(new Event('resize'));},0);
  (function loop(){q();setTimeout(loop,400);})();}
})();
"""

_CSS26 = r"""
/* ===== Revize 26 · mobil yoğunluk (< 768 px; Pro hariç) ===== */
/* 5 · hücre: ilk boyamada da son görünüm — şeffaf zemin, şeffaf poster (eski opak .bg-pub zemini silindi) */
html:not(.stage-full) #hucre #stage .fb{display:none}
.cell-poster{background:none!important}
.cell-poster img{position:absolute;inset:0 0 16% 0;margin:auto;width:auto!important;height:64%!important;max-width:100%;object-fit:contain!important}
@media (max-width:767px){
 /* bölüm boşluğu 56 px */
 html body #vHome #uzmanlik.hs,html body #vHome #urunler.hs,html body #vHome section.hs.st,html body #vHome #kurul-ozet.hs{padding-top:56px!important}
 html body #vHome #kalite-belgeler{padding-top:56px!important;padding-bottom:56px!important}
 html body #vHome #ozel-uretim{padding-bottom:56px!important}
 html body #vHakkimizda section:is(#biz,#vizyon,#degerler,.k12-how,#kalite,#sss-kurumsal){padding-top:56px!important;padding-bottom:56px!important}
 html body #vHakkimizda section.k12-cta{padding-bottom:56px!important}
 html body #vBilim section#sss{padding-top:56px!important;padding-bottom:56px!important}
 html body #vIletisim section#medya-merkezi{padding-top:56px!important;padding-bottom:56px!important;margin-top:40px!important}
 html body :is(#vHome,.view) :is(.hs-h,.k12-hd,.k12-cert-hd,.k24-h){margin-bottom:20px!important}
 /* başlık ve metin */
 html body :is(#vHome,.view):not(#vYasal) section h2:not(.k26-k){font-size:clamp(28px,7.4vw,34px)!important;line-height:1.1!important}
 html body #vHome .vh :is(h1,p).big,html body .view .pg h1{font-size:clamp(32px,9vw,40px)!important;line-height:1.08!important}
 html body :is(#vHome,.view) :is(.lede,.hp-p,.k12-p,.k13-ql-p,.k16-pl-p,.k15-p,.k22-film p,.hs-h>p:not(.eyebrow),.k12-hd>p:not(.k12-ey),.k12-cert-hd>p,.pg-in>p:not(.eyebrow)){font-size:16px!important;line-height:1.55!important}
 /* butonlar 48 px, içerik kadar; halka 28 px */
 html body :is(#vHome,.view) :is(a.b-pri,a.b-sec,a.k13-ql-b,a.k16-pl-b,a.k12-b,a.k17-b){min-height:48px!important;height:48px!important;width:auto!important;max-width:100%;align-self:flex-start;box-sizing:border-box}
 html body :is(#vHome,.view) :is(a.b-pri,a.b-sec) .o{width:28px!important;height:28px!important;flex:none}

 /* ana sayfa hero: görsel üstte (16:10, ~220 px), metin altta düz zeminde, kontroller metnin altında sağda */
 html body #vHome #vh.vh{display:flex!important;flex-direction:column!important;height:auto!important;min-height:0!important;padding:72px 0 20px!important;background:#12365F!important}
 html body #vHome #vh .vh-media{position:relative!important;inset:auto!important;top:auto!important;width:100%!important;height:auto!important;aspect-ratio:16/10;max-height:min(240px,27vh);flex:none;overflow:hidden}
 html body #vHome #vh .vh-media video{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;object-fit:cover}
 html body #vHome #vh .vh-veil{display:none!important}
 html body #vHome #vh .vh-copy{position:relative!important;inset:auto!important;transform:none!important;padding:20px 20px 0!important;margin:0!important;width:auto!important;max-width:none!important;text-align:start!important}
 html body #vHome #vh .vh-copy .btns{margin-top:18px!important}
 html body #vHome #vh .vh-copy .lede{margin-top:12px!important}
 html body #vHome #vh .vh-copy :is(.k18-alt,.k18-pr){margin-top:6px!important}
 html body #vHome #vh .vh-ctl{position:static!important;inset:auto!important;transform:none!important;align-self:flex-end;width:auto!important;height:40px!important;margin:16px 20px 0!important;gap:8px!important}
 html body #vHome #vh .vh-ctl :is(.vh-arr,.vh-pp){width:40px!important;height:40px!important;min-width:40px}
 html body #vHome #vh .vh-cap{display:none!important}

 /* ürün listesi: satır 52 px, başlık 17 px */
 html body #vHome #hpL li>a{min-height:52px!important;padding-block:6px!important;box-sizing:border-box}
 html body #vHome #hpL li>a b{font-size:17px!important;line-height:1.25!important}
 html body #vHome #urunler .hp-t>a.b-pri{margin-top:20px!important}

 /* Kalite ve Belgeler: 2×2 hap */
 html body #vHome #kalite-belgeler .k13-ql-in{gap:28px!important}
 html body #vHome #qlG{display:grid!important;grid-template-columns:1fr 1fr!important;gap:10px!important;width:100%!important;max-width:none!important;margin:0!important}
 html body #vHome #qlG .k13-ql-c{width:auto!important;height:auto!important;aspect-ratio:auto!important;margin:0!important;transform:none!important;border-radius:999px!important}
 html body #vHome #qlG .k13-ql-r{position:static!important;width:auto!important;height:52px!important;aspect-ratio:auto!important;border-radius:999px!important;display:flex!important;flex-direction:row!important;align-items:center!important;justify-content:center!important;gap:8px!important;padding:0 14px!important;box-sizing:border-box}
 html body #vHome #qlG .k13-ql-r b{font-size:16px!important;line-height:1!important;margin:0!important}
 html body #vHome #qlG .k13-ql-r small{font-size:12px!important;margin:0!important}
 html body #vHome #qlG .k13-ql-r img{max-height:32px!important;width:auto!important;border-radius:6px}

 /* Kurumsal · 4 ikonlu kart: 2×2, ikon 40 px, iç boşluk 16 px, metin 15 px */
 html body #vHakkimizda .k12-feat{display:grid!important;grid-template-columns:1fr 1fr!important;gap:10px!important}
 html body #vHakkimizda .k12-feat .k12-f{padding:16px!important;gap:6px!important;text-align:start!important;align-items:flex-start!important}
 html body #vHakkimizda .k12-feat .k12-fi{width:40px!important;height:40px!important;border-radius:12px!important;margin:0 0 4px!important}
 html body #vHakkimizda .k12-feat .k12-fi svg{width:20px!important;height:20px!important}
 html body #vHakkimizda .k12-feat .k12-f b{font-size:15px!important;line-height:1.3!important}
 html body #vHakkimizda .k12-feat .k12-f>span:not(.k12-fi){font-size:15px!important;line-height:1.45!important}

 /* Kurumsal · 4 adım: 2×2 kompakt ızgara, numara 32 px solda, metin sola hizalı */
 html body #vHakkimizda .k12-how .k19-how-f{aspect-ratio:16/9!important;max-height:210px;margin-bottom:20px!important}
 html body #vHakkimizda .k12-how .k19-how-f img{height:100%!important;object-fit:cover}
 html body #vHakkimizda .k12-steps{display:grid!important;grid-template-columns:1fr 1fr!important;gap:18px 12px!important;margin:0!important;padding:0!important}
 html body #vHakkimizda .k12-steps li{display:grid!important;grid-template-columns:32px 1fr!important;grid-template-areas:"n t" "n p"!important;column-gap:10px!important;row-gap:4px!important;align-items:start!important;text-align:start!important;padding:0!important;margin:0!important}
 html body #vHakkimizda .k12-steps li::before,html body #vHakkimizda .k12-steps li::after{display:none!important}
 html body #vHakkimizda .k12-steps li>i{grid-area:n;width:32px!important;height:32px!important;font-size:12px!important;margin:0!important;border-width:1.5px!important}
 html body #vHakkimizda .k12-steps li>h3{grid-area:t;font-size:15px!important;line-height:1.25!important;margin:4px 0 0!important}
 html body #vHakkimizda .k12-steps li>p{grid-area:p;font-size:14px!important;line-height:1.45!important;margin:0!important}

 /* Kurumsal · Değerlerimiz: 2×2 küçük kart, ikon 40 px sola hizalı */
 html body #vHakkimizda .k12-val-g{display:grid!important;grid-template-columns:1fr 1fr!important;gap:10px!important}
 html body #vHakkimizda .k12-val-g .k12-v{padding:16px!important;text-align:start!important;align-items:flex-start!important;border-radius:18px!important;min-height:0!important}
 html body #vHakkimizda .k12-val-g .k12-vi{width:40px!important;height:40px!important;margin:0 0 10px!important}
 html body #vHakkimizda .k12-val-g .k12-vi svg{width:20px!important;height:20px!important}
 html body #vHakkimizda .k12-val-g h3{font-size:16px!important;margin:0 0 4px!important}
 html body #vHakkimizda .k12-val-g p{font-size:14px!important;line-height:1.45!important;margin:0!important}


 /* Kurumsal · Biz kimiz: iki fotoğraf yan yana, hap altında tam genişlik */
 html body #vHakkimizda .k12-biz-f{display:grid!important;grid-template-columns:1fr 1fr!important;gap:10px!important;height:auto!important;min-height:0!important}
 html body #vHakkimizda .k12-biz-f>img{position:static!important;inset:auto!important;width:100%!important;height:auto!important;aspect-ratio:4/3!important;object-fit:cover;margin:0!important;transform:none!important;border-radius:16px!important}
 html body #vHakkimizda .k12-biz-f>.k12-ort{grid-column:1/-1;max-width:none!important;margin:0!important}
 html body #vHakkimizda .k12-biz-in{gap:28px!important}
 /* Kurumsal · Kalite: 2×2 kompakt belge kartı */
 html body #vHakkimizda .k12-cert-g{display:grid!important;grid-template-columns:1fr 1fr!important;gap:10px!important}
 html body #vHakkimizda .k12-cert-g .k12-ce{flex-direction:column!important;align-items:flex-start!important;gap:10px!important;padding:14px!important;min-height:0!important}
 html body #vHakkimizda .k12-cert-g .k12-cr{width:48px!important;height:48px!important;font-size:11px!important;flex:none}
 html body #vHakkimizda .k12-cert-g b{font-size:15px!important}
 html body #vHakkimizda .k12-cert-g small{font-size:13px!important}
 /* tanıtım filmi: video 16:9, metin altında */
 html body #vHakkimizda .k22-film .k19-fc{aspect-ratio:16/9!important;max-height:none!important}

 /* alt sabit öğeler */
 html:not(.stage-full) body{padding-bottom:calc(76px + env(safe-area-inset-bottom,0px))}
 html body .mb-bar{height:64px!important;min-height:64px}
 html body .mb-bar>:is(a,button){font-size:12px!important}
 html body .mb-bar svg{width:22px!important;height:22px!important}
 html body #totop.totop{width:44px!important;height:44px!important;bottom:calc(86px + env(safe-area-inset-bottom,0px))!important;transition:opacity .25s,visibility .25s}
 html:not(.k26-s1) body #totop.totop{opacity:0!important;visibility:hidden!important;pointer-events:none!important}
 html body #draftChip.draft-chip{transition:opacity .25s,visibility .25s}
 html.k26-s0 body #draftChip.draft-chip{opacity:0!important;visibility:hidden!important}
}

/* 2 · hamburger menü: soldan açılan panel (hamburgerin göründüğü genişliklerde) */
.k26-scr{display:none}
@media (max-width:1100px){
 html body .site .site-top .pub-nav{display:flex!important;position:fixed!important;inset:calc(var(--hdr,72px) + 8px) auto 16px 0!important;width:min(86vw,360px)!important;height:auto!important;max-height:none!important;margin:0!important;
  flex-direction:column!important;align-items:stretch!important;gap:0!important;padding:8px 20px calc(16px + env(safe-area-inset-bottom,0px))!important;overflow:auto!important;overscroll-behavior:contain;
  box-sizing:border-box!important;background:#fff!important;border-radius:0 24px 24px 0!important;box-shadow:0 24px 60px rgba(18,54,95,.25)!important;z-index:180!important;
  transform:translateX(-105%);visibility:hidden;transition:transform .3s cubic-bezier(.2,.7,.2,1),visibility 0s linear .3s}
 html body .site.nav-open .site-top .pub-nav{transform:translateX(0);visibility:visible;transition:transform .3s cubic-bezier(.2,.7,.2,1),visibility 0s}
 html[dir=rtl] body .site .site-top .pub-nav{inset:calc(var(--hdr,72px) + 8px) 0 16px auto!important;border-radius:24px 0 0 24px!important;transform:translateX(105%)}
 html[dir=rtl] body .site.nav-open .site-top .pub-nav{transform:translateX(0)}
 html.k26-nv .k26-scr{display:block;position:fixed;inset:var(--hdr,72px) 0 0 0;z-index:170;background:rgba(18,54,95,.35);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);animation:k26f .3s ease}
 @keyframes k26f{from{opacity:0}to{opacity:1}}
 /* satırlar 52 px, alt menüler akordeon */
 html body .site .site-top .pub-nav>*{flex-shrink:0!important}
 html body .site.nav-open .site-top .pub-nav>a.nv-home,html body .site.nav-open .site-top .pub-nav .nv-t{min-height:52px!important;height:52px!important;padding:0!important;font-size:17px!important;line-height:1.2!important}
 html body .site.nav-open .site-top .pub-nav>.nv{min-height:52px;padding:0!important;margin:0!important}
 html body .site.nav-open .site-top .pub-nav .nv-tg{height:52px!important;width:44px!important}
 html body .site.nav-open .site-top .pub-nav>.nv-sr2{min-height:52px!important;padding:0!important}
 /* dil düğmeleri: tek satır 36 px, sığmazsa yatay kaydırma */
 html body .site.nav-open .site-top .pub-nav>.lsw-m{display:flex!important;flex-wrap:nowrap!important;justify-content:flex-start!important;gap:8px!important;overflow-x:auto;padding:16px 0 8px!important;margin:0!important;flex:none}
 html body .site.nav-open .site-top .pub-nav>.lsw-m button{width:36px!important;height:36px!important;min-width:36px;flex:none;font-size:11px!important;padding:0!important}
 /* Sağlık Profesyonelleri: en altta tam genişlik */
 html body .site.nav-open .site-top .pub-nav>.nv-hcp{display:flex!important;order:99;margin-top:auto!important;width:100%!important;min-height:48px;align-items:center;justify-content:center;border-radius:999px!important;background:var(--k-a,#1E5AA8)!important;color:#fff!important;border:0!important;font:600 15px/1 var(--f-b)!important;flex:none}
 html body .site.nav-open .site-top .pub-nav>.lsw-m{order:98}
 html body .site.nav-open .site-top .pub-nav>.nv-hcp{margin-top:auto!important}
}
@media (max-width:1100px) and (prefers-reduced-motion:reduce){html body .site .site-top .pub-nav{transition:none!important}}

/* 3 · film ▶: sessiz önizleme oynarken köşede küçük "sesli izle" düğmesi; poster dururken ortada büyük */
#vHakkimizda .k19-fc.k26-pv>button{background:none!important}
#vHakkimizda .k19-fc.k26-pv>button i{position:absolute;inset:auto 16px 16px auto;width:44px!important;height:44px!important;background:rgba(255,255,255,.92)!important;box-shadow:0 6px 18px rgba(8,24,46,.3)}
#vHakkimizda .k19-fc.k26-pv>button i::before{margin-inline-start:0!important;margin-inline-end:6px;border-width:7px 0 7px 11px!important;border-color:transparent transparent transparent var(--k-d,#12365F)!important}
#vHakkimizda .k19-fc.k26-pv>button i::after{content:"";position:absolute;inset-inline-end:10px;top:50%;width:5px;height:10px;margin-top:-5px;border:2px solid var(--k-d,#12365F);border-inline-start:0;border-radius:0 10px 10px 0}
[dir=rtl] #vHakkimizda .k19-fc.k26-pv>button i{inset:auto auto 16px 16px}
#vHakkimizda .k19-fc.on>button{display:none!important}

/* 4 · Regenyal hapı: bütünü bağlantı, sağda ↗ */
#vHakkimizda a.k26-ort{text-decoration:none;cursor:pointer;transition:filter .2s,background-color .2s}
#vHakkimizda a.k26-ort:is(:hover,:focus-visible,:active){filter:brightness(.93)}
#vHakkimizda a.k26-ort:focus-visible{outline:2px solid var(--k-a);outline-offset:3px}
#vHakkimizda a.k26-ort .k26-ext{font-style:normal;margin-inline-start:auto;padding-inline-start:8px;font-size:15px;line-height:1;color:var(--k-d,#12365F);flex:none}

/* 6 · Pro genel bakış (telefon): başlık → metin → arama → katalog → hücre (300 px) → "Eksozom nedir?" */
.k26-ph{display:none}
@media (max-width:759px){
 html body #pro .pro-ui .pro-hero{padding-top:24px!important}
 html body #pro .pro-ui>.k26-ph{display:block;height:300px;flex:none;margin:16px 0 0;pointer-events:none}
 html body #pro .pro-ui>.ex-cap:not(.ex-abs){display:block!important;margin:16px 0 0!important;padding:16px 18px!important;border-radius:18px!important;background:rgba(255,255,255,.45)!important;-webkit-backdrop-filter:blur(10px)!important;backdrop-filter:blur(10px)!important;border:1px solid rgba(255,255,255,.7)!important;box-shadow:0 10px 30px rgba(18,54,95,.06)!important;position:relative!important;max-width:none!important}
 html body #pro .pro-ui>.ex-cap b{display:block;font-size:20px!important;line-height:1.25!important;margin:0 0 6px!important}
 html body #pro .pro-ui>.ex-cap p{font-size:15px!important;line-height:1.5!important;margin:0!important}
 html body #pro .pro-ui>.ex-cap+.cards{margin-top:32px!important}
}
"""


def revize26(h):
    # 5 · eski opak hücre zemini silinir (üstüne yazılmaz); mobil poster şeffaf ve hemen yüklenir
    h = _r26('.bg-pub{z-index:0;background:radial-gradient(55% 60% at 88% 10%,var(--k-aq),transparent 70%),radial-gradient(40% 55% at 70% 52%,var(--k-aq),transparent 70%),var(--pearl)}',
             '.bg-pub{z-index:0;background:none}', h)
    h = _r26('media/cell-poster.webp" alt="" decoding="async" loading="lazy">',
             'media/cell-poster-seffaf.webp" alt="" decoding="async" loading="eager" fetchpriority="high">', h)
    # 6 · Pro mobil: hücre yer tutucuyu izler; nefes 1 → 1.03, 4 s
    h = _r26(' if(n)place(L.pro,.5,Math.min(.33,260/H),Math.min(.15,96/H));',
             ' IF.k26Pro=()=>{if(W<760&&IF.k26P)place(L.pro,.5,IF.k26P.fy,IF.k26P.rf);};'
             'if(n){const K=IF.k26P;place(L.pro,.5,K?K.fy:Math.min(.33,260/H),K?K.rf:Math.min(.15,96/H));}', h)
    h = _r26(' const breath=1+.012*Math.sin(t*1.1);',
             ' const breath=(W<760&&IF.mode===\'pro\')?1.015+.015*Math.sin(t*Math.PI/2):1+.012*Math.sin(t*1.1);', h)
    h = _r26("const ey=hero.querySelector('.eyebrow');if(n.nextSibling!==ey||n.parentNode!==(ey||hero).parentNode)(ey?ey.parentNode:hero).insertBefore(n,ey||hero.firstChild);",
             "const ph=W<760&&window.k26Ph?k26Ph():null;if(ph){if(n.previousElementSibling!==ph)ph.after(n);}"
             "else{const ey=hero.querySelector('.eyebrow');if(n.nextSibling!==ey||n.parentNode!==(ey||hero).parentNode)(ey?ey.parentNode:hero).insertBefore(n,ey||hero.firstChild);}", h)
    # 4 · Regenyal hapı bağlantı olur
    h = _r26('<span class="k12-ort k19-ort">',
             '<a class="k12-ort k19-ort k26-ort" href="https://www.regenyal.eu" target="_blank" rel="noopener">', h)
    h = _r26('<span data-t="k12_ort"></span></span></div><div class="k12-biz-t">',
             '<span data-t="k12_ort"></span><i class="k26-ext" aria-hidden="true">↗</i></a></div><div class="k12-biz-t">', h)
    # JS + CSS
    h = _r26('/* Revize 3 · görsel odak noktası:', _JS26 + '/* Revize 3 · görsel odak noktası:', h)
    k = h.rindex('</style>')
    h = h[:k] + _CSS26 + h[k:]
    return h
