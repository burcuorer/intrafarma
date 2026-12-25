# -*- coding: utf-8 -*-
"""Revize 79 (25.12.2026) — docs: Drive KOMUT-revize-79.md (+ revize-79.zip)
1) Hipsafe: 3B görseller (açık/kapalı/karşıdan) ve "Açılışını izle" kısa videosu (düğmeye basılınca yüklenir).
2) Hipsafe grubu açılış alanı (urunler.html?eksen=hipsafe): kendi videosu.
3) Hakkımızda #tanitim: tek sütun, video üstte; film sesli başlar.
4) Hekim verisinde isteğe bağlı "site" alanı (kart bütünüyle bağlantı).
Birebir eşleşme; eşleşmezse durur. R79 ortam değişkeni hangi maddelerin uygulanacağını seçer (varsayılan hepsi)."""
import json as _json79, os as _os79

R79 = _os79.environ.get('R79', '1234')


def _r79(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 79: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


L79 = ['tr', 'en', 'es', 'fr', 'ar', 'it', 'ru']
T79 = {
    'k79_acik': {'tr': 'Açık', 'en': 'Open', 'es': 'Abierto', 'fr': 'Ouvert', 'ar': 'مفتوح', 'it': 'Aperto', 'ru': 'В раскрытом виде'},
    'k79_kapali': {'tr': 'Kapalı', 'en': 'Closed', 'es': 'Cerrado', 'fr': 'Fermé', 'ar': 'مغلق', 'it': 'Chiuso', 'ru': 'В сложенном виде'},
    'k79_karsi': {'tr': 'Karşıdan', 'en': 'Front', 'es': 'De frente', 'fr': 'De face', 'ar': 'من الأمام', 'it': 'Frontale', 'ru': 'Спереди'},
    'k79_izle': {'tr': 'Açılışını izle', 'en': 'Watch it open', 'es': 'Ver cómo se abre', 'fr': 'Voir l’ouverture', 'ar': 'شاهد طريقة الانفتاح', 'it': 'Guarda l’apertura', 'ru': 'Смотреть раскрытие'},
    'k79_geri': {'tr': 'Görsele dön', 'en': 'Back to image', 'es': 'Volver a la imagen', 'fr': 'Retour à l’image', 'ar': 'العودة إلى الصورة', 'it': 'Torna all’immagine', 'ru': 'Вернуться к изображению'},
    'k79_valt': {'tr': 'Hipsafe hava yastıklarının açılışı', 'en': 'Hipsafe airbags deploying', 'es': 'Apertura de los airbags de Hipsafe', 'fr': 'Déploiement des airbags Hipsafe', 'ar': 'انفتاح الوسائد الهوائية في Hipsafe', 'it': 'Apertura degli airbag di Hipsafe', 'ru': 'Раскрытие подушек безопасности Hipsafe'},
}

JS79_1 = r"""
/* ===== Revize 79 madde 1 · Hipsafe: 3 görünüm (açık/kapalı/karşıdan) + "Açılışını izle" kısa videosu ===== */
(function(){
 const B=()=>window.IF_BASE||'',tx=k=>{const l=(document.documentElement.lang||'tr').slice(0,2);return (T[l]&&T[l][k])||T.tr[k];};
 const VID={hipsafe:{v:'media/video/hipsafe-acilis.mp4?v=79',p:'media/video/hipsafe-acilis-poster.webp?v=79',fr:['media/urun/3d/hipsafe-kapali.webp?v=79','media/urun/3d/on/hipsafe.webp?v=68'],lb:['k79_acik','k79_kapali','k79_karsi']}};
 const PLAY='<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M4.5 2.8v10.4L13 8z" fill="currentColor"/></svg>',
  X='<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13" stroke="currentColor" stroke-width="2" stroke-linecap="round" fill="none"/></svg>';
 const run=()=>{if(!window.IF29||IF29.k79)return;const orig=IF29.mark;IF29.k79=1;
  IF29.mark=(img,p,sl)=>{const o=VID[sl];if(!o)return orig(img,p,sl);
   const c=img.parentElement;if(!c||!c.matches('.uc-vis,.pph'))return;if(c.dataset.u29===sl)return;c.dataset.u29=sl;
   c.querySelectorAll(':scope>.u29-x,:scope>.u29-bar,:scope>model-viewer,:scope>.u79-v').forEach(e=>e.remove());c.classList.remove('u29-3d-on','u79-on');img.hidden=false;
   const bar=document.createElement('div');bar.className='u29-bar';const fr=[img];
   o.fr.forEach((u,k)=>{const i2=document.createElement('img');i2.className='u29-x u3d';i2.src=B()+u;i2.alt=(img.alt||'')+' · '+tx(o.lb[k+1]);i2.loading='lazy';i2.decoding='async';i2.hidden=true;c.insertBefore(i2,fr[fr.length-1].nextSibling);fr.push(i2);});
   let cur=0,vd=null;const show=k=>{cur=k;fr.forEach((f,j)=>f.hidden=j!==k);th.forEach((b,j)=>b.setAttribute('aria-pressed',String(j===k&&!vd)));};
   const btn=document.createElement('button');btn.type='button';btn.className='u29-3d u79-play';
   const lbl=()=>{btn.innerHTML=vd?X:PLAY+'<b>'+tx('k79_izle')+'</b>';btn.setAttribute('aria-label',vd?tx('k79_geri'):tx('k79_izle'));btn.setAttribute('aria-pressed',String(!!vd));};
   const stop=()=>{if(!vd)return;vd.pause();vd.removeAttribute('src');vd.load();vd.remove();vd=null;c.classList.remove('u79-on');lbl();show(cur);};
   const th=fr.map((f,k)=>{const b=document.createElement('button');b.type='button';b.className='u29-th';b.setAttribute('aria-label',tx(o.lb[k]));b.title=tx(o.lb[k]);
    b.innerHTML='<img alt="" src="'+(k?B()+o.fr[k-1]:img.getAttribute('src'))+'">';b.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();stop();show(k);});bar.appendChild(b);return b;});
   btn.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();if(vd){stop();return;}
    vd=document.createElement('video');vd.className='u79-v';vd.muted=true;vd.defaultMuted=true;vd.loop=true;vd.playsInline=true;vd.setAttribute('playsinline','');vd.setAttribute('muted','');
    vd.poster=B()+o.p;vd.setAttribute('aria-label',tx('k79_valt'));vd.preload='auto';vd.src=B()+o.v;
    fr.forEach(f=>f.hidden=true);fr[fr.length-1].after(vd);c.classList.add('u79-on');lbl();th.forEach(b=>b.setAttribute('aria-pressed','false'));
    const pl=vd.play();if(pl&&pl.catch)pl.catch(()=>{});});
   lbl();bar.appendChild(btn);c.appendChild(bar);show(0);};
  /* sayfa zaten çizildiyse yeniden işaretle */
  document.querySelectorAll('.uc-vis>img.u3d,.pph>img.u3d').forEach(i=>{const c=i.parentElement;if(c&&c.dataset.u29==='hipsafe'){delete c.dataset.u29;IF29.mark(i,null,'hipsafe');}});};
 if(window.IF29)run();else document.addEventListener('DOMContentLoaded',run);
})();
"""

CSS79_1 = r"""
/* ===== Revize 79 madde 1 · Hipsafe açılış videosu (görsel alanında; zemin videonun kenar rengiyle aynı) ===== */
html body #site .uc-vis.u79-on.u79-on,html body #site #vUrunler #ucD .uc-vis.u79-on.u79-on.u79-on.u79-on,html body #site .pph.u79-on.u79-on,html body .pph.u79-on{background:linear-gradient(90deg,#D1DEED 0%,#DAE5F2 16.7%,#E0E9F4 33.3%,#E4ECF5 50%,#E4ECF5 66.7%,#DFE8F3 83.3%,#DAE4F0 100%) top/100% 50.5% no-repeat,linear-gradient(90deg,#CCDBEB 0%,#D1DEED 16.7%,#D7E2EF 33.3%,#DAE5F0 50%,#DAE5F2 66.7%,#D7E2EF 83.3%,#D2DFEC 100%) bottom/100% 50% no-repeat,#DAE5F0!important}
html body .uc-vis>.u79-v{position:absolute;inset:0;z-index:1;width:100%;height:100%;object-fit:contain;background:transparent;border-radius:inherit}
html body .pph>.u79-v{flex:1 1 auto;min-height:220px;width:100%;height:auto;object-fit:contain;background:transparent}
.uc-vis.u79-on>small{visibility:hidden}
html body #site .uc-vis.u79-on::after,html body #site .uc-vis.u79-on::before,html body .pph.u79-on::after,html body .pph.u79-on::before{opacity:0!important}
.u29-3d.u79-play{display:inline-flex;align-items:center;justify-content:center;gap:8px;font-size:14px;letter-spacing:0;white-space:nowrap}
.u29-3d.u79-play svg{margin:0;flex:0 0 auto}
.u29-3d.u79-play>b{font:inherit;display:inline}
@media (max-width:767px){.u29-3d.u79-play{font-size:13px;padding:0 12px}}
"""


def revize79(h):
    act = {int(c) for c in R79 if c in '1234'}
    if not act:
        return h
    d = {l: {k: v.get(l) or v['tr'] for k, v in T79.items()} for l in L79}
    k = h.index('const IF=window.IF=')
    h = h[:k] + 'for(const [l,o] of Object.entries(' + _json79.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + h[k:]
    if 1 in act:
        k = h.index('const IF=window.IF=')
        h = h[:k] + JS79_1 + h[k:]
        i = h.rindex('</style>')
        h = h[:i] + CSS79_1 + h[i:]
    return h
