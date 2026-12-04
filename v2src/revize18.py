# -*- coding: utf-8 -*-
"""Revize 18 (05.12.2026): müşteri dosyası 3 — docs/revize-18-musteri-3.md
1) ana sayfa hero'su 3 slayt (hücre · bilim ve portföy · premium kitler), her slaytın kendi metni ve butonu
2) ana sayfa Ürünler: yeni başlık, alt başlık, kısa metin; listede numara yerine nokta
3) ürün görsellerinde CSS 3D kutu (.box3d); ürün verisinde kutu / kutu3d alanları
4) İletişim menü kartında Regenyal fotoğrafı yerine Intrafarma binası
5) hücre: yönlendirme metni, Lipit Membran + Sitokinler etiketleri, yeni eksozom metni, 3 adım, otomatik anlatım
6) Pro giriş penceresi: başlık, iki paragraf, etiketler, 7 meslek, "Diğer" seçilince unvan alanı
Birebir eşleşme; eşleşmezse durur."""


def _r18(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 18: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


# ---------------------------------------------------------------- 1) hero
_V_MIKRO = ('<video class="vh-v" muted playsinline preload="none" poster="{{BASE}}media/video/hero-mikro-poster.webp" data-cap="v_cap3" data-lv="mikro" data-veil="koyu" '
            'data-src-m="{{BASE}}media/video/hero-mikro-dikey.mp4"><source src="{{BASE}}media/video/hero-mikro.mp4" type="video/mp4"></video>')
_V_SIR = ('<video class="vh-v" muted playsinline preload="none" poster="{{BASE}}media/video/lab-siringa-poster.webp" data-cap="v_cap2" data-lv="siringa" data-veil="acik">'
          '<source src="{{BASE}}media/video/lab-siringa.mp4" type="video/mp4"></video>')
_V_PREM = ('<video class="vh-v" muted playsinline preload="none" poster="{{BASE}}media/video/premium-poster.jpg" data-cap="v_cap5" data-lv="premium" data-copy="kit">'
           '<source src="{{BASE}}media/video/premium-loop.mp4" type="video/mp4"></video>')

_COPY = ('<div class="vh-copy k18-c" data-s="0"><h1 class="big" data-t="k18_s1_h"></h1><p class="lede" data-t="k18_s1_p"></p>'
         '<div class="btns"><a class="b-pri" href="#hucre" data-k18="hucre"><span data-t="k18_s1_cta"></span><span class="o"></span></a></div></div>\n'
         '      <div class="vh-copy k18-c" data-s="1" aria-hidden="true"><p class="big" data-t="k18_s2_h"></p><p class="lede" data-t="k18_s2_p"></p>'
         '<div class="btns"><a class="b-pri" href="urunler.html" tabindex="-1"><span data-t="k18_s2_cta"></span><span class="o"></span></a></div></div>\n'
         '      <div class="vh-copy vh-kit k18-c" data-s="2" aria-hidden="true"><p class="eyebrow" data-t="vk_ey"></p><p class="big vk-h" data-t="kb_slogan"></p>'
         '<p class="k18-alt" data-t="k18_s3_alt"></p><p class="k18-pr" data-t="k18_s3_pr"></p><p class="lede" data-t="k18_s3_p"></p>'
         '<div class="btns"><a class="b-pri" href="urunler.html?eksen=hyaluronik-asitler&amp;alt=kas-iskelet-sistemi" tabindex="-1"><span data-t="vk_cta"></span><span class="o"></span></a></div></div>\n')

# ---------------------------------------------------------------- 6) Pro giriş penceresi
_UNV = ('\n          <div class="k18-unv" id="k18UnvW"><div><label class="k18-unv-l" for="k18Unvan" data-t="k18_unv"></label>'
        '<input type="text" id="k18Unvan" name="unvan" autocomplete="organization-title" maxlength="80" tabindex="-1"></div></div>')

_R18_JS = r"""
/* ===== Revize 18 ===== */
/* 1 · hero: 3 slayt, her slaytın kendi metin bloğu (etkin videoya göre) */
{const vh=$('#vh');if(vh){const vs=[...vh.querySelectorAll('.vh-v')],C=[...vh.querySelectorAll('.vh-copy.k18-c')];
 const sync=()=>{const i=Math.max(0,vs.findIndex(v=>v.classList.contains('on')));vh.dataset.s=i;
  C.forEach(c=>{const on=+c.dataset.s===i;c.setAttribute('aria-hidden',String(!on));c.querySelectorAll('a').forEach(a=>{if(on)a.removeAttribute('tabindex');else a.setAttribute('tabindex','-1');});});};
 new MutationObserver(sync).observe(vh.querySelector('.vh-media'),{subtree:true,attributes:true,attributeFilter:['class']});sync();
 const b=vh.querySelector('[data-k18=hucre]');if(b)b.addEventListener('click',e=>{const s=$('#hucre');if(!s)return;e.preventDefault();
  s.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});
  setTimeout(()=>dispatchEvent(new CustomEvent('k18-hucre')),900);});}}
/* 2 · ana sayfa Ürünler: başlığın altında alt başlık */
{const h=$('#hpH');if(h&&!$('#urunler .k18-hp-alt')){const p=document.createElement('p');p.className='k18-hp-alt';p.dataset.t='k18_hp_alt';p.textContent=tr('k18_hp_alt');h.after(p);IF.onLang.push(()=>{p.textContent=tr('k18_hp_alt');});}}
/* 3 · ürün görsellerinde CSS 3D kutu. Veri: ürün.kutu (true/false), ürün.kutu3d (gerçek 3D render; doluysa kutu yerine o görsel).
   Varsayılan: adında "Kit" geçenler ve düz önden kutu fotoğrafı olanlar. */
{const KUTU=['regenflex-kit','arthroplus-kit','plusflex-kit','arthrys','arthrys-regain','regenflex-bio-plus','regenflex-starter','inartro','milliexo','moveura','hyalint'];
 const base=u=>String(u||'').split(/[?#]/)[0].split('/').pop().replace(/\.[a-z0-9]+$/i,'');
 let PM=null;const pmap=()=>{if(PM)return PM;PM={};((window.IFD&&IFD.PRODS)||[]).forEach(p=>{if(p&&p.img)PM[base(p.img)]=p;});return PM;};
 const isBox=p=>p.kutu!=null&&p.kutu!==''?!!p.kutu&&p.kutu!=='0'&&p.kutu!=='false':(/\bkit\b/i.test(p.n||'')||KUTU.includes(base(p.img)));
 const INFO={};
 const info=src=>INFO[src]||(INFO[src]=new Promise(res=>{const im=new Image();im.decoding='async';
  im.onload=()=>{try{const W=im.naturalWidth,H=im.naturalHeight,k=Math.min(1,360/Math.max(W,H)),w=Math.max(2,Math.round(W*k)),h=Math.max(2,Math.round(H*k));
   const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(im,0,0,w,h);const d=x.getImageData(0,0,w,h).data;
   let x0=w,y0=h,x1=-1,y1=-1;for(let y=0;y<h;y++)for(let i=0;i<w;i++)if(d[(y*w+i)*4+3]>60){if(i<x0)x0=i;if(i>x1)x1=i;if(y<y0)y0=y;if(y>y1)y1=y;}
   if(x1<x0||y1<y0)return res(null);
   const avg=(ax,ay,bx,by)=>{let r=0,g=0,b=0,n=0;for(let y=ay;y<=by;y++)for(let i=ax;i<=bx;i++){const q=(y*w+i)*4;if(d[q+3]>200){r+=d[q];g+=d[q+1];b+=d[q+2];n++;}}return n?[r/n,g/n,b/n]:[205,212,220];};
   const sw=Math.max(1,Math.round((x1-x0)*.04)),sh=Math.max(1,Math.round((y1-y0)*.05));
   res({A:W/H,bx:x0/w,by:y0/h,bw:(x1-x0+1)/w,bh:(y1-y0+1)/h,sd:avg(x1-sw,y0,x1,y1),tp:avg(x0,y0,x1,y0+sh)});}catch(e){res(null);}};
  im.onerror=()=>res(null);im.src=src;}));
 const rgb=(c,m,add)=>'rgb('+c.map(v=>Math.round(Math.min(255,v*m+add))).join(',')+')';
 const RO=window.ResizeObserver?new ResizeObserver(es=>es.forEach(e=>{const f=e.target.__b3;if(f)f();})):null;
 const make=(img,I)=>{const par=img.parentElement;if(!par)return;if(getComputedStyle(par).position==='static')par.style.position='relative';
  let bx=par.querySelector(':scope>.box3d');if(!bx){bx=document.createElement('span');bx.className='box3d';bx.setAttribute('aria-hidden','true');bx.innerHTML='<span class="b3-r"><span class="b3-t"></span><span class="b3-s"></span><span class="b3-f"></span></span>';par.appendChild(bx);}
  const f=bx.querySelector('.b3-f'),src=img.currentSrc||img.src;
  f.style.backgroundImage='url("'+src.replace(/"/g,'%22')+'")';
  f.style.backgroundSize=(100/I.bw)+'% '+(100/I.bh)+'%';
  f.style.backgroundPosition=(I.bw<1?I.bx/(1-I.bw)*100:0)+'% '+(I.bh<1?I.by/(1-I.bh)*100:0)+'%';
  bx.style.setProperty('--sc',rgb(I.sd,.82,0));bx.style.setProperty('--tc',rgb(I.tp,.75,64));
  img.classList.add('b3-src');par.classList.add('b3-on');
  const place=()=>{if(!img.isConnected)return;const cs=getComputedStyle(img),num=v=>parseFloat(v)||0;
   const pl=num(cs.paddingLeft),pr=num(cs.paddingRight),pt=num(cs.paddingTop),pb=num(cs.paddingBottom);
   const cw=img.offsetWidth-pl-pr,ch=img.offsetHeight-pt-pb;if(cw<4||ch<4){bx.style.display='none';return;}bx.style.display='';
   let dw=cw,dh=ch;if(cs.objectFit!=='fill'){if(cw/ch>I.A){dh=ch;dw=ch*I.A;}else{dw=cw;dh=cw/I.A;}}
   const op=cs.objectPosition.split(' ').map(v=>/%$/.test(v)?parseFloat(v)/100:.5);
   const ox=(cw-dw)*(op[0]==null?.5:op[0]),oy=(ch-dh)*(op[1]==null?.5:op[1]);
   const W=dw*I.bw*.86,H=dh*I.bh*.86;
   const L=img.offsetLeft+pl+ox+dw*I.bx+dw*I.bw*.06,T=img.offsetTop+pt+oy+dh*I.by+dh*I.bh*.08;
   Object.assign(bx.style,{left:L+'px',top:T+'px',width:W+'px',height:H+'px'});bx.style.setProperty('--d',Math.round(Math.min(W,H*1.6)*.22)+'px');};
  img.__b3=place;place();if(RO&&!img.__b3o){img.__b3o=1;RO.observe(img);}};
 const scan=()=>{const M=pmap();
  $$('.uc-art>img.uc-ci,.uc-vis>img,.kb-c>img,.mg-im>img').forEach(img=>{if(img.dataset.b3==='1'&&img.parentElement.querySelector(':scope>.box3d'))return;
   const p=M[base(img.getAttribute('src'))];if(!p)return;img.dataset.b3='1';
   if(p.kutu3d){if(img.getAttribute('src')!==p.kutu3d)img.src=p.kutu3d;return;}
   if(!isBox(p))return;
   const go=()=>info(img.getAttribute('src')).then(I=>{if(I)make(img,I);});
   if(img.complete&&img.naturalWidth)go();else img.addEventListener('load',go,{once:true});});};
 let q=0;new MutationObserver(()=>{if(!q){q=1;requestAnimationFrame(()=>{q=0;scan();});}}).observe(document.body,{childList:true,subtree:true});
 scan();addEventListener('resize',()=>$$('img.b3-src').forEach(i=>i.__b3&&i.__b3()));}
/* 5 · hücre: yönlendirme, 3 adım, otomatik anlatım (hücreden kopan eksozom → büyüteç ve bilgi kartı → alıcı hücre) */
{const sec=$('#hucre'),st=$('#stage'),cw=sec&&sec.querySelector('.cw');
 if(sec&&st&&cw){const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const IC=['<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 4.5v-2M4.6 6.1 3.2 4.7M3 10.5H1M13.4 6.1l1.4-1.4"/><path d="m9 9 11 4.2-4.6 1.6 3.8 3.8-1.8 1.8-3.8-3.8L12 21.2z"/></svg>',
   '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5M10.5 7.5v6M7.5 10.5h6"/></svg>',
   '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="5.5" cy="12" r="3.5"/><circle cx="18.5" cy="12" r="3.5"/><path d="M9 12h6"/><circle cx="12" cy="12" r="1.2"/></svg>'];
  const S=document.createElement('ol');S.className='k18-steps';S.setAttribute('aria-label',tr('c_ey')||'');
  S.innerHTML=[1,2,3].map(i=>'<li><span class="k18-si">'+IC[i-1]+'</span><span class="k18-sx"><small data-t="k18_c'+i+'_e"></small><b data-t="k18_c'+i+'_h"></b><span data-t="k18_c'+i+'_p"></span></span></li>').join('');
  cw.after(S);
  const txt=()=>S.querySelectorAll('[data-t]').forEach(e=>{e.textContent=tr(e.dataset.t);});txt();IF.onLang.push(txt);
  const step=i=>S.querySelectorAll('li').forEach((l,k)=>l.classList.toggle('on',k===i));
  if(RM)S.classList.add('k18-all');
  /* alıcı hücre ve yolculuk eden eksozom (DOM katmanı) */
  const R=document.createElement('div');R.className='k18-rx';R.setAttribute('aria-hidden','true');R.innerHTML='<i class="k18-rc"><i class="k18-rw"></i></i><i class="k18-bb"></i>';st.appendChild(R);
  const bb=R.querySelector('.k18-bb'),rc=R.querySelector('.k18-rc');
  const C3=()=>window.IF&&IF.c3,pub=()=>IF.mode==='public'&&!IF.overlay&&!document.documentElement.classList.contains('stage-full');
  const receive=()=>{if(RM)return;const W=st.clientWidth,H=st.clientHeight,desk=W>=760,c=IF.cell&&IF.cell.x?IF.cell:{x:W*.5,y:H*.5};
   const r0=Math.min(W,H)*(desk?.13:.16),sx=c.x+Math.min(W,H)*.2,sy=c.y-Math.min(W,H)*.06,tx=desk?W*.86:W*.78,ty=desk?H*.66:H*.8;
   rc.style.cssText='left:'+tx+'px;top:'+ty+'px;width:'+(r0*2)+'px;height:'+(r0*2)+'px';
   bb.style.cssText='left:'+sx+'px;top:'+sy+'px;--tx:'+(tx-sx-r0*.55)+'px;--ty:'+(ty-sy)+'px';
   R.classList.remove('go','hit');void R.offsetWidth;R.classList.add('on','go');
   T.push(setTimeout(()=>R.classList.add('hit'),2500),setTimeout(()=>R.classList.remove('go'),3200),setTimeout(()=>R.classList.remove('on','hit'),4200));};
  let T=[],auto=false,vis=false,idle=0,armed=true,lastN=0,lastF=0,shown=false;
  const clear=()=>{T.forEach(clearTimeout);T=[];};
  const stopAuto=()=>{if(!auto)return;auto=false;clear();R.classList.remove('on','go','hit');st.classList.remove('k18-auto');};
  const run=()=>{if(!auto)return;const c=C3();if(!c)return stopAuto();
   step(0);c.close();c.emit();
   T.push(setTimeout(()=>{if(!auto)return;step(1);c.open();},3000),
    setTimeout(()=>{if(!auto)return;c.close();step(2);receive();},9000),
    setTimeout(()=>{if(auto)run();},14000));};
  const startAuto=()=>{if(auto||!pub()||!C3())return;if(RM){if(!shown){shown=true;const c=C3();c.emit();setTimeout(()=>c.open(),1200);}return;}
   auto=true;armed=false;idle=0;st.classList.add('k18-auto');run();};
  st.addEventListener('pointerdown',()=>{idle=0;armed=true;if(auto)stopAuto();},true);
  addEventListener('keydown',e=>{if(e.key==='Escape')idle=0;});
  addEventListener('k18-hucre',()=>{idle=0;stopAuto();if(C3())return startAuto();
   const pb=sec.querySelector('.cell-poster button');if(pb)pb.click();let k=0;const w=setInterval(()=>{if(C3()||++k>40){clearInterval(w);if(C3())setTimeout(startAuto,600);}},200);});
  new IntersectionObserver(es=>{vis=es[0].intersectionRatio>=.5;if(!vis)stopAuto();},{threshold:[0,.5,1]}).observe(st);
  /* el ile kullanımda adımlar: eksozom salındı → 1, büyüteç açıldı → 2, büyüteç kapandı → 3 + alıcı hücre */
  setInterval(()=>{const c=C3();if(!c)return;const f=c.info();
   if(!auto){if(f.n>lastN&&!f.focus)step(0);if(f.focus&&!lastF)step(1);if(!f.focus&&lastF){step(2);if(vis&&pub())receive();}}
   lastN=f.n;lastF=f.focus;
   if(auto||!vis||document.hidden||!pub())return;idle+=300;
   if(idle>=(armed&&!f.acted?6000:20000))startAuto();},300);}}
/* 6 · Pro giriş penceresi: "Diğer Sağlık Profesyoneli" seçilince unvan alanı açılır (zorunlu) */
{const W=$('#k18UnvW'),I=$('#k18Unvan');if(W&&I){const lab=W.querySelector('label');
 const upd=()=>{const c=$('#gForm input[name=prof]:checked'),on=!!(c&&c.value==='p7');W.classList.toggle('on',on);I.required=on;I.tabIndex=on?0:-1;W.setAttribute('aria-hidden',String(!on));if(on)setTimeout(()=>I.focus({preventScroll:true}),260);};
 $$('#gForm input[name=prof]').forEach(r=>r.addEventListener('change',upd));I.addEventListener('input',()=>{$('#gErr').textContent='';});
 const ph=()=>{I.placeholder=tr('k18_unv');lab.textContent=tr('k18_unv');};ph();IF.onLang.push(ph);upd();}}
"""

_R18_CSS = r'''
/* ===================== Revize 18 ===================== */
/* 1 · hero: 3 slayt */
html body .vh .vh-copy.k18-c{display:none!important}
html body .vh[data-s="0"] .vh-copy.k18-c[data-s="0"],html body .vh[data-s="1"] .vh-copy.k18-c[data-s="1"],html body .vh[data-s="2"] .vh-copy.k18-c[data-s="2"]{display:block!important;animation:vkIn .7s ease both}
html body .vh .vh-copy.k18-c .big{max-width:15ch}
html body .vh .vh-copy.k18-c[data-s="0"] .big,html body .vh .vh-copy.k18-c[data-s="1"] .big{max-width:19ch;font-size:clamp(34px,4.4vw,60px);line-height:1.06}
html body .vh .vh-copy.k18-c .lede{max-width:560px}
html body .vh[data-veil=acik] .vh-veil{background:linear-gradient(90deg,rgba(255,255,255,.88),rgba(255,255,255,0) 58%)!important}
html body .vh .vh-kit .k18-alt{margin:12px 0 0;font:600 clamp(17px,1.5vw,21px)/1.35 var(--f-d);color:#fff}
html body .vh .vh-kit .k18-pr{margin:12px 0 0;font:700 14px/1.4 var(--f-b);letter-spacing:.02em;color:var(--k-aq)}
html body .vh .vh-kit .k18-pr+.lede{margin-top:10px!important}
@media (max-width:760px){html body .vh[data-veil=acik] .vh-veil{background:linear-gradient(0deg,rgba(255,255,255,.92) 0%,rgba(255,255,255,.66) 46%,rgba(255,255,255,0) 74%)!important}
 html body .vh .vh-copy.k18-c[data-s="0"] .big,html body .vh .vh-copy.k18-c[data-s="1"] .big{font-size:32px}}
@media (prefers-reduced-motion:reduce){html body .vh .vh-copy.k18-c{animation:none!important}}
/* 2 · ana sayfa Ürünler */
html body #urunler .k18-hp-alt{margin:10px 0 0;font:600 20px/1.3 var(--f-d);color:var(--k-a)}
html body #urunler .hp-l li a i{font-size:0!important;width:8px;height:8px;border-radius:50%;background:var(--k-aq)!important;color:transparent!important;align-self:center;justify-self:start;padding:0!important;min-width:0}
/* 3 · CSS 3D kutu */
html body img.b3-src.b3-src{visibility:hidden!important}
html body .box3d.box3d,html body .box3d.box3d :is(.b3-r,.b3-f,.b3-s,.b3-t){position:absolute!important;display:block!important;opacity:1!important;visibility:visible!important;margin:0!important;padding:0!important;font-size:0!important}
.box3d{position:absolute;z-index:2;pointer-events:none;perspective:1200px;-webkit-box-reflect:below 3px linear-gradient(transparent 72%,rgba(255,255,255,.25))}
.box3d .b3-r{position:absolute;inset:0;transform-style:preserve-3d;transform:rotateY(-22deg) rotateX(-6deg);transition:transform .5s cubic-bezier(.2,.7,.2,1)}
:is(.uc-c,.kb-c,.mg-c,.uc-vis):is(:hover,:focus-visible) .box3d .b3-r{transform:rotateY(-10deg) rotateX(-6deg)}
.box3d .b3-f{position:absolute;inset:0;background-repeat:no-repeat;transform:translateZ(.5px)}
.box3d .b3-s{position:absolute;top:0;left:100%;width:var(--d,20px);height:100%;transform-origin:0 50%;transform:rotateY(90deg);background:linear-gradient(90deg,rgba(0,0,0,.04),rgba(0,0,0,.2)),var(--sc,#8193a8)}
.box3d .b3-t{position:absolute;left:0;bottom:100%;width:100%;height:var(--d,20px);transform-origin:50% 100%;transform:rotateX(90deg);background:linear-gradient(0deg,rgba(255,255,255,.05),rgba(255,255,255,.35)),var(--tc,#e8eef4)}
[dir=rtl] .box3d .b3-r{transform:rotateY(22deg) rotateX(-6deg)}
[dir=rtl] .box3d .b3-s{left:auto;right:100%;transform-origin:100% 50%;transform:rotateY(-90deg)}
@media (prefers-reduced-motion:reduce){.box3d .b3-r{transition:none}}
/* 4 · İletişim menü kartı: Intrafarma binası */
html body .mg-im img[src*="intrafarma-bina"]{object-position:40% 40%!important;object-fit:cover!important}
/* 5 · hücre: yönlendirme (kutusuz), 3 adım, alıcı hücre */
html body #hucre .cell-tip{background:none!important;border:0!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;padding:6px 0!important;gap:10px!important;color:#fff!important;font-size:15px!important;font-weight:500}
html body #hucre .cell-tip>i{display:none!important}
html body #hucre .cell-tip svg{flex:none;width:26px;height:26px;fill:none;stroke:var(--k-aq);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
html body #hucre .cell-tip .k18-wv{animation:k18wv 1.8s ease-out infinite;transform-origin:9px 9px}
@keyframes k18wv{0%{opacity:0;transform:scale(.6)}30%{opacity:1}100%{opacity:0;transform:scale(1.25)}}
.k18-steps{list-style:none;margin:22px auto 0;padding:0;max-width:1180px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;position:relative;z-index:2}
.k18-steps li{display:flex;gap:14px;align-items:flex-start;padding:18px 20px;border-radius:18px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);opacity:.5;transition:opacity .45s,background .45s,border-color .45s}
.k18-steps li.on,.k18-steps.k18-all li{opacity:1;background:rgba(255,255,255,.12);border-color:rgba(76,189,180,.55)}
.k18-si{flex:none;width:40px;height:40px;border-radius:12px;display:grid;place-items:center;background:rgba(76,189,180,.16);transition:background .45s}
.k18-steps li.on .k18-si{background:var(--k-aq)}
.k18-si svg{width:22px;height:22px;fill:none;stroke:var(--k-aq);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;transition:stroke .45s}
.k18-steps li.on .k18-si svg{stroke:var(--k-dd)}
.k18-sx{display:flex;flex-direction:column;gap:4px;min-width:0}
.k18-sx small{font:600 11px/1.3 var(--f-m);letter-spacing:.08em;text-transform:uppercase;color:var(--k-aq)}
.k18-sx b{font:700 16px/1.3 var(--f-d);color:#fff}
.k18-sx>span{font-size:14px;line-height:1.5;color:rgba(255,255,255,.78)}
@media (max-width:860px){.k18-steps{grid-template-columns:1fr;gap:10px;margin-top:16px}.k18-steps li{padding:14px 16px}}
.k18-rx{position:absolute;inset:0;pointer-events:none;z-index:3;opacity:0;transition:opacity .5s}
.k18-rx.on{opacity:1}
.k18-rc{position:absolute;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(circle at 38% 34%,rgba(255,255,255,.5),rgba(150,220,214,.28) 42%,rgba(76,189,180,.12) 70%,rgba(76,189,180,.04));border:1.5px solid rgba(200,245,240,.55);box-shadow:inset 0 0 30px rgba(76,189,180,.3),0 0 40px rgba(76,189,180,.15)}
.k18-rw{position:absolute;inset:-2px;border-radius:50%;border:2px solid rgba(76,189,180,.9);opacity:0}
.k18-rx.hit .k18-rw{animation:k18hit 1.4s ease-out}
.k18-rx.hit .k18-rc{box-shadow:inset 0 0 40px rgba(76,189,180,.55),0 0 60px rgba(76,189,180,.45);transition:box-shadow .6s}
@keyframes k18hit{0%{opacity:.95;transform:scale(1)}100%{opacity:0;transform:scale(1.7)}}
.k18-bb{position:absolute;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;background:radial-gradient(circle at 35% 32%,#fff,rgba(220,240,255,.75) 35%,rgba(150,200,230,.35) 70%,rgba(255,255,255,.15));border:1px solid rgba(255,255,255,.8);box-shadow:0 0 18px rgba(255,255,255,.4);opacity:0}
.k18-rx.go .k18-bb{animation:k18go 2.7s cubic-bezier(.45,.05,.3,1) forwards}
@keyframes k18go{0%{opacity:0;transform:translate(0,0) scale(.6)}12%{opacity:1}80%{opacity:1;transform:translate(var(--tx),var(--ty)) scale(1)}100%{opacity:0;transform:translate(calc(var(--tx) + 14px),var(--ty)) scale(.3)}}
/* eksozom bilgi kartı: buzlu cam, 5 etiket hapı */
html body #stage .x-info{background:rgba(255,255,255,.88)!important;-webkit-backdrop-filter:blur(14px)!important;backdrop-filter:blur(14px)!important;border-radius:18px!important;color:var(--k-tx)!important;border:1px solid rgba(255,255,255,.9)!important;box-shadow:0 18px 40px rgba(8,22,36,.25)!important}
html body #stage .x-info h3{color:var(--k-d)!important}
html body #stage .x-info .x-t{color:var(--k-tx)!important;font-size:14px!important;line-height:1.55!important}
html body #stage .x-info .x-size{color:var(--k-t2)!important}
html body #stage .x-info .x-cargo{display:flex!important;flex-wrap:wrap!important;gap:6px!important;padding:0!important;margin:10px 0 0!important;list-style:none!important}
html body #stage .x-info .x-cargo li{margin:0!important;padding:5px 10px!important;border-radius:999px!important;background:var(--k-ice)!important;color:var(--k-d)!important;font:600 12px/1.2 var(--f-b)!important;border:0!important}
html body #stage .x-info .x-cargo li::before{display:none!important}
html body #stage .x-info::before{content:"";position:absolute;left:50%;top:-22px;width:1px;height:22px;background:rgba(255,255,255,.7)}
@media (max-width:759px){html body #stage .x-info{left:16px!important;right:16px!important;width:auto!important;max-width:none!important}html body #stage .x-info .x-t{font-size:14px!important}html body #stage .x-info::before{display:none}}
/* 6 · Pro giriş penceresi */
.k18-unv{display:grid;grid-template-rows:0fr;transition:grid-template-rows .25s ease,opacity .25s;opacity:0;margin-top:0}
.k18-unv>div{overflow:hidden}
.k18-unv.on{grid-template-rows:1fr;opacity:1;margin-top:12px}
.k18-unv-l{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.k18-unv input{width:100%;box-sizing:border-box;height:44px;padding:0 14px;border-radius:12px;border:1.5px solid #C5D3E2;background:#fff;font:500 15px var(--f-b);color:var(--k-d)}
.k18-unv input:focus{outline:0;border-color:var(--k-a);box-shadow:0 0 0 4px rgba(30,90,168,.14)}
html body .gate .g-body+.g-body{margin-top:-6px}
'''


def revize18(h):
    # 1) hero: 3 slayt (hücre · bilim ve portföy · premium kitler)
    a = h.index('<div class="vh-media" aria-hidden="true">') + len('<div class="vh-media" aria-hidden="true">')
    b = h.index('</div>', a)
    old = h[a:b]
    for v in (_V_MIKRO, _V_SIR, _V_PREM):
        if old.count(v) != 1:
            raise SystemExit('REVİZE 18: hero videosu bulunamadı: ' + v[:80])
    h = h[:a] + '\n        ' + _V_MIKRO.replace('class="vh-v"', 'class="vh-v on"', 1) + '\n        ' + _V_SIR + '\n        ' + _V_PREM + '\n      ' + h[b:]
    a = h.index('      <div class="vh-copy">\n')
    b = h.index('<p class="vh-cap"', a)
    blk = h[a:b]
    if 'vh-kit' not in blk or blk.count('<div class="vh-copy') != 2:
        raise SystemExit('REVİZE 18: hero metin blokları')
    h = h[:a] + '      ' + _COPY + '      ' + h[b:]
    h = _r18('<section class="vh" id="vh" aria-roledescription', '<section class="vh" id="vh" data-s="0" aria-roledescription', h)
    h = _r18('<b id="vhNum">01 / 06</b>', '<b id="vhNum">01 / 03</b>', h)
    # Revize 7'nin tek "kit" metin değişimi devre dışı (her slaytın kendi bloğu var)
    h = _r18("if(vh&&K&&M){const sync=()=>{const v=vh.querySelector('.vh-v.on'),on=!!(v&&v.dataset.copy==='kit');",
             "if(0&&vh&&K&&M){const sync=()=>{const v=vh.querySelector('.vh-v.on'),on=!!(v&&v.dataset.copy==='kit');", h)
    # 3) ürün verisi: kutu / kutu3d alanları (WordPress)
    h = _r18("img:p.img||'',", "img:p.img||'',kutu:p.kutu,kutu3d:p.kutu3d||'',", h)
    # 4) İletişim menü kartı: Intrafarma binası (WordPress: IF_CMS.orn.menu.iletisim ile değiştirilebilir)
    h = _r18("iletisim:'genis/regenyal-equipe.webp'}", "iletisim:'genis/intrafarma-bina-1200.webp'}", h)
    # 5) hücre: yönlendirme metni ve imleç / dokunma ikonu
    h = _r18("b.innerHTML='<i aria-hidden=\"true\"></i><span></span>';b.lastChild.textContent=tr(touch?'ct_tip_t':'ct_tip');",
             "b.innerHTML=(touch?'<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M9 11V5.5a1.5 1.5 0 0 1 3 0V11m0-1.5a1.5 1.5 0 0 1 3 0V12m0-1a1.5 1.5 0 0 1 3 0v4.5a6 6 0 0 1-6 6h-.6a6 6 0 0 1-4.9-2.5L4.3 15a1.5 1.5 0 0 1 2.4-1.8L9 15.5\"/><path class=\"k18-wv\" d=\"M5.6 4.6a5 5 0 0 1 6.8-1.3\"/></svg>'"
             ":'<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"m9 9 11 4.2-4.6 1.6 3.8 3.8-1.8 1.8-3.8-3.8L12 21.2z\"/><path class=\"k18-wv\" d=\"M9 4.5v-2M4.6 6.1 3.2 4.7M3 10.5H1M13.4 6.1l1.4-1.4\"/></svg>')+'<span></span>';b.lastChild.textContent=tr('k18_tip');", h)
    # revize 15'in 8 sn sonra açılan yan paneli kalkar (yerini otomatik anlatım alır)
    h = _r18("idle+=500;if(idle>=8000)start();", "idle+=500;", h)
    # eksozom: 5. etiket (Sitokinler, sol alt), 5 etiket hapı, bilgi kartı 320 px
    h = _r18("const lns=[0,1,2,3].map(()=>mk('polyline'", "const lns=[0,1,2,3,4].map(()=>mk('polyline'", h)
    h = _r18("sqs=[0,1,2,3].map(()=>mk('rect'", "sqs=[0,1,2,3,4].map(()=>mk('rect'", h)
    h = _r18("const XLB=[0,1,2,3].map(i=>{const d=document.createElement('div');d.className='x-lbl'+(i<2?' l':'');",
             "const XLB=[0,1,2,3,4].map(i=>{const d=document.createElement('div');d.className='x-lbl'+(i<2||i>3?' l':'');", h)
    h = _r18('<ul class="x-cargo"><li></li><li></li><li></li><li></li></ul>', '<ul class="x-cargo"><li></li><li></li><li></li><li></li><li></li></ul>', h)
    h = _r18("ys=[cy-d*.28,cy+d*.26,cy-d*.26,cy+d*.28];", "ys=[cy-d*.28,cy+d*.22,cy-d*.26,cy+d*.28,cy+d*.5];", h)
    h = _r18("XLB.forEach((el,i)=>{const l=i<2;", "XLB.forEach((el,i)=>{const l=i<2||i>3;", h)
    h = _r18("LX.add(g);if(!i)XANCH[3]=g;});}", "LX.add(g);if(!i)XANCH[3]=g;});{const a=new THREE.Object3D();a.position.set(-.36,-.5,.24);LX.add(a);XANCH[4]=a;}}", h)
    h = _r18("const iw=Math.min(420,Math.round(W*.36));", "const iw=Math.min(320,Math.round(W*.36));", h)
    # 6) Pro giriş penceresi: ikinci paragraf, 7 meslek (yeni anahtarlar), "Diğer" için unvan alanı, doğrulama
    h = _r18('<p class="g-body" data-t="g_body"></p>', '<p class="g-body" data-t="g_body"></p>\n        <p class="g-body" data-t="k18_g_body2"></p>', h)
    for i in range(1, 8):
        h = _r18('<input type="radio" name="prof" value="p%d"><span data-t="p%d"></span>' % (i, i),
                 '<input type="radio" name="prof" value="p%d"><span data-t="k18_p%d"></span>' % (i, i), h)
    h = _r18('<label class="chipr"><input type="radio" name="prof" value="p7"><span data-t="k18_p7"></span></label>\n          </div>',
             '<label class="chipr"><input type="radio" name="prof" value="p7"><span data-t="k18_p7"></span></label>\n          </div>' + _UNV, h)
    h = _r18("const prof=IF.tr(c?c.value:'p1');",
             "const uv=document.getElementById('k18Unvan'),prof=(c&&c.value==='p7'&&uv&&uv.value.trim())||IF.tr('k18_'+(c?c.value:'p1'));", h)
    h = _r18("if(!$('#gDecl').checked){$('#gErr').textContent=IF.tr('e_decl');return;}",
             "{const c=$('#gForm input[name=prof]:checked'),uv=$('#k18Unvan');if(c&&c.value==='p7'&&uv&&!uv.value.trim()){$('#gErr').textContent=IF.tr('k18_e_unv');uv.focus();return;}}"
             "if(!$('#gDecl').checked){$('#gErr').textContent=IF.tr('e_decl');return;}", h)
    # JS + CSS
    h = _r18("/* Revize 3 · görsel odak noktası:", _R18_JS.lstrip('\n') + "/* Revize 3 · görsel odak noktası:", h)
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 18: stil bloğu sayısı')
    return h.replace('</style>', _R18_CSS + '</style>')
