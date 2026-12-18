# -*- coding: utf-8 -*-
"""Revize 43 (18.12.2026) — KOMUT-revize-43-hucre-kalite.md: hücre animasyonu boyut, keskinlik, iç kısım, organel etiketleri, kapanış kartı.
Revize 42 akışı (storyboard) aynen kalır. Pro alanındaki hücre etkilenmez (görünüm ayarları yalnız genel sitede, K22 katsayısı k ile)."""

import json as _json43


def _r43(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 43: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css43(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


# ---------------------------------------------------------------------------
# Madde 1 — kaynak hücre alıcıdan büyük: alıcı çapı = kaynak çapının %68'i (masaüstü ve telefonda aynı oran)
# ---------------------------------------------------------------------------
def _m1(h):
    h = _r43("const zs=ez(clamp(S.zs)),pb=ez(clamp(S.pb)),k=desk()?.62:.52;",
             "const zs=ez(clamp(S.zs)),pb=ez(clamp(S.pb)),k=desk()?.74:.62;", h)
    h = _r43("const R2=aR*k;S.rc.wx=((sg>0?.75:.25)-.5)*vw;S.rc.wy=ay;S.rc.wr=R2;\n  return[lerp(x1,x2,pb),ay,lerp(r1,R2,pb)];}",
             "const RS=aR*k,R2=RS*.68;S.rc.wx=((sg>0?.75:.25)-.5)*vw;S.rc.wy=ay;S.rc.wr=R2;S.sr=lerp(r1,RS,pb);\n  return[lerp(x1,x2,pb),ay,S.sr];}", h)
    return h


# ---------------------------------------------------------------------------
# Madde 2 — keskinlik: DPR 2'ye kadar, düşürme alt sınırı 1.0 ve yalnız ≥3 sn yavaşlıkta, akışta kilitli;
# iç görüntü (kırılma dokusu) telefonda da tam çözünürlük; anisotropy en yüksek; akışta toz/parçacık azalır;
# genel sitedeki %10 gri karışım ve pürüzlülük artışı kapalı
# ---------------------------------------------------------------------------
def _m2(h):
    h = _r43("let DPR=Math.min(window.devicePixelRatio||1,1.5);", "let DPR=Math.min(window.devicePixelRatio||1,2);", h)
    h = _r43("let visible=true,fAvg=16,fLast=performance.now(),fCount=0,skip=0;",
             "let visible=true,fAvg=16,fLast=performance.now(),fCount=0,skip=0,slow43=0;", h)
    h = _r43(" if(++fCount%60===0&&fAvg>21&&DPR>.65){DPR=Math.max(.65,DPR-.15);renderer.setPixelRatio(DPR);resize();}",
             " if(++fCount%30===0){if(fAvg>21&&DPR>1&&!K42.S.on){if(!slow43)slow43=now;else if(now-slow43>=3000){DPR=Math.max(1,DPR-.25);renderer.setPixelRatio(DPR);resize();slow43=0;}}else slow43=0;}", h)
    h = _r43("const n=W<760;RTS=n?.75:1;", "const n=W<760;RTS=1;", h)
    h = _r43("t.anisotropy=8;", "t.anisotropy=renderer.capabilities.getMaxAnisotropy();", h)
    h = _r43("scene.add(dust);}", "scene.add(dust);IF.k43d=dust;}", h)
    h = _r43(" K42.upd(dt);\n",
             " K42.upd(dt);\n if(IF.k43d){const g=IF.k43d.geometry,n=g.attributes.position.count;g.setDrawRange(0,K42.S.on?Math.ceil(n*.45):n);}\n", h)
    h = _r43("K22.exo();", "K22.exo();if(K42.S.on)exo.forEach((e,i)=>{if(i%4===0)e.m.visible=false;});", h)
    h = _r43("outgoingLight=mix(outgoingLight,vec3(l22),.10*uK22);", "outgoingLight=mix(outgoingLight,vec3(l22),0.0*uK22);", h)
    h = _r43("m.roughness=Math.min(1,o.r+.05*k);", "m.roughness=o.r;", h)
    return h


# ---------------------------------------------------------------------------
# Madde 3 — iç kısım daha görünür (yalnız genel site; k=1 genel, k=0 Pro):
# zarda yansıma/iridescence/clearcoat azalır (kenar parlaması aynı), organeller daha doygun ve parlak, iç ışık artar
# ---------------------------------------------------------------------------
_K22_43 = ("   FM.forEach(m=>{m.opacity=1-.4*k;m.depthWrite=k<.5;});\n"
           "   {const o=O.get(memMat);if(o){memMat.iridescence=o.ir*q*(1-.55*k);memMat.clearcoat=o.cc*q*(1-.55*k);memMat.specularIntensity=o.sp*q*(1-.45*k);memMat.envMapIntensity=o.env*q*(1-.35*k);}}\n"
           "   [nucMat,erMat,brMat].forEach(m=>{const o=O.get(m);if(!o)return;m.color.copy(o.pc?o.c.clone().lerp(o.pc,k):o.c).multiplyScalar(1+.14*k);});\n"
           "   [golgiMat,golgiVes,mitoMat].forEach(m=>{const o=O.get(m);if(!o)return;m.color.copy(o.pc?o.c.clone().lerp(o.pc,k*.55):o.c).offsetHSL(0,.12*k,.04*k);});\n")


def _m3(h):
    h = _r43("   FM.forEach(m=>{m.opacity=1-.4*k;m.depthWrite=k<.5;});\n", _K22_43, h)
    h = _r43("rim.intensity=L0.rim*q;innerL.intensity=L0.inner*q;", "rim.intensity=L0.rim*q;innerL.intensity=L0.inner*q*(1+.35*k);", h)
    return h


# ---------------------------------------------------------------------------
# Madde 4 — organel etiketleri: boşta ve akış bitince görünür, organelin ekrandaki yerini izler,
# birbirine / başlığa / alıcı hücreye binmez; "Keşfedin" ile 0.4 sn'de kaybolur; telefonda 3 etiket, ≥12 px
# ---------------------------------------------------------------------------
_LB43_HEAD = r"""  /* Revize 43 madde 4: organel etiketleri — boşta ve akış bitince; organelin ekrandaki yerini izler, çakışmaz; telefonda 3 etiket */
  const lOn=!S.on&&(S.mode===0||(S.mode===2&&S.pb>.97))&&pub()&&!sec.classList.contains('k42-rmo');
  const fresh=!((S.la||0)>.001),nw=performance.now(),lrd=Math.min(.1,(nw-(S.lt||nw))/1000);S.lt=nw;S.la=clamp((S.la||0)+(lOn?1:-1)*lrd/.4);LBS.style.opacity=S.la.toFixed(3);LBS.classList.toggle('on',S.la>.001);
  if(S.la>.001){A.g.updateMatrixWorld(true);const r=(S.sr?S.sr/vh*H:SC.r)*1.1,cx=SC.x,cy=SC.y,ux=-so.x+4,uX=cwR.width-so.x-4,LH=22;
   if((S.lwT=(S.lwT||0)+dt)>1){S.lwT=0;LB.forEach(e=>{e._w=0;});}
"""
_LB43_TAIL = r"""
   const bx=[];
   LB.forEach((el,i)=>{const hid=(!dk||S.mode===2)&&(i===1||i===4);el.style.display=hid?'none':'';if(hid){LL[i].style.opacity=0;return;}
    const[px,py]=w2p(an[i]),back=an[i].z<A.g.position.z-SC.aR*.25;
    let dx=px-cx,dy=py-cy;if(Math.hypot(dx,dy)<r*.15){dx=sg*LOFF[i][0];dy=LOFF[i][1];}
    const n=Math.hypot(dx,dy)||1;dx/=n;dy/=n;
    let al=Math.abs(dx)<.4?'m':(dx>0?'s':'e');
    if(S.mode===2&&al!=='m'&&sg*dx>0){al='m';dy=(dy<0?-1:1)*Math.max(.92,Math.abs(dy));dx*=.35;}
    const rr=r+(al==='m'?20:16),x=cx+dx*rr,w=el._w||(el._w=el.offsetWidth);
    bx.push({el,i,al,px,py,back,y:cy+dy*rr,x0:al==='e'?x-w:al==='m'?x-w/2:x,w});});
   if(S.mode===2){/* akış sonu: solda yer yok — etiketler hücrenin altında iki sütun */
    const cl=[0,0];bx.sort((p,q)=>p.py-q.py).forEach(b=>{const s=b.i===0?1:0;b.al=(s===0)===(sg>0)?'e':'s';
     b.x0=b.al==='e'?cx-14-b.w:cx+14;b.row=cl[s]++;});
    const up=cy+r+22+(Math.max(cl[0],cl[1])-1)*(LH+2)>H-12&&cy-r-22-(Math.max(cl[0],cl[1])-1)*(LH+2)>12;
    bx.forEach(b=>{b.y=up?cy-r-22-b.row*(LH+2):cy+r+22+b.row*(LH+2);});}
   bx.forEach(b=>{b.x0=Math.min(Math.max(b.x0,ux),uX-b.w);
    if(S.mode===2&&S.rc.r>0){const L0=S.rc.cx-S.rc.r*1.1,R0=S.rc.cx+S.rc.r*1.1;if(b.x0<R0&&b.x0+b.w>L0&&Math.abs(b.y-S.rc.cy)<S.rc.r*1.1+LH/2)b.x0=sg>0?Math.max(ux,L0-b.w-4):Math.min(uX-b.w,R0+4);}});
   bx.sort((p,q)=>p.y-q.y);
   for(let k=0;k<4;k++)for(let a=0;a<bx.length;a++)for(let c=a+1;c<bx.length;c++){const p=bx[a],q=bx[c];if(p.x0<q.x0+q.w+6&&q.x0<p.x0+p.w+6&&q.y-p.y<LH+4){const d=(LH+4-(q.y-p.y))/2;p.y-=d;q.y+=d;}}
   const kk=1-Math.exp(-lrd*6);
   bx.forEach(b=>{const el=b.el,y=clamp(b.y,12,H-12);
    if(el._x==null||fresh){el._x=b.x0;el._y=y;}else{el._x+=(b.x0-el._x)*kk;el._y+=(y-el._y)*kk;}
    el.classList.toggle('e',b.al==='e');
    el.style.transform='translate('+(so.x+el._x).toFixed(1)+'px,'+(so.y+el._y).toFixed(1)+'px) translate(0,-50%)';
    const lx=b.al==='e'?el._x+b.w-3.5:el._x+3.5;
    setL(LL[b.i],so.x+lx,so.y+el._y,so.x+b.px,so.y+b.py,(b.back?.35:.75)*S.la);});}
  else LL.forEach(l=>{l.style.opacity=0;});
"""

_CSS43_4 = r"""
/* ==== Revize 43 madde 4 — organel etiketleri (opaklık betikle, 0.4 sn) ==== */
html body #hucre .k42-lbs{transition:none}
html body #hucre .k42-lbs .k42-lb{opacity:1;transition:none}
html body #hucre .k42-lbs .k42-lb{direction:ltr}
html body #hucre .k42-lbs .k42-lb b{unicode-bidi:plaintext}
html body #hucre .k42-lbs .k42-lb.e{flex-direction:row-reverse}
@media (max-width:1023px){html body #hucre .k42-lbs .k42-lb{font-size:13px;gap:6px}}
"""


# telefonda 3B hücre dokunulana kadar yüklenmez (poster görseli): posterde 3 sabit etiket, konumlar görseldeki organellere göre (%)
_UI43_4 = r"""
/* ===== Revize 43 madde 4: telefon posterinde organel etiketleri (Çekirdek, Mitokondri, Eksozom) ===== */
{const po=document.querySelector('#hucre .cell-poster');
 if(po&&!po.querySelector('.k43-pl')){const P=[['k42_nuc',40,-9,52,38],['k42_mito',13,109,22,80],['k42_exm',88,-8,86,21]];
  const d=document.createElement('div');d.className='k43-pl';d.setAttribute('aria-hidden','true');
  d.innerHTML='<svg viewBox="0 0 100 100" preserveAspectRatio="none">'+P.map(q=>'<line x1="'+q[1]+'" y1="'+(q[2]+(q[2]<0?4:-4))+'" x2="'+q[3]+'" y2="'+q[4]+'"/>').join('')+'</svg>'
   +P.map(q=>'<span class="k42-lb" data-k="'+q[0]+'" style="left:'+q[1]+'%;top:'+q[2]+'%"><i></i><b></b></span>').join('');
  po.appendChild(d);const f=()=>{d.querySelectorAll('[data-k]').forEach(e=>{e.lastChild.textContent=IF.tr(e.dataset.k);});};f();(IF.onLang=IF.onLang||[]).push(f);}}
"""

_CSS43_4P = r"""
html body #hucre .cell-poster .k43-pl{position:absolute;inset:0 0 16% 0;margin:auto;height:64%;aspect-ratio:1;pointer-events:none;transition:opacity .4s}
html body #hucre .cell-poster.busy .k43-pl,html body #hucre .cell-poster.gone .k43-pl{opacity:0}
html body #hucre .k43-pl svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
html body #hucre .k43-pl line{stroke:rgba(255,255,255,.75);stroke-width:1;vector-effect:non-scaling-stroke}
html body #hucre .k43-pl .k42-lb{opacity:1;transform:translate(-50%,-50%);font-size:13px;gap:6px}
"""


def _m4(h):
    a = h.index('  /* boşta organel etiketleri (yalnız ilk açılışta, masaüstü/tablet) */')
    z = h.index('showL?(back?.35:.75):0);});}\n', a) + len('showL?(back?.35:.75):0);});}\n')
    old = h[a:z]
    m0 = old.index('   if((S.miT+=dt)>1.5)')
    m1 = old.index('A.org.localToWorld(V1.copy(A.anch.er)).clone()];') + len('A.org.localToWorld(V1.copy(A.anch.er)).clone()];')
    h = h[:a] + _LB43_HEAD + old[m0:m1] + _LB43_TAIL + h[z:]
    h = _r43("const txt=()=>{[...LB,...CL].forEach(e=>{e.lastChild.textContent=IF.tr(e.dataset.k);});",
             "const txt=()=>{[...LB,...CL].forEach(e=>{e.lastChild.textContent=IF.tr(e.dataset.k);e._w=0;});", h)
    h = _r43('</script>\n\n<script type="importmap">', _UI43_4 + '</script>\n\n<script type="importmap">', h)
    return _css43(h, _CSS43_4 + _CSS43_4P)


# ---------------------------------------------------------------------------
# Madde 5 — kapanış kartı "Sonuç": alıcı hücre ışıkla cevap verdikten sonra açılır, "Baştan izle"ye kadar kalır.
# Masaüstü: sol sütunda düğmelerin altı (hücrelerin dışında); telefon: hücrelerin altı.
# Metin: TR + EN (komuttaki); diğer 5 dil şimdilik TR (çeviriler en son).
# ---------------------------------------------------------------------------
_H4_TR = "Eksozomlar; proteinler, RNA'lar, büyüme faktörleri ve sitokinler taşıyarak hücreler arasında biyolojik mesaj iletir. Bu iletişim, doku onarımı ve rejenerasyon süreçlerinin temelinde yer alır."
_H4_EN = "Exosomes carry proteins, RNAs, growth factors and cytokines, delivering biological messages between cells. This communication lies at the heart of tissue repair and regeneration."

_JS43_T = ("for(const l in T){const o=T[l];if(!o||typeof o!=='object')continue;"
           "if(l==='tr'){o.k42_golgi='Golgi Aygıtı';o.k42_exm='Eksozom';}else o.k42_exm=o.x_title||'Eksozom';"
           "o.k42_e4=l==='en'?'Conclusion':'Sonuç';o.k42_h4=l==='en'?" + _json43.dumps(_H4_EN, ensure_ascii=False) + ":" + _json43.dumps(_H4_TR, ensure_ascii=False) + ";}\n")

_CSS43_5 = r"""
/* ==== Revize 43 madde 5 — kapanış kartı (Sonuç) ==== */
html[data-page=home] body #hucre.cell-sec .k42-slot[data-s="3"] .k42-card{width:100%;max-width:540px;margin:22px 0 0}
html[data-page=home] body #hucre.cell-sec .k42-slot[data-s="3"] .k42-card b{font:500 16.5px/1.55 var(--f-b)}
html[data-page=home] body #hucre.cell-sec .k42-slot[data-s="3"] .k42-pg{display:none}
html[data-page=home] body #hucre.cell-sec.k42-on .k42-slot[data-s="3"]{height:auto}
@media (max-width:1023px){html[data-page=home] body #hucre.cell-sec .k42-slot[data-s="3"] .k42-card{margin:16px 0 4px;max-width:none}
 html[data-page=home] body #hucre.cell-sec .k42-slot[data-s="3"] .k42-card b{font-size:15.5px}}
"""


def _m5(h):
    h = _r43('const IF=window.IF=', _JS43_T + 'const IF=window.IF=', h)
    h = _r43("  if(t>=14.2&&S.step<3){S.step=3;if(ui)ui.card(-1);}", "  if(t>=13.3&&S.step<3){S.step=3;if(ui)ui.card(3);}", h)
    h = _r43("const put=()=>{if(mq.matches)cw.before(slot);else bx.after(slot);};",
             "const put=()=>{if(mq.matches){if(cs===3)cw.after(slot);else cw.before(slot);}else bx.after(slot);};", h)
    h = _r43("const card=s=>{cs=s;slot.dataset.s=s;", "const card=s=>{cs=s;put();slot.dataset.s=s;", h)
    return _css43(h, _CSS43_5)


def revize43(h):
    h = _m1(h)
    h = _m2(h)
    h = _m3(h)
    h = _m4(h)
    h = _m5(h)
    return h
