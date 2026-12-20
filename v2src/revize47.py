# -*- coding: utf-8 -*-
"""Revize 47 (20.12.2026) — hücre animasyonu: organel isimleri.
Komut: KOMUT-revize-47-organel-isimleri.md (madde 1–4).
1) Boşta hücre dönmez: organellerin önde göründüğü sabit poz (bir kez aranır), yalnız ±%1 nefes + yüzen eksozomlar.
   Akış başlayınca dönüş ~0.8 sn ease-in ile geri gelir.
2) İsimler iki sütunlu sabit şemada; dirsekli, kısa, 1 px beyaz %60 çizgiler; turkuaz nokta organel ucunda.
   Mobilde 3 isim (Çekirdek, Mitokondri, Eksozom); Arapçada sütunlar aynalanır.
3) Boşta görünür, akış başlayınca kaybolur, akış bitince geri gelmez (Revize 45 kuralı).
4) Dalgalı giriş (120 ms aralık, önce çizgi çizilir, sonra isim aşağıdan kayar) ve ters dalga çıkış (≤0.8 sn).
Pro alanı, akış tempo tablosu (TT), kartlar ve alıcı hücre değişmez."""


def _r47(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize47: %r bulundu %d, beklenen %d' % (a[:60], c, n))
    return h.replace(a, b)


def _cut47(h, start, end, new):
    if h.count(start) != 1 or h.count(end) != 1:
        raise SystemExit('revize47: bölüm işaretleri %r / %r' % (start[:40], end[:40]))
    i = h.index(start)
    j = h.index(end, i)
    return h[:i] + new + h[j:]


_LBL47 = r"""  /* Revize 47: organel isimleri — boşta sabit poz; iki sütunlu dengeli şema (sol: Eksozom, Mitokondri · sağ: Çekirdek, ER, Golgi);
     dirsekli kısa çizgiler (organel ucunda turkuaz nokta); dalgalı giriş (120 ms) ve ters dalga çıkış (80 ms, toplam ≤0.8 sn) */
  {const P=S.p47||(S.p47=(()=>{const NS='http://www.w3.org/2000/svg',g=document.createElementNS(NS,'g');g.setAttribute('class','k42-l47');
    const PA=[],DO=[];for(let i=0;i<5;i++){const p=document.createElementNS(NS,'path');p.setAttribute('pathLength','1');const c=document.createElementNS(NS,'circle');c.setAttribute('r','2.6');g.appendChild(p);g.appendChild(c);PA.push(p);DO.push(c);}
    SVG.appendChild(g);
    new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting))S.v47=true;},{threshold:.3}).observe(sec);
    IF.k47={q:null,idle:false,snap:false,rk:1};
    const bz=(a,b,c,d)=>x=>{if(x<=0)return 0;if(x>=1)return 1;let t=x;for(let k=0;k<8;k++){const u=1-t,X=3*a*t*u*u+3*c*t*t*u+t*t*t-x,dX=3*a*u*u+6*(c-a)*t*u+3*(1-c)*t*t;if(Math.abs(dX)<1e-6)break;t=Math.min(1,Math.max(0,t-X/dX));}const u=1-t;return 3*b*t*u*u+3*d*t*t*u+t*t*t;};
    const Q={PA,DO,st:'off',t0:0,li:[0,0,0,0,0],ti:[0,0,0,0,0],dy:[0,0,0,0,0],cL:[0,0,0,0,0],cT:[0,0,0,0,0],key:'',q:null,mi:0,box:[],
     EO:bz(.22,1,.36,1),EI:bz(.4,0,1,1)};
    /* sabit poz: hedef yönlere en iyi oturan dönüş bir kez aranır (çekirdek zaten merkezde; ER/Golgi/mitokondri/eksozom önde ve hedef yönde) */
    Q.pose=(dk,sg)=>{const G=A.g,q0=G.quaternion.clone(),oy=A.org.rotation.y,DEG=Math.PI/180;A.org.rotation.y=0;
     const TG=dk?{g:[.48,.55],m:[-.52,.42],x:[-.66,-.62]}:{m:[-.42,.5],x:[-.6,-.66]};
     const E=new THREE.Euler(),q=new THREE.Quaternion(),V=new THREE.Vector3();let best=1e9,bq=null,bm=0;
     const[c0x,c0y]=w2p(V.copy(G.position)),cR=Math.max(1,w2p(V.copy(G.position).add(V2.set(G.scale.x,0,0)))[0]-c0x),aRw=G.scale.x;
     const pr=V=>{const back=V.z<G.position.z;const[x,y]=w2p(V);return[(x-c0x)/cR,(y-c0y)/cR,back];};
     const d2=(p,t)=>(p[0]-sg*t[0])**2+(p[1]-t[1])**2+(p[2]?2:0);
     for(let yw=-180;yw<180;yw+=10)for(let pt=-30;pt<=30;pt+=10)for(let rl=-20;rl<=20;rl+=10){
      E.set(pt*DEG,yw*DEG,rl*DEG);q.setFromEuler(E);G.quaternion.copy(q);G.updateMatrixWorld(true);
      let s=.002*(Math.abs(pt)+Math.abs(rl))+.0004*Math.abs(yw);
      if(TG.e)s+=d2(pr(A.org.localToWorld(V.copy(A.anch.er))),TG.e);
      if(TG.g)s+=d2(pr(A.org.localToWorld(V.copy(A.anch.golgi))),TG.g);
            let mb=1e9,mi=0;for(let i=0;i<A.mpos.length;i++){const v=d2(pr(A.org.localToWorld(V.copy(A.mpos[i]))),TG.m);if(v<mb){mb=v;mi=i;}}s+=mb;
      if(s<best){best=s;bq=q.clone();bm=mi;}}
     if(!bq){G.quaternion.copy(q0);A.org.rotation.y=oy;G.updateMatrixWorld(true);return;}
     /* eksozom ucu (ve zardaki tomurcuk noktası): seçilen pozda hedef yöne düşen zar noktası */
     G.quaternion.copy(bq);G.updateMatrixWorld(true);A.mem.getWorldQuaternion(qTmp);const tx=sg*TG.x[0]*.95,ty=-TG.x[1]*.95;
     S.LD=new THREE.Vector3(tx,ty,Math.sqrt(Math.max(.05,1-tx*tx-ty*ty))).normalize().applyQuaternion(qTmp.invert());
     G.quaternion.copy(q0);A.org.rotation.y=oy;G.updateMatrixWorld(true);Q.q=bq;Q.mi=bm;};
    /* boştayken yüzen eksozomlar isimlerin üstüne gelmez */
    IF.k47r=(e,dt)=>{if(!Q.box.length)return;const px=SC.x+e.o.x*SC.r,py=SC.y-e.o.y*SC.r;
     for(const b of Q.box){if(px>b[0]-26&&px<b[2]+26&&py>b[1]-26&&py<b[3]+26){e.v.x+=(px<(b[0]+b[2])/2?-1:1)*3.5*dt;e.v.y+=(py<(b[1]+b[3])/2?1:-1)*2.5*dt;}}};
    return Q;})());
   const rmo=sec.classList.contains('k42-rmo'),key=(dk?'d':'m')+sg;
   if(P.key!==key){P.key=key;P.q=null;}
   const idle=!S.on&&S.mode===0&&pub()&&!rmo;
   if(idle&&!P.q&&SC.r>40){P.pose(dk,sg);IF.k47.snap=P.st==='off';}
   IF.k47.q=P.q;IF.k47.idle=idle&&!!P.q;
   const ang=P.q?A.g.quaternion.angleTo(P.q):9;IF.k47.ang=ang;const want=idle&&!!P.q&&!!S.v47&&ang<.05;
   const now=performance.now(),RM=matchMedia('(prefers-reduced-motion: reduce)').matches,ORD=dk?[0,4,1,3,2]:[0,3,2];
   if(want&&P.st!=='in'){P.st='in';P.t0=now;}
   if(!want&&P.st==='in'){P.st='out';P.t0=now;for(let i=0;i<5;i++){P.cL[i]=P.li[i];P.cT[i]=P.ti[i];}}
   const el0=now-P.t0;IF.k47.st=P.st;IF.k47.t0=P.t0;
   for(let i=0;i<5;i++){P.li[i]=0;P.ti[i]=0;P.dy[i]=0;}
   ORD.forEach((i,k)=>{let li=0,ti=0,dy=0;
    if(P.st==='in'){if(RM){li=ti=clamp(el0/200);}else{li=P.EO(clamp((el0-k*120)/450));ti=P.EO(clamp((el0-k*120-450)/400));dy=(1-ti)*7;}}
    else if(P.st==='out'){const j=ORD.length-1-k;if(RM){const f=1-clamp(el0/200);li=P.cL[i]*f;ti=P.cT[i]*f;}
     else{const a=P.EI(clamp((el0-j*80)/300));ti=P.cT[i]*(1-a);dy=-4*a;li=P.cL[i]*(1-P.EI(clamp((el0-j*80-300)/160)));}}
    P.li[i]=li;P.ti[i]=ti;P.dy[i]=dy;});
   const mx=Math.max(...P.li,...P.ti);S.la=Math.max(...P.ti);
   LL.forEach(l=>{l.style.opacity=0;});LBS.style.opacity='1';LBS.classList.toggle('on',mx>.001);P.box=[];
   if(mx>.001&&P.q){A.g.updateMatrixWorld(true);
    const r=SC.r,cx=SC.x,cy=SC.y,ux=-so.x+4,uX=cwR.width-so.x-4;
    /* yuva: [sütun (+1 hücrenin sağı, Arapçada aynalanır), dikey sıra] */
    const SL=dk?[[1,-1],[1,1],[-1,-1],[-1,1],[1,0]]:[[1,-1],null,[-1,-1],[-1,1],null];
    const gp=dk?34:12,d=Math.max(34,r*.5),D=r*.96,hw=dk?r:Math.sqrt(Math.max(0,r*r-(D-9)*(D-9)));
    const an=i=>{if(i===0||i===4){const[nx,ny]=w2p(A.nuc.getWorldPosition(V1));return[nx,ny,i?r*.43:NR*r*.8];}
     if(i===2){A.mem.getWorldQuaternion(qTmp);return w2p(V1.copy(S.LD||LD).applyQuaternion(qTmp).multiplyScalar(SC.aR).add(A.g.position));}
     return w2p(A.org.localToWorld(V1.copy(i===1?A.anch.golgi:i===3?(A.mpos[P.mi]||A.anch.er):A.anch.er)));};
    LB.forEach((el,i)=>{const sl=SL[i],pa=P.PA[i],dt_=P.DO[i];
     if(!sl){el.style.display='none';pa.style.opacity=0;dt_.style.opacity=0;return;}el.style.display='';
     const side=sl[0]*sg,y=cy+sl[1]*(dk?d:D),edge=cx+side*(hw+gp),av=Math.max(64,side>0?uX-edge:edge-ux);
     if(!el._w){el.style.whiteSpace='';el.style.maxWidth='';el._w=el.offsetWidth;el._av=-1;}
     if(Math.abs(av-el._av)>2){el._av=av;const wr=el._w>av;el.style.whiteSpace=wr?'normal':'';el.style.maxWidth=wr?av.toFixed(0)+'px':'';el.style.textAlign=side>0?'left':'right';el._w2=wr?el.offsetWidth:el._w;}
     const w=el._w2;
     let x0=side>0?edge:edge-w;x0=Math.min(Math.max(x0,ux),uX-w);
     const lx=side>0?x0-6:x0+w+6,ex=lx-side*16;let[ax,ay,nr]=an(i);
     if(i===0||i===4){const vx=ex-ax,vy=y-ay,vl=Math.hypot(vx,vy)||1;ax+=vx/vl*nr;ay+=vy/vl*nr;}
     const li=P.li[i],ti=P.ti[i];
     pa.setAttribute('d','M'+(so.x+ax).toFixed(1)+' '+(so.y+ay).toFixed(1)+'L'+(so.x+ex).toFixed(1)+' '+(so.y+y).toFixed(1)+'L'+(so.x+lx).toFixed(1)+' '+(so.y+y).toFixed(1));
     pa.style.strokeDashoffset=(1-li).toFixed(4);pa.style.opacity=li>.001?1:0;
     dt_.setAttribute('cx',(so.x+ax).toFixed(1));dt_.setAttribute('cy',(so.y+ay).toFixed(1));dt_.style.opacity=Math.min(1,li*4).toFixed(3);
     el.style.opacity=ti.toFixed(3);
     el.style.transform='translate('+(so.x+x0).toFixed(1)+'px,'+(so.y+y+P.dy[i]).toFixed(1)+'px) translate(0,-50%)';
     if(ti>.01)P.box.push([x0,y-10,x0+w,y+10]);});}
   else{LB.forEach(el=>{el.style.opacity=0;});P.PA.forEach(p=>{p.style.opacity=0;});P.DO.forEach(c=>{c.style.opacity=0;});}}
"""

CSS47 = r"""
/* ===== Revize 47: organel isimleri — dirsekli çizgiler, nokta organel ucunda ===== */
html body #hucre .k42-lbs .k42-lb>i{display:none}
.k42-l47 path{fill:none;stroke:rgba(255,255,255,.6);stroke-width:1;stroke-dasharray:1 2;stroke-linejoin:round}
.k42-l47 circle{fill:#4CBDB4}
"""


def revize47(h):
    # Madde 2–4: isim bloğu yeniden
    h = _cut47(h, '  /* Revize 45 madde 3: organel isimleri YALNIZ', '  /* büyütme paneli, çerçeve ve iki çizgi */', _LBL47)
    # Madde 2: yüzen eksozomlar isimlerden uzak durur
    h = _r47('else if(!e.sel){e.v.multiplyScalar(Math.exp(-dt*.8));', 'else if(!e.sel){if(IF.k47r&&IF.k47&&IF.k47.idle)IF.k47r(e,dt);e.v.multiplyScalar(Math.exp(-dt*.8));', h)
    # Madde 1: nefes ±%1
    h = h.replace('budAt(LD)', 'budAt(S.LD||LD)')  # Revize 47: tomurcuk, Eksozom isminin gösterdiği noktada
    if 'budAt(LD)' in h or h.count('budAt(S.LD||LD)') != 2:
        raise SystemExit('revize47: budAt')
    h = _r47(":1+.012*Math.sin(t*1.1);", ":1+.01*Math.sin(t*1.1);", h)
    # Madde 1: boşta dönüş yok → sabit poza yumuşak oturur; akış başlayınca dönüş 0.8 sn ease-in ile gelir
    h = _r47("if(!drag||drag.touch){if(Math.abs(rotVel.x)+Math.abs(rotVel.y)>.05){",
             "if(!drag||drag.touch){{const k8=IF.k47;if(k8&&k8.idle&&k8.q&&!drag)rotVel.set(0,0);}if(Math.abs(rotVel.x)+Math.abs(rotVel.y)>.05){", h)
    h = _r47("else{qTmp.setFromAxisAngle(UPV,dt*.05);qUser.premultiply(qTmp);}}}",
             "else{const k7=IF.k47;if(k7&&k7.idle&&k7.q){if(k7.snap){k7.snap=false;qUser.copy(k7.q);}else qUser.slerp(k7.q,1-Math.exp(-dt*3));}"
             "else{const s7=K42.S,f7=s7&&s7.on?Math.min(1,s7.t/.8):1;qTmp.setFromAxisAngle(UPV,dt*.05*f7*f7);qUser.premultiply(qTmp);}}}}", h)
    h = _r47(" A.g.quaternion.copy(qUser);\n",
             " A.g.quaternion.copy(qUser);\n"
             " /* Revize 47: organel/çekirdek salınımı boşta durur, akışta ease-in ile geri gelir */\n"
             " const rk47=(()=>{const k7=IF.k47,s7=K42.S;if(!k7)return 1;const tg=(IF.mode==='public'&&!cmp&&k7.idle)?0:(s7&&s7.on?Math.pow(Math.min(1,s7.t/.8),2):1);"
             "k7.rk=tg<k7.rk?k7.rk+(tg-k7.rk)*Math.min(1,dt*4):tg;return k7.rk;})();\n", h)
    h = _r47("A.nuc.position.set(0,0,0);A.nuc.scale.setScalar(NR*pulse);A.nuc.rotation.y=Math.sin(t*.16)*.3;",
             "A.nuc.position.set(0,0,0);A.nuc.scale.setScalar(NR*pulse);A.nuc.rotation.y=Math.sin(t*.16)*.3*rk47;", h)
    h = _r47("A.org.scale.setScalar(Math.max(os,1e-3));A.org.rotation.y=Math.sin(t*.16)*.3;",
             "A.org.scale.setScalar(Math.max(os,1e-3));A.org.rotation.y=Math.sin(t*.16)*.3*rk47;", h)
    i = h.rindex('</style>')
    h = h[:i] + CSS47 + h[i:]
    return h
