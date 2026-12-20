# -*- coding: utf-8 -*-
"""Revize 48 (20.12.2026) — hücre animasyonu: sahnelerde büyük hücreler, turkuaz "keşfedin" düğmesi, oynat/duraklat.
Komut: KOMUT-revize-48-hucre-buton-boyut.md (madde 1–3).
1) Transfer ve Sonuç sahnelerinde kaynak hücre ~%28 büyük (k: masaüstü .74→.95, mobil .62→.80), alıcı = kaynak × .68; çift alanı daha iyi kullanır.
   Transfer kartı alıcı hücrenin altına yaslanır (kaynakla çakışmaz).
2) Düğme dolu turkuaz (#1B7A76, beyaz yazıyla 5.13:1; hover #166B68, 6.29:1), beyaz yazı, görünür odak halkası.
3) Beyaz daire içinde turkuaz ▶ / ⏸; yazı değişmez. Duraklat: S.t, eksozomlar, dönüşler durur; kart kalır. Devam: kaldığı yerden.
Revize 48b (KOMUT-revize-48b-eksozom-dugme.md): kart yuvası en uzun Sonuç kartına göre sabit yükseklik → "Eksozom ürünlerini keşfet" itilmez."""
import json as _json48


def _r48(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize48: %r bulundu %d, beklenen %d' % (a[:60], c, n))
    return h.replace(a, b)


T48 = {  # tr, en, es, fr, it, ru, ar
    'k48_play': ('Oynat', 'Play', 'Reproducir', 'Lire', 'Riproduci', 'Воспроизвести', 'تشغيل'),
    'k48_pause': ('Duraklat', 'Pause', 'Pausar', 'Pause', 'Pausa', 'Пауза', 'إيقاف مؤقت'),
}
L48 = ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')

CSS48 = r"""
/* ===== Revize 48 madde 2–3: "keşfedin" düğmesi dolu turkuaz, beyaz yazı; beyaz daire içinde turkuaz ▶/⏸ ===== */
html body #hucre .k42-go.k42-go,html body #hucre .k42-go.k42-go.play{background:#1B7A76;border-color:#1B7A76;color:#fff;cursor:pointer;gap:12px;padding:8px 24px 8px 10px;transition:background .2s,border-color .2s,box-shadow .2s}
html body #hucre .k42-go.k42-go:hover{background:#166B68;border-color:#166B68}
html body #hucre .k42-go.k42-go:focus-visible{background:#166B68;border-color:#166B68;outline:2px solid #fff;outline-offset:3px;box-shadow:0 0 0 6px rgba(76,189,180,.6)}
html[dir=rtl] body #hucre .k42-go.k42-go{padding:8px 10px 8px 24px}
html body #hucre .k42-go.k42-go svg{width:1.65em;height:1.65em;min-width:26px;min-height:26px;stroke:none;transform:none}
html body #hucre .k42-go.k42-go svg .c{fill:#fff}
html body #hucre .k42-go.k42-go svg .p{fill:#1B7A76}
html body #hucre .k42-go .k48-vh{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
/* madde 1: Transfer kartı alıcı hücrenin altında, biraz daha dar */
html body #hucre .k42-card.k42-cb{width:340px}
/* Revize 48b: kart yuvası sabit yükseklik (en uzun Sonuç kartı, 7 dil) — "Eksozom ürünlerini keşfet" itilmez */
@media (min-width:1024px){html[data-page=home] body #hucre.cell-sec.k25>.k42-slot.k42-slot,html[data-page=home] body #hucre.cell-sec.k42-on>.k42-slot.k42-slot[data-s="3"]{height:var(--k48h,190px);min-height:0}}
"""

JS48 = r"""
/* ===== Revize 48b: kart yuvası yüksekliği = en uzun Sonuç kartı (7 dil) + boşluk; sahneden sahneye bölüm yüksekliği değişmez ===== */
{const sec=document.getElementById('hucre'),K=IF.k42;
 if(sec&&K&&K.slot&&K.cA){const mq=matchMedia('(min-width:1024px)');
  const fit=()=>{if(!mq.matches){sec.style.removeProperty('--k48h');return;}
   const sl=K.slot,c=K.cA.cloneNode(true);c.classList.add('on');c.style.cssText='position:absolute;visibility:hidden;left:0;top:0;transition:none';
   const s0=sl.dataset.s;sl.dataset.s='3';sl.appendChild(c);let mx=0,m0=0;
   try{m0=parseFloat(getComputedStyle(c).marginTop)||0;Object.keys(T).forEach(l=>{const d=T[l]||{};c.querySelector('small').textContent=d.k42_e4||T.tr.k42_e4||'';c.querySelector('b').textContent=d.k42_h4||T.tr.k42_h4||'';mx=Math.max(mx,c.offsetHeight);});}catch(e){}
   c.remove();if(s0==null)delete sl.dataset.s;else sl.dataset.s=s0;
   if(mx>0)sec.style.setProperty('--k48h',Math.max(150,Math.ceil(mx+m0+4))+'px');};
  fit();mq.addEventListener('change',fit);(IF.onLang||[]).push(()=>requestAnimationFrame(fit));if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);}}
"""


def revize48(h):
    # ---- Madde 1: Transfer + Sonuç sahnelerinde büyük hücreler
    h = _r48("const zs=ez(clamp(S.zs)),pb=ez(clamp(S.pb)),k=desk()?.74:.62;",
             "const zs=ez(clamp(S.zs)),pb=ez(clamp(S.pb)),k=desk()?.95:.8;", h)
    h = _r48("const x1=ax-sg*vw*.2*zs,r1=aR*(1-.12*zs),x2=((sg>0?.25:.75)-.5)*vw;",
             "const x1=ax-sg*vw*.2*zs,r1=aR*(1-.12*zs),x2=((sg>0?.27:.73)-.5)*vw;", h)
    h = _r48("S.rc.wx=((sg>0?.75:.25)-.5)*vw;", "S.rc.wx=((sg>0?.76:.24)-.5)*vw;", h)
    # Transfer kartı: alıcı hücrenin (ve adının) altında, alıcıya yaslı
    h = _r48("const cb=ui.cB,w=cb.offsetWidth,h=cb.offsetHeight,midx=(SC.x+S.rc.cx)/2,yb=Math.max(SC.y+SC.r*1.12,S.rc.cy+S.rc.r*1.12)+24+16;\n"
             "   const y=Math.max(6,Math.min(H-h-6,yb)),x=Math.min(Math.max(midx-w/2,-so.x+6),cwR.width-so.x-w-6);",
             "const cb=ui.cB,w=cb.offsetWidth,h=cb.offsetHeight,yb=S.rc.cy+S.rc.r*1.12+24+12,xa=sg>0?S.rc.cx+S.rc.r*1.1-w:S.rc.cx-S.rc.r*1.1;\n"
             "   const y=Math.max(6,Math.min(H-h-6,yb)),x=Math.min(Math.max(xa,-so.x+6),cwR.width-so.x-w-6);", h)

    # ---- Madde 3: duraklat / devam
    h = _r48("Object.assign(S,{on:true,t:0,mode:1,", "Object.assign(S,{ps:false,on:true,t:0,mode:1,", h)
    h = _r48("function stop(){clr();Object.assign(S,{on:false,mode:0,", "function stop(){clr();Object.assign(S,{ps:false,on:false,mode:0,", h)
    h = _r48("S.last=now;if(S.on){S.t+=rd;story(rd);}}", "S.last=now;if(S.on&&!S.ps){S.t+=rd;story(rd);}}", h)
    h = _r48("R3.ry+=dt*.14;", "R3.ry+=S.ps?0:dt*.14;", h)
    h = _r48(" for(let i=EXS.length-1;i>=0;i--){const e=EXS[i],o=e.o;",
             " for(let i=EXS.length-1;i>=0;i--){const e=EXS[i],o=e.o;if(K42.S.ps&&!e.dying)continue;", h)
    h = _r48("else{const s7=K42.S,f7=s7&&s7.on?Math.min(1,s7.t/.8):1;qTmp.setFromAxisAngle(UPV,dt*.05*f7*f7);",
             "else{const k9=IF.k47,f7=k9?k9.rk:1;qTmp.setFromAxisAngle(UPV,dt*.05*f7);", h)
    h = _r48("(s7&&s7.on?Math.pow(Math.min(1,s7.t/.8),2):1)", "(s7&&s7.on?(s7.ps?0:Math.pow(Math.min(1,s7.t/.8),2)):1)", h)
    h = _r48("IF.c3.play=()=>K42.play();IF.c3.story=()=>({on:K42.S.on,t:K42.S.t,mode:K42.S.mode});",
             "IF.c3.play=()=>K42.play();IF.c3.pause=v=>{K42.S.ps=!!v&&K42.S.on;};IF.c3.story=()=>({on:K42.S.on,t:K42.S.t,mode:K42.S.mode,ps:!!K42.S.ps,rc:[K42.S.rc.cx,K42.S.rc.cy,K42.S.rc.r]});", h)

    # ---- Madde 2–3: düğme simgesi ve durumları
    h = _r48("go.innerHTML='<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"></svg><span></span>';",
             "go.innerHTML='<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"></svg><span class=\"k48-vh\"></span><span></span>';", h)
    h = _r48("const ICO={idle:'<path d=\"m6 4 13 5.2-5.6 1.9 4.4 4.4-2.2 2.2-4.4-4.4L9.3 19z\"/>',",
             "const ICO={p48:'<circle cx=\"12\" cy=\"12\" r=\"12\" class=\"c\"/><path d=\"M9.4 6.9v10.2l8.2-5.1z\" class=\"p\"/>',"
             "z48:'<circle cx=\"12\" cy=\"12\" r=\"12\" class=\"c\"/><path d=\"M8.3 7.2h2.6v9.6H8.3zM13.1 7.2h2.6v9.6h-2.6z\" class=\"p\"/>',"
             "idle:'<path d=\"m6 4 13 5.2-5.6 1.9 4.4 4.4-2.2 2.2-4.4-4.4L9.3 19z\"/>',", h)
    h = _r48("const lab=()=>{go.querySelector('svg').innerHTML=ICO.idle;go.lastChild.textContent=String(tr('k18_tip')||'').replace(/[.。]\\s*$/,'');\n"
             "   go.classList.toggle('play',gs==='play');go.classList.remove('again');go.setAttribute('aria-pressed',String(gs==='play'));};",
             "const lab=()=>{const pl=gs==='play';go.querySelector('svg').innerHTML=pl?ICO.z48:ICO.p48;go.lastChild.textContent=String(tr('k18_tip')||'').replace(/[.。]\\s*$/,'');\n"
             "   go.querySelector('.k48-vh').textContent=tr(pl?'k48_pause':'k48_play')+': ';\n"
             "   go.classList.toggle('play',pl);go.classList.toggle('paused',gs==='pause');go.classList.remove('again');go.setAttribute('aria-pressed',String(pl));};", h)
    h = _r48("go.addEventListener('click',e=>{e.preventDefault();if(gs==='play'&&!(RM||off()))return;start();});",
             "go.addEventListener('click',e=>{e.preventDefault();const c3=IF.c3,st3=c3&&c3.story&&c3.story();\n"
             "   /* Revize 48: oynarken duraklat, duraklatılmışken kaldığı yerden devam; bitince baştan */\n"
             "   if(!(RM||off())&&c3&&c3.pause&&st3&&st3.on){if(gs==='play'){c3.pause(true);gs='pause';lab();return;}if(gs==='pause'){c3.pause(false);gs='play';lab();return;}}\n"
             "   if(gs==='play'&&!(RM||off()))return;start();});", h)

    # çeviriler (7 dil)
    d = {l: {k: v[i] for k, v in T48.items()} for i, l in enumerate(L48)}
    js_t = 'for(const [l,o] of Object.entries(' + _json48.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n'
    k = h.index('const IF=window.IF=')
    h = h[:k] + js_t + h[k:]
    # 48b: kart yuvası yüksekliği
    m = "</script>\n\n<script type=\"importmap\">"
    if h.count(m) != 1:
        raise SystemExit('revize48: importmap')
    h = h.replace(m, JS48 + m)
    i = h.rindex('</style>')
    h = h[:i] + CSS48 + h[i:]
    return h
