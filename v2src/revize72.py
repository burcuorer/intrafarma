# -*- coding: utf-8 -*-
"""Revize 72 (24.12.2026) — KOMUT-revize-72.md. Ana sayfa hücre bölümü (#hucre), yalnız masaüstü (>=1024).
Yeni metin yok (k42_e1..3, k42_h1..4). Örnek: revize-72.zip (ornek-hucre.css/js), siteye işlendi.
Madde 1: alıcı hücre eksozom kaynaşınca ~1,8 kat büyür, kaynak hafif küçülür (K42 lay(), S.gw).
Madde 2: sahne bölümün sağ %57'si, tuval kenarlarında yumuşak maske (RTL aynalı).
Madde 3: alt kart yerine üç adımlı şerit + kelime kelime cümle (.k72); hücre adları etiket.
Madde 4: düğmeler 506 px ızgara, 52 px; .k43-cta .k25-btns içine (yalnız masaüstü)."""


def _r72(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 72: eşleşme %d (beklenen %d): %s' % (c, n, a[:100]))
    return h.replace(a, b)


def _css(h, css):
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


JS72 = r"""
/* ===== Revize 72 madde 3–4: hücre anlatım şeridi (masaüstü >=1024) — Salgılanma / Eksozom / Transfer; cümle kelime kelime.
   Telefon/tablette eski kartlar sürer (CSS ile gizlenir/gösterilir). ===== */
{const sec=document.getElementById('hucre'),U=IF.k42;
 if(sec&&U&&U.slot&&U.card){const mq=matchMedia('(min-width:1024px)'),tr=k=>IF.tr(k),d=document.createElement('div');d.className='k72';
  d.innerHTML='<ol aria-hidden="true"></ol><p class="k72-s" role="status"><span class="k48-vh"></span><b aria-hidden="true"></b></p>';
  U.slot.appendChild(d);const ol=d.querySelector('ol'),b=d.querySelector('b'),vh=d.querySelector('.k48-vh');let li=[],w=0,cur=0;
  const adim=()=>{ol.innerHTML=[1,2,3].map(i=>'<li><i></i><span></span></li>').join('');li=[...ol.children];li.forEach((e,i)=>{e.lastChild.textContent=tr('k42_e'+(i+1));});};
  const yaz=s=>{cur=s;const t=String(tr('k42_h'+(s+1))||''),sp=document.createElement('span');vh.textContent=t;
   t.split(/\s+/).filter(Boolean).forEach((k,n)=>{const e=document.createElement('em');e.textContent=k;e.style.setProperty('--n',n);sp.append(e,' ');});
   b.classList.remove('go','x');b.classList.toggle('uz',s===3);b.replaceChildren(sp);void b.offsetWidth;b.classList.add('go');};
  adim();yaz(0);
  const oc=U.card;U.card=s=>{oc(s);if(s<0||s===cur)return;clearTimeout(w);b.classList.add('x');w=setTimeout(()=>yaz(s),300);};
  (IF.onLang=IF.onLang||[]).push(()=>{adim();clearTimeout(w);yaz(cur);});
  const T=[[0,6.5],[6.5,14.5],[14.5,24]];
  (function f(){requestAnimationFrame(f);if(!mq.matches)return;const s=IF.c3&&IF.c3.story&&IF.c3.story();if(!s)return;
   li.forEach((e,i)=>{const p=s.on?Math.max(0,Math.min(1,(s.t-T[i][0])/(T[i][1]-T[i][0]))):s.mode===2?1:0,on=s.on&&s.t>=T[i][0]&&s.t<T[i][1];
    e.firstChild.style.setProperty('--p',p.toFixed(4));e.classList.toggle('on',on||(!s.on&&s.mode===2));e.classList.toggle('run',on&&!s.ps);});})();
  /* madde 4: "Eksozom ürünlerini keşfet" sarmalayıcısı masaüstünde düğme ızgarasına taşınır; altında eski yerine döner */
  const c=sec.querySelector('.k43-cta'),bx=sec.querySelector('.k25-btns');
  if(c&&bx&&window.IF_R72_BTN){const yer=document.createComment('k43-cta');c.before(yer);
   const tas=()=>{if(mq.matches){if(c.parentNode!==bx)bx.append(c);}else if(c.parentNode===bx)yer.after(c);};tas();mq.addEventListener('change',tas);}}}
"""

CSS72_2 = r"""
/* Revize 72 madde 2: sahne bölümün sağ %57'sini üstten alta kaplar; tuval kenarlarında yumuşak geçiş (sol %5, üst/alt %9) */
@media (min-width:1024px){
html[data-page=home] body #hucre.cell-sec.k25{position:relative;overflow:hidden}
html[data-page=home] body #hucre.cell-sec.k25>.cw.cw{z-index:2!important;position:absolute!important;top:0;bottom:0;inset-inline-end:0;inset-inline-start:43%;grid-area:auto!important;align-self:stretch!important;justify-self:stretch!important;width:auto!important;height:auto;max-width:none!important;margin:0!important}
html[data-page=home]:not(.stage-full) body #hucre.cell-sec .cw #stage.stage{height:100%!important;min-height:0;aspect-ratio:auto}
html[data-page=home]:not(.stage-full) body #hucre.cell-sec.k25 .cw .stage.stage>canvas#gl{-webkit-mask-image:linear-gradient(90deg,transparent,#000 5%),linear-gradient(180deg,transparent,#000 9%,#000 91%,transparent);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent,#000 5%),linear-gradient(180deg,transparent,#000 9%,#000 91%,transparent);mask-composite:intersect}
html[data-page=home][dir=rtl]:not(.stage-full) body #hucre.cell-sec.k25 .cw .stage.stage>canvas#gl{-webkit-mask-image:linear-gradient(270deg,transparent,#000 5%),linear-gradient(180deg,transparent,#000 9%,#000 91%,transparent);mask-image:linear-gradient(270deg,transparent,#000 5%),linear-gradient(180deg,transparent,#000 9%,#000 91%,transparent)}
html[data-page=home] body #hucre.cell-sec.k25>:is(.k25-btns,.k42-slot,.hs-h,.k43-cta){z-index:3}
html[data-page=home] body #hucre.cell-sec.k25>:is(.k15-hv,.k16-hv-lab,.k27-vin){z-index:-1}
}
"""

CSS72_3 = r"""
/* Revize 72 madde 3: masaüstünde alt kartlar yerine anlatım şeridi; telefon/tablette şerit yok, kartlar sürer */
#hucre .k72{display:none}
@media (min-width:1024px){
html body #hucre .k42-slot>.k42-card,html:not(.stage-full) body #hucre .k42-card.k42-cb{display:none!important}
html body #hucre .k72{display:grid;gap:16px;max-width:506px;margin-top:4px}
html body #hucre .k42-ov{z-index:5}
html body #hucre .k42-ov .k42-lb.k42-cl{padding:6px 14px 6px 12px;border-radius:99px;background:rgba(14,38,72,.72);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);box-shadow:inset 0 0 0 1px rgba(255,255,255,.16)}
}
#hucre .k72 ol{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:0;padding:0;list-style:none}
#hucre .k72 li{position:relative;padding-top:12px;font:600 13px/1.3 var(--f-b);color:rgba(255,255,255,.62);transition:color .4s}
#hucre .k72 li::before,#hucre .k72 li i{content:"";position:absolute;inset-inline-start:0;top:0;height:3px;border-radius:3px;width:100%;background:rgba(255,255,255,.2)}
#hucre .k72 li i{width:calc(var(--p,0)*100%);background:#6FD3C9}
#hucre .k72 li.on{color:#fff}
#hucre .k72 li i::after{content:"";position:absolute;inset-inline-end:-6px;top:50%;width:12px;height:12px;margin-top:-6px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#BFF1EA 35%,#4CBDB4 75%);box-shadow:0 0 0 4px rgba(111,211,201,.22),0 0 14px rgba(111,211,201,.9);opacity:0;transform:scale(.4);transition:opacity .3s,transform .3s}
#hucre .k72 li.on.run i::after,#hucre .k72 li.on i::after{opacity:1;transform:none}
#hucre .k72 li:not(.run) i::after{opacity:0}
#hucre .k72 .k72-s{margin:0}
#hucre .k72 b{display:block;font:700 clamp(24px,2.1vw,32px)/1.2 var(--f-d);letter-spacing:-.01em;color:#fff;transition:opacity .3s}
#hucre .k72 b.x{opacity:0}
#hucre .k72 b>span{background:linear-gradient(90deg,#6FD3C9,rgba(111,211,201,.35)) 0 100%/0 3px no-repeat;padding-bottom:7px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
html[dir=rtl] #hucre .k72 b>span{background-position:100% 100%}
#hucre .k72 b.go>span{background-size:100% 3px;transition:background-size 1.1s cubic-bezier(.22,.8,.3,1) .15s}
#hucre .k72 b em{display:inline-block;font-style:normal;opacity:0;transform:translateY(.45em)}
#hucre .k72 b.go em{opacity:1;transform:none;transition:opacity .45s,transform .55s cubic-bezier(.2,.8,.3,1);transition-delay:calc(var(--n)*85ms)}
#hucre .k72 b.uz{font:500 17px/1.55 var(--f-b);letter-spacing:0;color:rgba(255,255,255,.92)}
#hucre .k72 b.uz>span{background:none;display:block;position:relative;padding:0;padding-inline-start:18px}
#hucre .k72 b.uz>span::before{content:"";position:absolute;inset-inline-start:0;top:.3em;bottom:.3em;width:3px;border-radius:3px;background:#6FD3C9;transform:scaleY(0);transform-origin:top}
#hucre .k72 b.uz.go>span::before{transform:none;transition:transform 1.2s cubic-bezier(.22,.8,.3,1)}
#hucre .k72 b.uz.go em{transition-delay:calc(var(--n)*28ms)}
@media (prefers-reduced-motion:reduce){#hucre .k72 *,#hucre .k72 *::before,#hucre .k72 *::after{transition:none!important}}
"""

CSS72_4 = r"""
/* Revize 72 madde 4: düğmeler tek ızgara (506 px): yeşil üstte tam genişlik, altında eşit iki mavi; üçü 52 px, aralık 12 px */
@media (min-width:1024px){
html[data-page=home] body #hucre.cell-sec.k25>.k25-btns.k25-btns{display:grid!important;grid-template-columns:1fr 1fr;gap:12px;width:506px;max-width:100%}
html[data-page=home] body #hucre .k25-btns>.k42-go.k42-go{grid-column:1/-1;width:100%;box-sizing:border-box;height:52px;min-height:0;margin:0}
html[data-page=home] body #hucre .k25-btns .b-pri{width:100%;box-sizing:border-box;height:52px;min-height:0;justify-content:space-between;padding-block:0;white-space:nowrap;margin:0}
html[data-page=home] body #hucre.cell-sec .k25-btns .k43-cta{display:block;margin:0!important;grid-area:auto}
html[data-page=home] body #hucre.cell-sec.k25>.hs-h{max-width:506px}
}
"""


def revize72(h, madde='1234'):
    if '1' in madde:
        h = _r72("  const zs=ez(clamp(S.zs)),pb=ez(clamp(S.pb)),k=desk()?.95:.8;\n  const x1=ax-sg*vw*.2*zs,r1=aR*(1-.12*zs),x2=((sg>0?.27:.73)-.5)*vw;\n  const RS=aR*k,R2=RS*.68;",
                 "  const zs=ez(clamp(S.zs)),pb=ez(clamp(S.pb)),k=desk()?.86:.8;\n  const x1=ax-sg*vw*.23*zs,r1=aR*(1-.27*zs),x2=((sg>0?.29:.71)-.5)*vw;\n"
                 "  /* Revize 72 madde 1: alıcı hücre başta küçük; eksozom kaynaşınca ~1,8 kat büyür, kaynak hafif küçülür; kapanışta büyük kalır */\n"
                 "  S.gw=(S.gw||0)+(((S.on&&S.t>=TT.fuse+.3)||(!S.on&&S.mode===2)?1:0)-(S.gw||0))*Math.min(1,dt*1.3);\n"
                 "  const gw=ez(clamp(S.gw)),RS=aR*k*(1-.13*gw),R2=aR*k*lerp(.54,desk()?.96:.82,gw);", h)
        h = _r72("Object.assign(S,{ps:false,on:true,t:0,mode:1,", "Object.assign(S,{ps:false,on:true,t:0,gw:0,mode:1,", h)
        h = _r72("Object.assign(S,{ps:false,on:false,mode:0,step:-1,zs:0,pb:0,rv:0});", "Object.assign(S,{ps:false,on:false,mode:0,step:-1,zs:0,pb:0,rv:0,gw:0});", h)
    if '2' in madde:
        h = _css(h, CSS72_2)
    if '3' in madde:
        h = _r72("{const sec=document.getElementById('hucre'),K=IF.k42;", JS72.replace('window.IF_R72_BTN', ('1' if '4' in madde else '0')) + "{const sec=document.getElementById('hucre'),K=IF.k42;", h)
        h = _css(h, CSS72_3)
    if '4' in madde:
        h = _css(h, CSS72_4)
    return h
