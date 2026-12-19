# -*- coding: utf-8 -*-
"""Revize 45 (19.12.2026) — hücre akışı: tempo (~24 sn), yazı kartları, organel isimleri, canlı 3B alıcı hücre.
Komut: KOMUT-revize-45-hucre-akis.md (madde 1–4). Pro alanı ve azaltılmış hareket (k42-rm) akışı değişmez."""


def _r45(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize45: %r bulundu %d, beklenen %d' % (a[:60], c, n))
    return h.replace(a, b)


def _cut45(h, start, end, new):
    """start'tan (dahil) end'e (hariç) kadar olan bölümü new ile değiştirir."""
    if h.count(start) != 1 or h.count(end) != 1:
        raise SystemExit('revize45: bölüm işaretleri %r / %r' % (start[:40], end[:40]))
    i = h.index(start)
    j = h.index(end, i)
    return h[:i] + new + h[j:]


# ---------- Madde 1: zaman tablosu + yavaş hücre hareketleri; Madde 4: alıcı hücre (3B) ----------
_LAY45 = r""" /* Revize 45 madde 1: akışın bütün zamanları tek tabloda (sn). em: eksozom salınımları, rp: zar dalgaları */
 const TT={em:[.3,1.35,2.4,3.45,4.5],rp:[.1,1.8,3.6],glow:5,pick:[5,13],pickRel:6.4,c1:6.5,zs:[6.2,13.6],fr:6.6,zm:[7,13.6],ch:[7.6,.8],mz:[6.6,14],pb:13.6,rv:14,c2:14.5,go:15.5,dur:4,path:[15.3,20.5],fuse:19.5,glw:20,c3:22,end:24,cl:15.3};
 IF.k45={TT};
 /* hücre konumu: 2. adımda sola kayar ve biraz küçülür; 3. adımda geri çekilir (kaynak solda, alıcı sağda). Hızlar Revize 45'te ~%35 yavaş */
 function lay(ax,ay,aR,dt){if(!ok)return[ax,ay,aR];const sg=sgn();
  S.zs+=((S.on&&S.t>=TT.zs[0]&&S.t<TT.zs[1]&&desk()?1:0)-S.zs)*Math.min(1,dt*1.7);
  S.pb+=(((S.on&&S.t>=TT.pb)||(!S.on&&S.mode===2)?1:0)-S.pb)*Math.min(1,dt*1.2);
  const zs=ez(clamp(S.zs)),pb=ez(clamp(S.pb)),k=desk()?.74:.62;
  const x1=ax-sg*vw*.2*zs,r1=aR*(1-.12*zs),x2=((sg>0?.25:.75)-.5)*vw;
  const RS=aR*k,R2=RS*.68;S.rc.wx=((sg>0?.75:.25)-.5)*vw;S.rc.wy=ay;S.rc.wr=R2;S.sr=lerp(r1,RS,pb);
  return[lerp(x1,x2,pb),ay,S.sr];}
 /* Revize 45 madde 4: alıcı hücre masaüstünde canlı 3B — kaynak hücrenin şekil/dokuları paylaşılır, organeller yarı yarıya, pembe zar.
    Telefon/tablet, azaltılmış hareket ya da 3 sn boyunca ağır kare süresi → eski görsel (alici-hucre.webp) yedek olarak sürer. */
 const R3={ok:null,C:null,UR:null,MUR:null,mm:null,bad:0,gT:-99,ry:0,warm:false};
 const r3ok=()=>R3.ok!==false&&desk()&&!matchMedia('(pointer:coarse)').matches&&!matchMedia('(prefers-reduced-motion: reduce)').matches;
 function mkR(){if(R3.C||R3.ok===false)return R3.C;try{
  const UR={uTime:U.uTime,uSplit:{value:0},uDiv:U.uDiv,uPtrDir:{value:new THREE.Vector3(0,0,1)},uPtrAmt:{value:0},uRip:{value:[0,1,2,3].map(()=>new THREE.Vector4(0,0,1,-99))},uBud:{value:[0,1,2,3].map(()=>new THREE.Vector4(0,1,0,-99))},uNM:{value:new THREE.Matrix3()}};
  const MUR={uRT:MU.uRT,uFull:MU.uFull,uTint:{value:new THREE.Color('#F7A3C2')},uRim:{value:new THREE.Color('#F6B6CE')},uGlow:{value:0},uEd:MU.uEd};
  const mm=memMat.clone();mm.onBeforeCompile=sh=>{memMat.onBeforeCompile(sh);Object.assign(sh.uniforms,UR,MUR);};mm.customProgramCacheKey=()=>'k45rcv';
  const C=makeCell();C.mem.material=mm;C.mem.onBeforeRender=(r,s,c)=>{_m4.multiplyMatrices(c.matrixWorldInverse,C.mem.matrixWorld);UR.uNM.value.getNormalMatrix(_m4);};
  C.org.traverse(o=>{if(o.isInstancedMesh)o.count=Math.ceil(o.count/2);});C.ves.count=32;
  C.g.position.set(vw*3,0,0);C.g.scale.setScalar(.01);scene.add(C.g);
  try{C.g.visible=true;renderer.compile(scene,cam);}catch(e){}C.g.visible=false;
  Object.assign(R3,{C,UR,MUR,mm});return C;}catch(e){R3.ok=false;return null;}}
 if(ok){const w=()=>{if(!R3.warm&&r3ok()&&IF.mode==='public'){R3.warm=true;mkR();}};(window.requestIdleCallback||setTimeout)(w,{timeout:6000});}
 function rRip(){const C=R3.C;if(!C||!C.g.visible||!S.cp)return;p2w(S.cp[0],S.cp[1],V3);V3.z=0;V3.sub(C.g.position);C.g.updateMatrixWorld(true);C.mem.getWorldQuaternion(qTmp);V3.applyQuaternion(qTmp.invert()).normalize();
  [0,.35,.7].forEach((d,i)=>{const v=R3.UR.uRip.value[i];v.set(V3.x+(i?(Math.random()-.5)*.3:0),V3.y+(i?(Math.random()-.5)*.3:0),V3.z,T+d);});}
"""

_STORY45 = r""" function story(dt){const t=S.t,ui=UI(),sg=sgn();
  if(S.step<0){S.step=0;if(ui)ui.card(0);}
  const em=TT.em;while(S.emit<em.length&&t>=em[S.emit]){S.emit++;emitFront();}
  const rp=TT.rp;while(S.rip<rp.length&&t>=rp[S.rip]){S.rip++;const d=randDir();d.z=Math.abs(d.z)+.3;d.normalize();U.uRip.value[ripIdx].set(d.x,d.y,d.z,T);ripIdx=(ripIdx+1)%4;}
  if(t>=TT.pick[0]&&t<TT.pick[1]&&!S.sel)pick();
  if(t>=TT.c1&&S.step<1){S.step=1;if(ui)ui.card(1);}
  if(t>=TT.c2&&S.step<2){S.step=2;if(ui)ui.card(2);}
  if(t>=TT.go&&S.sel&&!S.sel.wt){S.sel.tgt=null;S.sel.wt=S.sel.g.position.clone();S.p0=S.sel.g.position.clone();}
  if(S.sel&&S.sel.wt&&S.p0){const x=clamp((t-TT.go)/TT.dur),u=x*x*x*(x*(x*6-15)+10);PP.set(S.rc.cx,S.rc.cy,0);
   const a=sg>0?Math.PI*.86:Math.PI*.14,cx=S.rc.cx+Math.cos(a)*S.rc.r*.92,cy=S.rc.cy-Math.sin(a)*S.rc.r*.92;p2w(cx,cy,V2);V2.z=.1;
   V1.copy(S.p0).lerp(V2,.5);V1.y+=vh*.2;const m=1-u;S.sel.wt.set(m*m*S.p0.x+2*m*u*V1.x+u*u*V2.x,m*m*S.p0.y+2*m*u*V1.y+u*u*V2.y,m*m*S.p0.z+2*m*u*V1.z+u*u*V2.z);
   S.path=[w2p(S.p0),w2p(V1),w2p(V2)];S.cp=[cx,cy];}
  if(t>=TT.fuse&&!S.fx){S.fx=true;fuse();rRip();}
  if(t>=TT.glw&&!S.glow){S.glow=true;rx.classList.add('glow');R3.gT=T;}
  if(t>=TT.c3&&S.step<3){S.step=3;if(ui)ui.card(3);}
  if(t>=TT.end){S.on=false;S.mode=2;S.idleT=0;S.nx=4;rx.classList.remove('glow');sec.classList.remove('k42-run');if(ui)ui.btn('again');}}
"""

# ---------- Madde 3: organel isimleri yalnız boşta; sabit halka, sıra korunur (çizgiler kesişmez), yumuşak takip ----------
_LBL45 = r"""  /* Revize 45 madde 3: organel isimleri YALNIZ boşta (akış başlayınca 0.4 sn'de söner, akış bitince geri gelmez).
     Hücre kenarının hemen dışında sabit halka; isim organelin yönünde; açısal sıra korunarak aralanır (çizgiler kesişmez); yumuşak takip */
  const lOn=!S.on&&S.mode===0&&pub()&&!sec.classList.contains('k42-rmo');
  const fresh=!((S.la||0)>.001),nw=performance.now(),lrd=Math.min(.1,(nw-(S.lt||nw))/1000);S.lt=nw;S.la=clamp((S.la||0)+(lOn?1:-1)*lrd/.4);LBS.style.opacity=S.la.toFixed(3);LBS.classList.toggle('on',S.la>.001);
  if(S.la>.001){A.g.updateMatrixWorld(true);const r=SC.r,cx=SC.x,cy=SC.y,ux=-so.x+4,uX=cwR.width-so.x-4,LH=22,rr=r*1.1+12;
   if((S.lwT=(S.lwT||0)+dt)>1){S.lwT=0;LB.forEach(e=>{e._w=0;});}
   if((S.miT+=dt)>4){S.miT=0;/* önde ve zara yakın mitokondri (çizgi kısa kalır); mevcut olan yeterince iyiyse değişmez */
    const sc=i=>{V1.copy(A.mpos[i]);A.org.localToWorld(V1);const[qx,qy]=w2p(V1);return Math.hypot(qx-SC.x,qy-SC.y)/SC.r+(V1.z>A.g.position.z?.6:-1);};
    let bi=0,bs=-1e9;A.mpos.forEach((m,i)=>{const v=sc(i);if(v>bs){bs=v;bi=i;}});if(!(S.mi>=0&&S.mi<A.mpos.length)||sc(S.mi)<bs-.3)S.mi=bi;}
   const an=[A.nuc.getWorldPosition(V1).clone().add(V2.set(0,NR*SC.aR*.55,0)),
    A.org.localToWorld(V1.copy(A.anch.golgi)).clone(),
    (()=>{A.mem.getWorldQuaternion(qTmp);return V1.copy(LD).applyQuaternion(qTmp).multiplyScalar(SC.aR*1.0).add(A.g.position).clone();})(),
    A.org.localToWorld(V1.copy(A.mpos[S.mi]||A.anch.er)).clone(),
    A.org.localToWorld(V1.copy(A.anch.er)).clone()];
   const bx=[];
   LB.forEach((el,i)=>{const hid=!dk&&(i===1||i===4);el.style.display=hid?'none':'';if(hid){LL[i].style.opacity=0;return;}
    const[px,py]=w2p(an[i]),back=an[i].z<A.g.position.z-SC.aR*.25;
    let dx=px-cx,dy=py-cy;if(Math.hypot(dx,dy)<r*.15){dx=sg*LOFF[i][0];dy=LOFF[i][1];}
    bx.push({el,i,px,py,back,a:Math.atan2(dy,dx),w:el._w||(el._w=el.offsetWidth)});});
   const place=b=>{const c=Math.cos(b.a),s=Math.sin(b.a);b.al=c>=0?'s':'e';const x=cx+c*rr;b.y=cy+s*rr+(Math.abs(c)<.5?Math.sign(s)*LH*.35:0);b.x0=b.al==='e'?x-b.w:x;};
   const hit=(p,q)=>p.x0<q.x0+q.w+8&&q.x0<p.x0+p.w+8&&Math.abs(p.y-q.y)<LH+4;
   bx.sort((p,q)=>p.a-q.a);bx.forEach(place);
   const out=b=>b.al==='s'?b.x0+b.w-uX:ux-b.x0;
   for(let k=0;k<60;k++){let mv=false;
    bx.forEach(b=>{if(out(b)>0){const t=Math.sin(b.a)>=0?Math.PI/2:-Math.PI/2;b.a+=Math.sign(t-b.a)*.04;place(b);mv=true;}});
    for(let a=0;a<bx.length;a++){const p=bx[a],q=bx[(a+1)%bx.length];if(p===q)break;if(hit(p,q)){const d=.035;p.a-=d;q.a+=d;place(p);place(q);mv=true;}}if(!mv)break;}
   const kk=1-Math.exp(-lrd*4.5);
   bx.forEach(b=>{const el=b.el,x0=Math.min(Math.max(b.x0,ux),uX-b.w),y=clamp(b.y,12,H-12),tO=b.back?.42:1;
    if(el._x==null||fresh){el._x=x0;el._y=y;el._o=tO;}else{el._x+=(x0-el._x)*kk;el._y+=(y-el._y)*kk;el._o+=(tO-el._o)*kk;}
    if(el._al!==b.al){el._al=b.al;el.classList.toggle('e',b.al==='e');}
    el.style.opacity=el._o.toFixed(3);
    el.style.transform='translate('+(so.x+el._x).toFixed(1)+'px,'+(so.y+el._y).toFixed(1)+'px) translate(0,-50%)';
    const lx=b.al==='e'?el._x+b.w-3.5:el._x+3.5;
    setL(LL[b.i],so.x+lx,so.y+el._y,so.x+b.px,so.y+b.py,.75*el._o*S.la);});}
  else LL.forEach(l=>{l.style.opacity=0;});
"""

_TAIL45 = r"""  /* transfer yolu, temas halkası, hücre adları (Revize 45: hücre adları akış sonunda da kalır; Transfer kartı adları kesmez) */
  const pOn=S.on&&S.path&&S.t>=TT.path[0]&&S.t<TT.path[1];if(S.path){const[a,b,c]=S.path;TRP.setAttribute('d','M'+(so.x+a[0])+' '+(so.y+a[1])+'Q'+(so.x+b[0])+' '+(so.y+b[1])+' '+(so.x+c[0])+' '+(so.y+c[1]));}
  TRP.style.opacity=pOn?.9:0;if(S.cp){RG.style.left=(so.x+S.cp[0])+'px';RG.style.top=(so.y+S.cp[1])+'px';}
  const cOn=(S.on&&S.t>=TT.cl)||(!S.on&&S.mode===2&&S.pb>.6);
  const ui=UI();let cr=null;
  if(ui&&ui.cB&&dk&&ui.cB.classList.contains('on')){const cb=ui.cB,w=cb.offsetWidth,h=cb.offsetHeight,midx=(SC.x+S.rc.cx)/2,yb=Math.max(SC.y+SC.r*1.12,S.rc.cy+S.rc.r*1.12)+24+16;
   const y=Math.max(6,Math.min(H-h-6,yb)),x=Math.min(Math.max(midx-w/2,-so.x+6),cwR.width-so.x-w-6);cr=[x,y,w,h];
   cb.style.transform='translate('+(so.x+x).toFixed(1)+'px,'+(so.y+y).toFixed(1)+'px)';}
  [[SC.x,SC.y,SC.r],[S.rc.cx,S.rc.cy,S.rc.r]].forEach(([x,y,r],i)=>{const el=CL[i];el.style.opacity=cOn?1:0;const w=el._w||(el._w=el.offsetWidth)||90;
   let ly=Math.min(H-30,y+r*1.12);if(cr&&x+w/2>cr[0]-8&&x-w/2<cr[0]+cr[2]+8&&ly+26>cr[1]-8&&ly<cr[1]+cr[3]+8)ly=Math.max(4,y-r*1.12-30);
   el.style.transform='translate('+(so.x+x).toFixed(1)+'px,'+(so.y+ly).toFixed(1)+'px) translate(-50%,0)';});
 }
"""

_RX45 = r"""  /* alıcı hücre: masaüstünde canlı 3B (Revize 45 madde 4); yedek: görsel (tuvalin altında) */
  S.rv+=(((S.on&&S.t>=TT.rv)||(!S.on&&S.mode===2)?1:0)-S.rv)*Math.min(1,dt*1.3);
  {const rv=ez(clamp(S.rv)),R=S.rc.wr/vh*H,cx0=(S.rc.wx/vw+.5)*W,cy=(.5-S.rc.wy/vh)*H,cx=cx0+sg*(1-rv)*(W*.5+R*1.3);
   S.rc.cx=cx;S.rc.cy=cy;S.rc.r=R;const sz=R*2*1.07;
   const want3=rv>.002&&r3ok(),C=want3?mkR():R3.C,on3=!!C&&want3&&R3.ok!==false;
   if(C){C.g.visible=on3;if(on3){p2w(cx,cy,V3);const br=1+.018*Math.sin(T*.9);R3.ry+=dt*.14;
     C.g.position.set(V3.x,V3.y,0);C.g.scale.setScalar(S.rc.wr*br);C.g.rotation.set(.22+.06*Math.sin(T*.21),R3.ry,.1);
     C.nuc.scale.setScalar(NR*(1+.02*Math.sin(T*1.7)));C.nuc.rotation.y=Math.sin(T*.16)*.3;updVes(C,T);
     const mm=R3.mm;mm.iridescence=memMat.iridescence;mm.clearcoat=memMat.clearcoat;mm.specularIntensity=memMat.specularIntensity;mm.envMapIntensity=memMat.envMapIntensity;
     R3.MUR.uGlow.value=R3.gT>-50?.85*Math.exp(-Math.max(0,T-R3.gT)*1.4)*Math.min(1,Math.max(0,T-R3.gT)*6):0;
     if(S.on&&fAvg>24){if((R3.bad+=dt)>3){R3.ok=false;C.g.visible=false;}}else R3.bad=Math.max(0,R3.bad-dt);}}
   rx.style.opacity=(rv>.002&&!(C&&C.g.visible))?Math.min(1,rv*2.5):0;rx.style.width=rx.style.height=sz.toFixed(1)+'px';
   rx.style.transform='translate('+(cx-sz/2).toFixed(1)+'px,'+(cy-sz/2).toFixed(1)+'px)';}
"""


def revize45(h):
    # Madde 1 + 4: zaman tablosu, lay(), alıcı hücre
    h = _cut45(h, ' /* hücre konumu: 2. adımda sola kayar', ' const glow=()=>S.on&&S.t<3?', _LAY45)
    h = _r45(" const glow=()=>S.on&&S.t<3?(.22+.2*Math.sin(S.t*7))*Math.min(1,S.t*4)*Math.min(1,(3-S.t)*2.5):0;",
             " const glow=()=>S.on&&S.t<TT.glow?(.22+.2*Math.sin(S.t*7))*Math.min(1,S.t*4)*Math.min(1,(TT.glow-S.t)*2.5):0;", h)
    h = _r45('  if(!best&&S.t>4.4)', '  if(!best&&S.t>TT.pickRel)', h)
    h = _cut45(h, ' function story(dt){', ' /* kendiliğinden: akıştan önce', _STORY45)
    # play(): yeniden başlarken alıcı hücre parlaması sıfırlanır, 3B hücre önceden hazırlanır
    h = _r45("Object.assign(S,{on:true,t:0,mode:1,step:-1,emit:0,rip:0,fx:false,p0:null,glow:false});rx.classList.remove('glow');",
             "Object.assign(S,{on:true,t:0,mode:1,step:-1,emit:0,rip:0,fx:false,p0:null,glow:false,path:null,cp:null});rx.classList.remove('glow');R3.gT=-99;if(r3ok())mkR();", h)
    # Pro / başka mod: 3B alıcı hücre gizli
    h = _r45("  if(IF.mode!=='public'){if(S.on||S.mode||S.pb>.001){stop();S.pb=0;S.zs=0;}ov.style.display='none';rx.style.opacity=0;return;}",
             "  if(IF.mode!=='public'){if(S.on||S.mode||S.pb>.001){stop();S.pb=0;S.zs=0;}ov.style.display='none';rx.style.opacity=0;if(R3.C)R3.C.g.visible=false;return;}", h)
    h = _cut45(h, '  /* alıcı hücre (görsel', "  stage.classList.toggle('k42-wide'", _RX45)
    # büyütme paneli / çerçeve / telefonda yer açma zamanları
    h = _r45('  const zOn=S.on&&S.t>=3.7&&S.t<8.2&&!!S.sel;', '  const zOn=S.on&&S.t>=TT.zm[0]&&S.t<TT.zm[1]&&!!S.sel;', h)
    h = _r45("cw.classList.toggle('k42-mz',!dk&&S.on&&S.t>=3.4&&S.t<8.6);", "cw.classList.toggle('k42-mz',!dk&&S.on&&S.t>=TT.mz[0]&&S.t<TT.mz[1]);", h)
    h = _r45('Math.floor((S.t-4.3)/.55)+1', 'Math.floor((S.t-TT.ch[0])/TT.ch[1])+1', h)
    h = _r45('  if(S.sel&&S.on&&S.t<8.4){', '  if(S.sel&&S.on&&S.t<TT.zm[1]+.2){', h)
    h = _r45('FR.style.opacity=S.t>=3.4?1:0;', 'FR.style.opacity=S.t>=TT.fr?1:0;', h)
    # Madde 3: organel isimleri
    h = _cut45(h, '  /* Revize 43 madde 4: organel etiketleri', '  /* büyütme paneli, çerçeve ve iki çizgi */', _LBL45)
    # Madde 2: hücre adları + Transfer kartı yerleşimi
    h = _cut45(h, '  /* transfer yolu, temas halkası, hücre adları */', ' return{lay,upd,auto,play,stop,glow,S,ok};})();', _TAIL45)

    # Madde 2: kartlar — aynı kutuda içerik değişirken çapraz geçiş (önce söner, sonra yenisi gelir); kart kendiliğinden kapanmaz
    h = _r45("const card=s=>{cs=s;put();slot.dataset.s=s;sec.classList.toggle('k42-on',s>=0);[cA,cB].forEach(c=>{c.classList.remove('on');c.dataset.x='';});\n   if(s<0)return;const c=(s===2&&!mq.matches)?cB:cA;fill(c);requestAnimationFrame(()=>c.classList.add('on'));};",
             "let k45t=0;const card=s=>{clearTimeout(k45t);const was=[cA,cB].find(c=>c.classList.contains('on')),c=s<0?null:((s===2&&!mq.matches)?cB:cA);\n"
             "   [cA,cB].forEach(x=>{x.classList.remove('on');x.dataset.x='';});sec.classList.toggle('k42-on',s>=0||!!was);\n"
             "   const show=()=>{cs=s;put();slot.dataset.s=s;sec.classList.toggle('k42-on',s>=0);if(!c)return;fill(c);requestAnimationFrame(()=>c.classList.add('on'));};\n"
             "   if(was&&was===c)k45t=setTimeout(show,230);else show();};", h)

    css = r"""
/* Revize 45 madde 2: kart başlıkları okunaklı (masaüstü 28 px, mobil 20 px); geçiş ~0.4 sn */
.k42-card{transition:opacity .32s,transform .32s}
.k42-card b{font-size:28px;line-height:1.18;letter-spacing:-.01em}
.k42-card.k42-cb{width:380px}
@media (max-width:1023px){html body #hucre .k42-card b{font-size:20px;line-height:1.25}
 html body #hucre.k42-on .k42-slot{height:128px}}
"""
    i = h.rindex('</style>')
    h = h[:i] + css + h[i:]
    return h
