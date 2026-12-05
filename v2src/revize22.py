# -*- coding: utf-8 -*-
"""Revize 22 (05.12.2026): hücre bölümü, Kurumsal film ve iş birlikleri, Klinik Alanlar, soru-cevap — docs/revize-22-hucre-kurumsal-sss.md
1a) hücre başlığı kartsız, iki sütun (1180), hafif degrade perde; #uzmanlik alt boşluğu (beyaz bant) kısaldı
1b) "Dokun" dairesi ve "Hücreye tıklayın" hapı kalktı
1c) "Eksozom salgılat": hikâye bir kez oynar (kopma → açılır pencere; pencere kapanınca alıcı hücre). Pencere kendiliğinden kapanmaz
1d) kurumsal sahnede WebGL zemini saydam (alfa), kutu zemini %15; Pro'da ve geçişte zemin eskisi gibi opak
1f) sahne küçük (max 560 / 62vh, mobil 420), çerçevesiz, kenarda yumuşak maske; renk doygunluğu −%35, palete yakın tonlar,
    parlama −%40, yüzen baloncuklar yarı sayıda / max 48 px / %60; hareket %30 yavaş. Hepsi Pro'ya geçişte (ct) özgün değerlere döner
1e) 3 adım kartı hep tam opak; aktif kart aqua kenar + dolu ikon; eyebrow min-height
2a) Tanıtım filmi iki sütun: sessiz döngü önizleme + ▶ / "Filmi İzleyin"
2b) Global İş Birliklerimiz: 3 satır, dönüşümlü kayan ince şerit
3)  Klinik Alanlar: 3×3 kuralı kalktı, 5 + 4 (≈200 px kart), tablet 3, telefon 2
4)  Soru-cevap: Bilim düzeni ortak (Bilim, Klinik alan sayfaları, Kurumsal). Pro'ya dokunulmaz
5)  Pro Genel bakış "Eksozom nedir?": sola hizalı buzlu kart, hücreye binmez (gerekirse hücre biraz küçülür / yukarı kayar)
Birebir eşleşme; eşleşmezse durur."""
import re as _re22


def _r22(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 22: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


# ---------------------------------------------------------------- hücre motoru (cell3, modül içi)
_K22_CELL = r"""
/* ===== Revize 22 · kurumsal sahne daha klinik: doygunluk −%35, palete yakın tonlar, parlama −%40, yüzen baloncuklar yarıya,
   hareket %30 yavaş. k = 1 − ct: genel sitede 1, Pro'da 0 (özgün değerler). ===== */
const K22=(()=>{const U={value:1},mats=new Set(),O=new Map();let k=1,lk=-1;
 const add=m=>{if(m&&m.isMeshStandardMaterial)mats.add(m);};
 /* yüzen baloncuklar: kendi (saydamlaşabilen) malzemeleri, yarısı genel sitede gizli */
 const FM=[];exo.forEach((e,i)=>{e.k22h=i%2===1;e.m.traverse(x=>{if(!x.isMesh)return;const o=x.material,c=o.clone();c.onBeforeCompile=o.onBeforeCompile;c.customProgramCacheKey=o.customProgramCacheKey;c.transparent=true;x.material=c;FM.push(c);});});
 [A.g,B.g,lensScene].forEach(o=>o.traverse(x=>{if(x.material)[].concat(x.material).forEach(add);}));
 add(exoMat);cargoMats.forEach(add);FM.forEach(add);
 const PAL=[[h=>h>.83||h<.05,'#D9A3B0'],[h=>h>=.05&&h<.17,'#E6D3A0'],[h=>h>=.45&&h<.7,'#5E8FC8'],[h=>h>=.7&&h<=.83,'#8FA6D6']];
 const hsl={};
 mats.forEach(m=>{const o={cc:m.clearcoat,env:m.envMapIntensity,sp:m.specularIntensity,sh:m.sheen,r:m.roughness,ir:m.iridescence,c:m.color.clone(),pc:null};
  m.color.getHSL(hsl);if(hsl.s>.15&&hsl.l<.92){const t=PAL.find(p=>p[0](hsl.h));if(t)o.pc=m.color.clone().lerp(new THREE.Color(t[1]),.55);}
  O.set(m,o);
  const pb=m.onBeforeCompile,ck=m.customProgramCacheKey();
  m.onBeforeCompile=function(sh,r){if(pb)pb.call(this,sh,r);sh.uniforms.uK22=U;
   sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\nuniform float uK22;')
    .replace('#include <opaque_fragment>','{float l22=dot(outgoingLight,vec3(.2126,.7152,.0722));outgoingLight=mix(outgoingLight,vec3(l22),.15*uK22);}\n#include <opaque_fragment>');};
  m.customProgramCacheKey=()=>'k22|'+ck;m.needsUpdate=true;});
 const L0={rim:rim.intensity,inner:innerL.intensity,key:key.intensity};
 let last=null,acc=0;
 return {
  time:raw=>{if(last===null)last=raw;let d=raw-last;last=raw;if(d<0)d=0;acc+=d*(IF.mode==='public'?.7:1);return acc;},
  upd:ct=>{k=1-ct;U.value=k;MU.uGlow.value*=1-.2*k;dustMat.uniforms.uA.value=(1-ct)*(1-.4*k);
   if(Math.abs(k-lk)<.001)return;lk=k;const q=1-.15*k;
   O.forEach((o,m)=>{if(o.cc)m.clearcoat=o.cc*q;if(o.sh)m.sheen=o.sh*q;if(o.ir)m.iridescence=o.ir*q;m.envMapIntensity=o.env*q;if(o.sp!=null)m.specularIntensity=o.sp*q;m.roughness=Math.min(1,o.r+.05*k);
    if(o.pc)m.color.copy(o.c).lerp(o.pc,k);});
   FM.forEach(m=>{m.opacity=1-.4*k;m.depthWrite=k<.5;});
   rim.intensity=L0.rim*q;innerL.intensity=L0.inner*q;key.intensity=L0.key*(1+.15*k);renderer.toneMappingExposure=1+.15*k;},
  exo:()=>{exo.forEach(e=>{e.m.visible=!(e.k22h&&k>.5);if(k<=0)return;const mx=24*vh/Math.max(1,H)*(cam.position.z-e.z)/cam.position.z,s=e.m.scale.x;if(s>mx)e.m.scale.setScalar(s+(mx-s)*k);});}};})();
"""


def _cell(h):
    # 1d) saydam WebGL zemini: kanvas alfa, arka plan alfası (genel site: 0, Pro/geçiş: 1), kopya katmanı ön-çarpımlı alfa
    h = _r22("new THREE.WebGLRenderer({canvas,antialias:true,alpha:false,powerPreference:'high-performance'})",
             "new THREE.WebGLRenderer({canvas,antialias:true,alpha:true,powerPreference:'high-performance'})", h)
    h = _r22("uFlash:{value:0},uFC:{value:new THREE.Vector2(-999,-999)}}", "uFlash:{value:0},uFC:{value:new THREE.Vector2(-999,-999)},uPA:{value:1},uCR:{value:0}}", h)
    h = _r22("uniform float uFlash;uniform vec2 uFC;", "uniform float uFlash;uniform vec2 uFC;uniform float uPA;uniform float uCR;", h)
    h = _r22("gl_FragColor=vec4(pow(max(col,0.0),vec3(2.2)),1.0);",
             "gl_FragColor=vec4(pow(max(col,0.0),vec3(2.2)),clamp(max(mix(uPA,1.0,m),uCR>0.0?smoothstep(uCR*1.01,uCR*0.985,distance(px,uCell)):0.0)+edge+uFlash*0.5,0.0,1.0));", h)
    h = _r22("void main(){vec3 c=texture2D(tBg,gl_FragCoord.xy/uRes).rgb;c+=(hh(gl_FragCoord.xy+fract(uTime))-0.5)*0.006;gl_FragColor=vec4(c,1.0);\n #include <colorspace_fragment>\n }",
             "void main(){vec4 t4=texture2D(tBg,gl_FragCoord.xy/uRes);vec3 c=t4.rgb;c+=(hh(gl_FragCoord.xy+fract(uTime))-0.5)*0.006;gl_FragColor=vec4(c,t4.a);\n #include <colorspace_fragment>\n gl_FragColor.rgb*=gl_FragColor.a;\n }", h)
    h = _r22(" bgMat.uniforms.uPro.value=IF.mode==='pro'?1:0;",
             " bgMat.uniforms.uPro.value=IF.mode==='pro'?1:0;bgMat.uniforms.uPA.value=(IF.mode==='public'&&!document.documentElement.classList.contains('stage-full'))?0:1;", h)
    # 1d) hücrenin içi (organeller) her zaman %100 opak: hücre diski içinde zemin alfası 1
    h = _r22("bgMat.uniforms.uCell.value.set(sc.x*pr,(H-sc.y)*pr);", "bgMat.uniforms.uCell.value.set(sc.x*pr,(H-sc.y)*pr);bgMat.uniforms.uCR.value=SC.r*pr;", h)
    # 1f) klinik görünüm, yavaş hareket, yüzen baloncuklar
    h = _r22("var xReady=false;", _K22_CELL.lstrip('\n') + "var xReady=false;", h)
    h = _r22("const t=clock.getElapsedTime()*SPD,dt=Math.min(.05,Math.max(0,t-tPrev));",
             "const t=K22.time(clock.getElapsedTime()*SPD),dt=Math.min(.05,Math.max(0,t-tPrev));", h)
    h = _r22(" dustMat.uniforms.uA.value=1-ct;", " dustMat.uniforms.uA.value=1-ct;K22.upd(ct);", h)
    h = _r22("e.m.rotation.y=t*.2+e.ph;});", "e.m.rotation.y=t*.2+e.ph;});K22.exo();", h)
    # 1f) sahne alçaldı: büyüteç halkası küçülebilir ki açılır pencere sahneye sığsın
    h = _r22("if(desk){d=Math.round(clamp(Math.min(H*.46,W*.26,H-ih-58),170,330));", "if(desk){d=Math.round(clamp(Math.min(H*.46,W*.26,H-ih-58),120,330));", h)
    # 1c) düğmeden gelen eylem "kullanıcı etkileşti" sayılır
    h = _r22("close:()=>closeX(),info:", "close:()=>closeX(),act:()=>{userActed=true;idleT=0;},info:", h)
    # 1f) (Burcu, 05.12 ek) hücre boyu aynı kalsın, videolu alan küçülsün: sahne alçaldı (≈500 px), hücre çapı ≈400 px korunur
    h = _r22(" place(L.pub,.5,n?.42:.47,n?.32:.36);", "{const Hh=Math.max(1,H),R2=Math.min(200,Math.max(110,(Hh-124)/2));place(L.pub,.5,n?.42:(Hh-104-R2)/Hh,n?.32:R2/Hh);}", h)
    # açılır pencere biraz geniş (daha az satır), alçak sahneye sığsın
    h = _r22("if(desk){const iw=Math.min(320,Math.round(W*.36));", "if(desk){const iw=Math.min(400,Math.round(W*.36));", h)
    # 5) Pro Genel bakış: hücre yerleşimi metin kartına göre ayarlanabilir (yalnız masaüstü Pro)
    h = _r22("else place(L.pro,.63,.44,.23);", "else{const K=IF.k22P;place(L.pro,.63,K?K.fy:.44,K?K.rf:.23);}", h)
    return h


# ---------------------------------------------------------------- sayfa JS
_R22_JS = r"""
/* ===== Revize 22 ===== */
/* 1c · "Eksozom salgılat": hikâye bir kez — eksozom kopar, büyür ve açılır pencere açılır; pencere ✕ ya da hücreye tıklanınca kapanır,
   kapanınca alıcı hücreyle birleşme (Revize 18'in el ile kullanım adımları). Etkileşimsiz otomatik oynatma aynı. */
{const st=$('#stage');if(st){let tm=[];
 st.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#emitBtn');if(!b)return;e.stopPropagation();e.preventDefault();
  const c=window.IF&&IF.c3;if(!c)return;tm.forEach(clearTimeout);tm=[];if(c.act)c.act();c.close();const n0=c.info().n;c.emit();
  const t0=Date.now(),wait=()=>{if(IF.mode!=='public')return;const f=c.info();if(f.n>n0&&Date.now()-t0>2400){c.open();return;}if(Date.now()-t0<6000)tm.push(setTimeout(wait,150));};
  tm.push(setTimeout(wait,400));},true);}}
/* 1a · başlık bloğu (2 sütun) için alanlar */
{const h=$('#hucre>.hs-h');if(h)h.classList.add('k22-hh');}
/* 2a · Tanıtım filmi: sessiz döngü önizleme; ▶ ya da "Filmi İzleyin" ile sesli ve kontrollü baştan */
{const fc=$('#vHakkimizda .k19-fc');if(fc){const pb=fc.querySelector('button'),RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let pv=null;
 if(pb&&!RM&&fc.dataset.src){pv=document.createElement('video');pv.className='k22-pv';pv.muted=true;pv.loop=true;pv.playsInline=true;pv.preload='none';
  ['muted','playsinline','disablepictureinpicture'].forEach(a=>pv.setAttribute(a,''));pv.setAttribute('aria-hidden','true');pv.tabIndex=-1;if(fc.dataset.po)pv.poster=fc.dataset.po;fc.insertBefore(pv,pb);
  new IntersectionObserver(es=>es.forEach(en=>{if(!pv)return;if(en.isIntersecting){if(!pv.getAttribute('src'))pv.src=fc.dataset.src;const p=pv.play();if(p&&p.catch)p.catch(()=>{});}else pv.pause();}),{threshold:.2}).observe(fc);}
 if(pb)pb.addEventListener('click',()=>{if(pv){pv.pause();pv.remove();pv=null;}});
 const fb=$('#vHakkimizda .k22-fb');if(fb&&pb)fb.addEventListener('click',()=>{if(!fc.classList.contains('on'))pb.click();if(innerWidth<900)fc.scrollIntoView({block:'center',behavior:RM?'auto':'smooth'});});}}
/* 2b · Global İş Birliklerimiz: 3 satır, dönüşümlü yön (sağa / sola / sağa), farklı hız; klonlar aria-hidden */
window.k22Mq=g=>{const it=[...g.querySelectorAll(':scope>.k12-lg')];if(!it.length)return;g.classList.add('k22-mq');g.innerHTML='';
 const R=[[],[],[]];it.forEach((x,i)=>R[i%3].push(x));const D=[38,34,40];
 R.forEach((r,ri)=>{if(!r.length)return;const row=document.createElement('div');row.className='k22-mr '+(ri%2?'k22-l':'k22-r');row.style.setProperty('--d',D[ri]+'s');
  const t=document.createElement('div');t.className='k22-mt';const rep=Math.max(2,Math.ceil(1700/(r.length*152)));
  for(let half=0;half<2;half++)for(let k=0;k<rep;k++)r.forEach(x=>{const c=(half||k)?x.cloneNode(true):x;if(half||k){c.setAttribute('aria-hidden','true');c.classList.add('k22-cl');}t.appendChild(c);});
  row.appendChild(t);g.appendChild(row);});
 const sync=()=>g.querySelectorAll('.k22-mr').forEach(row=>{const a=[...row.querySelectorAll('.k12-lg:not(.k22-cl)')];row.querySelectorAll('.k22-cl').forEach((c,i)=>{const o=a[i%a.length];if(o)c.classList.toggle('lg-light',o.classList.contains('lg-light'));});});
 setTimeout(sync,1600);setTimeout(sync,3200);};
{const g=$('#hkPt');if(g&&!g.classList.contains('k22-mq')&&g.querySelector(':scope>.k12-lg'))k22Mq(g);}
/* 4 · soru-cevap: tek düzen (Bilim örneği). Pro'daki SSS hariç */
$$('section.fq, #vHakkimizda section.k12-sss').forEach(s=>{if(!s.closest('#pro'))s.classList.add('k22-qa');});
"""

# ---------------------------------------------------------------- CSS
_R22_CSS = r'''
/* ===================== Revize 22 ===================== */
/* 1a · hücre başlığı: kartsız, iki sütun, 1180 kapsayıcı; yazı tarafında hafif degrade perde */
html[data-page=home] body #hucre.cell-sec{padding-top:0!important}
html[data-page=home] body section#uzmanlik.hs.hs.hs.hs{padding-bottom:32px!important}
html[data-page=home] body #hucre{scroll-margin-top:-20px}
html[data-page=home] body #hucre>.hs-h.k22-hh{position:relative;z-index:2;display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,640px);grid-template-areas:"ey p" "h p";column-gap:clamp(32px,5vw,80px);row-gap:14px;align-items:start;max-width:1180px!important;margin:0 auto 22px!important;padding:40px 0 0!important;background:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
html[data-page=home] body #hucre>.hs-h.k22-hh::before{content:"";position:absolute;z-index:-1;top:0;bottom:-40px;left:calc(50% - 50vw);right:calc(50% - 50vw);background:linear-gradient(180deg,rgba(14,42,74,.55),rgba(14,42,74,0));pointer-events:none}
html[data-page=home] body #hucre>.hs-h.k22-hh>.eyebrow{grid-area:ey;margin:0!important}
html[data-page=home] body #hucre>.hs-h.k22-hh>h2{grid-area:h;margin:0!important}
html[data-page=home] body #hucre>.hs-h.k22-hh>p:not(.eyebrow){grid-area:p;margin:0!important;max-width:640px!important;align-self:start;font-size:16px!important;line-height:1.55!important}
html[data-page=home] body #hucre .cell-tip{margin:0 auto 8px!important}
/* 1b · eski yönlendirmeler */
html body #hucre .k15-dokun,html body #stage .anno.hint{display:none!important}
/* 1d · 1f · sahne: küçük, çerçevesiz, %15 zemin kenara doğru saydamlaşır (yalnız genel site; Pro/geçişte dokunulmaz) */
html[data-page=home]:not(.stage-full) body #hucre .cw{max-width:1320px;margin-inline:auto;position:relative;z-index:3}
html[data-page=home]:not(.stage-full) body #hucre .cw .stage.stage{height:clamp(480px,64vh,560px)!important;min-height:0!important;border:0!important;border-radius:0!important;box-shadow:none!important;background:radial-gradient(ellipse 58% 60% at 50% 50%,rgba(18,54,95,.15) 55%,rgba(18,54,95,0) 100%)!important}
html[data-page=home]:not(.stage-full) body #hucre .cw .stage.stage>canvas#gl{-webkit-mask-image:radial-gradient(ellipse at 50% 50%,#000 55%,transparent 80%);mask-image:radial-gradient(ellipse at 50% 50%,#000 55%,transparent 80%)}
html[data-page=home]:not(.stage-full) body #hucre .cw::before,html[data-page=home]:not(.stage-full) body #hucre .cw::after{display:none!important}
/* etiketler ve açılır pencere: sitenin kart dili */
html body #stage .x-lbl{border-radius:10px;border-color:rgba(255,255,255,.55);background:rgba(14,42,74,.62);font:500 13px/1.25 var(--f-b)}
html body #stage .x-info .x-size{font-family:var(--f-m)}
html body #stage .x-info h3{font-family:var(--f-d)}
/* 1e · 3 adım kartı hep belirgin; aktif: aqua kenar + dolu ikon */
html body #hucre .k18-steps{max-width:1180px;margin-top:16px}
html body #hucre .k18-steps li,html body #hucre .k18-steps li.on,html body #hucre .k18-steps.k18-all li{opacity:1!important;background:rgba(14,42,74,.6)!important;border-color:rgba(255,255,255,.14)!important}
html body #hucre .k18-steps li.on{border-color:var(--k-aq)!important;box-shadow:inset 0 0 0 1px var(--k-aq)}
html body #hucre .k18-steps .k18-sx>span{color:rgba(255,255,255,.88)}
@media (min-width:861px){html body #hucre .k18-steps .k18-sx small{min-height:2.6em}}
@media (max-width:760px){
 html[data-page=home] body #hucre>.hs-h.k22-hh{grid-template-columns:minmax(0,1fr);grid-template-areas:"ey" "h" "p";padding-top:64px!important;margin-inline:0!important}
 html[data-page=home]:not(.stage-full) body #hucre .cw .stage.stage{height:420px!important}
 html[data-page=home]:not(.stage-full) body #hucre .cw .stage.stage.x-open{height:680px!important}}
/* 2a · Tanıtım filmi: iki sütun (7/12 + 5/12) */
#vHakkimizda .k22-film .k22-fw{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(32px,4.5vw,64px);align-items:center;max-width:1180px;margin-inline:auto}
#vHakkimizda .k22-film .k19-fc{max-width:none;width:100%;max-height:400px;margin:0;border-radius:24px}
#vHakkimizda .k22-film .k19-fc>button i{width:76px;height:76px;background:#fff}
#vHakkimizda .k22-film .k19-fc>button i::before{border-color:transparent transparent transparent var(--k-d)}
#vHakkimizda .k22-film .k19-fc>button:is(:hover,:focus-visible) i{background:#fff}
#vHakkimizda .k22-film .k19-fc>video.k22-pv{pointer-events:none}
#vHakkimizda .k22-film .k19-fc.on>video.k22-pv{display:none}
#vHakkimizda .k22-pv::-webkit-media-controls,#vHakkimizda .k22-pv::-webkit-media-controls-panel,#vHakkimizda .k22-pv::-webkit-media-controls-start-playback-button,#vHakkimizda .k22-pv::-webkit-media-controls-overlay-play-button{display:none!important;-webkit-appearance:none;opacity:0}
#vHakkimizda .k22-ft .k22-ey{margin:0 0 12px}
#vHakkimizda .k22-ft .k12-h2{margin:0 0 16px}
#vHakkimizda .k22-ft .k12-p{margin:0 0 28px;max-width:44ch}
#vHakkimizda .k22-fb{display:inline-flex;align-items:center;gap:12px;height:52px;padding:0 26px;border:0;border-radius:999px;background:var(--k-a);color:#fff;font:600 16px/1 var(--f-b);cursor:pointer;transition:background .25s}
#vHakkimizda .k22-fb:is(:hover,:focus-visible){background:var(--k-ah)}
#vHakkimizda .k22-fb i{font-style:normal;font-size:12px}
@media (max-width:900px){#vHakkimizda .k22-film .k22-fw{grid-template-columns:minmax(0,1fr);gap:28px}#vHakkimizda .k22-film .k19-fc{border-radius:20px}}
/* 2b · Global İş Birliklerimiz: 3 satır kayan ince şerit */
html body #vHakkimizda #is-ortaklari.k12-sec.k12-sec{padding-top:32px!important;padding-bottom:32px!important}
html body #vHakkimizda #is-ortaklari .k12-hd.k12-hd{margin-bottom:18px!important}
#vHakkimizda #hkPt.k22-mq{display:flex!important;flex-direction:column;gap:12px;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
#vHakkimizda #hkPt .k22-mr{overflow:hidden}
#vHakkimizda #hkPt .k22-mt{display:flex;gap:12px;width:max-content;animation:k22mqL var(--d,36s) linear infinite}
#vHakkimizda #hkPt .k22-r .k22-mt{animation-name:k22mqR}
#vHakkimizda #hkPt.k22-mq:hover .k22-mt{animation-play-state:paused}
@keyframes k22mqL{from{transform:translateX(0)}to{transform:translateX(calc(-50% - 6px))}}
@keyframes k22mqR{from{transform:translateX(calc(-50% - 6px))}to{transform:translateX(0)}}
#vHakkimizda #hkPt.k22-mq .k12-lg{flex:none;width:140px!important;height:60px!important;min-height:0!important;padding:10px 14px!important;margin:0!important;border-radius:12px!important;border:1px solid #E3ECF5!important;background:#fff!important;box-shadow:none!important;display:grid!important;place-items:center;aspect-ratio:auto!important}
#vHakkimizda #hkPt.k22-mq .k12-lg img{max-width:100%!important;max-height:34px!important;width:auto!important;height:auto!important;object-fit:contain;filter:grayscale(1) opacity(.72);transition:filter .3s}
#vHakkimizda #hkPt.k22-mq .k12-lg.lg-light img{filter:grayscale(1) brightness(.45) opacity(.8)}
#vHakkimizda #hkPt.k22-mq .k12-lg:hover img{filter:none}
#vHakkimizda #hkPt.k22-mq .k12-lg.lg-light:hover img{filter:brightness(.45)}
@media (max-width:760px){#vHakkimizda #hkPt.k22-mq .k12-lg{width:116px!important;height:52px!important;padding:8px 10px!important}#vHakkimizda #hkPt.k22-mq .k12-lg img{max-height:28px!important}}
@media (prefers-reduced-motion:reduce){#vHakkimizda #hkPt .k22-mt{animation:none!important}#vHakkimizda #hkPt .k22-mr{overflow-x:auto}}
/* 3 · Klinik Alanlar: 2 satır (5 + 4), ≈200 px kart, kare görsel; tablet 3, telefon 2 */
html body #vUzmanlik #uzG.uz-g.uz-g.uz-g{display:flex!important;flex-wrap:wrap;justify-content:center;gap:28px 24px!important;max-width:1180px;margin-inline:auto}
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c{flex:0 0 200px;width:200px;min-width:0;grid-column:auto!important;border-radius:20px!important}
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c>img{margin:10px 10px 0;width:calc(100% - 20px)!important;aspect-ratio:1/1!important;border-radius:14px}
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c::after{top:10px;left:10px;width:calc(100% - 20px);aspect-ratio:1/1;border-radius:14px}
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c .ua-n{margin:12px 14px 0!important;font-size:11px!important}
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c .ua-x{padding:4px 14px 16px!important;gap:8px}
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c .ua-tt b{font-size:15.5px!important}
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c .ua-tt small{font-size:12.5px!important}
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c .ua-x>i{width:30px!important;height:30px!important;font-size:13px}
@media (max-width:1100px){html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c{flex-basis:calc((100% - 48px)/3);width:auto}}
@media (max-width:600px){html body #vUzmanlik #uzG.uz-g.uz-g.uz-g{gap:16px 14px!important}html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c{flex-basis:calc((100% - 14px)/2)}}
/* 4 · soru-cevap: tek düzen (solda başlık yapışkan, sağda akordeon) */
html body :is(#vBilim,#vAlan,#vHakkimizda,#vHome,#vUrunler) section.k22-qa.k22-qa.k22-qa.k22-qa.k22-qa{padding-top:120px!important;padding-bottom:120px!important;margin-top:0!important;background:#fff!important}
html body section.fq.k22-qa.k22-qa,html body section.k22-qa .k12-sss-in.k12-sss-in{display:grid!important;grid-template-columns:minmax(0,4fr) minmax(0,8fr);column-gap:clamp(40px,5vw,88px);row-gap:0;align-items:start}
html body section.k22-qa>.hs-h,html body section.k22-qa .k12-sss-t{position:sticky;top:120px;margin:0!important;max-width:none!important}
html body section.k22-qa :is(.hs-h h2,.k12-h2){font-size:clamp(32px,3.3vw,46px)!important;line-height:1.08!important;margin:8px 0 0!important}
html body section.k22-qa .k12-sss-t .k12-p{margin-top:16px}
html body section.k22-qa :is(.fq-l,.k12-sss-l){display:block!important;max-width:none!important;margin:0!important;border-top:1px solid rgba(18,54,95,.14)!important;gap:0!important}
html body section.k22-qa :is(.fq-l,.k12-sss-l)>details{margin:0!important;padding:0!important;border:0!important;border-bottom:1px solid rgba(18,54,95,.14)!important;border-radius:0!important;background:none!important;box-shadow:none!important}
html body section.k22-qa details>summary{display:flex!important;align-items:center;justify-content:space-between;gap:24px;padding:32px 0!important;margin:0!important;list-style:none;cursor:pointer;font:700 clamp(20px,1.75vw,25px)/1.3 var(--f-d)!important;color:var(--k-d)!important;letter-spacing:-.01em}
html body section.k22-qa details>summary b{font:inherit!important;color:inherit!important}
html body section.k22-qa details>summary .k12-qi{display:none!important}
html body section.k22-qa details>summary::-webkit-details-marker{display:none}
html body section.k22-qa details>summary::after{content:""!important;display:block!important;flex:none;width:44px;height:44px;border-radius:50%;border:1.5px solid rgba(30,90,168,.35);background:linear-gradient(var(--k-a),var(--k-a)) center/14px 2px no-repeat,linear-gradient(var(--k-a),var(--k-a)) center/2px 14px no-repeat!important;transform:none!important;transition:background .3s,border-color .3s}
html body section.k22-qa details>summary:hover::after{border-color:var(--k-a)}
html body section.k22-qa details[open]>summary::after{background:linear-gradient(#fff,#fff) center/14px 2px no-repeat,var(--k-a)!important;border-color:var(--k-a)}
html body section.k22-qa details>summary:focus-visible{outline:2px solid var(--k-a);outline-offset:4px;border-radius:8px}
html body section.k22-qa details>p{margin:-12px 0 32px!important;max-width:720px!important;font:400 17px/1.7 var(--f-b)!important;color:var(--k-tx)!important}
html body section.k22-qa details[open]>p{animation:k22qa .3s ease both}
@keyframes k22qa{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){html body section.k22-qa details[open]>p{animation:none}}
@media (max-width:900px){
 html body :is(#vBilim,#vAlan,#vHakkimizda,#vHome,#vUrunler) section.k22-qa.k22-qa.k22-qa.k22-qa.k22-qa{padding-top:72px!important;padding-bottom:72px!important}
 html body section.fq.k22-qa.k22-qa,html body section.k22-qa .k12-sss-in.k12-sss-in{grid-template-columns:minmax(0,1fr);row-gap:28px}
 html body section.k22-qa>.hs-h,html body section.k22-qa .k12-sss-t{position:static}
 html body section.k22-qa details>summary{padding:24px 0!important;font-size:19px!important}
 html body section.k22-qa details>summary::after{width:40px;height:40px}
 html body section.k22-qa details>p{font-size:16px!important;margin:-8px 0 24px!important}}
/* 5 · Pro Genel bakış: "Eksozom nedir?" sola hizalı, okunur buzlu kart */
html body #pro .ex-cap.ex-abs.k22-cap{transform:none!important;text-align:start!important;width:min(560px,40vw)!important;max-width:560px!important;padding:20px 24px!important;border-radius:18px!important;background:rgba(255,255,255,.6)!important;-webkit-backdrop-filter:blur(12px)!important;backdrop-filter:blur(12px)!important;border:1px solid rgba(18,54,95,.08)!important;box-shadow:0 10px 30px rgba(18,54,95,.06)!important}
html body #pro .ex-cap.ex-cap b{font:700 22px/1.3 var(--f-b)!important;color:var(--k-d)!important;font-style:normal!important}
html body #pro .ex-cap.ex-cap p{margin:6px 0 0!important;font:400 17px/1.6 var(--f-b)!important;color:var(--k-tx)!important;font-style:normal!important;letter-spacing:0!important}
@media (max-width:900px){html body #pro .ex-cap.ex-cap:not(.ex-abs){max-width:none!important;margin:0 0 16px!important}html body #pro .ex-cap.ex-cap:not(.ex-abs) b{font-size:20px!important}html body #pro .ex-cap.ex-cap:not(.ex-abs) p{font-size:16px!important}}
html[data-page=home] body #hucre .k18-steps{position:relative;z-index:2}
'''

# 5) Pro "Eksozom nedir?" yerleşimi (masaüstü): hücrenin altında ≥24 px, kartlara ≥40 px; sığmazsa hücre biraz küçülür / yukarı kayar
_CAP_OLD = ("    n.classList.add('ex-abs');n.style.top=Math.round(.44*H+R+10)+'px';n.style.left=Math.round((rtl?.37:.63)*W)+'px';\n"
            "    /* alttaki kartlara binmesin */const cd=pro.querySelector('.pro-ui>.cards');if(cd){const ov=n.getBoundingClientRect().bottom-cd.getBoundingClientRect().top+8;if(ov>0)n.style.top=(parseFloat(n.style.top)-ov)+'px';}}")
_CAP_NEW = ("    n.classList.add('ex-abs','k22-cap');n.style.transform='none';\n"
            "    /* Revize 22: hücreyle arası ≥24 px, alttaki kartlara ≥40 px; sığmazsa hücre biraz küçülür / yukarı kayar */\n"
            "    {const cd=pro.querySelector('.pro-ui>.cards'),nv=document.getElementById('proNav'),pt=pro.getBoundingClientRect().top,ch=n.offsetHeight;\n"
            "     let r=R,cy=.44*H;if(cd&&cd.offsetParent&&ch){const lim=cd.getBoundingClientRect().top-pt-40-ch-24,top=Math.max((nv?nv.getBoundingClientRect().bottom-pt:80)+64,cy-R-60);\n"
            "      if(cy+R>lim){r=Math.max(R*.62,Math.min(R,(lim-top)/2));cy=Math.min(cy,lim-r);}\n"
            "      const K={fy:cy/H,rf:r/H},P0=IF.k22P;if(r<R-.5||P0){if(!P0||Math.abs(P0.fy-K.fy)>.001||Math.abs(P0.rf-K.rf)>.001){IF.k22P=(r<R-.5)?K:null;if(IF.relayout)IF.relayout();}}}\n"
            "     n.style.top=Math.round(cy+r+24)+'px';const w=n.offsetWidth,cx=(rtl?.37:.63)*W;\n"
            "     const al=()=>{const a=document.getElementById('an6'),ar=a&&+getComputedStyle(a).opacity>.5?a.getBoundingClientRect():null;\n"
            "      let x=ar?(rtl?ar.right-w:ar.left):(rtl?cx+r*1.6-w:cx-r*1.6);x=Math.max(24,Math.min(W-w-24,x));n.style.left=Math.round(x)+'px';};\n"
            "     al();requestAnimationFrame(()=>requestAnimationFrame(al));setTimeout(al,700);}}")
_CAP_MOB_OLD = "   else{n.classList.remove('ex-abs');n.style.top=n.style.left='';"
_CAP_MOB_NEW = "   else{n.classList.remove('ex-abs','k22-cap');n.style.top=n.style.left=n.style.transform='';if(IF.k22P){IF.k22P=null;if(IF.relayout)IF.relayout();}"


def _film(h):
    i = h.index('<section class="k12-sec k19-film" id="tanitim"')
    j = h.index('</section>', i) + len('</section>')
    old = h[i:j]
    a = old.index('<div class="k19-fc"')
    fc = old[a:old.rindex('</div></section>')]
    if fc.count('<div') != fc.count('</div>'):
        raise SystemExit('REVİZE 22: film kartı ayrıştırılamadı')
    new = ('<section class="k12-sec k19-film k22-film" id="tanitim" aria-labelledby="k19FilmH"><div class="k12-w k22-fw">'
           '<div class="k22-fv">' + fc + '</div>'
           '<div class="k22-ft"><p class="k12-ey k22-ey" data-t="k22_film_ey"></p><h2 id="k19FilmH" class="k12-h2" data-t="k22_film_h"></h2>'
           '<p class="k12-p" data-t="k22_film_p"></p><button type="button" class="k22-fb"><span data-t="k22_film_b"></span><i aria-hidden="true">▶</i></button></div>'
           '</div></section>')
    return h[:i] + new + h[j:]


def revize22(h):
    h = _cell(h)
    # 1a) Revize 19'daki koyu buzlu başlık kartı kalkar
    h = _r22("{const h=document.querySelector('#hucre>.hs-h');if(h)h.classList.add('k19-loc');}",
             "/* Revize 22: başlık kartı kaldırıldı (k19-loc eklenmez) */", h)
    # 1c) açılır pencere açıkken boşta kalma sayacı işlemez (otomatik anlatım pencereyi kapatmasın)
    h = _r22("if(auto||!vis||document.hidden||!pub())return;idle+=300;",
             "if(auto||!vis||document.hidden||!pub())return;if(f.focus){idle=0;return;}idle+=300;", h)
    # 2a) film iki sütun
    h = _film(h)
    # 2b) iş birlikleri: Revize 12 ızgarası çizildikten sonra kayan şeride dönüşür
    h = _r22(" return true;}\nfunction renderHK(){", " if(window.k22Mq)k22Mq(g);\n return true;}\nfunction renderHK(){", h)
    # 3) Revize 19'daki 3×3 kural kaldırılır
    h = _r22("html body #vUzmanlik #uzG.uz-g.uz-g{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:32px 28px!important;max-width:1180px}",
             "/* Revize 22: Klinik Alanlar 3×3 kuralı kaldırıldı */", h)
    # 5) Pro "Eksozom nedir?"
    h = _r22(_CAP_OLD, _CAP_NEW, h)
    h = _r22(_CAP_MOB_OLD, _CAP_MOB_NEW, h)
    h = _r22("/* Revize 3 · görsel odak noktası:", _R22_JS.lstrip('\n') + "/* Revize 3 · görsel odak noktası:", h)
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 22: stil bloğu sayısı')
    return h.replace('</style>', _R22_CSS + '</style>')
