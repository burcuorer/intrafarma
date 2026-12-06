# -*- coding: utf-8 -*-
"""Revize 25 (06.12.2026): hücre bölümü iki sütun, tek ekrana sığar — docs/revize-25-hucre-kompakt.md
Masaüstü (≥ 1024 px): 1180 px kapsayıcı, iki sütun (5fr / 6fr, 48 px), dikeyde ortalı. Solda eyebrow, başlık,
metin, yönlendirme, butonlar, 3 adım (kompakt dikey liste); sağda sahne min(460px, 58vh). Açılır pencere
sahnede baloncuğun yanında, en fazla 300 px.
Tablet / telefon: tek sütun, başlık → sahne (380 / 300 px) → butonlar → 3 adım.
Butonlar: sol sütundakiler sahnedeki özgün düğmelerin kopyasıdır ve onlara tıklar. Özgünler sahnede kalır,
yalnız genel görünümde gizlenir; Pro geçişi, kapı ve hücre davranışı aynıdır.
Birebir eşleşme; eşleşmezse durur."""


def _r25(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 25: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


_S = 'html[data-page=home] body #hucre.cell-sec.k25'          # bölüm (JS .k25 ekler; JS yoksa eski düzen)
_N = 'html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25'  # Pro / tam ekran dışında

_K25_CSS = r"""
/* ===== Revize 25 · hücre bölümü iki sütun, tek ekrana sığar ===== */
/* sahnedeki özgün butonlar genel görünümde gizli (sol sütundaki kopyaları onlara tıklar); tam ekran ve Pro'da eskisi gibi */
{N} #pub .pub-hero{display:none!important}
{S} .k25-btns{display:flex;flex-wrap:wrap;align-items:center;gap:12px;position:relative;z-index:3}
{S} .k25-btns .b-tour{display:inline-flex!important}
html.tip-on body #hucre.cell-sec.k25 .k25-btns .k25-em{animation:tipM 1.8s ease-out infinite}
/* 3 adım: kart değil, kompakt dikey liste; hepsi tam opak, etkin adımda başta aqua çizgi */
{S} .k18-steps{display:flex!important;flex-direction:column;gap:14px;max-width:none!important;margin:0!important;padding:0!important}
{S} .k18-steps li,{S} .k18-steps li.on,{S} .k18-steps.k18-all li{display:flex;align-items:center;gap:12px;opacity:1!important;padding:2px 0!important;padding-inline-start:14px!important;
 background:none!important;border:0!important;border-inline-start:2px solid rgba(255,255,255,.18)!important;border-radius:0!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
{S} .k18-steps li.on{border-inline-start-color:var(--k-aq)!important}
{S} .k18-steps .k18-si{flex:none;width:32px!important;height:32px!important;border-radius:10px}
{S} .k18-steps .k18-si svg{width:18px!important;height:18px!important}
{S} .k18-steps .k18-sx{display:flex;flex-direction:column;gap:1px;min-width:0}
{S} .k18-steps .k18-sx small{min-height:0!important;margin:0!important;font-size:10.5px!important;line-height:1.3!important;letter-spacing:.08em}
{S} .k18-steps .k18-sx b{font-size:15px!important;line-height:1.3!important;margin:0!important}
{S} .k18-steps .k18-sx>span{font-size:14px!important;line-height:1.4!important;margin:0!important}

@media (min-width:1024px){
 {S}{display:grid!important;box-sizing:border-box;grid-template-columns:minmax(0,5fr) minmax(0,6fr);
  grid-template-rows:1fr auto auto auto auto 1fr;grid-template-areas:". s" "h s" "t s" "b s" "p s" ". s";
  column-gap:48px;align-items:start;min-height:0!important;max-height:100vh;
  padding:72px max(24px,calc((100% - 1180px) / 2))!important}
 {S}>.hs-h.k22-hh{grid-area:h;display:block!important;margin:0!important;padding:0!important;max-width:none!important}
 {S}>.hs-h.k22-hh::before{display:none!important}
 {S}>.hs-h.k22-hh>.eyebrow{margin:0 0 10px!important}
 {S}>.hs-h.k22-hh>h2{margin:0 0 14px!important;font-size:clamp(32px,3.2vw,48px)!important;line-height:1.08!important}
 {S}>.hs-h.k22-hh>p:not(.eyebrow){margin:0!important;max-width:480px!important;font-size:17px!important;line-height:1.55!important}
 {S}>.cell-tip{grid-area:t;justify-self:start;margin:14px 0 0!important;padding-inline:0!important;text-align:start}
 {S}>.k25-btns{grid-area:b;margin-top:18px}
 {S}>.k18-steps{grid-area:p;margin-top:24px!important}
 {S}>.cw{grid-area:s;align-self:center;width:100%;max-width:none!important;margin:0!important;padding:0!important}
 {N} .cw .stage.stage.stage,{N} .cw .stage.stage.stage.x-open{height:min(460px,58vh)!important}
 /* açılır pencere: en fazla 300 px, baloncuğun yanında (konumu JS hesaplar), sayfa dışına taşmaz */
 {N} #stage.stage{overflow:visible!important}
 {N} #stage .x-info.k25-xi{width:300px!important;max-width:300px!important;left:var(--k25x)!important;top:var(--k25y)!important;right:auto!important;bottom:auto!important}
 {N} #stage .x-info.k25-xi::before{display:none!important}
}
/* kısa dizüstü ekranları: dış boşluk ve aralıklar sıkışır, bölüm tek ekranda kalır */
@media (min-width:1024px) and (max-height:820px){
 {S}{padding-block:40px!important}
 {S}>.k18-steps{margin-top:18px!important;gap:10px!important}
 {S}>.k25-btns{margin-top:14px}
 {S}>.hs-h.k22-hh>p:not(.eyebrow){font-size:16px!important}
}
@media (max-width:1023px){
 {S}>.k25-btns{justify-content:center;margin:16px auto 0;padding-inline:16px}
 {S} .k25-btns .k25-em{display:none!important}   /* tablet ve telefonda eskisi gibi yalnız giriş butonu */
 {S}>.k18-steps{max-width:560px!important;margin:22px auto 0!important;padding-inline:16px!important}
 {N} .cw .stage.stage.stage:not(.x-open){height:380px!important}
}
@media (min-width:760px) and (max-width:1023px){
 {S}>.hs-h.k22-hh{display:block!important}
 {S}>.hs-h.k22-hh>.eyebrow{margin:0 0 8px!important}
 {S}>.hs-h.k22-hh>h2{margin:0 0 12px!important}
 {S}>.hs-h.k22-hh>p:not(.eyebrow){max-width:640px!important}
}
@media (max-width:759px){
 {N} .cw .stage.stage.stage:not(.x-open){height:300px!important}
}
""".replace('{N}', _N).replace('{S}', _S)

_K25_JS = r"""
/* ===== Revize 25 · hücre bölümü iki sütun: sol sütunda butonlar. Kopyalar sahnedeki özgün düğmelere tıklar,
   özgünler sahnede kalır (Pro geçişi ve kapı aynı). Açılır pencere masaüstünde baloncuğun yanında, en fazla 300 px ===== */
{const sec=document.getElementById('hucre'),cw=sec&&sec.querySelector('.cw'),st=document.getElementById('stage'),
  g=document.querySelector('#pub .pub-hero [data-gate]'),hb=g&&g.parentElement,ob=()=>document.getElementById('emitBtn')||document.getElementById('tourBtn'),em=ob();
 if(sec&&cw&&st&&g&&hb&&em&&!sec.querySelector('.k25-btns')){
  const kopya=o=>{const c=o.cloneNode(true);['id','data-gate','data-magnet'].forEach(a=>c.removeAttribute(a));c.querySelectorAll('[id]').forEach(x=>x.removeAttribute('id'));return c;};
  const box=document.createElement('div');box.className='k25-btns';
  const cg=kopya(g),ce=kopya(em);ce.classList.add('k25-em');box.append(cg,ce);
  cg.addEventListener('click',e=>{e.preventDefault();g.click();});
  ce.addEventListener('click',e=>{e.preventDefault();const o=ob();if(o)o.click();});
  /* özgün "Eksozom salgılat" düğmesinin durumu (etiket, oynuyor / durdu) kopyaya yansır. Hücre modülü yüklenince
     tourBtn yerini emitBtn'e bırakır; bu yüzden düğmelerin kapsayıcısı izlenir */
  const esle=()=>{const o=ob();if(!o)return;const c=kopya(o);ce.className=c.className+' k25-em';ce.innerHTML=c.innerHTML;
   ['aria-label','aria-pressed','title'].forEach(a=>{if(o.hasAttribute(a))ce.setAttribute(a,o.getAttribute(a));else ce.removeAttribute(a);});};
  esle();new MutationObserver(esle).observe(hb,{attributes:true,childList:true,subtree:true,characterData:true});
  cw.after(box);sec.classList.add('k25');
  /* açılır pencere konumu: halkanın (büyüteç) yanında; sığmazsa altında. Sol sütuna taşabilir, sayfa dışına taşmaz */
  const desk=matchMedia('(min-width:1024px)');let raf=0;
  const yerlestir=()=>{raf=0;const xi=st.querySelector('.x-info'),ring=st.querySelector('.x-ring');
   if(!xi)return;const on=desk.matches&&!document.documentElement.classList.contains('stage-full')&&xi.classList.contains('on')&&ring;
   xi.classList.toggle('k25-xi',!!on);if(!on)return;
   const S=st.getBoundingClientRect(),R=ring.getBoundingClientRect(),W=300,G=16,H=xi.offsetHeight||260,vw=document.documentElement.clientWidth;
   let x=R.left-S.left-W-G;                /* halkanın solunda */
   if(S.left+x<16)x=R.right-S.left+G;      /* sığmazsa sağında */
   let y=R.top-S.top+R.height/2-H/2;
   if(S.left+x+W>vw-16){x=Math.min(Math.max(R.left-S.left+R.width/2-W/2,16-S.left),vw-16-W-S.left);y=R.bottom-S.top+G;}
   y=Math.max(8,Math.min(y,S.height-H-8));
   xi.style.setProperty('--k25x',Math.round(x)+'px');xi.style.setProperty('--k25y',Math.round(y)+'px');
   raf=requestAnimationFrame(yerlestir);};
  new MutationObserver(()=>{if(!raf)raf=requestAnimationFrame(yerlestir);}).observe(st,{attributes:true,attributeFilter:['class'],subtree:true});
 }}
"""


def revize25(h):
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 25: </style> sayısı')
    h = h.replace('</style>', _K25_CSS + '</style>')
    h = _r25("})();\n\n\n</script>\n\n<script type=\"importmap\">", "})();\n" + _K25_JS + "\n\n</script>\n\n<script type=\"importmap\">", h)
    return h
