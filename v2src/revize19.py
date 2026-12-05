# -*- coding: utf-8 -*-
"""Revize 19 (05.12.2026): yerleşim düzeltmeleri, görsel dili, Regenyal görsellerini azaltma — docs/revize-19-yerlesim-ve-gorsel-dili.md
1) form kartı: lacivert zemin + üstüne binen beyaz kart, özel onay kutusu, lacivert yıldız/link; İngilizce terimler büyük harfte lang="en"
2) videolar: muted/playsinline/disablepictureinpicture, görünürken play().catch, WebKit oynat düğmesi gizli
3) hero'larda kaydırma efekti (CSS scroll-driven, desteklemeyende rAF), hareketi azalt'ta kapalı
4) Regenyal görselleri yalnız Kurumsal "Üretim ortağımız" bloğunda; Intrafarma görselleri (srcset 1200w/2400w);
   4a) Kurumsal hero'da bina videosu, Biz kimiz altında Tanıtım Filmi kartı
5) hücre bölümü: perde %15, yazıların arkasında yerel koyu zemin
6) görselli kartlar için tek dil (Klinik Alanlar 3×3, ürün kartları, mega menü)
7) alan bannerları: 1200 px sürümü derlemede üretilir, srcset
Birebir eşleşme; eşleşmezse durur."""
import os as _os19


def _r19(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 19: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


_M19 = _os19.path.join(HERE, '..', 'media')


def _ex19(rel):
    return _os19.path.exists(_os19.path.join(_M19, rel))


def _ss19(name, sizes='100vw'):
    """media/genis/<name>.webp için src + srcset (1200w / 2400w)."""
    src = '{{BASE}}media/genis/%s.webp' % name
    if _ex19('genis/%s-1200.webp' % name):
        return 'src="%s" srcset="{{BASE}}media/genis/%s-1200.webp 1200w, %s 2400w" sizes="%s"' % (src, name, src, sizes)
    return 'src="%s"' % src


def _banner1200():
    """alan bannerları: <key>-banner-1200.webp yoksa üret (dosya silinmez)."""
    try:
        from PIL import Image
    except Exception:
        return 0
    import glob
    n = 0
    for f in sorted(glob.glob(_os19.path.join(_M19, 'brans', '*-banner.webp'))):
        o = f[:-5] + '-1200.webp'
        if _os19.path.exists(o):
            continue
        im = Image.open(f)
        w, hh = im.size
        if w <= 1200:
            continue
        im.resize((1200, round(hh * 1200 / w)), Image.LANCZOS).save(o, 'WEBP', quality=86, method=6)
        n += 1
    return n


_R19_JS = r"""
/* ===== Revize 19 ===== */
/* 1 · İngilizce terimler: Türkçe sayfada büyük harfe çevrilen yazılarda <span lang="en"> (PRİVATE → PRIVATE) */
{const TERMS=['Private Label','Private','Premium','Science','Clinical','Laboratories','Studio','Bio','Regain','Online','Media'];
 let RX=null;const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
 const rx=()=>{if(RX)return RX;const P=((window.IFD&&IFD.PRODS)||[]).map(p=>p&&p.n).filter(n=>n&&/i/.test(n));
  const L=[...new Set(P.concat(TERMS))].sort((a,b)=>b.length-a.length).map(esc);RX=new RegExp('(^|[^\\p{L}])('+L.join('|')+')(?=$|[^\\p{L}])','gu');return RX;};
 const LOG=window.K19_EN=[];
 const run=()=>{const lg=(document.documentElement.lang||'tr').slice(0,2);if(lg!=='tr'&&lg!=='az')return;const R=rx();
  const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,{acceptNode:n=>{const p=n.parentElement;if(!p||/^(SCRIPT|STYLE|TEXTAREA|OPTION)$/.test(p.tagName)||p.closest('[lang=en],[contenteditable]'))return 2;R.lastIndex=0;return R.test(n.data)?1:2;}});
  const ns=[];while(w.nextNode())ns.push(w.currentNode);
  ns.forEach(n=>{const p=n.parentElement;if(getComputedStyle(p).textTransform!=='uppercase')return;const f=document.createDocumentFragment();let i=0,m;R.lastIndex=0;const s=n.data;
   while((m=R.exec(s))){const a=m.index+m[1].length;if(a>i)f.appendChild(document.createTextNode(s.slice(i,a)));const sp=document.createElement('span');sp.lang='en';sp.textContent=m[2];f.appendChild(sp);i=a+m[2].length;
    LOG.push((p.closest('[id]')||{}).id+' · '+(p.className||p.tagName)+' · '+m[2]);}
   if(i<s.length)f.appendChild(document.createTextNode(s.slice(i)));n.replaceWith(f);});};
 let t=0;const q=()=>{clearTimeout(t);t=setTimeout(run,250);};
 q();IF.onLang.push(q);new MutationObserver(q).observe(document.body,{childList:true,subtree:true,characterData:true});}
/* 2 · videolar: sessiz + satır içi + resim içinde resim yok; görünürken oynat, reddedilirse poster kalır */
{const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting){if(v.currentSrc||v.getAttribute('src')||v.querySelector('source')){const p=v.play();if(p&&p.catch)p.catch(()=>{});}}else if(!v.paused)v.pause();}),{threshold:.15}):null;
 const fx=v=>{if(v.controls||v.dataset.k19v)return;v.dataset.k19v=1;v.muted=true;v.defaultMuted=true;v.playsInline=true;
  ['muted','playsinline','disablepictureinpicture','disableremoteplayback'].forEach(a=>v.setAttribute(a,''));try{v.disablePictureInPicture=true;}catch(e){}
  if(v.classList.contains('vh-v'))return; /* açılış slaytlarını kendi düzeni oynatır */
  v.setAttribute('autoplay','');if(!v.dataset.k19once)v.setAttribute('loop','');if(io)io.observe(v);};
 document.querySelectorAll('video').forEach(fx);
 new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(n=>{if(n.nodeType!==1)return;if(n.tagName==='VIDEO')fx(n);else n.querySelectorAll&&n.querySelectorAll('video').forEach(fx);}))).observe(document.body,{childList:true,subtree:true});}
/* 4 · iç sayfa hero görselleri: Kurumsal (bina videosu), İletişim (bina akşam), Medya (hekim eğitimi) */
{const B=window.IF_BASE||'',key=(document.documentElement.dataset.page||'').toLowerCase(),pg=document.querySelector('.view:not([hidden])>.pg.k17-hero');
 const still=matchMedia('(max-width:760px)').matches||matchMedia('(prefers-reduced-motion: reduce)').matches||!!(navigator.connection&&navigator.connection.saveData);
 const ss=n=>'src="'+B+'media/genis/'+n+'.webp" srcset="'+B+'media/genis/'+n+'-1200.webp 1200w, '+B+'media/genis/'+n+'.webp 2400w" sizes="(max-width:760px) 100vw, 60vw"';
 const IM={iletisim:['intrafarma-bina-gece','60% 55%'],guncel:['intrafarma-egitim','50% 45%']};
 if(pg&&IM[key]&&!pg.querySelector('.k17-m')){const f=document.createElement('figure');f.className='k17-m';f.setAttribute('aria-hidden','true');
  f.innerHTML='<img '+ss(IM[key][0])+' alt="" decoding="async" fetchpriority="high">';f.firstElementChild.style.setProperty('--fp',IM[key][1]);
  pg.classList.remove('k17-sade');pg.appendChild(f);pg.classList.add('k17-has');}
 /* Kurumsal: sağ yarıda bina videosu (10 sn; sonu başına bağlanmadığı için son 0,6 sn'de hafif solma ile başa döner). Telefonda yalnız poster. */
 const fm=key==='hakkimizda'&&pg&&pg.querySelector('.k17-m');
 if(fm&&!still&&!fm.querySelector('video')){const v=document.createElement('video');v.dataset.k19once=1;v.preload='metadata';v.poster=B+'media/video/intrafarma-bina-poster.webp';
  v.src=B+'media/video/intrafarma-bina.mp4';v.style.setProperty('--fp','72% 40%');v.className='k19-bv';
  v.addEventListener('timeupdate',()=>{if(v.duration&&v.duration-v.currentTime<.6)v.classList.add('k19-fd');});
  v.addEventListener('ended',()=>{v.currentTime=0;const p=v.play();if(p&&p.catch)p.catch(()=>{});setTimeout(()=>v.classList.remove('k19-fd'),60);});
  v.addEventListener('playing',()=>{const im=fm.querySelector('img');if(im)im.remove();},{once:true});fm.appendChild(v);}
 /* Tanıtım Filmi kartı: tıklanınca aynı kartta sesli ve kontrollü oynar. Panelde YouTube linki doluysa YouTube (nocookie) */
 const fc=document.querySelector('#vHakkimizda .k19-fc');
 if(fc){const yt=String(((window.IF_CMS&&IF_CMS.orn)||{}).tanitim||'').trim(),id=(yt.match(/(?:youtu\.be\/|v=|\/shorts\/|\/embed\/)([\w-]{11})/)||[])[1]||(/^[\w-]{11}$/.test(yt)?yt:'');
  fc.querySelector('button').addEventListener('click',()=>{if(fc.classList.contains('on'))return;fc.classList.add('on');
   if(id){fc.insertAdjacentHTML('beforeend','<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0" title="'+esc2(tr('k19_film_h'))+'" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe>');return;}
   const v=document.createElement('video');v.controls=true;v.playsInline=true;v.setAttribute('playsinline','');v.poster=fc.dataset.po;v.src=fc.dataset.src;fc.appendChild(v);const p=v.play();if(p&&p.catch)p.catch(()=>{});});}}
/* 3 · hero kaydırma efekti: görsel katman hafif yukarı çekilir ve küçülür, yazı katmanı hafif yükselir */
{if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
 const SD=!!(window.CSS&&CSS.supports&&CSS.supports('animation-timeline: view()')&&CSS.registerProperty);
 if(SD)document.documentElement.classList.add('k19-sd');
 const mark=()=>{document.querySelectorAll('#vh, .view:not([hidden])>.pg.k17-hero').forEach(h=>{h.classList.add('k19-hh');
  const m=h.id==='vh'?h.querySelector('.vh-media'):h.querySelector(':scope>.k17-m, :scope>.pg-vid');if(m)m.classList.add('k19-hm');
  (h.id==='vh'?h.querySelectorAll('.vh-copy'):h.querySelectorAll(':scope>.pg-in')).forEach(x=>x.classList.add('k19-ht'));});};
 mark();setTimeout(mark,1200);
 if(!SD){let on=0;const tick=()=>{on=0;document.querySelectorAll('.k19-hh').forEach(h=>{const r=h.getBoundingClientRect();if(r.bottom<-50||r.top>innerHeight)return;
   const p=Math.min(1,Math.max(0,-r.top/Math.max(1,r.height)));h.style.setProperty('--k19p',p.toFixed(4));});};
  addEventListener('scroll',()=>{if(!on){on=1;requestAnimationFrame(tick);}},{passive:true});tick();}}}
/* 5 · hücre: başlık ve adımların arkasına yerel koyu zemin (bölüm karartılmaz) */
{const h=document.querySelector('#hucre>.hs-h');if(h)h.classList.add('k19-loc');}
"""

_R19_CSS = r"""
/* ===================== Revize 19 ===================== */
/* 1 · form kartı: tamamı lacivert, beyaz form kartı üstüne biner */
html body :is(#vUretim,#vIletisim) .ct.k17-fc.k17-fc.k17-fc{background:var(--k-d)!important;box-shadow:0 30px 70px rgba(18,54,95,.22)!important;border:0!important}
html body :is(#vUretim,#vIletisim) .k17-fc>.ct-st.k17-fl.k17-fl{padding-block:56px 44px!important;padding-inline:40px 80px!important}
html body :is(#vUretim,#vIletisim) .k17-fl .k17-ey.k17-ey{margin:0 0 14px!important}
html body :is(#vUretim,#vIletisim) .k17-fc>.ct-card.k17-fr.k17-fr{position:relative;z-index:2;margin-block:20px!important;margin-inline:-40px 20px!important;border-radius:24px!important;box-shadow:0 24px 60px rgba(8,24,46,.35),0 2px 8px rgba(8,24,46,.18)!important}
html body :is(#vUretim,#vIletisim) .k17-fr .k17-rq.k17-rq,html body :is(#vUretim,#vIletisim) .k17-fr .k17-rq b,html body :is(#vUretim,#vIletisim) .k17-f .lb .rq.rq{color:var(--k-d)!important}
html body :is(#vUretim,#vIletisim) .k17-f .k17-bar .chk a.chk-a,html body :is(#vUretim,#vIletisim) .k17-f .k17-bar .chk.chk a{color:var(--k-d)!important;text-decoration:underline!important;text-underline-offset:2px;font-weight:600!important}
html body :is(#vUretim,#vIletisim) .k17-f .k17-bar .chk.chk a:hover{color:var(--k-a)!important}
html body :is(#vUretim,#vIletisim) .k17-f .k17-bar .chk.chk input[type=checkbox]{appearance:none!important;-webkit-appearance:none!important;box-sizing:border-box;width:20px!important;height:20px!important;min-width:20px;border:1.5px solid #9FB4C9!important;border-radius:6px!important;background:#fff center/14px 14px no-repeat!important;cursor:pointer;accent-color:auto;transition:background-color .15s,border-color .15s,box-shadow .15s}
html body :is(#vUretim,#vIletisim) .k17-f .k17-bar .chk.chk input[type=checkbox]:checked{background-color:var(--k-d)!important;border-color:var(--k-d)!important;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23fff' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E")!important}
html body :is(#vUretim,#vIletisim) .k17-f .k17-bar .chk.chk input[type=checkbox]:focus-visible{outline:none!important;border-color:var(--k-a)!important;box-shadow:0 0 0 4px rgba(30,90,168,.25)!important}
html body :is(#vUretim,#vIletisim) .k17-f .k17-bar .chk.chk.err input[type=checkbox]{border-color:#B4232F!important}
@media (max-width:860px){
 html body :is(#vUretim,#vIletisim) .k17-fc>.ct-st.k17-fl.k17-fl{padding:28px 22px 132px!important}
 html body :is(#vUretim,#vIletisim) .k17-fc>.ct-card.k17-fr.k17-fr{margin:-28px 12px 12px!important;border-radius:20px!important}
}
/* 2 · WebKit'in kendi oynat düğmesi görünmesin (autoplay reddedilirse poster kalır) */
video::-webkit-media-controls-start-playback-button{display:none!important;-webkit-appearance:none}
video:not([controls])::-webkit-media-controls{display:none!important}
video:not([controls])::-webkit-media-controls-panel{display:none!important}
/* 3 · hero kaydırma efekti */
@property --k19p{syntax:'<number>';inherits:true;initial-value:0}
html body .k19-hh{--k19y:-6%;--k19s:.06;--k19r:28px}
@media (max-width:760px){html body .k19-hh{--k19y:-3%;--k19s:.03;--k19r:0px}}
@media (prefers-reduced-motion:no-preference){
 html body #site .k19-hh.k19-hh .k19-hm.k19-hm.k19-hm{translate:0 calc(var(--k19p,0)*var(--k19y));scale:calc(1 - var(--k19p,0)*var(--k19s));border-radius:calc(var(--k19p,0)*var(--k19r))!important;overflow:hidden!important;transform-origin:50% 0}
 html body .k19-hh .k19-ht{translate:0 calc(var(--k19p,0)*-24px);filter:opacity(calc(1 - var(--k19p,0)*.15))}
 @supports (animation-timeline: view()){html.k19-sd body .k19-hh{view-timeline:--k19h block;view-timeline-inset:0px;animation:k19p linear both;animation-timeline:--k19h;animation-range:exit-crossing 0% exit-crossing 100%}}
}
@keyframes k19p{from{--k19p:0}to{--k19p:1}}
/* 4 · Kurumsal hero bina videosu */
html body .k17-m video.k19-bv{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:var(--fp,72% 40%)!important;transition:opacity .6s ease}
html body .k17-m video.k19-bv.k19-fd{opacity:.85}
/* 4 · Biz kimiz: Regenyal yalnız "Üretim ortağımız" kartında, küçük görsellerle */
#vHakkimizda .k12-ort.k19-ort{display:flex;align-items:center;gap:12px;max-width:300px;padding:10px 16px 10px 10px}
#vHakkimizda .k19-ort .k19-rg{display:flex;flex:none}
#vHakkimizda .k19-ort .k19-rg img{width:52px;height:52px;object-fit:cover;border-radius:12px;border:2px solid #fff;display:block}
#vHakkimizda .k19-ort .k19-rg img+img{margin-inline-start:-14px}
/* 4 · Nasıl çalışıyoruz: flakon paketleme görseli */
#vHakkimizda .k19-how-f{margin:0 0 clamp(32px,4vw,52px);border-radius:24px;overflow:hidden;aspect-ratio:21/8;box-shadow:0 24px 50px rgba(18,54,95,.12)}
#vHakkimizda .k19-how-f img{width:100%;height:100%;object-fit:cover;object-position:50% 50%;display:block}
@media (max-width:760px){#vHakkimizda .k19-how-f{aspect-ratio:4/3;border-radius:18px}}
/* 4a · Tanıtım Filmi kartı */
#vHakkimizda .k19-film{padding-block:clamp(48px,6vw,96px)!important}
#vHakkimizda .k19-fc{position:relative;max-width:1100px;margin:0 auto;aspect-ratio:16/9;border-radius:28px;overflow:hidden;background:var(--k-dd);box-shadow:0 30px 70px rgba(18,54,95,.18)}
#vHakkimizda .k19-fc>img,#vHakkimizda .k19-fc>video,#vHakkimizda .k19-fc>iframe{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border:0;display:block}
#vHakkimizda .k19-fc>button{position:absolute;inset:0;display:grid;place-items:center;width:100%;border:0;background:linear-gradient(0deg,rgba(14,42,74,.35),rgba(14,42,74,0) 60%);cursor:pointer;padding:0}
#vHakkimizda .k19-fc>button i{display:grid;place-items:center;width:88px;height:88px;border-radius:50%;background:var(--k-a);box-shadow:0 14px 36px rgba(8,24,46,.35);transition:transform .3s cubic-bezier(.2,.7,.2,1),background .3s}
#vHakkimizda .k19-fc>button i::before{content:"";margin-inline-start:6px;border-style:solid;border-width:15px 0 15px 24px;border-color:transparent transparent transparent #fff}
#vHakkimizda .k19-fc>button:is(:hover,:focus-visible) i{transform:scale(1.07);background:var(--k-ah)}
#vHakkimizda .k19-fc>button:focus-visible{outline:3px solid #fff;outline-offset:-6px}
#vHakkimizda .k19-fc.on>button,#vHakkimizda .k19-fc.on>img{display:none}
@media (max-width:760px){#vHakkimizda .k19-fc{border-radius:20px}#vHakkimizda .k19-fc>button i{width:68px;height:68px}}
/* 5 · hücre: perde %15, arkadaki videolar görünür, yazıların arkasında yerel koyu zemin */
html body #hucre.band.dark{--bb:var(--k-dd)}
html body #hucre.band.dark::before{opacity:1!important}
html body #hucre :is(.k16-hv-lab,.k15-hv){opacity:1!important}
html body #hucre .k16-hv-lab{height:clamp(360px,46vw,640px)!important}
html body #hucre :is(.k16-hv-lab,.k15-hv)::after{content:"";position:absolute;inset:0;background:rgba(14,42,74,.15);-webkit-backdrop-filter:blur(2px);backdrop-filter:blur(2px)}
html body #hucre>.hs-h.k19-loc{position:relative;z-index:2;max-width:760px;margin-inline:auto;padding:22px 28px!important;border-radius:18px;background:rgba(14,42,74,.55);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px)}
html body #hucre .k18-steps li{background:rgba(14,42,74,.55)!important;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px)}
html body #hucre .k18-steps li.on,html body #hucre .k18-steps.k18-all li{background:rgba(14,42,74,.72)!important}
html body #hucre .cw .stage{border:1px solid rgba(255,255,255,.25)!important}
@media (max-width:760px){html body #hucre>.hs-h.k19-loc{padding:18px 18px!important;margin-inline:12px}}
/* 6 · görselli kartlar için tek dil */
/* Klinik Alanlar: 3×3 */
html body #vUzmanlik #uzG.uz-g.uz-g{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:32px 28px!important;max-width:1180px}
html body #vUzmanlik #uzG .ua-c.ua-c{grid-column:auto!important;background:var(--k-z)!important;border:0!important;border-radius:22px!important;box-shadow:0 14px 34px rgba(18,54,95,.10)!important;transition:box-shadow .35s ease,transform .35s cubic-bezier(.2,.7,.2,1)!important}
html body #vUzmanlik #uzG .ua-c.ua-c:hover{box-shadow:0 22px 48px rgba(18,54,95,.16)!important;transform:translateY(-4px)!important}
html body #vUzmanlik #uzG .ua-c.ua-c>img{margin:12px 12px 0;width:calc(100% - 24px)!important;aspect-ratio:4/3!important;border-radius:16px;filter:saturate(1.06) contrast(1.03)!important}
html body #vUzmanlik #uzG .ua-c.ua-c:hover>img{transform:none!important}
html body #vUzmanlik #uzG .ua-c.ua-c::after{content:""!important;display:block!important;position:absolute;top:12px;left:12px;width:calc(100% - 24px);aspect-ratio:4/3;border-radius:16px;box-shadow:inset 0 -40px 40px -20px rgba(14,42,74,.18);pointer-events:none;background:none!important}
html body #vUzmanlik #uzG .ua-c.ua-c .ua-n{margin:16px 18px 0!important;font-size:12px!important;color:var(--k-t2)!important}
html body #vUzmanlik #uzG .ua-c.ua-c .ua-x{padding:6px 18px 20px!important;gap:12px}
html body #vUzmanlik #uzG .ua-c.ua-c .ua-tt b{font-size:18px!important;line-height:1.3!important;font-weight:700;color:var(--k-d)!important}
html body #vUzmanlik #uzG .ua-c.ua-c .ua-tt small{font-size:14px!important;margin-top:4px;color:var(--k-tx2)!important}
html body #vUzmanlik #uzG .ua-c.ua-c .ua-x>i{width:34px!important;height:34px!important;font-size:14px;border:1.5px solid var(--k-a)!important;color:var(--k-a)!important;background:none!important}
html body #vUzmanlik #uzG .ua-c.ua-c:hover .ua-x>i{background:var(--k-a)!important;color:#fff!important}
@media (max-width:1000px){html body #vUzmanlik #uzG.uz-g.uz-g{grid-template-columns:repeat(2,minmax(0,1fr))!important}html body #vUzmanlik #uzG .ua-c.ua-c:is(:nth-child(6),:last-child){grid-column:auto!important}}
@media (max-width:600px){html body #vUzmanlik #uzG.uz-g.uz-g{grid-template-columns:1fr!important;gap:20px!important}html body #vUzmanlik #uzG .ua-c.ua-c:is(:nth-child(6),:last-child){grid-column:auto!important}html body #vUzmanlik #uzG .ua-c.ua-c .ua-n{margin:14px 16px 0!important}}
/* ürün kartları */
html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c{background:var(--k-z)!important;border:0!important;border-radius:22px!important;box-shadow:0 14px 34px rgba(18,54,95,.10)!important;transition:box-shadow .35s ease,transform .35s cubic-bezier(.2,.7,.2,1)!important;padding-bottom:20px!important}
html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c:is(:hover,:focus-visible){box-shadow:0 22px 48px rgba(18,54,95,.16)!important;transform:translateY(-4px)!important}
html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c .uc-art{position:relative;margin:12px 12px 4px!important;width:auto!important;border-radius:16px!important;overflow:hidden;background:#fff!important}
html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c .uc-art>img{filter:saturate(1.06) contrast(1.03)}
html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c .uc-art::after{content:""!important;position:absolute;inset:0;border-radius:16px;box-shadow:inset 0 -40px 40px -20px rgba(14,42,74,.18);pointer-events:none;z-index:3}
html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c .uc-t{padding-inline:18px!important;margin-top:12px!important;font-size:12px!important;color:var(--k-t2)!important}
html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c>b{padding-inline:18px 56px!important;font-size:18px!important;font-weight:700!important;color:var(--k-d)!important}
html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c .uc-acc{padding-inline:18px!important;font-size:14px!important;color:var(--k-tx2)!important}
html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c .uc-go{position:absolute!important;inset:auto 18px 20px auto!important;display:grid!important;place-items:center;width:32px!important;height:32px!important;border-radius:50%;border:1.5px solid var(--k-a)!important;color:var(--k-a)!important;background:none!important;font-size:14px!important;line-height:1!important;transition:background .25s,color .25s}
html[dir=rtl] body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c .uc-go{inset:auto auto 20px 18px!important}
html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c:is(:hover,:focus-visible) .uc-go{background:var(--k-a)!important;color:#fff!important}
@media (max-width:760px){html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c>b{font-size:15.5px!important;padding-inline:14px 48px!important}html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c :is(.uc-t,.uc-acc){padding-inline:14px!important}html body #site :is(.uc-g,.al-cards) .uc-c.uc-c.uc-c .uc-art{margin:10px 10px 2px!important}}
/* mega menü kartları */
html body :is(#nvUa,.mg-in,.mg-g) .mg-c.mg-c{background:var(--k-z)!important;border-radius:22px!important;padding:12px 12px 0!important;box-shadow:0 14px 34px rgba(18,54,95,.10)!important;transition:box-shadow .35s ease,transform .35s cubic-bezier(.2,.7,.2,1)}
html body :is(#nvUa,.mg-in,.mg-g) .mg-c.mg-c:is(:hover,:focus-visible){box-shadow:0 22px 48px rgba(18,54,95,.16);transform:translateY(-4px)}
html body :is(#nvUa,.mg-in,.mg-g) .mg-c.mg-c .mg-im{position:relative;border-radius:16px!important;overflow:hidden}
html body :is(#nvUa,.mg-in,.mg-g) .mg-c.mg-c .mg-im img{filter:saturate(1.06) contrast(1.03)}
html body :is(#nvUa,.mg-in,.mg-g) .mg-c.mg-c .mg-im::after{content:"";position:absolute;inset:0;border-radius:16px;box-shadow:inset 0 -40px 40px -20px rgba(14,42,74,.18);pointer-events:none}
html body :is(#nvUa,.mg-in,.mg-g) .mg-c.mg-c .mg-tx{padding:16px 6px 20px}
html body :is(#nvUa,.mg-in,.mg-g) .mg-c.mg-c .mg-tx b{font-size:16px;font-weight:700;color:var(--k-d)}
html body :is(#nvUa,.mg-in,.mg-g) .mg-c.mg-c .mg-tx small{font-size:13px;color:var(--k-tx2)}
@media (max-width:1000px){html body :is(#nvUa,.mg-in,.mg-g) .mg-c.mg-c{padding:8px 8px 0!important;border-radius:18px!important}html body :is(#nvUa,.mg-in,.mg-g) .mg-c.mg-c .mg-tx{padding:10px 4px 12px}}
"""

_FILM_SRC = 'intrafarma-tanitim' if _ex19('video/intrafarma-tanitim.mp4') else 'intrafarma-bina'
_FILM_PO = 'intrafarma-tanitim-poster' if _ex19('video/intrafarma-tanitim-poster.webp') else 'intrafarma-bina-poster'
_FILM = ('<section class="k12-sec k19-film" id="tanitim" aria-labelledby="k19FilmH"><div class="k12-w"><div class="k12-hd k12-c">'
         '<p class="k12-ey" data-t="k19_film_ey"></p><h2 id="k19FilmH" class="k12-h2" data-t="k19_film_h"></h2></div>'
         '<div class="k19-fc" data-src="{{BASE}}media/video/%s.mp4" data-po="{{BASE}}media/video/%s.webp">'
         '<img src="{{BASE}}media/video/%s.webp" alt="" loading="lazy" decoding="async">'
         '<button type="button" aria-label="Tanıtım filmini oynat"><i aria-hidden="true"></i></button></div></div></section>'
         % (_FILM_SRC, _FILM_PO, _FILM_PO))


def revize19(h):
    n = _banner1200()
    if n:
        LOG.append('revize19: %d banner 1200 sürümü üretildi' % n)
    # 4) Kurumsal hero: bina posteri (masaüstünde JS video ekler)
    h = _r19('<figure class="k17-m" aria-hidden="true"><img src="{{BASE}}media/genis/hero-uretim.webp" alt="" decoding="async" fetchpriority="high" style="--fp:60% 50%"></figure>',
             '<figure class="k17-m" aria-hidden="true"><img src="{{BASE}}media/video/intrafarma-bina-poster.webp" alt="" decoding="async" fetchpriority="high" style="--fp:72% 40%"></figure>', h)
    # Biz kimiz: büyük görseller Intrafarma lobi + depo; Regenyal küçük görsellerle yalnız ortak kartında
    h = _r19('<img class="k12-im1" src="{{BASE}}media/gorsel/regenyal-equipe.jpg" alt="Regenyal Laboratories, İtalya" loading="lazy" decoding="async">'
             '<img class="k12-im2" src="{{BASE}}media/gorsel/regenyal-laboratuvar.jpg" alt="" loading="lazy" decoding="async"><span class="k12-ort" data-t="k12_ort"></span>',
             '<img class="k12-im1" ' + _ss19('intrafarma-lobi', '(max-width:760px) 100vw, 40vw') + ' alt="Intrafarma binası, giriş ve lobi" loading="lazy" decoding="async">'
             '<img class="k12-im2" ' + _ss19('intrafarma-depo', '(max-width:760px) 100vw, 30vw') + ' alt="Intrafarma soğuk zincir deposu ve sevkiyat" loading="lazy" decoding="async">'
             '<span class="k12-ort k19-ort"><span class="k19-rg"><img src="{{BASE}}media/genis/regenyal-equipe.webp" alt="Regenyal Laboratories, İtalya" loading="lazy" decoding="async">'
             '<img src="{{BASE}}media/genis/regenyal-laboratuvar.webp" alt="Regenyal laboratuvarı" loading="lazy" decoding="async"></span>'
             '<span data-t="k12_ort"></span></span>', h)
    # 4a) Biz kimiz altında Tanıtım Filmi
    i = h.index('<section class="k12-sec k12-biz" id="biz"')
    j = h.index('</section>', i) + len('</section>')
    h = h[:j] + _FILM + h[j:]
    # Nasıl çalışıyoruz: flakon paketleme görseli (başlık ile adımlar arasında)
    h = _r19('<h2 id="hkHowH" class="k12-h2" data-t="k12_how_h"></h2></div><ol class="k12-steps">',
             '<h2 id="hkHowH" class="k12-h2" data-t="k12_how_h"></h2></div><figure class="k19-how-f"><img '
             + _ss19('intrafarma-flakon-paket', '(max-width:1200px) 100vw, 1200px') + ' alt="Temiz odada flakon paketleme" loading="lazy" decoding="async"></figure><ol class="k12-steps">', h)
    # Özel Üretim süreç görselleri
    h = _r19('<img data-rv="up" src="{{BASE}}media/gorsel/regenyal-equipe.jpg" alt="Regenyal Laboratories, İtalya — tesis" width="1200" height="749" loading="lazy" decoding="async">'
             '<img data-rv="up" src="{{BASE}}media/gorsel/regenyal-laboratuvar.jpg" alt="Regenyal laboratuvarında üretim" width="1200" height="714" loading="lazy" decoding="async">'
             '<img data-rv="up" src="{{BASE}}media/gorsel/regenyal-siringhe.jpg" alt="Regenyal ürünlerinin yakın planı" width="1200" height="889" loading="lazy" decoding="async">',
             '<img data-rv="up" ' + _ss19('intrafarma-ambalaj', '(max-width:760px) 100vw, 33vw') + ' alt="Üretim hattı ve kalite kontrol" width="1200" height="749" loading="lazy" decoding="async">'
             '<img data-rv="up" ' + _ss19('intrafarma-flakon-paket', '(max-width:760px) 100vw, 33vw') + ' alt="Temiz odada flakon paketleme" width="1200" height="714" loading="lazy" decoding="async">'
             '<img data-rv="up" ' + _ss19('intrafarma-depo', '(max-width:760px) 100vw, 33vw') + ' alt="Soğuk zincir depo ve sevkiyat" width="1200" height="889" loading="lazy" decoding="async">', h)
    # Bilim · Üretim fotoğrafları
    h = _r19('<figure class="k15-f"><img src="{{BASE}}media/genis/hero-uretim.webp" alt="" loading="lazy" decoding="async">',
             '<figure class="k15-f"><img ' + _ss19('intrafarma-flakon-paket', '(max-width:760px) 100vw, 33vw') + ' alt="" loading="lazy" decoding="async">', h)
    h = _r19('<figure class="k15-f"><img src="{{BASE}}media/genis/regenyal-siringhe.webp" alt="" loading="lazy" decoding="async">',
             '<figure class="k15-f"><img ' + _ss19('intrafarma-depo', '(max-width:760px) 100vw, 33vw') + ' alt="" loading="lazy" decoding="async">', h)
    # Basında Biz film kartı yedeği, eski döngü listeleri, Üretim bandı
    h = _r19("img(F.img||B+'media/gorsel/regenyal-laboratuvar.jpg')", "img(F.img||B+'media/genis/intrafarma-egitim-1200.webp')", h)
    h = _r19("'genis/regenyal-siringhe.webp'],", "'genis/intrafarma-flakon-paket-1200.webp'],", h)
    h = _r19("const img=new URL((window.IF_BASE||'')+'media/gorsel/regenyal-laboratuvar.jpg',location.href).href;",
             "const img=new URL((window.IF_BASE||'')+'media/genis/intrafarma-ambalaj-1200.webp',location.href).href;", h)
    # mega menü görselleri
    h = _r19("nv_urg:'genis/regenyal-laboratuvar.webp',nv_urs:'genis/hero-uretim.webp',nv_ozc:'genis/lab-tezgah.webp',nv_ilk:'genis/hero-uretim.webp',kurumsal:'genis/hero-uretim.webp',",
             "nv_urg:'genis/intrafarma-depo-1200.webp',nv_urs:'genis/intrafarma-flakon-paket-1200.webp',nv_ozc:'genis/ozel-uretim-hero.webp',nv_ilk:'genis/intrafarma-ambalaj-1200.webp',kurumsal:'genis/intrafarma-lobi-1200.webp',", h)
    # 7) alan bannerı: eski yol (media/alan, alan-genis, banner) yok sayılır; srcset 1200w/2400w
    h = _r19("(Array.isArray(O.alan)&&O.alan[i])",
             "(Array.isArray(O.alan)&&O.alan[i]&&!/media\\/(alan|alan-genis|banner)\\//.test(O.alan[i])&&O.alan[i])", h)
    h = _r19("im.className='al-img';im.alt='';im.decoding='async';im.src=u;",
             "im.className='al-img';im.alt='';im.decoding='async';if(/brans\\/[a-z-]+-banner\\.webp$/.test(u)){im.srcset=u.replace(/\\.webp$/,'-1200.webp')+' 1200w, '+u+' 2400w';im.sizes='(max-width:760px) 100vw, 60vw';}im.src=u;", h)
    # JS + CSS
    h = _r19("/* Revize 3 · görsel odak noktası:", _R19_JS.lstrip('\n') + "/* Revize 3 · görsel odak noktası:", h)
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 19: stil bloğu sayısı')
    return h.replace('</style>', _R19_CSS + '</style>')
