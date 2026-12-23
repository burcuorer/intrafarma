# -*- coding: utf-8 -*-
"""Revize 68 (23.12.2026) — KOMUT-revize-68.md. Yalnızca Türkçe.
Madde 1: 25 üründe yan (3/4) + karşıdan (on) görsel ve 3D (glb). Dosyalar revize-68-1..4.zip'ten media/urun/3d/{,on/,glb/}.
  ON / GLB / K3D listeleri derlemede klasörden okunur (revize21/29); burada yalnız sürüm ?v=68 yapılır.
  Imag: media/urun/3d/imag.webp (build.py IF_IMG). model-viewer ışık ayarları ve Wellisair açı/zemin ayarları değişmez."""


def _r68(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 68: eşleşme %d (beklenen %d): %s' % (c, n, a[:100]))
    return h.replace(a, b)

JS68_2 = r"""
/* ===== Revize 68 madde 2: ürün kütüphanesi gruplama + boş sonuç veren filtre seçenekleri soluk (Pro + kurumsal Ürünler) ===== */
window.k68={
 subs:a=>{const S=(window.IFD&&IFD.AXSUB)||{};return Object.keys(S).filter(k=>S[k][0]===a);},
 m:(p,ax,ca,s)=>(ax<0||pIn(p,ax))&&(!s||p.s===s)&&(ca<0||pCA(p).includes(ca)),
 off:(PR,ax,ca,s,nA,nC)=>{const a=new Set(),c=new Set();
  for(let i=0;i<nA;i++)if(i!==ax&&!PR.some(p=>k68.m(p,i,ca,'')))a.add(i);
  for(let i=0;i<nC;i++)if(i!==ca&&!PR.some(p=>k68.m(p,ax,i,s)))c.add(i);return {a,c};},
 dis:el=>{el.classList.add('k68-off');el.setAttribute('aria-disabled','true');if(el.tagName==='BUTTON')el.disabled=true;else{el.removeAttribute('href');el.setAttribute('tabindex','-1');el.setAttribute('role','link');}},
 ord:(list,get)=>{const key=o=>{const p=get(o),ks=k68.subs(p.a),si=p.s&&ks.length>1?ks.indexOf(p.s)+1:0;return p.a*100+si;};
  return list.map((o,k)=>[o,k]).sort((x,y)=>key(x[0])-key(y[0])||x[1]-y[1]).map(x=>x[0]);},
 axn:a=>{const A=IFD.AX[IF.lang]||IFD.AX.en||IFD.AX.tr;return A[a]||'';},
 subn:k=>{if(k==='genital-estetik'&&IF.tr('k58_gen_h')!=='k58_gen_h')return IF.tr('k58_gen_h');const S=IFD.AXSUB[k];return S?IF.tr(S[1]):'';},
 head:(p,v)=>{const h=[];const ng=!v||v.a!==p.a;if(ng)h.push(['g',k68.axn(p.a)]);
  if(p.s&&k68.subs(p.a).length>1&&(ng||v.s!==p.s))h.push(['s',k68.subn(p.s)]);return h;},
 uc:(list,card)=>{const e=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);let o='',v=null,open=false;
  k68.ord(list,x=>x.p).forEach(x=>{const hs=k68.head(x.p,v);if(hs.length){if(open)o+='</div>';hs.forEach(([l,t])=>{o+=l==='g'?'<h2 class="uc-sh k68-hg">'+e(t)+'</h2>':'<h3 class="uc-sh k68-hs">'+e(t)+'</h3>';});o+='<div class="uc-gg">';open=true;}
   o+=card(x);v=x.p;});return o+(open?'</div>':'');}
};
"""

CSS68_2 = r"""
/* Revize 68 madde 2: soluk (boş sonuç veren) filtre seçenekleri + grup başlıkları */
html body .chip.k68-off,html body .chip.k68-off:hover{opacity:.38;cursor:not-allowed;pointer-events:none;box-shadow:none}
html body #site #ucG .uc-sh.uc-sh{font-size:12px!important;line-height:1.2!important}
html body #site #ucG .uc-sh.k68-hs.k68-hs{margin:14px 0 12px;font-size:11px!important;letter-spacing:.07em;color:#5B6B7C}
/* gruplu ızgara düz listeyle aynı sütunlarda (4 / 3 / 2) */
html body #site #ucG .uc-gg{grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;align-items:stretch}
@media (max-width:1100px){html body #site #ucG .uc-gg{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:760px){html body #site #ucG .uc-gg{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}}
html body #ucG .uc-sh.k68-hg+.uc-sh.k68-hs{margin-top:2px}
html body .pgrid>.k68-h{grid-column:1/-1;margin:16px 2px 0;font:600 var(--t1)/1.2 var(--f-m);letter-spacing:.08em;text-transform:uppercase;color:#A8E0DD}
html body .pgrid>.k68-h:first-child{margin-top:0}
html body .pgrid>.k68-h.k68-hs{margin-top:2px;font-size:11px;letter-spacing:.06em;color:rgba(255,255,255,.74)}
html body .pgrid>.k68-h+.pcard,html body .pgrid>.k68-h+.k68-h{margin-top:0}
html body .k68-clr{margin-top:14px}
"""


def revize68(h, madde='1234'):
    if '1' in madde:
        h = _r68("'media/urun/3d/'+sl+'.webp'+(sl==='sw-abmc-bmac'?'?v=67':'?v=57'):''", "'media/urun/3d/'+sl+'.webp'+(sl==='regenflex-t-m'?'?v=68b':'?v=68'):''", h)  # T&M: yeni dosya Drive'dan ayrıca geldi
        h = _r68("'media/urun/3d/on/'+sl+'.webp?v=57'", "'media/urun/3d/on/'+sl+'.webp?v=68'", h)
        h = _r68("'media/urun/3d/glb/'+sl+'.glb?v=57'", "'media/urun/3d/glb/'+sl+'.glb?v=68'", h)
    if '2' in madde:
        # Pro / kurumsal katalog kaplaması (renderChips + renderCat)
        h = _r68("AX[L].forEach((n,i)=>ax.appendChild(chip(n,CS.ax===i,'',()=>{CS.ax=CS.ax===i?-1:i;CS.det=-1;renderCat();})));",
                 "{const O=k68.off(PRODS,CS.ax,CS.ca,'',AX[L].length,CA[L].length);AX[L].forEach((n,i)=>{const c=chip(n,CS.ax===i,'',()=>{CS.ax=CS.ax===i?-1:i;CS.det=-1;if(CS.ax>=0&&CS.ca>=0&&!PRODS.some(p=>k68.m(p,CS.ax,CS.ca,'')))CS.ca=-1;renderCat();});if(O.a.has(i))k68.dis(c);ax.appendChild(c);});}", h)
        h = _r68("CA[L].forEach((n,i)=>{const c=chip(IF_CA1(n),CS.ca===i,'sm',()=>{CS.ca=CS.ca===i?-1:i;CS.det=-1;renderCat();});",
                 "const O68=k68.off(PRODS,CS.ax,CS.ca,'',AX[L].length,CA[L].length);CA[L].forEach((n,i)=>{const c=chip(IF_CA1(n),CS.ca===i,'sm',()=>{CS.ca=CS.ca===i?-1:i;CS.det=-1;if(CS.ax>=0&&CS.ca>=0&&!PRODS.some(p=>k68.m(p,CS.ax,CS.ca,'')))CS.ax=-1;renderCat();});if(O68.c.has(i))k68.dis(c);", h)
        h = _r68("catBody.innerHTML='';\n if(!list.length){catBody.innerHTML='<p class=\"cat-empty\">'+IF.tr('cat_empty')+'</p>';return;}",
                 "catBody.innerHTML='';\n if(!list.length){catBody.innerHTML='<p class=\"cat-empty\">'+IF.tr('cat_empty')+'</p><button type=\"button\" class=\"b-sec k68-clr\">'+IF.tr('k68_clr')+'</button>';catBody.querySelector('.k68-clr').addEventListener('click',()=>{CS.ax=-1;CS.ca=-1;CS.q='';$('#catQ').value='';CS.det=-1;renderCat();});return;}\n const GR=CS.ax<0;if(GR){const o=k68.ord(list,x=>x);list.length=0;list.push(...o);}let PV=null;", h)
        h = _r68("catBody.scrollTop=0;});g.appendChild(b);});",
                 "catBody.scrollTop=0;});if(GR)k68.head(p,PV).forEach(([lv,t])=>{const hd=document.createElement(lv==='g'?'h3':'h4');hd.className='k68-h'+(lv==='s'?' k68-hs':'');hd.textContent=t;g.appendChild(hd);});PV=p;g.appendChild(b);});", h)
        # kurumsal Ürünler sayfası (renderUC)
        h = _r68("AX.forEach((n,i)=>ax.appendChild(chip(n,ucHref({ax:i}),UC.ax===i)));",
                 "{const O=k68.off(PR,UC.ax,UC.ca,'',AX.length,CA.length);AX.forEach((n,i)=>{const cf=UC.ca>=0&&!PR.some(p=>k68.m(p,i,UC.ca,''));const c=chip(n,ucHref(cf?{ax:i,ca:-1}:{ax:i}),UC.ax===i);if(O.a.has(i))k68.dis(c);ax.appendChild(c);});}", h)
        h = _r68("CA.forEach((n,i)=>{const c=chip(IF_CA1(n),ucHref({ca:i}),UC.ca===i,'sm');",
                 "const O68=k68.off(PR,UC.ax,UC.ca,UC.s,AX.length,CA.length);CA.forEach((n,i)=>{const cf=UC.ax>=0&&!PR.some(p=>k68.m(p,UC.ax,i,UC.s));const c=chip(IF_CA1(n),ucHref(cf?{ca:i,ax:-1}:{ca:i}),UC.ca===i,'sm');if(O68.c.has(i))k68.dis(c);", h)
        h = _r68(" if(!det){\n  const ax=$('#ucAx');", " if(!det){\n  if(UC.ax>=0&&UC.ca>=0&&!PR.some(p=>k68.m(p,UC.ax,UC.ca,UC.s)))UC.ca=-1;\n  const ax=$('#ucAx');", h)
        h = _r68("$('#ucG').classList.toggle('uc-grp',!!grp);", "$('#ucG').classList.toggle('uc-grp',!!grp||(UC.ax<0&&list.length>0));", h)
        h = _r68(":list.map(({p,i})=>ucCard(p,i,L,AX)).join('');", ":(UC.ax<0?k68.uc(list,o=>ucCard(o.p,o.i,L,AX)):list.map(({p,i})=>ucCard(p,i,L,AX)).join(''));", h)
        I18 = {'k68_clr': 'Filtreleri temizle'}
        js = JS68_2 + 'for(const [l,o] of Object.entries(' + __import__('json').dumps({l: I18 for l in ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')}, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n'
        h = _r68('const IF=window.IF=', js + 'const IF=window.IF=', h)
        i = h.rindex('</style>')
        h = h[:i] + CSS68_2 + h[i:]
    if '3' in madde:
        # PRODS klinik alan eşleşmesi (0 Ortopedi, 1 Nöroloji, 2 Üroloji, 3 Kadın Doğum, 4 Dermatoloji) — yalnız bu üç ürün
        h = _r68('{"n": "Milliexo", "a": 1}', '{"n": "Milliexo", "a": 1, "ca": [0, 1, 2, 3, 4]}', h)
        for n in ('Chronohyal Time', 'Chronohyal Volume'):
            h = _r68('"n": "%s", "a": 2, "s": "genital-estetik", "ca": [3, 4]' % n, '"n": "%s", "a": 2, "s": "genital-estetik", "ca": [2, 3, 4]' % n, h)
    if '4' in madde:
        # Medya Merkezi giriş cümlesi: "Haberler, " çıkar (Haberler bölümü Revize 56'da kalktı). Yalnız Türkçe.
        a = '"pgg_p": "Haberler, katıldığımız kongre ve fuarlar, düzenlediğimiz toplantılar ve duyurular."'
        h = _r68(a, '"pgg_p": "Katıldığımız kongre ve fuarlar, düzenlediğimiz toplantılar ve duyurular."', h, h.count(a) or 1)
        h = h.replace('>Haberler, katıldığımız kongre ve fuarlar, düzenlediğimiz toplantılar ve duyurular.<', '>Katıldığımız kongre ve fuarlar, düzenlediğimiz toplantılar ve duyurular.<')
    return h
