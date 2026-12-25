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
    'ax_p7': {'tr': 'Düşmelere karşı hava yastıklı akıllı kemer.', 'en': 'Smart airbag belt against falls.', 'es': 'Cinturón inteligente con airbag frente a las caídas.', 'fr': 'Ceinture intelligente à airbag contre les chutes.', 'ar': 'حزام ذكي بوسائد هوائية للحماية من السقوط.', 'it': 'Cintura intelligente con airbag contro le cadute.', 'ru': 'Умный пояс с подушками безопасности при падениях.'},
    'k79_hs_alt': {'tr': 'Düşmelere karşı hava yastıklı akıllı kemer.', 'en': 'Smart airbag belt against falls.', 'es': 'Cinturón inteligente con airbag frente a las caídas.', 'fr': 'Ceinture intelligente à airbag contre les chutes.', 'ar': 'حزام ذكي بوسائد هوائية للحماية من السقوط.', 'it': 'Cintura intelligente con airbag contro le cadute.', 'ru': 'Умный пояс с подушками безопасности при падениях.'},
    'k79_site': {'tr': 'web sitesi (yeni sekmede açılır)', 'en': 'website (opens in a new tab)', 'es': 'sitio web (se abre en una pestaña nueva)', 'fr': 'site web (s’ouvre dans un nouvel onglet)', 'ar': 'الموقع الإلكتروني (يُفتح في علامة تبويب جديدة)', 'it': 'sito web (si apre in una nuova scheda)', 'ru': 'веб-сайт (откроется в новой вкладке)'},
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


JS79_2 = r"""
/* ===== Revize 79 madde 2 · Hipsafe grubu açılış alanı videosu (grup değişince genel video geri gelir) ===== */
window.k79Grp=function(on){const B=window.IF_BASE||'';
 const RM=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
 const go=()=>{const hero=document.querySelector('#vUrunler .k17-hero');if(!hero)return false;const f=hero.querySelector('.k17-m');if(!f||!f.firstElementChild)return false;const el=f.firstElementChild;
  const was=hero.classList.contains('k79');if(!on&&!was)return true;
  if(!f.dataset.k79o)f.dataset.k79o=JSON.stringify({src:el.getAttribute('src'),po:el.getAttribute('poster')||'',fp:el.style.getPropertyValue('--fp'),ah:f.getAttribute('aria-hidden')});
  const O=JSON.parse(f.dataset.k79o),mob=matchMedia('(max-width:600px)').matches,vd=el.tagName==='VIDEO';
  hero.classList.toggle('k79',on);
  if(on){const n=mob?'hipsafe-hayat-dikey':'hipsafe-hayat',po=B+'media/video/'+n+'-poster.webp?v=79';
   const l=(document.documentElement.lang||'tr').slice(0,2),alt=(T[l]&&T[l].k79_hs_alt)||T.tr.k79_hs_alt;
   f.removeAttribute('aria-hidden');f.setAttribute('role','img');f.setAttribute('aria-label',alt);
   el.style.setProperty('--fp',mob?'50% 50%':'60% 50%');
   if(!vd||RM()){/* hareketi azalt: yalnız poster */if(vd){el.pause();el.autoplay=false;el.preload='none';if(el.getAttribute('poster')!==po){el.poster=po;el.setAttribute('src',B+'media/video/'+n+'.mp4?v=79');el.load();}}else if(el.getAttribute('src')!==po)el.setAttribute('src',po);}
   else{const src=B+'media/video/'+n+'.mp4?v=79';if(el.getAttribute('src')!==src){el.poster=po;el.setAttribute('src',src);el.load();}el.autoplay=true;const p=el.play();if(p&&p.catch)p.catch(()=>{});}}
  else{f.removeAttribute('role');f.removeAttribute('aria-label');if(O.ah!==null)f.setAttribute('aria-hidden',O.ah);
   el.style.setProperty('--fp',O.fp);if(vd){el.autoplay=true;el.preload='metadata';}
   if(el.getAttribute('src')!==O.src){el.setAttribute('src',O.src);if(vd){el.poster=O.po;el.load();if(!RM()){const p=el.play();if(p&&p.catch)p.catch(()=>{});}}}}
  return true;};
 if(!go()){let n=0;const t=setInterval(()=>{if(go()||++n>20)clearInterval(t);},150);}};
"""

CSS79_2 = r"""
/* Revize 79 madde 2: Hipsafe açılış videosu konumu (masaüstü 60% 50%) */
html body #site #vUrunler .k17-hero.k79>.k17-m>:is(video,img){object-position:var(--fp,60% 50%)!important}
"""


JS79_3 = r"""
/* ===== Revize 79 madde 3 · tanıtım filmi tıklanınca sesi açık başlar (muted yok, ses 1) ===== */
(function(){const fix=v=>{if(!v||v.k79)return;v.k79=1;v.muted=false;v.defaultMuted=false;v.removeAttribute('muted');v.volume=1;v.controls=true;v.removeAttribute('controlslist');};
 new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(n=>{if(n.tagName==='VIDEO'&&n.parentElement&&n.parentElement.matches('.k19-fc[data-k53]')&&!n.classList.contains('k22-pv'))fix(n);}))).observe(document.documentElement,{childList:true,subtree:true});
})();
"""

CSS79_3 = r"""
/* ===== Revize 79 madde 3 · Hakkımızda › Tanıtım Filmi: tek sütun, video üstte (en çok 1180 px, 1920/804), metin altta ===== */
html body #vHakkimizda .k22-film .k22-fw.k22-fw{display:block!important;max-width:1180px;margin-inline:auto}
html body #vHakkimizda .k22-film .k22-fv{width:100%}
html body #site #vHakkimizda .k22-film .k19-fc.k19-fc{aspect-ratio:1920/804!important;max-height:none!important;width:100%!important;max-width:none!important;margin:0!important}
html body #site #vHakkimizda .k22-film .k19-fc>:is(img,video){position:absolute;inset:0;width:100%!important;height:100%!important;object-fit:cover!important;background:#000}
html body #vHakkimizda .k22-film .k22-ft{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);column-gap:clamp(32px,5vw,72px);align-items:start;margin-top:clamp(28px,3.5vw,44px)}
html body #vHakkimizda .k22-film .k22-ft>.k22-ey{grid-column:1;grid-row:1;margin-bottom:10px}
html body #vHakkimizda .k22-film .k22-ft>h2{grid-column:1;grid-row:2/4;margin:0}
html body #vHakkimizda .k22-film .k22-ft>.k12-p{grid-column:2;grid-row:1/3;margin:0 0 20px}
html body #vHakkimizda .k22-film .k22-ft>.k22-fb{grid-column:2;grid-row:3;justify-self:start}
@media (max-width:760px){html body #vHakkimizda .k22-film .k22-ft{display:block}
 html body #vHakkimizda .k22-film .k22-ft>h2{margin-bottom:14px}
 html body #site #vHakkimizda .k22-film .k19-fc.k19-fc{border-radius:18px}}
"""


JS79_4 = r"""
/* ===== Revize 79 madde 4 · hekim kartı: isteğe bağlı kişisel web sitesi (kartın tamamı bağlantı, yeni sekme) ===== */
(function(){const g=window.k36Dr;if(!g||g.k79)return;
 window.k36Dr=(j,m,tr,esc)=>{let o=g(j,m,tr,esc);const H=(window.IF_HEKIM||[])[j];const u=H&&String(H.site||'').trim();
  if(!u||!/^https:\/\//.test(u))return o;
  const n=(()=>{const v=tr(H.n);return v&&v!==H.n?v:'';})(),lb=(n?n+((document.documentElement.lang||'').slice(0,2)==='ar'?'، ':', '):'')+tr('k79_site');
  o=o.replace(/^<figure class="([^"]*)"/,'<figure class="$1 k79-site"');
  return o.replace(/<\/figure>$/,'<a class="k79-dl" href="'+esc(u)+'" target="_blank" rel="noopener noreferrer" aria-label="'+esc(lb)+'"></a></figure>');};
 window.k36Dr.k79=1;})();
"""

CSS79_4 = r"""
/* Revize 79 madde 4: hekim kartından kişisel siteye bağlantı (boyut/hiza değişmez) */
html body figure.k79-site{position:relative;cursor:pointer}
html body figure.k79-site>a.k79-dl{position:absolute;inset:0;z-index:4;border-radius:inherit}
html body figure.k79-site>a.k79-dl:focus-visible{outline:3px solid var(--k-t1,#1F8F98);outline-offset:3px}
html body figure.k79-site figcaption>b::after{content:"";display:inline-block;width:.62em;height:.62em;margin-inline-start:.38em;vertical-align:.12em;opacity:.7;
 background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M4 1.5h6.5V8M10.5 1.5 1.5 10.5' fill='none' stroke='%23000' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M4 1.5h6.5V8M10.5 1.5 1.5 10.5' fill='none' stroke='%23000' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat}
[dir=rtl] figure.k79-site figcaption>b::after{transform:scaleX(-1)}
html body figure.k79-site:hover figcaption>b{text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
html body figure.k79-site:hover figcaption>b::after{opacity:1}
"""

SITE79 = {'k54_dr5_n': 'https://drcopcu.com/', 'k71_dr6_n': 'https://guliskavadar.com/', 'k71_dr7_n': 'https://bugracetinmd.com/', 'k71_dr8_n': 'https://gokhanmeric.net/'}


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
    if 2 in act:
        a = "if(window.k58Grp)k58Grp(!det&&IFU.AXS[UC.ax]==='biodekontaminant'&&!UC.q.trim());"
        h = _r79(a, a + "if(window.k79Grp)k79Grp(!det&&IFU.AXS[UC.ax]==='hipsafe'&&!UC.q.trim());", h)
        k = h.index('const IF=window.IF=')
        h = h[:k] + JS79_2 + h[k:]
        i = h.rindex('</style>')
        h = h[:i] + CSS79_2 + h[i:]
    if 3 in act:
        n = h.count('intrafarma-tanitim-filmi.mp4?v=6')
        if n < 1:
            raise SystemExit('REVİZE 79: film adresi (?v=6) bulunamadı')
        h = h.replace('intrafarma-tanitim-filmi.mp4?v=6', 'intrafarma-tanitim-filmi.mp4?v=7')  # yeni ses kanalı: önbellek yenilensin
        k = h.index('const IF=window.IF=')
        h = h[:k] + JS79_3 + h[k:]
        i = h.rindex('</style>')
        h = h[:i] + CSS79_3 + h[i:]
    if 4 in act:
        for n, u in SITE79.items():
            h = _r79("n:'%s'," % n, "n:'%s',site:'%s'," % (n, u), h)
        a = "window.k36Dr=(j,m,tr,esc)=>{"
        i = h.index(a)
        j = h.index('};', h.index("return m==='kur'", i)) + 2
        h = h[:j] + JS79_4 + h[j:]
        i = h.rindex('</style>')
        h = h[:i] + CSS79_4 + h[i:]
    return h
