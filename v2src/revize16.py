import re
# Revize 16 (04.12.2026): düzen düzeltmeleri — docs/revize-16-duzen.md
# 1) ana sayfa Ürünler beyaz zemin  2) iş birlikleri boşlukları, Özel Üretim kutusu  3) Klinik Alanlar şeridi: uzun kartlar,
# otomatik kayma, sürükleme, sonsuz döngü  4) Bilim ve Üretim bloğu bilim.html'e; ana sayfada hücre başlığında lab videosu
# 5) Kurumsal Vizyon/Misyon/Kalite sekmeleri  6) uretim.html düzeni  7) alan bannerları kırpılmadan
# Renkler --k-* tokenleri; yeni metinler yalnız TR (k16_*). transform.py'de revize15'ten sonra.


def _r16(old, new, h, count=1):
    n = h.count(old)
    if n != count:
        raise SystemExit('REVİZE 16 EŞLEŞMEDİ (%d): %s' % (n, old[:100]))
    return h.replace(old, new)


def _cut(h, start, end_tag='</section>'):
    a = h.index(start)
    b = h.index(end_tag, a) + len(end_tag)
    return h[:a], h[a:b], h[b:]


_PL = ('<section class="k16-plw" id="ozel-uretim" aria-labelledby="plH"><div class="k16-pl" data-rv="rise">'
       '<div class="k16-pl-t"><p class="pl-ey" data-t="pl_ey"></p><h2 id="plH" class="k13-h2" data-t="k16_pl_h"></h2><p class="k16-pl-p" data-t="pl_p"></p>'
       '<a class="k16-pl-b" href="uretim.html#isbirligi"><span data-t="pl_cta"></span> →</a></div>'
       '<figure class="k16-pl-f"><img src="{{BASE}}media/genis/portfolio-regenflex-studio.webp" alt="" loading="lazy" decoding="async"></figure></div></section>')

_VMK = ('<section class="k12-sec k16-vmk" id="vizyon" aria-labelledby="hkVizH"><div class="k12-w k16-vmk-in">'
        '<figure class="k16-vmk-f"><img src="{{BASE}}media/genis/lab-eldiven.webp" alt="" loading="lazy" decoding="async"></figure>'
        '<div class="k16-vmk-t"><p class="k12-ey" data-t="k16_vmk_ey"></p><h2 id="hkVizH" class="k12-h2" data-t="k16_vmk_h"></h2>'
        '<div class="k16-tabs" role="tablist">'
        + ''.join('<button type="button" role="tab" id="k16t%d" aria-controls="k16p%d" aria-selected="%s"%s data-t="k16_t%d"></button>'
                  % (i, i, 'true' if i == 1 else 'false', '' if i == 1 else ' tabindex="-1"', i) for i in (1, 2, 3)) +
        '</div>'
        '<div class="k16-pane" role="tabpanel" id="k16p1" aria-labelledby="k16t1"><h3 data-t="hk_vz"></h3><p data-t="hk_vzp"></p></div>'
        '<div class="k16-pane" role="tabpanel" id="k16p2" aria-labelledby="k16t2" hidden><h3 data-t="hk_ms"></h3><p data-t="hk_msp"></p></div>'
        '<div class="k16-pane" role="tabpanel" id="k16p3" aria-labelledby="k16t3" hidden><h3 data-t="nv_kal"></h3><p data-t="k12_kalp"></p>'
        '<a class="k12-lnk" href="#kalite"><span data-t="k16_cert"></span> →</a></div>'
        '</div></div></section>')

_LAB = ('<div class="k16-hv-lab" aria-hidden="true"><video class="k15-bgv" muted loop playsinline preload="none" poster="{{BASE}}media/video/lab-tezgah-poster.webp" '
        'data-src="{{BASE}}media/video/lab-tezgah.mp4"></video></div>')

_R16_JS = r"""
/* ===== Revize 16 ===== */
/* ana sayfa Klinik Alanlar şeridi: sonsuz döngü (klonlar), 4 sn'de bir kayma, sürükleme, giriş hareketi */
{const sec=$('#uzmanlik.k13-ua'),g=sec&&$('#uaG');
 if(g){const RM=matchMedia('(prefers-reduced-motion: reduce)').matches,rtl=()=>document.documentElement.dir==='rtl';
  const orig=()=>[...g.querySelectorAll('.ua-c:not(.k16-cl)')];
  const step=()=>{const c=g.querySelector('.ua-c');if(!c)return 380;const s=getComputedStyle(g);return c.getBoundingClientRect().width+(parseFloat(s.columnGap||s.gap)||20);};
  const clone=()=>{if(g.querySelector('.k16-cl')||!orig().length)return;orig().forEach(c=>{const k=c.cloneNode(true);k.classList.add('k16-cl','in');k.setAttribute('aria-hidden','true');k.tabIndex=-1;k.querySelectorAll('a,button').forEach(x=>x.tabIndex=-1);g.appendChild(k);});};
  new MutationObserver(()=>clone()).observe(g,{childList:true});clone();
  const span=()=>orig().length*step();
  const wrap=()=>{const L=Math.abs(g.scrollLeft),S=span();if(S&&L>=S-2){g.classList.add('k16-jump');g.scrollLeft=(rtl()?-1:1)*(L-S);requestAnimationFrame(()=>g.classList.remove('k16-jump'));}};
  let st=0;g.addEventListener('scroll',()=>{clearTimeout(st);st=setTimeout(wrap,140);},{passive:true});
  /* otomatik kayma: fare üstündeyken, sekme gizliyken, hareket azaltmada durur */
  let hov=false,drag=null,vis=false;g.addEventListener('mouseenter',()=>hov=true);g.addEventListener('mouseleave',()=>hov=false);
  new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis&&!sec.classList.contains('k16-in')){sec.classList.add('k16-in');}},{threshold:.25}).observe(g);
  /* yumuşak kayış: yavaş başlar, yavaş durur (ease-in-out), 1,6 sn */
  let anim=0;const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
  const glide=(dx,dur)=>{cancelAnimationFrame(anim);const s0=g.scrollLeft,t0=performance.now();g.classList.add('k16-jump','k16-gl');
   const f=now=>{const t=Math.min(1,(now-t0)/dur);g.scrollLeft=s0+dx*ease(t);if(t<1)anim=requestAnimationFrame(f);else{anim=0;g.classList.remove('k16-jump','k16-gl');wrap();}};anim=requestAnimationFrame(f);};
  if(!RM)setInterval(()=>{if(hov||drag||anim||!vis||document.hidden)return;glide((rtl()?-1:1)*step(),1600);},5500);
  /* sürükleme (fare) */
  g.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'||e.button!==0)return;cancelAnimationFrame(anim);anim=0;g.classList.remove('k16-gl');drag={x:e.clientX,l:g.scrollLeft,m:0};g.classList.add('k16-drag');});
  addEventListener('pointermove',e=>{if(!drag)return;const d=e.clientX-drag.x;drag.m=Math.max(drag.m,Math.abs(d));g.scrollLeft=drag.l-d;});
  addEventListener('pointerup',()=>{if(!drag)return;const m=drag.m;drag=null;g.classList.remove('k16-drag');
   const i=Math.round(Math.abs(g.scrollLeft)/step());glide((rtl()?-1:1)*i*step()-g.scrollLeft,650);
   if(m>6){const stop=ev=>{ev.preventDefault();ev.stopPropagation();};g.addEventListener('click',stop,{capture:true,once:true});setTimeout(()=>g.removeEventListener('click',stop,true),60);}});
  g.addEventListener('dragstart',e=>e.preventDefault());
  /* oklar da aynı yumuşak hareketle */
  [['#uaPrev',-1],['#uaNext',1]].forEach(([q,d])=>{const bt=$(q);if(bt)bt.addEventListener('click',e=>{e.stopImmediatePropagation();const k=Math.round(Math.abs(g.scrollLeft)/step())+d;glide((rtl()?-1:1)*Math.max(0,k)*step()-g.scrollLeft,1000);},true);});}}
/* Kurumsal: Vizyon / Misyon / Kalite sekmeleri (ok tuşlarıyla gezinme) */
{const tl=document.querySelector('.k16-tabs');if(tl){const tabs=[...tl.querySelectorAll('[role=tab]')];
 const sel=t=>{tabs.forEach(x=>{const on=x===t,p=document.getElementById(x.getAttribute('aria-controls'));x.setAttribute('aria-selected',String(on));x.tabIndex=on?0:-1;
   if(on){p.hidden=false;p.classList.remove('k16-on');void p.offsetWidth;p.classList.add('k16-on');}else p.hidden=true;});};
 tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{const k={ArrowRight:1,ArrowLeft:-1,ArrowDown:1,ArrowUp:-1}[e.key];if(e.key==='Home'||e.key==='End'){e.preventDefault();const n=tabs[e.key==='Home'?0:tabs.length-1];sel(n);n.focus();return;}
  if(!k)return;e.preventDefault();const d=document.documentElement.dir==='rtl'&&(e.key==='ArrowRight'||e.key==='ArrowLeft')?-k:k,n=tabs[(i+d+tabs.length)%tabs.length];sel(n);n.focus();});});}}
"""

_R16_CSS = r'''
/* ===================== Revize 16: düzen ===================== */
/* 1 · ana sayfa Ürünler: beyaz zemin */
html body .hs.hp.k16-hp{background:#fff!important}
html body .k16-hp .hp-f.kb-on{background:var(--k-z)!important;border-radius:24px!important;box-shadow:0 18px 40px rgba(18,54,95,.08)!important}
html body .k16-hp .hp-l li{border-color:#E6EEF6!important}
html body .k16-hp .hp-l li a{transition:transform .25s ease,color .25s ease}
html body .k16-hp .hp-l li a:is(:hover,:focus-visible){transform:translateX(4px);background:none!important}
html body .k16-hp .hp-l li a:is(:hover,:focus-visible) :is(b,span,i){color:var(--k-a)!important}
[dir=rtl] .k16-hp .hp-l li a:is(:hover,:focus-visible){transform:translateX(-4px)}

/* 2 · iş birlikleri şeridi ve Özel Üretim kutusu */
html body #kurul-ozet>.st-pt{margin-top:64px!important;padding:64px 0 64px!important}
.k16-plw{padding:0 clamp(16px,4vw,56px) 104px;background:#fff}
.k16-pl{max-width:1280px;margin:0 auto;box-sizing:border-box;border-radius:28px;background:var(--k-cd);padding:56px;display:flex;gap:48px;align-items:center;overflow:visible}
.k16-pl-t{flex:1.2 1 0;min-width:0}
.k16-pl .pl-ey{margin:0 0 14px;font:500 var(--t1)/1.2 var(--f-m);letter-spacing:.18em;color:var(--k-t2)}
.k16-pl .k13-h2{font-size:clamp(32px,3.4vw,44px);line-height:1.08;margin:0 0 16px}
.k16-pl-p{margin:0 0 28px;font-size:16px;line-height:1.6;color:var(--k-tx2);max-width:520px}
.k16-pl-b{display:inline-flex;align-items:center;gap:6px;min-height:50px;padding:0 26px;border-radius:999px;background:var(--k-a);color:#fff;font:700 15px/1 var(--f-b);text-decoration:none;box-shadow:0 10px 22px rgba(30,90,168,.22)}
.k16-pl-b:hover,.k16-pl-b:focus-visible{background:var(--k-ah)}
.k16-pl-f{flex:1 1 0;min-width:0;margin:0 -96px 0 0}
[dir=rtl] .k16-pl-f{margin:0 0 0 -96px}
.k16-pl-f img{display:block;width:100%;height:340px;object-fit:cover;border-radius:22px;box-shadow:0 24px 50px rgba(18,54,95,.14)}
@media (max-width:900px){.k16-plw{padding-bottom:72px}.k16-pl{flex-direction:column;align-items:stretch;padding:32px 24px;gap:28px}.k16-pl-f{margin:0}.k16-pl-f img{height:220px}}

/* 3 · Klinik Alanlar şeridi: 360×480, sol sütun kartlarla hizalı, sağda solan kenar */
html body .hs.ua.k13-ua{align-items:stretch}
html body .ua .k13-strip .ua-c{flex:0 0 360px!important;width:360px!important;height:480px!important}
html body .ua .ua-g.k13-strip{gap:20px!important;align-self:start;padding-bottom:8px!important;cursor:grab;
 -webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 80px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 80px),transparent)}
[dir=rtl] .ua .ua-g.k13-strip{-webkit-mask-image:linear-gradient(270deg,#000 calc(100% - 80px),transparent);mask-image:linear-gradient(270deg,#000 calc(100% - 80px),transparent)}
html body .ua .ua-g.k13-strip.k16-drag{cursor:grabbing;scroll-snap-type:none;scroll-behavior:auto}
html body .ua .ua-g.k13-strip.k16-drag .ua-c{pointer-events:none}
html body .ua .ua-g.k13-strip.k16-jump{scroll-behavior:auto;scroll-snap-type:none}
html body .k13-ua .k13-ua-l{height:480px;margin-top:8px;box-sizing:border-box;padding:0!important}
@media (min-width:1101px){html body .k13-ua .k13-h2{margin-bottom:12px}html body .k13-ua .k13-ua-p{margin-bottom:16px;font-size:15px}html body .k13-ua .k13-chips{margin-bottom:16px;gap:6px}html body .k13-ua .k13-nav{margin-top:0}html body .k13-ua .k13-prog{margin-top:14px}}
.k13-ua .ua-c:not(.k16-cl){opacity:0;transform:translateX(40px)}
.k13-ua.k16-in .ua-c{opacity:1;transform:none;transition:opacity .5s ease,transform .6s cubic-bezier(.2,.7,.2,1)}
.k13-ua.k16-in .ua-c:nth-child(1){transition-delay:0ms}.k13-ua.k16-in .ua-c:nth-child(2){transition-delay:60ms}.k13-ua.k16-in .ua-c:nth-child(3){transition-delay:120ms}
.k13-ua.k16-in .ua-c:nth-child(4){transition-delay:180ms}.k13-ua.k16-in .ua-c:nth-child(5){transition-delay:240ms}.k13-ua.k16-in .ua-c:nth-child(n+6){transition-delay:300ms}
html body .k13-ua.k16-in .ua-c:hover{transform:translateY(-4px);transition-delay:0ms}
@media (prefers-reduced-motion:reduce){.k13-ua .ua-c:not(.k16-cl){opacity:1;transform:none}}
@media (max-width:1100px){html body .k13-ua .k13-ua-l{height:auto}}
@media (max-width:640px){html body .ua .k13-strip .ua-c{flex-basis:78vw!important;width:78vw!important;height:calc(78vw * 1.25)!important}html body .ua .ua-g.k13-strip{-webkit-mask-image:none;mask-image:none}}

/* 4 · Bilim ve Üretim bilim.html'de; şişe beyaz kartta */
html body #vBilim .k15-bu{margin:0;padding-top:calc(var(--hdr,72px) + clamp(40px,5vw,72px))!important}
html body #vBilim .k15-bu h1.k13-h2{margin-top:0}
.k16-bottle{position:absolute;right:0;top:0;width:78%;aspect-ratio:1820/700;max-height:330px;background:#fff;border-radius:24px;overflow:hidden;box-shadow:0 24px 50px rgba(18,54,95,.10)}
[dir=rtl] .k16-bottle{right:auto;left:0}
.k16-bottle .k15-bottle{position:static;width:100%;height:100%;object-fit:cover;mix-blend-mode:normal;opacity:1;
 -webkit-mask-image:radial-gradient(120% 120% at 60% 45%,#000 55%,transparent 100%);mask-image:radial-gradient(120% 120% at 60% 45%,#000 55%,transparent 100%)}
@media (max-width:900px){.k16-bottle{position:static;width:100%;max-height:none}}
/* ana sayfa hücre: başlığın arkasında laboratuvar videosu, altında flakon-DNA */
.k16-hv-lab{position:absolute;inset:0 0 auto 0;height:clamp(260px,32vw,420px);z-index:-1;overflow:hidden;opacity:.25;pointer-events:none;-webkit-mask-image:linear-gradient(180deg,#000 40%,transparent);mask-image:linear-gradient(180deg,#000 40%,transparent)}
.k16-hv-lab video{width:100%;height:100%;object-fit:cover}
html body #hucre .k15-hv{inset:auto 0 0 0;height:60%;-webkit-mask-image:linear-gradient(0deg,#000 40%,transparent);mask-image:linear-gradient(0deg,#000 40%,transparent)}

/* 5 · Kurumsal: fotoğraf + sekmeler */
#vHakkimizda .k16-vmk{padding-top:clamp(72px,8vw,104px)}
#vHakkimizda .k16-vmk-in{display:flex;gap:64px;align-items:center}
#vHakkimizda .k16-vmk-f{flex:1 1 0;min-width:0;margin:0}
#vHakkimizda .k16-vmk-f img{display:block;width:100%;height:460px;object-fit:cover;object-position:70% 50%;border-radius:28px}
#vHakkimizda .k16-vmk-t{flex:1 1 0;min-width:0}
#vHakkimizda .k16-vmk-t .k12-h2{margin-bottom:28px}
#vHakkimizda .k16-tabs{display:flex;gap:28px;border-bottom:1px solid #E6EEF6;margin-bottom:24px;overflow-x:auto;scrollbar-width:none}
#vHakkimizda .k16-tabs::-webkit-scrollbar{display:none}
#vHakkimizda .k16-tabs [role=tab]{flex:none;border:0;background:none;padding:0 0 12px;margin-bottom:-1px;border-bottom:2px solid transparent;font:700 16px/1.2 var(--f-b);color:var(--k-tx2);cursor:pointer}
#vHakkimizda .k16-tabs [role=tab][aria-selected=true]{color:var(--k-a);border-bottom-color:var(--k-a)}
#vHakkimizda .k16-tabs [role=tab]:focus-visible{outline:2px solid var(--k-a);outline-offset:4px;border-radius:4px}
#vHakkimizda .k16-pane h3{margin:0 0 10px;font:700 22px/1.25 var(--f-d);color:var(--k-d)}
#vHakkimizda .k16-pane p{margin:0 0 18px;font-size:16px;line-height:1.65;color:var(--k-tx2)}
#vHakkimizda .k16-pane.k16-on{animation:k16f .25s ease both}
@keyframes k16f{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){#vHakkimizda .k16-pane.k16-on{animation:none}}
@media (max-width:900px){#vHakkimizda .k16-vmk-in{flex-direction:column;align-items:stretch;gap:28px}#vHakkimizda .k16-vmk-f img{height:260px}}

/* 6 · uretim.html */
html body #vUretim>.pg{padding-top:calc(var(--hdr,72px) + 56px)!important}
html body #vUretim .ur-cta{margin-top:96px}
html body #vUretim .ur-band{position:relative}
html body #vUretim .ur-band-in{max-width:none!important;width:100%!important;margin:0!important;padding:calc(var(--hdr,72px) + 56px) var(--px,clamp(16px,4vw,56px)) 64px!important;box-sizing:border-box!important}
html body #vUretim .ur-band-in h2{font-size:48px!important;line-height:1.08}
html body #vUretim .ur-band-in p:not(.eyebrow){font-size:18px!important;max-width:560px}
html body #vUretim .ur-band::after{background:linear-gradient(90deg,#fff 0%,rgba(255,255,255,.92) 30%,rgba(255,255,255,0) 62%)!important}
html body #vUretim .ur-ct{margin:48px auto 0!important;max-width:none;padding-inline:0!important;box-sizing:border-box;display:flex!important;gap:48px!important;align-items:flex-start!important;transform:none!important;top:auto!important}
html body #vUretim .ur-ct>.ct-st{flex:.8 1 0!important;min-width:0;margin:0!important;padding-top:0!important}
html body #vUretim .ur-ct>.ct-card{flex:1.2 1 0!important;min-width:0;margin:0!important;background:#fff!important;border-radius:24px!important;border:1px solid #E6EEF6!important;padding:40px!important;box-shadow:none!important;box-sizing:border-box}
html body #vUretim .ur-ct .ct-pane{padding:0!important;margin:0!important}
html body #vUretim .ur-ct .if-fm-f{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:16px 16px!important}
html body #vUretim .ur-ct .if-fm-f .full{grid-column:1/-1}
html body #vUretim .pg-sec{padding-bottom:96px}
@media (max-width:900px){html body #vUretim .ur-band-in h2{font-size:34px!important}html body #vUretim .ur-ct{flex-direction:column!important}html body #vUretim .ur-ct>:is(.ct-st,.ct-card){flex:none!important;width:100%}html body #vUretim .ur-ct>.ct-card{padding:24px!important}html body #vUretim .ur-ct .if-fm-f{grid-template-columns:1fr!important}}

/* 7 · alan bannerları: 21:9, görsel tam görünür, yazı soldaki boş alanda */
@media (min-width:761px){
 html body #vAlan>.pg.has-vid{min-height:clamp(460px,calc(100vw * 9 / 21),680px)!important;height:auto!important;padding:calc(var(--hdr,72px) + 40px) 0 80px!important;display:flex!important;align-items:center!important;box-sizing:border-box}
 html body #vAlan>.pg.has-vid{min-height:calc(var(--hdr,72px) + clamp(460px,calc(100vw * 9 / 21),680px))!important}
 html body #vAlan>.pg.has-vid .pg-vid{top:var(--hdr,72px)!important;bottom:0!important;left:0!important;right:0!important;width:100%!important;height:auto!important}
 html body #vAlan>.pg.has-vid .pg-vid img{width:100%;height:100%;object-fit:cover!important;object-position:var(--fp,70% 40%)!important}
 html body #vAlan>.pg.has-vid .pg-vid::after{background:linear-gradient(90deg,rgba(255,255,255,.92) 0%,rgba(255,255,255,.75) 32%,rgba(255,255,255,0) 55%),linear-gradient(0deg,#fff 0,rgba(255,255,255,0) 80px)!important}
 html body #vAlan>.pg.has-vid .pg-in{position:relative;z-index:2;max-width:none!important;width:100%!important;flex:1 1 auto;margin:0!important;padding-inline:max(clamp(16px,4vw,56px),calc((100vw - 1280px) / 2))!important;box-sizing:border-box!important}
 html body #vAlan>.pg.has-vid .pg-in>:is(h1,p,nav,.eyebrow){max-width:620px}
 html body #vAlan>.pg.has-vid .pg-in>p{max-width:520px}
 html body #vAlan>.pg.has-vid h1{font-size:clamp(40px,3.8vw,56px)!important;color:var(--k-d)!important}
}
html body #vAlan .al-h2{color:var(--k-a)!important;opacity:1}
@media (max-width:760px){
 html body #vAlan>.pg.has-vid{display:flex!important;flex-direction:column;padding:var(--hdr,64px) 0 32px!important;min-height:0!important;background:#fff!important}
 html body #vAlan>.pg.has-vid .pg-vid{position:relative!important;inset:auto!important;order:-1;flex:none!important;width:100%!important;height:calc(100vw * 10 / 16)!important;max-height:none!important;aspect-ratio:16/10}
 html body #vAlan>.pg.has-vid .pg-vid img{width:100%;height:100%;object-fit:cover!important;object-position:var(--fp,78% 40%)!important}
 html body #vAlan>.pg.has-vid .pg-vid::after{background:linear-gradient(0deg,#fff 0,rgba(255,255,255,0) 48px)!important}
 html body #vAlan>.pg.has-vid .pg-in{padding:20px 16px 0!important}
}
/* Klinik Alanlar sayfası: sade, ferah 3 sütun kart (görsel üstte, yazı altta beyaz zeminde) */
html body #vUzmanlik section.uz{padding-block:clamp(48px,6vw,88px) clamp(64px,8vw,112px)!important}
html body #vUzmanlik #uzG.uz-g{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:clamp(20px,2.6vw,36px) clamp(20px,2.4vw,32px)!important;max-width:1200px;margin-inline:auto!important;padding:0!important;overflow:visible!important}
html body #vUzmanlik #uzG .ua-c{position:relative;display:flex!important;flex-direction:column;height:auto!important;min-height:0!important;aspect-ratio:auto!important;background:#fff!important;border:1px solid rgba(18,54,95,.09);border-radius:12px!important;overflow:hidden;box-shadow:none!important;transform:none!important;transition:box-shadow .35s ease,border-color .35s ease!important;color:var(--k-tx)!important;text-decoration:none}
html body #vUzmanlik #uzG .ua-c::before,html body #vUzmanlik #uzG .ua-c::after{display:none!important}
html body #vUzmanlik #uzG .ua-c>img{position:static!important;inset:auto!important;width:100%!important;height:auto!important;aspect-ratio:4/3;object-fit:cover!important;object-position:50% 28%!important;transform:none!important;transition:transform .6s cubic-bezier(.22,.61,.36,1)!important;filter:none!important}
html body #vUzmanlik #uzG .ua-c .ua-n{position:static!important;order:2;display:block;margin:20px 22px 0;padding:0!important;background:none!important;border:0!important;backdrop-filter:none!important;font:500 11px/1 var(--mono,ui-monospace,monospace)!important;letter-spacing:.14em;color:var(--k-t2)!important;width:auto!important;height:auto!important}
html body #vUzmanlik #uzG .ua-c .ua-x{position:static!important;order:3;inset:auto!important;display:flex!important;align-items:flex-start;gap:12px;margin:0!important;padding:8px 22px 22px!important;background:none!important;backdrop-filter:none!important;border:0!important;flex:1 1 auto;color:inherit!important}
html body #vUzmanlik #uzG .ua-c .ua-i{display:none!important}
html body #vUzmanlik #uzG .ua-c .ua-tt{flex:1 1 auto;min-width:0;min-height:48px}
html body #vUzmanlik #uzG .ua-c .ua-tt b{display:block;font-size:19px!important;line-height:1.25!important;font-weight:700;color:var(--k-d)!important;text-shadow:none!important}
html body #vUzmanlik #uzG .ua-c .ua-tt small{display:block;margin-top:6px;font-size:13.5px!important;line-height:1.45;color:var(--k-tx2)!important;opacity:1!important;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-shadow:none!important}
html body #vUzmanlik #uzG .ua-c .ua-x>i{position:static!important;flex:none;display:grid;place-items:center;width:34px!important;height:34px!important;border-radius:50%;border:1px solid rgba(18,54,95,.16)!important;background:none!important;color:var(--k-a)!important;font-style:normal;font-size:15px;transition:background .3s ease,color .3s ease,border-color .3s ease,transform .3s ease!important}
@media (hover:hover){
 html body #vUzmanlik #uzG .ua-c:hover{border-color:rgba(30,90,168,.22);box-shadow:0 18px 40px -22px rgba(18,54,95,.35)!important}
 html body #vUzmanlik #uzG .ua-c:hover>img{transform:scale(1.035)!important}
 html body #vUzmanlik #uzG .ua-c:hover .ua-x>i{background:var(--k-a)!important;border-color:var(--k-a)!important;color:#fff!important;transform:translateX(2px)}
}
html body #vUzmanlik #uzG .ua-c:focus-visible{outline:2px solid var(--k-a);outline-offset:3px}
@media (max-width:1000px){html body #vUzmanlik #uzG.uz-g{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
@media (max-width:600px){html body #vUzmanlik #uzG.uz-g{grid-template-columns:1fr!important;gap:20px!important}html body #vUzmanlik #uzG .ua-c .ua-tt small{white-space:normal}html body #vUzmanlik #uzG .ua-c>img{aspect-ratio:16/10}}
'''


def revize16(h):
    # 1) Ürünler bölümü beyaz zemin
    h = _r16('<section class="hs hp band tint" id="urunler"', '<section class="hs hp k16-hp" id="urunler"', h)
    # 2) Özel Üretim kutusu
    a, old, b = _cut(h, '<section class="hs pl" id="ozel-uretim"')
    h = a + _PL + b
    # 3) şerit: klonlar sayaçta sayılmaz, sayaç döngüde 01–09 arasında kalır, "ileri" hiç kapanmaz
    h = _r16("const cards=()=>[...g.querySelectorAll('.ua-c')],rtl=", "const cards=()=>[...g.querySelectorAll('.ua-c:not(.k16-cl)')],rtl=", h)
    h = _r16("const idx=()=>Math.max(0,Math.min(cards().length-1,Math.round(Math.abs(g.scrollLeft)/step())));",
             "const idx=()=>Math.round(Math.abs(g.scrollLeft)/step())%Math.max(1,cards().length);", h)
    h = _r16("$('#uaNext').disabled=Math.abs(g.scrollLeft)+g.clientWidth>=g.scrollWidth-4;", "$('#uaNext').disabled=false;", h)
    # 4) Bilim ve Üretim bloğu: ana sayfadan bilim.html girişine (hero'nun hemen altı)
    a, blok, b = _cut(h, '<section class="k15-bu" id="bilim-uretim"')
    h = a.rstrip() + '\n    ' + b.lstrip()
    blok = _r16('<img class="k15-bottle" src="{{BASE}}media/genis/hero-urun.webp" alt="" loading="lazy" decoding="async">',
                '<div class="k16-bottle"><img class="k15-bottle" src="{{BASE}}media/genis/hero-urun.webp" alt="" loading="lazy" decoding="async"></div>', blok)
    # Bilim sayfası: üstteki video hero kaldırıldı, Bilim ve Üretim bloğu sayfa girişi (h1) oldu
    blok = _r16('<h2 id="buH" class="k13-h2" data-t="k15_h"></h2>', '<h1 id="buH" class="k13-h2" data-t="k15_h"></h1>', blok)
    blok = _r16('class="k15-bottle" src="{{BASE}}media/genis/hero-urun.webp" alt="" loading="lazy"', 'class="k15-bottle" src="{{BASE}}media/genis/hero-urun.webp" alt="" fetchpriority="high"', blok)
    i = h.index('<div class="view" id="vBilim" hidden>') + len('<div class="view" id="vBilim" hidden>')
    i = h.index('<section class="pg', i)
    j = h.index('</section>', i) + len('</section>')
    h = h[:i] + blok + h[j:]
    # ana sayfa hücre: başlığın arkasında laboratuvar videosu
    h = _r16('<div class="k15-hv" aria-hidden="true">', _LAB + '<div class="k15-hv" aria-hidden="true">', h)
    # 5) Kurumsal: Vizyon / Misyon / Kalite sekmeleri
    a, old, b = _cut(h, '<section class="k12-sec k12-vmk" id="vizyon"')
    h = a + _VMK + b
    # JS
    h = _r16("/* Revize 3 · görsel odak noktası:", _R16_JS.lstrip('\n') + "/* Revize 3 · görsel odak noktası:", h)
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 16: stil bloğu sayısı')
    return h.replace('</style>', _R16_CSS + '</style>')
