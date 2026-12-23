# -*- coding: utf-8 -*-
"""Revize 20 (05.12.2026): ürün uygulama videoları (YouTube) — docs/revize-20-urun-uygulama-videolari.md
1) veri: ürün.videolar = [{baslik, youtube, sure, alan, dil}] (0–6); Revize 70: bağlantısı olmayan kayıt gösterilmez, alan yoksa bölüm yok
2) gösterim: mevcut .yt kutusu (çerez onaylı, tıklayınca yüklenir); link boşsa yer tutucu kart
3) Pro ürün penceresi: "Uygulama Videoları" bölümü (açıklamanın altında, sekmelerin üstünde); pencere kapanınca video durur
   Kurumsal ürün detayı: kilitli kart (dolu video yoksa hiç yok); klinik alan sayfası: eşleşen dolu video varsa kilitli şerit
Pro giriş/geçiş işleyişine dokunulmaz. Birebir eşleşme; eşleşmezse durur."""


def _r20(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 20: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


_R20_JS = r"""
/* ===== Revize 20 · ürün uygulama videoları (YouTube) =====
   Veri: ürün.videolar = [{baslik, youtube (tam link ya da kimlik), sure, alan (klinik alan anahtarı), dil}] — en fazla 6.
   Alan hiç yoksa prototipte 2 boş kayıt (yer tutucu). Kapak görseli (i.ytimg.com) yalnız medya çerezine izin verildiyse yüklenir. */
{const ytId=u=>{u=String(u||'').trim();if(!u)return '';const m=u.match(/(?:youtu\.be\/|[?&]v=|\/shorts\/|\/embed\/|\/live\/)([\w-]{11})/);return m?m[1]:(/^[\w-]{11}$/.test(u)?u:'');};
 const VL=p=>{const v=Array.isArray(p&&p.videolar)?p.videolar:[];return v.slice(0,6).map((o,i)=>({t:String(o&&o.baslik||'').trim()||tr('k20_def')+' '+(i+1),id:ytId(o&&o.youtube),s:String(o&&o.sure||'').trim(),a:String(o&&o.alan||'').trim()})).filter(x=>x.id);}; /* Revize 70 madde 3: bağlantı yoksa bölüm yok */
 const md=()=>{try{const c=IF.consent&&IF.consent();return !!(c&&(c.md||(window.IF_CK&&IF_CK.simple)));}catch(e){return false;}};
 const cov=id=>'https://i.ytimg.com/vi/'+id+'/hqdefault.jpg';
 const PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.5"/><path d="M10 8.2v7.6l6-3.8z"/></svg>';
 const LOCK='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/></svg>';
 const card=v=>v.id?'<figure class="k20-v"><div class="yt" data-yt="'+esc2(v.id)+'" data-title="'+esc2(v.t)+'"'+(md()?' data-poster="'+cov(v.id)+'"':'')+'></div><figcaption><b>'+esc2(v.t)+'</b>'+(v.s?'<small>'+esc2(v.s)+'</small>':'')+'</figcaption></figure>'
  :'<figure class="k20-v k20-ph" aria-disabled="true"><div class="k20-ph-b">'+PLAY+'<span data-t="k20_soon">'+esc2(tr('k20_soon'))+'</span></div><figcaption><b>'+esc2(v.t)+'</b></figcaption></figure>';
 /* Pro ürün penceresi */
 const Q=s=>document.querySelector(s);let CUR=null;
 const proDraw=p=>{const old=Q('#zoom .k20-pv');if(old)old.remove();if(!p)return;const L=VL(p);if(!L.length)return;const tb=Q('#zTabs');if(!tb)return;
  const s=document.createElement('section');s.className='k20-pv'+(L.length>2?' k20-sc':'');s.setAttribute('aria-labelledby','k20PvH');
  s.innerHTML='<h4 id="k20PvH" data-t="k20_h">'+esc2(tr('k20_h'))+'</h4><div class="k20-g">'+L.map(card).join('')+'</div>';tb.before(s);if(IF.ytInit)IF.ytInit();};
 const pe=window.proExtra;if(pe)window.proExtra=p=>{pe(p);CUR=p;proDraw(p);};
 const pr=window.proRestore;if(pr)window.proRestore=()=>{pr();CUR=null;proDraw(null);};
 const z=Q('#zoom');if(z){let was=false;new MutationObserver(()=>{const on=!z.hidden&&z.classList.contains('open');if(was&&!on&&Q('#zoom .k20-pv iframe'))proDraw(CUR);was=on;}).observe(z,{attributes:true,attributeFilter:['hidden','class']});}
 /* Kurumsal ürün detayı: kilitli kart (dolu video yoksa hiç yok) */
 const lock=(cover,img,extra)=>{const bg=cover?cov(cover):img;return '<div class="k20-lk'+(extra||'')+'"><span class="k20-lk-bg"'+(bg?' style="background-image:url(&quot;'+esc2(encodeURI(bg))+'&quot;)"':'')+'></span>'
  +'<div class="k20-lk-in">'+LOCK+'<b data-t="k20_lock">'+esc2(tr('k20_lock'))+'</b><button type="button" class="k20-go"><span data-t="g_go">'+esc2(tr('g_go'))+'</span></button></div></div>';};
 window.k20Lock=p=>{const o=document.querySelector('#ucD .k20-lk');if(o)o.remove();const F=VL(p).filter(v=>v.id);if(!F.length)return;
  const at=document.querySelector('#ucD .ux')||document.querySelector('#ucD .uc-dg');if(!at)return;
  at.insertAdjacentHTML('afterend',lock(md()?F[0].id:'',p.img||'',''));const b=document.querySelector('#ucD .k20-lk .k20-go');
  if(b)b.addEventListener('click',()=>{IF.after=p.n;IF.openGate();});};
 {const u=new URLSearchParams(location.search).get('urun');const P=(window.IFD&&IFD.PRODS)||[];if(u&&window.IFU&&IFU.slug){const p=P.find(x=>IFU.slug(x.n)===u);if(p&&document.querySelector('#ucD .uc-dg')&&!document.querySelector('#ucD .k20-lk'))k20Lock(p);}}
 /* Klinik alan sayfası: bu alandaki dolu videolar (kilitli kartlar), yoksa şerit yok */
 const alanStrip=()=>{const v=document.getElementById('vAlan');if(!v)return;const o=v.querySelector('.k20-as');if(o)o.remove();
  const k=new URLSearchParams(location.search).get('alan')||'';if(!k)return;const P=((window.IFD&&IFD.PRODS)||[]);const L=[];
  P.forEach(p=>VL(p).forEach(x=>{if(x.id&&x.a===k)L.push({p,x});}));if(!L.length)return;
  const s=document.createElement('section');s.className='k20-as';
  s.innerHTML='<div class="k20-as-in"><h2 data-t="k20_alan_h">'+esc2(tr('k20_alan_h'))+'</h2><div class="k20-as-g">'+L.map(({p,x})=>'<figure class="k20-v">'+lock(md()?x.id:'',p.img||'',' k20-sm')+'<figcaption><b>'+esc2(x.t)+'</b><small>'+esc2(p.n)+(x.s?' · '+esc2(x.s):'')+'</small></figcaption></figure>').join('')+'</div></div>';
  const last=[...v.querySelectorAll('.al-g')].pop();if(last)last.after(s);else v.appendChild(s);
  s.querySelectorAll('.k20-go').forEach((b,i)=>b.addEventListener('click',()=>{IF.after=L[i].p.n;IF.openGate();}));};
 window.k20Alan=alanStrip;setTimeout(alanStrip,600);
 IF.onLang.push(()=>{if(CUR)proDraw(CUR);alanStrip();});}
"""

_R20_CSS = r"""
/* ===================== Revize 20 · uygulama videoları ===================== */
#zoom .k20-pv{margin:18px 0 20px}
#zoom .k20-pv h4{margin:0 0 12px;font:700 17px/1.3 var(--f-d);color:var(--k-d)}
.k20-g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.k20-sc .k20-g{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:calc(50% - 8px);overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px;scrollbar-width:thin}
.k20-sc .k20-g>.k20-v{scroll-snap-align:start}
.k20-v{margin:0;min-width:0}
.k20-v .yt,.k20-v .k20-ph-b,.k20-v .k20-lk{border-radius:18px;box-shadow:0 10px 26px rgba(18,54,95,.10);aspect-ratio:16/9}
.k20-v .yt>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.k20-v .yt .yt-play b{display:none}
.k20-v figcaption{display:flex;justify-content:space-between;align-items:baseline;gap:10px;padding:10px 4px 0}
.k20-v figcaption b{font:700 15px/1.35 var(--f-b);color:var(--k-d);min-width:0}
.k20-v figcaption small{flex:none;font-size:12px;color:var(--k-tx2)}
.k20-ph-b{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;background:var(--k-z);color:var(--k-tx2);cursor:default}
.k20-ph-b svg{width:46px;height:46px;fill:none;stroke:currentColor;stroke-width:1.4;opacity:.4}
.k20-ph-b svg path{fill:currentColor;stroke:none}
.k20-ph-b span{font-size:12px;font-weight:600;letter-spacing:.02em;padding:4px 10px;border-radius:999px;background:#fff;color:var(--k-tx2)}
.k20-ph figcaption b{color:var(--k-tx2)}
@media (max-width:760px){.k20-g{grid-template-columns:1fr}.k20-sc .k20-g{grid-auto-flow:row;grid-auto-columns:auto;overflow:visible}}
/* kilitli kart */
.k20-lk{position:relative;overflow:hidden;border-radius:22px;background:var(--k-d);min-height:220px;display:grid;place-items:center;margin:28px 0;box-shadow:0 14px 34px rgba(18,54,95,.14)}
.k20-lk-bg{position:absolute;inset:-24px;background:var(--k-d) center/cover no-repeat;filter:blur(18px) saturate(1.1);opacity:.55;transform:scale(1.05)}
.k20-lk::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,42,74,.35),rgba(14,42,74,.7))}
.k20-lk-in{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center;gap:12px;padding:28px 24px;text-align:center;color:#fff}
.k20-lk-in svg{width:34px;height:34px;fill:none;stroke:#fff;stroke-width:1.6;stroke-linecap:round}
.k20-lk-in b{font:700 18px/1.35 var(--f-d)}
.k20-go{border:0;border-radius:999px;padding:12px 22px;background:#fff;color:var(--k-d);font:700 14px/1 var(--f-b);cursor:pointer;transition:background .25s,color .25s}
.k20-go:hover,.k20-go:focus-visible{background:var(--k-aq);color:var(--k-dd)}
.k20-lk.k20-sm{margin:0;min-height:0;aspect-ratio:16/9}
.k20-lk.k20-sm .k20-lk-in{gap:8px;padding:14px}
.k20-lk.k20-sm .k20-lk-in b{font-size:15px}
.k20-lk.k20-sm .k20-go{padding:9px 16px;font-size:13px}
/* klinik alan şeridi */
#vAlan .k20-as{padding:clamp(32px,4vw,56px) 0}
#vAlan .k20-as-in{max-width:1240px;margin:0 auto}
#vAlan .k20-as h2{margin:0 0 18px;font:700 clamp(22px,2.2vw,28px)/1.2 var(--f-d);color:var(--k-d)}
#vAlan .k20-as-g{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(260px,32%);gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px}
#vAlan .k20-as-g>.k20-v{scroll-snap-align:start}
@media (max-width:760px){#vAlan .k20-as-g{grid-auto-columns:82%}}
"""


def revize20(h):
    h = _r20("kutu3d:p.kutu3d||'',", "kutu3d:p.kutu3d||'',videolar:Array.isArray(p.videolar)?p.videolar:undefined,", h)
    h = _r20("const g=$('#ucGate');if(g)g.addEventListener('click',()=>{IF.after=p.n;IF.openGate();});ucExtra(p,L);",
             "const g=$('#ucGate');if(g)g.addEventListener('click',()=>{IF.after=p.n;IF.openGate();});ucExtra(p,L);if(window.k20Lock)k20Lock(p);", h)
    h = _r20("/* Revize 3 · görsel odak noktası:", _R20_JS.lstrip('\n') + "/* Revize 3 · görsel odak noktası:", h)
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 20: stil bloğu sayısı')
    return h.replace('</style>', _R20_CSS + '</style>')
