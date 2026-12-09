# -*- coding: utf-8 -*-
"""Revize 29 (08.12.2026): Regenflex Kit 3D pilotu — docs/revize-29-regenflex-3d.md
Kod ürün adına değil slug'a bağlıdır; media/urun/3d/ altında dosyası olan her ürüne aynı kural uygulanır.
1) Tek görsel standardı: 3/4 render (media/urun/3d/<slug>.webp) 9 yerde ana görsel. Kart içinde genişliğin
   --urun-doluluk'u (%78), ortada, alt boşluk üstten fazla; filtre, maske, perde, ek gölge yok (img.u3d).
2) Ürün sayfası ve Pro ürün penceresi galerisi: 1. kare 3/4, 2. kare karşıdan (media/urun/3d/on/<slug>.webp).
3) Döndürülebilir 3D: <model-viewer> (assets/vendor/model-viewer/, dış CDN yok), köşedeki "3D" düğmesine
   basınca yüklenir. Model: ürün verisindeki model3d, boşsa media/urun/3d/glb/<slug>.glb (derleme anında listelenir).
Birebir eşleşme; eşleşmezse durur."""
import glob as _glob29, json as _json29, os as _os29


def _r29(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 29: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _ls29(sub, ext):
    d = _os29.path.join(HERE, '..', 'media', 'urun', '3d', *sub)
    return sorted(_os29.path.basename(f)[:-len(ext)] for f in _glob29.glob(_os29.path.join(d, '*' + ext)))


_JS29 = r"""
/* ===== Revize 29 · ürün 3D: galeri (3/4 + karşıdan) ve döndürülebilir model (model-viewer, düğmeyle yüklenir) ===== */
(function(){
 const ON=__ON__,GLB=__GLB__,B=()=>window.IF_BASE||'';
 const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
 const T=()=>{const l=(document.documentElement.lang||'tr').slice(0,2);return {
  on:{tr:'Karşıdan',en:'Front'}[l]||'Karşıdan',tq:{tr:'3/4 görünüm',en:'3/4 view'}[l]||'3/4 görünüm',
  d3:{tr:'3D modeli göster',en:'Show 3D model'}[l]||'3D modeli göster',im:{tr:'Görsele dön',en:'Back to image'}[l]||'Görsele dön'};};
 let lib=null;const load=()=>lib||(lib=new Promise((res,rej)=>{if(window.customElements&&customElements.get('model-viewer'))return res();
  const s=document.createElement('script');s.type='module';s.src=B()+'assets/vendor/model-viewer/model-viewer.min.js';
  s.onload=()=>customElements.whenDefined('model-viewer').then(res);s.onerror=()=>{lib=null;rej(new Error('model-viewer'));};document.head.appendChild(s);}));
 /* galeri: .uc-vis (kurumsal ürün sayfası) ve .pph (Pro ürün penceresi) */
 const mark=(img,p,sl)=>{const c=img.parentElement;if(!c||!c.matches('.uc-vis,.pph'))return;
  if(c.dataset.u29===sl)return;c.dataset.u29=sl;
  c.querySelectorAll(':scope>.u29-x,:scope>.u29-bar,:scope>model-viewer').forEach(e=>e.remove());c.classList.remove('u29-3d-on');img.hidden=false;
  const on=ON.includes(sl)?B()+'media/urun/3d/on/'+sl+'.webp':'',glb=(p&&p.model3d)||(GLB.includes(sl)?B()+'media/urun/3d/glb/'+sl+'.glb':'');
  if(!on&&!glb)return;
  const t=T(),bar=document.createElement('div');bar.className='u29-bar';
  const fr=[img];if(on){const i2=document.createElement('img');i2.className='u29-x u3d';i2.src=on;i2.alt=(img.alt||'')+' · '+t.on;i2.loading='lazy';i2.decoding='async';i2.hidden=true;img.after(i2);fr.push(i2);}
  let cur=0;const show=k=>{cur=k;fr.forEach((f,j)=>f.hidden=j!==k);th.forEach((b,j)=>b.setAttribute('aria-pressed',String(j===k)));};
  const th=fr.length>1?fr.map((f,k)=>{const b=document.createElement('button');b.type='button';b.className='u29-th';b.setAttribute('aria-label',k?t.on:t.tq);
   b.innerHTML='<img alt="" src="'+(k?on:img.getAttribute('src'))+'">';b.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();close3();show(k);});bar.appendChild(b);return b;}):[];
  let mv=null;const btn=glb?document.createElement('button'):null;
  const close3=()=>{if(!mv)return;mv.remove();mv=null;c.classList.remove('u29-3d-on');if(btn){btn.textContent='3D';btn.setAttribute('aria-label',t.d3);btn.setAttribute('aria-pressed','false');}show(cur);};
  const fail=()=>{close3();if(btn)btn.remove();};
  if(btn){btn.type='button';btn.className='u29-3d';btn.textContent='3D';btn.setAttribute('aria-label',t.d3);btn.setAttribute('aria-pressed','false');
   btn.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();if(mv){close3();return;}
    btn.classList.add('ld');load().then(()=>{btn.classList.remove('ld');
     mv=document.createElement('model-viewer');mv.className='u29-mv';
     const A={src:glb,alt:(p&&p.n?p.n:'Ürün')+' 3D model','camera-controls':'','touch-action':'pan-y','shadow-intensity':'0.6',exposure:'0.85','tone-mapping':'neutral','environment-image':'neutral',
      'interaction-prompt':'none','camera-orbit':'35deg 72deg auto','min-camera-orbit':'auto 30deg auto','max-camera-orbit':'auto 88deg auto',
      'min-field-of-view':'27deg','max-field-of-view':'30deg','field-of-view':'30deg','disable-pan':'',loading:'eager'};
     if(!RM){A['auto-rotate']='';A['auto-rotate-delay']='0';A['rotation-per-second']='14deg';}
     Object.keys(A).forEach(k=>mv.setAttribute(k,A[k]));
     mv.addEventListener('error',fail);
     mv.addEventListener('load',()=>{try{const r=mv.getCameraOrbit().radius;mv.minCameraOrbit='auto 30deg '+(r*1.05).toFixed(3)+'m';mv.maxCameraOrbit='auto 88deg '+(r*1.4).toFixed(3)+'m';}catch(e){}},{once:true});
     fr.forEach(f=>f.hidden=true);fr[0].after(mv);c.classList.add('u29-3d-on');
     btn.innerHTML='<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13" stroke="currentColor" stroke-width="2" stroke-linecap="round" fill="none"/></svg>';btn.setAttribute('aria-label',t.im);btn.setAttribute('aria-pressed','true');}).catch(()=>{btn.classList.remove('ld');fail();});});
   bar.appendChild(btn);}
  c.appendChild(bar);};
 window.IF29={mark};
 /* görsel yeniden kullanılırsa (src değişirse) işaret ve galeri sıfırlanır; tarama yeniden tetiklenir */
 new MutationObserver(ms=>{let k=false;ms.forEach(m=>{const i=m.target;if(i.tagName!=='IMG'||i.classList.contains('u29-x'))return;
  if(i.classList.contains('u3d')&&!/\/3d\//.test(i.getAttribute('src')||'')){i.classList.remove('u3d');const c=i.parentElement;if(c){c.classList.remove('has-u3d','u29-3d-on');delete c.dataset.u29;c.querySelectorAll(':scope>.u29-x,:scope>.u29-bar,:scope>model-viewer').forEach(e=>e.remove());}}
  k=true;});if(k){const n=document.createComment('u29');document.body.appendChild(n);n.remove();}}).observe(document.body,{attributes:true,attributeFilter:['src'],subtree:true});
})();
"""

_CSS29 = r"""
/* ===== Revize 29 · tek ürün görseli standardı (3/4 render, şeffaf zemin, gölge render'da) ===== */
:root{--urun-doluluk:78%;--urun-doluluk-kucuk:94%}
html body img.u3d{filter:none!important;-webkit-mask-image:none!important;mask-image:none!important;mix-blend-mode:normal!important;box-shadow:none!important;opacity:1!important;animation:none!important;transform:none!important;
 object-fit:contain!important;object-position:50% 50%!important;box-sizing:border-box!important;background:none!important;border-radius:0!important;
 padding:calc((100% - var(--urun-doluluk))*.3) calc((100% - var(--urun-doluluk))/2) calc((100% - var(--urun-doluluk))*.6)!important}
html body img.u3d[hidden]{display:none!important}
/* kartlardaki beyaz perde ve maske: 3D render'da yok */
html body .uc-c .uc-art.has-u3d{-webkit-mask-image:none!important;mask-image:none!important}
html body .uc-c .uc-art.has-u3d::after{display:none!important}
html body .pthumb.has-u3d .pack-haze{display:none!important}
html body .pthumb.has-u3d{background:#f1f7f8!important}
html body .pthumb.has-u3d img.u3d{inset:0!important;width:100%!important;height:100%!important}
/* küçük resimler (Pro liste, arama): ayrı doluluk, alt boşluk azaltılmış */
html body .pthumb.has-u3d img.u3d{padding:calc((100% - var(--urun-doluluk-kucuk))*.3) calc((100% - var(--urun-doluluk-kucuk))/2) calc((100% - var(--urun-doluluk-kucuk))*.35)!important}
html body #vHome #urunler .hp-f .kb-c.has-u3d>img.u3d,html body .kb-c.has-u3d>img.u3d{width:100%!important;max-width:none!important;max-height:none!important;flex:1 1 auto;min-height:0!important;height:auto}
html body .mg-im.has-u3d img.u3d{width:100%!important;height:100%!important}
html body .uc-vis.has-u3d img.u3d{position:absolute!important;inset:0!important;width:100%!important;height:100%!important}
html body .pph.has-u3d>img.u3d{flex:1 1 auto!important;min-height:0!important;width:100%!important;height:auto!important}
/* arama 48 px kare: yüzde dolgu satır genişliğine göre hesaplandığı için piksel; 48 px'te %94 ≈ 1,5 px yan, 1 px üst/alt */
html body .srch-r img.u3d{padding:1px 1.5px 1px!important}
/* galeri çubuğu: küçük kareler solda, 3D düğmesi sağda */
.u29-bar{position:absolute;left:12px;right:12px;bottom:12px;z-index:3;display:flex;align-items:center;gap:8px;pointer-events:none}
.u29-bar>*{pointer-events:auto}
.pph>.u29-bar{position:relative;left:auto;right:auto;bottom:auto;flex:0 0 auto;margin-top:-4px}
.u29-th{width:48px;height:48px;padding:3px;border-radius:10px;border:1px solid rgba(18,54,95,.16);background:rgba(255,255,255,.9);cursor:pointer;display:grid;place-items:center}
html body .u29-bar .u29-th img{position:static!important;inset:auto!important;width:100%!important;height:100%!important;object-fit:contain!important;padding:0!important;transform:none!important;filter:none!important}
.u29-th[aria-pressed=true]{border-color:var(--k-d,#12365F);box-shadow:0 0 0 1px var(--k-d,#12365F)}
.u29-3d{margin-inline-start:auto;min-width:48px;height:48px;padding:0 14px;border-radius:999px;border:1px solid rgba(18,54,95,.18);background:rgba(255,255,255,.92);color:var(--k-d,#12365F);font:700 15px/1 var(--f-d);letter-spacing:.02em;cursor:pointer}
.u29-3d:hover,.u29-3d:focus-visible{background:#fff;border-color:var(--k-d,#12365F)}
.u29-3d svg{display:block;margin:auto}
.u29-3d.ld{opacity:.6;cursor:progress}
.u29-mv{display:block;width:100%;height:100%;background:transparent;--poster-color:transparent;--progress-bar-color:var(--k-t1,#1F8F98)}
.uc-vis.has-u3d>.u29-mv{position:absolute;inset:0;z-index:1}
.pph.has-u3d>.u29-mv{flex:1 1 auto;min-height:220px;height:auto}
.uc-vis.u29-3d-on>small{visibility:hidden}
.uc-vis.has-u3d:has(>.u29-bar)>small{margin-bottom:60px}
@media (max-width:767px){html body #vHome #urunler .hp-f .kb-c.has-u3d>img.u3d{padding:4px 8px 10px!important;height:100%!important;max-height:150px!important}
.u29-th{width:44px;height:44px}.u29-3d{height:44px;min-width:44px}}
"""


def revize29(h):
    ON, GLB = _ls29(['on'], '.webp'), _ls29(['glb'], '.glb')
    # ürün verisine model3d alanı
    h = _r29("kutu3d:p.kutu3d||'',", "kutu3d:p.kutu3d||'',model3d:p.model3d||'',", h)
    # Revize 21 geçiş kuralı: 9 yer (Pro liste, Pro pencere ve arama eklendi); 3D render'a u3d işareti
    h = _r29("$$('.uc-art>img.uc-ci,.uc-vis>img,.kb-c>img,.mg-im>img').forEach(img=>{",
             "$$('.uc-art>img.uc-ci,.uc-vis>img:not(.u29-x),.kb-c>img,.mg-im>img,.srch-r img,.pthumb>img,.pph>img:not(.u29-x),.u29-th>img').forEach(img=>{if(img.closest('.u29-th'))return;", h)
    h = _r29("if(k3){if(img.getAttribute('src')!==k3)img.src=k3;return;}}",
             "if(k3){if(img.getAttribute('src')!==k3)img.src=k3;img.classList.add('u3d');img.parentElement.classList.add('has-u3d');window.IF29&&IF29.mark(img,p,sl);return;}}", h)
    # Revize 29 düzeltme 3: --im göreli adresi CSS'te assets/ klasörüne göre çözülüyor (404, katman hiç görünmüyordu).
    # Görünümü değiştirmemek için --im yalnız dış (https) görsellerde yazılır; yerel görselde istek de katman da yok.
    for _a, _b in (
        ("(p.img?';--im:url(&quot;'+esc2(encodeURI(p.img))+'&quot;)':'')",
         "(/^https?:/.test(p.img||'')?';--im:url(&quot;'+esc2(encodeURI(p.img))+'&quot;)':'')"),
        ("const im=p.img?' style=\"--im:url(&quot;'+esc2(encodeURI(p.img))+'&quot;)\"':'';",
         "const im=/^https?:/.test(p.img||'')?' style=\"--im:url(&quot;'+esc2(encodeURI(p.img))+'&quot;)\"':'';")):
        if h.count(_a) != 1:
            raise SystemExit('revize29: --im kalıbı bulunamadı: ' + _a[:40])
        h = h.replace(_a, _b)
    js = _JS29.replace('__ON__', _json29.dumps(ON)).replace('__GLB__', _json29.dumps(GLB))
    h = _r29('/* Revize 3 · görsel odak noktası:', js + '/* Revize 3 · görsel odak noktası:', h)
    k = h.rindex('</style>')
    return h[:k] + _CSS29 + h[k:]
