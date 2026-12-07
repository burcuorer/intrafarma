# -*- coding: utf-8 -*-
"""Revize 27 (07.12.2026): hücre bölümünde derinlik — docs/revize-27-hucre-kontrast.md
Arka plan yavaş (0.4×), bulanık (3 / 2 px), soluk (%35) + vinyet; hücrenin arkasında hale; organeller yeniden canlı
(doygunluk düşüşü %15 → %10, palet #D98FA3 / #E8C97A / --k-a ailesi), zar kenarı %15 koyu. Parlama Revize 22'deki gibi azaltılmış kalır.
Tüm hücre ayarları k = 1 − ct ile yalnız kurumsal sahnede; Pro'da k = 0 (özgün değerler).
Yedek: #hucre.k27-still → video yerine poster, yavaş zoom (önizleme: adrese ?k27=still).
Birebir eşleşme; eşleşmezse durur."""


def _r27(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 27: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


_JS27 = r"""
/* ===== Revize 27 · hücre bölümü: sakin arka plan (0.4×, Safari'de döngüde yeniden), vinyet merkezi, hale konumu, mobil blur kapatma, yedek durağan zoom ===== */
(function(){
 const sec=document.getElementById('hucre');if(!sec)return;
 const R=.4,V=[...sec.querySelectorAll(':scope>.k16-hv-lab video,:scope>.k15-hv video')];
 const fix=v=>{try{if(v.defaultPlaybackRate!==R)v.defaultPlaybackRate=R;if(Math.abs(v.playbackRate-R)>.01)v.playbackRate=R;}catch(e){}};
 V.forEach(v=>{fix(v);['loadedmetadata','play','playing','seeked','ratechange'].forEach(x=>v.addEventListener(x,()=>fix(v)));
  let lt=0;v.addEventListener('timeupdate',()=>{if(v.currentTime<lt)fix(v);lt=v.currentTime;});});
 /* yedek: poster + yavaş zoom */
 V.forEach(v=>{const l=v.parentElement,po=v.dataset.po||v.getAttribute('poster');if(l&&po)l.style.setProperty('--k27po','url("'+po+'")');});
 try{if(/[?&]k27=still\b/.test(location.search))sec.classList.add('k27-still');}catch(e){}
 if(sec.classList.contains('k27-still'))V.forEach(v=>{const s=()=>{try{v.pause();}catch(e){}};s();v.addEventListener('play',s);});
 /* vinyet ve hale: hücrenin bulunduğu yere göre */
 const st=document.getElementById('stage'),ha=st&&st.querySelector('.k27-halo');
 let vis=false,raf=0;
 const place=()=>{raf=0;if(!st||!vis||document.documentElement.classList.contains('stage-full'))return;
  const sr=st.getBoundingClientRect(),hr=sec.getBoundingClientRect();const c=window.IF&&IF.cell;
  const x=c&&c.r>0?c.x:sr.width/2,y=c&&c.r>0?c.y:sr.height*.42,r=c&&c.r>0?c.r:Math.min(sr.width,sr.height)*.32;
  sec.style.setProperty('--k27x',Math.round(sr.left-hr.left+x)+'px');sec.style.setProperty('--k27y',Math.round(sr.top-hr.top+y)+'px');
  if(ha){const d=Math.round(r*2.8);ha.style.width=ha.style.height=d+'px';ha.style.left=Math.round(x-d/2)+'px';ha.style.top=Math.round(y-d/2)+'px';}
  raf=requestAnimationFrame(place);};
 new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis&&!raf)raf=requestAnimationFrame(place);}).observe(sec);
 /* mobil: kare hızı düşerse blur kapanır, yalnız opaklık kalır */
 if(matchMedia('(max-width:767px)').matches){let done=false;new IntersectionObserver(es=>{if(done||!es[0].isIntersecting)return;done=true;
  let n=0;const t0=performance.now();const f=()=>{n++;const dt=performance.now()-t0;if(dt<2000)requestAnimationFrame(f);else if(n/(dt/1000)<40)sec.classList.add('k27-nb');};
  setTimeout(()=>requestAnimationFrame(f),1200);}).observe(sec);}
})();
"""

_CSS27 = r"""
/* ===== Revize 27 · hücre bölümünde derinlik: video → vinyet → hale → hücre → etiketler ===== */
html body #hucre :is(.k16-hv-lab,.k15-hv){opacity:.35!important}
html body #hucre :is(.k16-hv-lab,.k15-hv)::after{background:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
html body #hucre :is(.k16-hv-lab,.k15-hv) video{filter:blur(3px);transform:scale(1.04);transform-origin:50% 50%}
@media (max-width:767px){html body #hucre :is(.k16-hv-lab,.k15-hv) video{filter:blur(2px)}}
html body #hucre.k27-nb :is(.k16-hv-lab,.k15-hv) video{filter:none}
/* vinyet: merkez (hücre) saydam, kenarlar koyu */
#hucre>.k27-vin{position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(ellipse 70% 75% at var(--k27x,70%) var(--k27y,50%),rgba(18,54,95,0) 30%,rgba(18,54,95,.35) 100%)}
html.stage-full #hucre>.k27-vin{display:none}
/* hale: hücrenin hemen arkasında, 1.4 kat, aynı nefes ritmi */
#stage>.k27-halo{position:absolute;left:50%;top:42%;width:0;height:0;z-index:0;pointer-events:none;border-radius:50%;
 background:radial-gradient(closest-side,rgba(76,189,180,.12),rgba(76,189,180,0));animation:k27b 5.7s ease-in-out infinite alternate}
@keyframes k27b{from{transform:scale(.985)}to{transform:scale(1.015)}}
html.stage-full #stage>.k27-halo{display:none}
/* yedek: video yerine poster, yavaş zoom (20 s, ileri-geri) */
#hucre.k27-still :is(.k16-hv-lab,.k15-hv) video{visibility:hidden}
#hucre.k27-still :is(.k16-hv-lab,.k15-hv)::before{content:"";position:absolute;inset:0;background:var(--k27po) center/cover no-repeat;filter:blur(3px);animation:k27z 20s ease-in-out infinite alternate}
#hucre.k27-still .k15-hv::before{mix-blend-mode:screen}
@keyframes k27z{from{transform:scale(1.04)}to{transform:scale(1.09)}}
@media (max-width:767px){#hucre.k27-still :is(.k16-hv-lab,.k15-hv)::before{filter:blur(2px)}}
@media (prefers-reduced-motion:reduce){#stage>.k27-halo,#hucre.k27-still :is(.k16-hv-lab,.k15-hv)::before{animation:none}}
"""


def revize27(h):
    # 2 · organeller: doygunluk düşüşü %15 → %10, palet Revize 27 tonlarına
    h = _r27('.15*uK22);}', '.10*uK22);}', h)
    h = _r27("const PAL=[[h=>h>.83||h<.05,'#D9A3B0'],[h=>h>=.05&&h<.17,'#E6D3A0'],[h=>h>=.45&&h<.7,'#5E8FC8'],[h=>h>=.7&&h<=.83,'#8FA6D6']];",
             "const PAL=[[h=>h>.83||h<.05,'#D98FA3'],[h=>h>=.05&&h<.17,'#E8C97A'],[h=>h>=.45&&h<.7,'#2E6CC0'],[h=>h>=.7&&h<=.83,'#6F8FD6']];", h)
    # 2 · zar kenarı %15 koyu (yalnız kurumsal sahne)
    h = _r27('uRim:{value:new THREE.Color()},uGlow:{value:0}};', 'uRim:{value:new THREE.Color()},uGlow:{value:0},uEd:{value:0}};', h)
    h = _r27('uniform vec3 uRim;uniform float uGlow;', 'uniform vec3 uRim;uniform float uGlow;uniform float uEd;', h)
    h = _r27('outgoingLight=rf*(1.0-0.5*fr)+uRim*fr*0.75+outgoingLight+uGlow*vec3(0.55,0.9,0.95)*(0.25+fr*1.2);',
             'outgoingLight=rf*(1.0-0.5*fr)+uRim*fr*0.75+outgoingLight+uGlow*vec3(0.55,0.9,0.95)*(0.25+fr*1.2);outgoingLight*=1.0-uEd*fr;', h)
    h = _r27('upd:ct=>{k=1-ct;U.value=k;', 'upd:ct=>{k=1-ct;U.value=k;MU.uEd.value=.15*k;', h)
    # 3 · katmanlar: vinyet (videoların üstünde) ve hale (kanvasın arkasında)
    h = _r27('<div class="k15-hv" aria-hidden="true"><video class="k15-bgv" muted loop playsinline preload="none" data-po="{{BASE}}media/video/flakon-dna-poster.webp" data-src="{{BASE}}media/video/flakon-dna.mp4"></video></div>',
             '<div class="k15-hv" aria-hidden="true"><video class="k15-bgv" muted loop playsinline preload="none" data-po="{{BASE}}media/video/flakon-dna-poster.webp" data-src="{{BASE}}media/video/flakon-dna.mp4"></video></div><div class="k27-vin" aria-hidden="true"></div>', h)
    h = _r27('<canvas id="gl" aria-hidden="true"></canvas>', '<div class="k27-halo" aria-hidden="true"></div><canvas id="gl" aria-hidden="true"></canvas>', h)
    h = _r27('/* Revize 3 · görsel odak noktası:', _JS27 + '/* Revize 3 · görsel odak noktası:', h)
    k = h.rindex('</style>')
    return h[:k] + _CSS27 + h[k:]
