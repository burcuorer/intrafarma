# -*- coding: utf-8 -*-
"""Revize 23 (06.12.2026): video envanteri, Safari video düzeltmesi, açılış hızı — docs/revize-23-safari-video.md
Envanter: docs/video-envanteri.md
1) Arka plan videoları (video:not([controls])): WebKit'in gri ▶ / kontrol katmanı CSS ile gizli, pointer-events:none
2) Otomatik oynatma reddedilirse: poster görünür, video .k23-blocked alır; ilk dokunuş / tıklama / tuşta görünürdeki
   engelli videolar yeniden denenir. Gizli görünümdeki (hidden / ana sayfa kabuğu gizliyken #vHome) videolar oynamaz,
   yüklenmez; görünüm değişince oynayanlar durur
3) Kasıtlı ▶ düğmeleri tek tıkla: aynı tıklamada src → sesli + kontrollü play(); reddedilirse sessiz yeniden dener.
   YouTube / Vimeo iframe autoplay=1&playsinline=1. Düğmeler en üst katmanda
4) Açılış hızı: hero'da yalnız ilk slayt (poster CSS'ten hemen, video ilk slayt başlarken); diğer slaytların posteri
   ve videosu açılışta inmez. Poster'lar data-po'da; gizli görünümde hiç inmez, ekrana 300 px kala iner.
   Hücre modülü bölüme 300 px kala yüklenir. premium-poster WebP (105 → 25 KB)
Birebir eşleşme; eşleşmezse durur."""


def _r23(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 23: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


_K23_CSS = r"""
/* ===== Revize 23 · Safari video ===== */
/* 1 · arka plan videoları: WebKit'in ▶ ve kontrol katmanı hiç görünmez, tıklamayı yakalamaz (her seçici ayrı kural:
   tanımayan tarayıcı yalnız o kuralı atlar) */
video:not([controls]){pointer-events:none}
video:not([controls])::-webkit-media-controls{display:none!important;-webkit-appearance:none;opacity:0}
video:not([controls])::-webkit-media-controls-panel{display:none!important;-webkit-appearance:none;opacity:0}
video:not([controls])::-webkit-media-controls-start-playback-button{display:none!important;-webkit-appearance:none;opacity:0}
video:not([controls])::-webkit-media-controls-overlay-play-button{display:none!important;-webkit-appearance:none;opacity:0}
video:not([controls])::-webkit-media-controls-enclosure{display:none!important;-webkit-appearance:none;opacity:0}
/* 4 · ilk ekran posterleri CSS'ten: yalnız o sayfada ve görünürken iner (gizli görünümde bayt yok) */
html[data-page="home"] #vh .vh-v[data-lv="mikro"]:not([poster]){background:url("../media/video/hero-mikro-poster.webp") 50% 25%/cover no-repeat}
html[data-page="bilim"] #vBilim .k15-bu-bg video:not([poster]){background:url("../media/video/lab-tezgah-poster.webp") 50% 50%/cover no-repeat}
/* 3 · kasıtlı oynat düğmeleri en üstte */
#vHakkimizda .k19-fc>button{z-index:3}
.vplay{z-index:3}
"""

_K23_CORE = r"""/* ===== Revize 23 · Safari video: red durumunda poster + ilk etkileşimde yeniden deneme, gizli görünüm videoları ===== */
window.K23=(()=>{
 /* gizli: hidden bir görünümün içinde ya da başka sayfa görünümü açıkken ana sayfa kabuğunda */
 const hid=v=>!!(v.closest('[hidden]')||(v.closest('#vHome')&&document.querySelector('.site.on-view')));
 const po=v=>{if(v&&v.dataset&&v.dataset.po&&!v.getAttribute('poster'))v.poster=v.dataset.po;};
 const vis=v=>{if(hid(v))return false;const r=v.getBoundingClientRect();return r.width>0&&r.height>0&&r.bottom>0&&r.top<innerHeight;};
 const P=HTMLMediaElement.prototype.play,EV=['pointerdown','touchstart','touchend','keydown','click'];let armed=false;
 const retry=()=>{document.querySelectorAll('video.k23-blocked').forEach(v=>{
   if(v.classList.contains('vh-v')&&!v.classList.contains('on'))return;if(!vis(v))return;
   v.classList.remove('k23-blocked');const p=P.call(v);if(p&&p.catch)p.catch(()=>v.classList.add('k23-blocked'));});
  if(!document.querySelector('video.k23-blocked'))disarm();};
 const arm=()=>{if(armed)return;armed=true;EV.forEach(t=>addEventListener(t,retry,{capture:true,passive:true}));};
 const disarm=()=>{if(!armed)return;armed=false;EV.forEach(t=>removeEventListener(t,retry,{capture:true,passive:true}));};
 HTMLMediaElement.prototype.play=function(){
  const v=this;
  if(v.tagName==='VIDEO'&&!v.controls&&hid(v)){try{v.pause();}catch(e){}return Promise.resolve();}
  const p=P.apply(v,arguments);
  if(v.tagName==='VIDEO'&&p&&p.then)p.then(()=>v.classList.remove('k23-blocked'),err=>{
   if(err&&err.name==='NotAllowedError'&&!v.controls){po(v);v.classList.add('k23-blocked');arm();}});
  return p;};
 /* görünüm değişince gizlenen görünümdeki videolar durur */
 const sweep=()=>document.querySelectorAll('video').forEach(v=>{if(!v.paused&&hid(v))v.pause();});
 const watch=()=>{const mo=new MutationObserver(sweep),s=document.querySelector('.site');
  if(s)mo.observe(s,{attributes:true,attributeFilter:['class']});
  document.querySelectorAll('.view').forEach(x=>mo.observe(x,{attributes:true,attributeFilter:['hidden']}));};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',watch,{once:true});else watch();
 return {hid,po,vis,retry};})();
"""


def revize23(h):
    # ---------------------------------------------------------------- CSS
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 23: </style> sayısı')
    h = h.replace('</style>', _K23_CSS + '</style>')

    # ---------------------------------------------------------------- çekirdek (ilk betiğin başı: hiçbir play() çağrısından önce)
    h = _r23("<script>/* v2: sayfa adresleri.", "<script>\n" + _K23_CORE + "/* v2: sayfa adresleri.", h)

    # ---------------------------------------------------------------- hero: posterler data-po'da (açılışta yalnız ilk slaytınki CSS'ten)
    h = _r23('<video class="vh-v on" muted playsinline preload="none" poster="{{BASE}}media/video/hero-mikro-poster.webp"',
             '<video class="vh-v on" muted playsinline preload="none" data-po="{{BASE}}media/video/hero-mikro-poster.webp"', h)
    h = _r23('<video class="vh-v" muted playsinline preload="none" poster="{{BASE}}media/video/lab-siringa-poster.webp"',
             '<video class="vh-v" muted playsinline preload="none" data-po="{{BASE}}media/video/lab-siringa-poster.webp"', h)
    h = _r23('<video class="vh-v" muted playsinline preload="none" poster="{{BASE}}media/video/premium-poster.jpg"',
             '<video class="vh-v" muted playsinline preload="none" data-po="{{BASE}}media/video/premium-poster.webp"', h)
    # telefon: dikey video ayrı <source> (media); tarayıcı açılışta yatay videoyu hiç istemez
    h = _r23('data-src-m="{{BASE}}media/video/hero-mikro-dikey.mp4"><source src="{{BASE}}media/video/hero-mikro.mp4" type="video/mp4">',
             'data-src-m="{{BASE}}media/video/hero-mikro-dikey.mp4"><source src="{{BASE}}media/video/hero-mikro.mp4" type="video/mp4" media="(min-width:641px)"><source src="{{BASE}}media/video/hero-mikro-dikey.mp4" type="video/mp4">', h)
    # sonraki slayta artık metadata ön yüklemesi yok; posteri 3 sn sonra gelir. Telefon kaynağı yüklemeden önce seçilir
    h = _r23(" if(v.preload==='none'){v.preload='auto';v.load();}\n const nx=vs[(cur+1)%vs.length];if(nx.preload==='none'){nx.preload='metadata';}",
             " K23.po(v);if(v.dataset.srcM&&matchMedia('(max-width:640px)').matches){const s=v.querySelector('source');if(s&&s.getAttribute('src')!==v.dataset.srcM)s.setAttribute('src',v.dataset.srcM);}\n"
             " if(v.preload==='none'){v.preload='auto';v.load();}\n const nx=vs[(cur+1)%vs.length];clearTimeout(go.k23);go.k23=setTimeout(()=>K23.po(nx),3000);", h)
    # panelden gelen hero videosu: yalnız etkin ve yüklenmiş slayt yeniden yüklenir
    h = _r23("if(o.poster)v.poster=o.poster;const s=v.querySelector('source');if(o.mp4&&s){s.src=o.mp4;v.load();}",
             "if(o.poster){v.dataset.po=o.poster;if(v.getAttribute('poster'))v.poster=o.poster;}const s=v.querySelector('source');if(o.mp4&&s){s.src=o.mp4;if(v.classList.contains('on')&&v.preload!=='none')v.load();}", h)

    # ---------------------------------------------------------------- hücre ve Bilim arka plan videoları
    for a in ('lab-tezgah', 'flakon-dna'):
        n = 2 if a == 'lab-tezgah' else 1
        h = _r23('<video class="k15-bgv" muted loop playsinline preload="none" poster="{{BASE}}media/video/%s-poster.webp"' % a,
                 '<video class="k15-bgv" muted loop playsinline preload="none" data-po="{{BASE}}media/video/%s-poster.webp"' % a, h, n)
    h = _r23(" const o=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting){if(off())return;if(!v.src){v.src=v.dataset.src;}const p=v.play();if(p&&p.catch)p.catch(()=>{});}else v.pause();}),{threshold:.1});\n $$('video.k15-bgv').forEach(v=>o.observe(v));}",
             " const ld=v=>{K23.po(v);if(!off()&&!v.getAttribute('src')&&v.dataset.src)v.src=v.dataset.src;};\n"
             " const n=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&!K23.hid(e.target)){ld(e.target);n.unobserve(e.target);}}),{rootMargin:'300px 0px'});\n"
             " const o=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting&&!K23.hid(v)){ld(v);if(off())return;const p=v.play();if(p&&p.catch)p.catch(()=>{});}else v.pause();}),{threshold:.1});\n"
             " $$('video.k15-bgv').forEach(v=>{n.observe(v);o.observe(v);});}", h)

    # ---------------------------------------------------------------- Kurumsal film önizlemesi: poster yalnız ekrana gelince
    h = _r23("if(fc.dataset.po)pv.poster=fc.dataset.po;", "if(fc.dataset.po)pv.dataset.po=fc.dataset.po;", h)
    h = _r23("if(!pv.getAttribute('src'))pv.src=fc.dataset.src;", "K23.po(pv);if(!pv.getAttribute('src'))pv.src=fc.dataset.src;", h)

    # ---------------------------------------------------------------- kasıtlı ▶: tek tıkla sesli; red → sessiz
    h = _r23("v.poster=fc.dataset.po;v.src=fc.dataset.src;fc.appendChild(v);const p=v.play();if(p&&p.catch)p.catch(()=>{});});}}",
             "v.muted=false;v.poster=fc.dataset.po;v.src=fc.dataset.src;fc.appendChild(v);const p=v.play();if(p&&p.catch)p.catch(()=>{v.muted=true;const q=v.play();if(q&&q.catch)q.catch(()=>{});});});}}", h)
    h = _r23("+id+'?autoplay=1&rel=0\"", "+id+'?autoplay=1&playsinline=1&rel=0\"", h)
    h = _r23("'?autoplay=1&rel=0&modestbranding=1'", "'?autoplay=1&playsinline=1&rel=0&modestbranding=1'", h)
    h = _r23("'?autoplay=1&dnt=1'", "'?autoplay=1&playsinline=1&dnt=1'", h)
    h = _r23(" box.innerHTML=k==='mp4'?'<video controls autoplay playsinline src=\"'+esc2(src)+'\"></video>':'<iframe src=\"'",
             " if(k==='mp4'){box.textContent='';const v=document.createElement('video');v.controls=true;v.playsInline=true;v.setAttribute('playsinline','');v.muted=false;v.src=src;box.appendChild(v);box.classList.add('on');\n"
             "  const p=v.play();if(p&&p.catch)p.catch(()=>{v.muted=true;const q=v.play();if(q&&q.catch)q.catch(()=>{});});return;}\n"
             " box.innerHTML='<iframe src=\"'", h)
    h = _r23("allowfullscreen loading=\"lazy\"></iframe>';box.classList.add('on');});",
             "allowfullscreen></iframe>';box.classList.add('on');});", h)

    # ---------------------------------------------------------------- hücre modülü bölüme 300 px kala
    h = _r23("{rootMargin:'700px 0px'}).observe(_h)", "{rootMargin:'300px 0px'}).observe(_h)", h)
    return h
