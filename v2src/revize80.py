# -*- coding: utf-8 -*-
"""Revize 80 (25.12.2026) — Drive KOMUT-revize-80.md (+ revize-80.zip). Site incelemesi düzeltmeleri.
R80 ortam değişkeni hangi maddelerin uygulanacağını seçer (varsayılan hepsi). Birebir eşleşme; eşleşmezse durur.
Sayfa bazındaki işler (gizli görünüm görselleri, paylaşım/arama etiketleri) build.py'dedir."""
import json as _json80, os as _os80, re as _re80

R80 = _os80.environ.get('R80', '12345678')


def _r80(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 80: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _ins_js(h, js):
    k = h.index('const IF=window.IF=')
    return h[:k] + js + h[k:]


def _ins_css(h, css):
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


CSS80_1 = r"""
/* ===== Revize 80 madde 1 · üst menü alt çizgisi: 2 px marka çizgisi + yumuşak gölge (her genişlikte, kaydırınca da aynı) ===== */
html body header.site-top.site-top,html body header.site-top.site-top.scrolled{border-bottom:0!important;box-shadow:0 10px 30px -12px rgba(18,54,95,.28)!important}
html body header.site-top.site-top::after{content:""!important;position:absolute!important;left:0;right:0;bottom:0;top:auto!important;height:2px!important;width:auto!important;display:block!important;pointer-events:none;z-index:1;
 background:linear-gradient(90deg,#4CBDB4,#1E5AA8 55%,rgba(30,90,168,0))!important;opacity:1!important;transform:none!important}
html[dir=rtl] body header.site-top.site-top::after{background:linear-gradient(270deg,#4CBDB4,#1E5AA8 55%,rgba(30,90,168,0))!important}
"""


CSS80_3 = r"""
/* ===== Revize 80 madde 3 · Bilimsel Platform açılışı: iç sayfa şablonu (solda yol + başlık + 3 bağlantı, sağda lab-tezgah videosu) ===== */
html body #site #vBilim>.pg.k17-hero.k80-bh{margin:0}
html body #site #vBilim>.pg.k17-hero.k80-bh .k17-sub{margin-top:22px}
html body #site #vBilim .k80-bk{padding:clamp(40px,5vw,64px) 0 clamp(24px,3vw,40px)}
html body #site #vBilim .k80-bk .k15-ph{margin-top:0}
@media (min-width:761px){[dir=rtl] body #site #vBilim>.pg.k17-hero.k17-hero .k17-m{left:0!important;right:auto!important;-webkit-mask-image:linear-gradient(270deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important;mask-image:linear-gradient(270deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important}}
"""

JS80_4 = r"""
/* ===== Revize 80 madde 4 · boş bölümlerde iskelet kutusu yok =====
   Etkinlik / duyuru / haber: tek satırlık not. Bilgilendirme Yazıları: bölüm ve menü bağlantısı gizli.
   İçerik eklenince (.pend-card yerine içerik gelir) bu kurallar devreye girmez. */
window.k80Bos=function(id){const pc=document.querySelector(id+' > .pend-card');if(!pc)return false;
 if(id==='#blog'){const w=document.getElementById('yayinlar')||pc.closest('section');if(w)w.hidden=true;
  document.querySelectorAll('a[href$="#yayinlar"],a[href$="#blog"]').forEach(a=>{a.hidden=true;a.setAttribute('aria-hidden','true');a.tabIndex=-1;});return true;}
 const sp=pc.querySelector('span[data-t]'),k=sp?sp.dataset.t:'';const p=document.createElement('p');p.className='soon-n k80-tek';
 p.innerHTML='<span'+(k?' data-t="'+k+'"':'')+'>'+(sp?sp.innerHTML:'')+'</span>';pc.replaceWith(p);return true;};
"""

CSS80_4 = r"""
/* ===== Revize 80 madde 4 · boş bölüm: tek satır, kutu yok ===== */
html body #site .hs>.soon-n.k80-tek{margin:4px 0 0;max-width:760px;color:var(--k-tx2,#5B6B7B);font:400 16px/1.6 var(--f-b)}
html body #site a.mg-c[hidden]{display:none!important}
"""

JS80_5 = r"""
/* ===== Revize 80 madde 5 · hız =====
   a) Sayfada görünmeyen bölümlerin görselleri derlemede data-k80s/ss/p'ye alınır; öğe görünür olunca (yakınlaşınca) yüklenir.
   b) Mega menü görselleri menü açılınca yüklenir (data-k80m).
   c) Ana sayfa açılışı: yalnız etkin slaydın videosu; sıradaki, bitişe 2 sn kala hazırlanır (her video bir kez istenir). */
(function(){
 const R=e=>{if(!e||!e.dataset)return;const d=e.dataset;
  if(d.k80ss!=null){if(!e.getAttribute('srcset'))e.setAttribute('srcset',d.k80ss);delete d.k80ss;}
  if(d.k80s!=null){if(!e.getAttribute('src'))e.setAttribute('src',d.k80s);delete d.k80s;}
  if(d.k80p!=null){e.setAttribute('poster',d.k80p);delete d.k80p;}
  if(d.k80m!=null){e.setAttribute('src',d.k80m);delete d.k80m;}
  e.querySelectorAll&&e.querySelectorAll('source[data-k80s],source[data-k80ss]').forEach(R);
  if(e.tagName==='VIDEO'&&e.querySelector('source')&&e.preload!=='none'&&e.readyState===0)try{e.load();}catch(x){}};
 window.k80Yukle=r=>{if(!r)return;if(r.dataset&&(r.dataset.k80s!=null||r.dataset.k80ss!=null||r.dataset.k80p!=null||r.dataset.k80m!=null))R(r);
  r.querySelectorAll('[data-k80s],[data-k80ss],[data-k80p],[data-k80m]').forEach(e=>{if(!e.closest('[hidden]'))R(e.tagName==='SOURCE'?e.parentElement:e);});};
 const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){io.unobserve(x.target);R(x.target);}}),{rootMargin:'700px 1600px'}):null;
 const scan=()=>document.querySelectorAll('[data-k80s],[data-k80ss],[data-k80p]').forEach(e=>{const t=e.tagName==='SOURCE'?e.parentElement:e;if(!t||t.k80o)return;t.k80o=1;if(io)io.observe(t);else R(t);});
 window.k80Tara=scan;
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',scan);else scan();
 /* betikle eklenen loading=lazy görseller: tarayıcının geniş ön yükleme payı yerine ekrana ~700 px kala yüklenir
    (adres sonradan başka bir değerle değişirse eski adres geri yazılmaz; kayan logo şeridi hariç) */
 if(io){const lz=g=>{if(g.k80o||g.getAttribute('loading')!=='lazy'||g.closest('#ptTrack,.k80-ac,[data-k80keep]'))return;
   const s=g.getAttribute('src'),ss=g.getAttribute('srcset');if(!s&&!ss)return;g.k80o=1;
   if(ss){g.dataset.k80ss=ss;g.removeAttribute('srcset');}if(s){g.dataset.k80s=s;g.removeAttribute('src');}io.observe(g);};
  new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(n=>{if(n.nodeType!==1)return;if(n.tagName==='IMG')lz(n);else if(n.querySelectorAll)n.querySelectorAll('img[loading="lazy"]').forEach(lz);}))).observe(document.documentElement,{childList:true,subtree:true});
  document.querySelectorAll('img[loading="lazy"]').forEach(g=>{if(!g.naturalWidth)lz(g);});}
 /* mega menü: üstüne gelince, odaklanınca ya da telefonda menü açılınca */
 const ac=n=>{if(!n||n.classList.contains('k80-ac'))return;n.classList.add('k80-ac');k80Yukle(n);};
 const near=e=>{const n=e.target&&e.target.closest&&e.target.closest('.nv');if(n)ac(n);};
 document.addEventListener('pointerover',near,{passive:true});document.addEventListener('focusin',near);document.addEventListener('touchstart',near,{passive:true});
 const st=()=>{const si=document.querySelector('.site');if(!si)return;new MutationObserver(()=>{if(si.classList.contains('nav-open')){document.documentElement.classList.add('k80-mga');document.querySelectorAll('.nv').forEach(ac);}}).observe(si,{attributes:true,attributeFilter:['class']});};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',st);else st();
})();
"""

JS80_6 = r"""
/* ===== Revize 80 madde 6 · paylaşım etiketleri: sayfa başlığıyla eş (ürün sayfasında ürün adı) ===== */
window.k80Meta=function(){const set=(sel,v)=>{const m=document.querySelector(sel);if(m&&v)m.setAttribute('content',v);};
 const t=document.title;set('meta[property="og:title"]',t);set('meta[name="twitter:title"]',t);
 const u=document.querySelector('meta[property="og:url"]');if(u){if(!u.dataset.k80)u.dataset.k80=u.getAttribute('content');
  const q=new URLSearchParams(location.search),k=new URLSearchParams();['urun','alan','ax','ca'].forEach(x=>{if(q.get(x))k.set(x,q.get(x));});
  const s=k.toString();u.setAttribute('content',u.dataset.k80+(s?(u.dataset.k80.endsWith('/')?'index.html':'')+'?'+s:''));}};
"""

CSS80_7 = r"""
/* ===== Revize 80 madde 7 · telefon düzeni ===== */
/* Bilimsel Platform danışman hekimleri: telefonda 2 sütun, tüm kartlar aynı yükseklikte */
@media (max-width:760px){
 html body #site #vBilim #kurul .soon-kur .soon-g.soon-g{grid-template-columns:repeat(2,minmax(0,1fr))!important;grid-auto-rows:1fr;gap:12px!important;align-items:stretch}
 html body #site #vBilim #kurul .soon-kur .soon-g>*{height:100%;min-width:0;box-sizing:border-box}
 html body #site #vBilim #kurul .soon-kur .dr31{padding:12px 8px 14px!important}
 html body #site #vBilim #kurul .soon-kur .dr31-ph.dr31-ph{width:min(112px,72%)!important;max-width:112px!important;margin:4px auto 10px!important}
 html body #site #vBilim #kurul .soon-kur .dr31 figcaption{padding:0 2px;overflow-wrap:anywhere;hyphens:auto}
 html body #site #vBilim #kurul .soon-kur .dr31 b{font-size:13.5px;line-height:1.3}
 html body #site #vBilim #kurul .soon-kur .dr31 span,html body #site #vBilim #kurul .soon-kur .dr31 small{font-size:12px;line-height:1.4}
}
/* hücre bölümü: "Endoplazmik Retikulum" etiketi panelden taşmasın diye iki satır */
html body .k42-lb[data-k="k42_er"]{white-space:normal;align-items:flex-start}
html body .k42-lb[data-k="k42_er"] i{margin-top:5px}
html body .k42-lb[data-k="k42_er"] b{display:block;width:min-content;white-space:normal;line-height:1.2}
"""

CSS80_8 = r"""
/* ===== Revize 80 madde 8 · kontrolde bulunan Arapça düzen hataları ===== */
/* iç sayfa açılış görseli RTL'de solda (Hakkımızda'daki gibi); metnin altına binmez */
@media (min-width:761px){[dir=rtl] body #site :is(#vUrunler,#vUretim,#vIletisim,#vGuncel,#vUzmanlik,#vAlan,#vYasal)>.pg.k17-hero.k17-hero:not(.k62) .k17-m{left:0!important;right:auto!important;
 -webkit-mask-image:linear-gradient(270deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important;mask-image:linear-gradient(270deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important}}
/* klinik alan açılışı (k19 şablonu): RTL'de görsel solda, maske ters yönde */
@media (min-width:761px){[dir=rtl] body #site #vAlan>.pg.k19-hh .k19-hm{left:0!important;right:auto!important;
 -webkit-mask-image:linear-gradient(270deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important;mask-image:linear-gradient(270deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important}}
/* ana sayfa slaytı: açık örtülü slaytta telefonda koyu alt geçiş kaldırılır (koyu yazı açık zeminde okunur) */
@media (max-width:760px){html body .vh[data-veil=acik] .vh-media::after{background:linear-gradient(0deg,rgba(255,255,255,.9) 0%,rgba(255,255,255,.62) 42%,rgba(255,255,255,0) 72%)!important}}
/* KVKK: Türkçe yasal metin Arapça arayüzde de kendi yönünde (kelime ve noktalama sırası bozulmaz) */
html[dir=rtl] body #vYasal :is(h1,h2,h3,h4,p,li,dt,dd,td,th,figcaption){unicode-bidi:plaintext;text-align:start}
"""

V80 = r'(media/video/(?:lab-siringa-dikey|lab-siringa|hero-mikro|lab-tezgah)(?:-poster)?\.(?:mp4|webp))(?![?\w-])'


def revize80(h):
    act = {int(c) for c in R80 if c in '12345678'}
    if not act:
        return h
    if 1 in act:
        h = _ins_css(h, CSS80_1)
    if 2 in act:
        # yenilenen videolar ve posterleri: adres eki ?v=80 (aynı dosya adı, önbellek yenilensin)
        h, n = _re80.subn(V80, r'\1?v=80', h)
        if n < 8:
            raise SystemExit('REVİZE 80: video adresi az bulundu: %d' % n)
        h = _r80("const po=B+'media/video/'+o.v+'-poster.webp';", "const po=B+'media/video/'+o.v+'-poster.webp?v=80';", h)
        h = _r80("v.src=B+'media/video/'+o.v+'.mp4';f.appendChild(v);", "v.src=B+'media/video/'+o.v+'.mp4?v=80';f.appendChild(v);", h)
    if 3 in act:
        a = h.index('<section class="k15-bu" id="bilim-uretim"')
        b = h.index('<div class="k15-w k15-ph">', a)
        e = h.index('</section>', b)
        old = h[a:b]
        for k in ('k15_ey', 'k15_h', 'k15_p', 'nav_cell', 'nav_kurul', 'ft_sss'):
            if k not in old:
                raise SystemExit('REVİZE 80: Bilim açılışında %s yok' % k)
        nav = old[old.index('<nav class="sub k17-sub"'):]
        nav = nav[:nav.index('</nav>') + 6]
        hero = ('<section class="pg band tint k17-hero k80-bh" id="bilim-uretim" aria-labelledby="buH"><div class="pg-in" data-rv="rise">'
                '<p class="eyebrow" data-t="k15_ey"></p><h1 id="buH" data-t="k15_h"></h1><p data-t="k15_p"></p>' + nav + '</div></section>\n    '
                '<section class="k80-bk" aria-label="Bilim ve üretim">' + h[b:e] + '</section>')
        h = h[:a] + hero + h[e + len('</section>'):]
        # sağ yarıda lab-tezgah videosu: Ürünler'deki iç sayfa video düzeneği (aynı solma maskesi, tam opaklık)
        h = _r80("const M={urunler:{v:'lab-siringa',vm:'lab-siringa-dikey',fp:'70% 50%'},",
                 "const M={bilim:{v:'lab-tezgah',fp:'60% 50%'},urunler:{v:'lab-siringa',vm:'lab-siringa-dikey',fp:'70% 50%'},", h)
        # Revize 17 tek iç sayfa hero bileşeni kurallarına Bilim görünümü de dahil
        L17 = ':is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero'
        if h.count(L17) < 25:
            raise SystemExit('REVİZE 80: hero bileşeni kuralları az: %d' % h.count(L17))
        h = h.replace(L17, ':is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel,#vBilim)>.pg.k17-hero')
        h = _ins_css(h, CSS80_3)
    if 4 in act:
        h = _ins_js(h, JS80_4)
        h = _r80("function soonCards(){['#haberler','#etkinlikler','#duyurular','#kurul','#blog'].forEach(id=>{const pc=$(id+' > .pend-card');if(!pc)return;",
                 "function soonCards(){['#haberler','#etkinlikler','#duyurular','#kurul','#blog'].forEach(id=>{if(id!=='#kurul'&&window.k80Bos&&k80Bos(id))return;const pc=$(id+' > .pend-card');if(!pc)return;", h)
        # Danışman Hekimlerimiz altındaki "Danışma kurulu üyeleri bu alanda tanıtılacak." satırı kaldırıldı (hekim kartları kalır)
        h = _r80("+'</div><p class=\"soon-n\"><span'+(k?' data-t=\"'+k+'\"':'')+'>'+esc2(k?tr(k):'')+'</span></p>';\n pc.replaceWith(d);});}",
                 "+'</div>'+(kk&&IF_HEKIM.length?'':'<p class=\"soon-n\"><span'+(k?' data-t=\"'+k+'\"':'')+'>'+esc2(k?tr(k):'')+'</span></p>');\n pc.replaceWith(d);});}", h)
        h = _ins_css(h, CSS80_4)
    if 5 in act:
        h = _ins_js(h, JS80_5)
        # b) mega menü kart görselleri: menü açılana dek adres data-k80m'de
        h = _r80("""s.innerHTML=u?'<img src="'+esc2(u)+'" alt="" loading="lazy" decoding="async">':'';""",
                 """s.innerHTML=u?'<img '+(s.closest('.k80-ac')||document.documentElement.classList.contains('k80-mga')?'src':'data-k80m')+'="'+esc2(u)+'" alt="" loading="lazy" decoding="async">':'';""", h)
        # c) açılış slaytları: sıradaki video bitişe 2 sn kala hazırlanır; go() içinde yeniden load yok
        h = _r80("const nx=vs[(cur+1)%vs.length];clearTimeout(go.k23);go.k23=setTimeout(()=>K23.po(nx),3000);",
                 "const nx=vs[(cur+1)%vs.length];clearTimeout(go.k23);go.k23=setTimeout(()=>K23.po(nx),3000);"
                 "if(!v.k80t){v.k80t=1;v.addEventListener('timeupdate',()=>{const n=vs[(vs.indexOf(v)+1)%vs.length];if(n===v||n.preload!=='none'||!v.classList.contains('on'))return;"
                 "if(v.duration&&v.duration-v.currentTime<=2){K23.po(n);if(n.dataset.srcM&&matchMedia('(max-width:640px)').matches){const s=n.querySelector('source');if(s&&s.getAttribute('src')!==n.dataset.srcM)s.setAttribute('src',n.dataset.srcM);}n.preload='auto';n.load();}});}", h)
        # d) iş ortağı logoları: dosyası olmayanlar için istek yok (ad yazıyla gösterilir)
        _pd = _os80.path.join(_os80.path.dirname(_os80.path.abspath(HERE)), 'media', 'ortaklar')
        _pt = sorted(f[:-5] for f in _os80.listdir(_pd) if f.endswith('.webp'))
        if len(_pt) < 5:
            raise SystemExit('REVİZE 80: ortak logoları bulunamadı')
        # (sonraki wp77 "if(!f)" satırı adı yazıyla gösterir; burada yalnız dosyası olmayan yerel logoyu boşaltıyoruz)
        h = _r80("[0,1].forEach(copy=>PT.forEach(([f,n,u,dk])=>{\n const a=document.createElement(u?'a':'span');",
                 "[0,1].forEach(copy=>PT.forEach(([f,n,u,dk])=>{\n if(f&&!/[\\/.]/.test(f)&&window.K80_PT&&K80_PT.indexOf(f)<0)f='';\n const a=document.createElement(u?'a':'span');", h)
        h = _ins_js(h, 'window.K80_PT=' + _json80.dumps(_pt) + ';  /* Revize 80: media/ortaklar içinde dosyası olan logolar (derlemede) */\n')
    if 6 in act:
        h = _ins_js(h, JS80_6)
        h = _r80(" document.title=t?t+' · Intrafarma':'Intrafarma';}", " document.title=t?t+' · Intrafarma':'Intrafarma';if(window.k80Meta)k80Meta();}", h)
    if 7 in act:
        h = _ins_css(h, CSS80_7)
    if 8 in act:
        h = _ins_css(h, CSS80_8)
    # SON (yeni maddeler bu satırın üstüne)
    return h
