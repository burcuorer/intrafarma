import re, colorsys
# Revize 15 (04.12.2026): yeni hero videosu, renk birliği ve eksikler — docs/revize-15-video-renk-eksikler.md
# 1) hero: Regenyal cihaz klibi yerine mikroskobik dünya (telefonda dikey), ikinci video slaytı şırınga (açık perde)
# 2) renk: --k-* tek kaynak; eski değişkenler takma ad, sabit mavi/lacivert hex'ler tokene çevrildi; özel üretim bandı açık zemin
# 3) rakamlar tek kaynak IF_RAKAM (IF_CMS.rakam): 15 / 20+ / 38 / 34+ / 196+
# 4) Klinik Alanlar menüsü Ürünler menüsü yapısında: liste + öne çıkan 3 alan + "Tüm Klinik Alanlar"
# 5) hücre: 8 sn dokunulmazsa kendiliğinden anlatım (oturumda bir kez), "Dokun" ipucu
# 6) ızgaralar birlikte görünür (kurul vb.), 1,5 sn güvenlik ağı
# 7) ana sayfa: Bilim ve Üretim bölümü (Klinik Alanlar ile Hücre arasında); hücre başlığının arkasında flakon-DNA videosu
# 8) iş birlikleri logoları: gri ton, açık logolar koyulaştırılır, üstüne gelince renkli
# Yeni metinler yalnız TR (k15_*). WordPress: docs/WP-BEKLEYENLER.md. transform.py'de revize14'ten sonra.


def _r15(old, new, h, count=1):
    n = h.count(old)
    if n != count:
        raise SystemExit('REVİZE 15 EŞLEŞMEDİ (%d): %s' % (n, old[:100]))
    return h.replace(old, new)


_TOK = {'--k-d': '#12365F', '--k-dd': '#0E2A4A', '--k-a': '#1E5AA8', '--k-ah': '#2468C2', '--k-tx': '#1A2B3C', '--k-tx2': '#5B6B7A',
        '--k-t1': '#1C9AA0', '--k-t2': '#17707A', '--k-aq': '#4CBDB4', '--k-ice': '#EAF2FB', '--k-z': '#F4F8FC', '--k-cd': '#F0EEE9'}
_SKIP_DEF = re.compile(r'--(k-|page|oc\b|category|mist-surface)')


def _tok(hx):
    """sabit mavi/lacivert/teal/gri-mavi hex → en yakın token (None: dokunma)"""
    h = hx if len(hx) == 6 else ''.join(c * 2 for c in hx)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, l, s = colorsys.rgb_to_hls(r, g, b)
    hue = hh * 360
    if not (165 <= hue <= 240):
        return None
    if s >= .35:
        if l < .24:
            return '--k-d'
        if hue < 200:  # teal
            return '--k-aq' if l >= .5 else ('--k-t1' if l >= .33 else '--k-t2')
        if l < .3:
            return '--k-d'
        if l < .55:
            return '--k-a'
        return None
    if hue >= 180 and s > .06:  # gri-mavi metin
        if l < .3:
            return '--k-tx'
        if l < .62:
            return '--k-tx2'
    return None


def _colors(css):
    """kural gövdelerindeki sabit hex'leri tokene çevirir (seçicilerdeki #id'lere ve token tanımlarına dokunmaz)"""
    def body(m):
        txt = m.group(1)
        out = []
        for decl in re.split(r'(;)', txt):
            name = decl.split(':', 1)[0].strip()
            if name.startswith('--') and _SKIP_DEF.match(name):
                out.append(decl)
                continue
            if 'data:' in decl:
                out.append(decl)
                continue
            def rep(mm):
                t = _tok(mm.group(1))
                return 'var(%s)' % t if t else mm.group(0)
            out.append(re.sub(r'#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})(?![0-9A-Za-z])', rep, decl))
        return '{' + ''.join(out) + '}'
    return re.sub(r'\{([^{}]*)\}', body, css)


_VID = ('<video class="vh-v" muted playsinline preload="none" poster="{{BASE}}media/video/hero-mikro-poster.webp" data-cap="v_cap3" data-lv="mikro" data-veil="koyu" '
        'data-src-m="{{BASE}}media/video/hero-mikro-dikey.mp4"><source src="{{BASE}}media/video/hero-mikro.mp4" type="video/mp4"></video>')
_SIR = ('<video class="vh-v" muted playsinline preload="none" poster="{{BASE}}media/video/lab-siringa-poster.webp" data-cap="v_cap2" data-lv="siringa" data-veil="acik">'
        '<source src="{{BASE}}media/video/lab-siringa.mp4" type="video/mp4"></video>')

_BU = ('\n    <section class="k15-bu" id="bilim-uretim" aria-labelledby="buH"><div class="k15-bu-bg" aria-hidden="true">'
       '<video class="k15-bgv" muted loop playsinline preload="none" poster="{{BASE}}media/video/lab-tezgah-poster.webp" data-src="{{BASE}}media/video/lab-tezgah.mp4"></video></div>'
       '<div class="k15-w k15-bu-in"><div class="k15-bu-t"><p class="eyebrow" data-t="k15_ey"></p><h2 id="buH" class="k13-h2" data-t="k15_h"></h2><p class="k15-p" data-t="k15_p"></p>'
       '<div class="k15-nums"><div class="k15-gl"><b data-rk="yil">15</b><span data-t="k15_n1"></span></div><div class="k15-gl"><b data-rk="urun">38</b><span data-t="k15_n2"></span></div></div></div>'
       '<div class="k15-bu-v"><img class="k15-bottle" src="{{BASE}}media/genis/hero-urun.webp" alt="" loading="lazy" decoding="async">'
       '<div class="k15-gl k15-c1"><span class="k15-gmp">GMP</span><span><b data-t="k15_g1"></b><small data-t="k15_g1p"></small></span></div>'
       '<div class="k15-gl k15-c2"><b data-t="k15_g2"></b><small data-t="k15_g2p"></small></div>'
       '<div class="k15-gl k15-c3"><b data-t="k15_g3"></b><small data-t="k15_g3p"></small></div></div></div>'
       '<div class="k15-w k15-ph">' + ''.join(
           '<figure class="k15-f"><img src="{{BASE}}media/%s" alt="" loading="lazy" decoding="async"><figcaption><b data-t="k15_f%d"></b><span data-t="k15_f%dp"></span></figcaption></figure>' % (src, i, i)
           for i, src in ((1, 'genis/hero-uretim.webp'), (2, 'genis/lab-eldiven.webp'), (3, 'genis/regenyal-siringhe.webp'))) +
       '</div></section>')

_HV = ('<div class="k15-hv" aria-hidden="true"><video class="k15-bgv" muted loop playsinline preload="none" poster="{{BASE}}media/video/flakon-dna-poster.webp" '
       'data-src="{{BASE}}media/video/flakon-dna.mp4"></video></div>')

_R15_JS = r"""
/* ===== Revize 15 ===== */
/* rakamlar: tek kaynak (WordPress: IF_CMS.rakam) — [data-rk] öğeleri dil değişince de güncellenir */
window.IF_RAKAM=window.IF_RAKAM||Object.assign({yil:'15',alan:'20+',urun:'38',ortak:'34+',kongre:'196+'},(window.IF_CMS&&IF_CMS.rakam)||{});
{const fill=()=>$$('[data-rk]').forEach(e=>{if(e.closest('.st-g'))return;const v=IF_RAKAM[e.dataset.rk];if(v!=null)e.textContent=v;});fill();IF.onLang.push(()=>setTimeout(fill,0));}
/* hero: telefonda dikey video; perde etkin slayta göre (koyu / açık) */
{const vh=$('#vh');if(vh){if(matchMedia('(max-width:640px)').matches)vh.querySelectorAll('video[data-src-m]').forEach(v=>{const s=v.querySelector('source');if(s)s.src=v.dataset.srcM;});
 const sync=()=>{const v=vh.querySelector('.vh-v.on');vh.dataset.veil=(v&&v.dataset.veil)||'';};
 new MutationObserver(sync).observe(vh.querySelector('.vh-media'),{subtree:true,attributes:true,attributeFilter:['class']});sync();}}
/* arka plan videoları: ekrandayken oynar; telefonda, hareket azaltmada ve veri tasarrufunda yalnız poster */
{const off=()=>matchMedia('(max-width:760px)').matches||matchMedia('(prefers-reduced-motion: reduce)').matches||(navigator.connection&&navigator.connection.saveData);
 const o=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting){if(off())return;if(!v.src){v.src=v.dataset.src;}const p=v.play();if(p&&p.catch)p.catch(()=>{});}else v.pause();}),{threshold:.1});
 $$('video.k15-bgv').forEach(v=>o.observe(v));}
/* ızgaralar birlikte görünür: gözlemci kartlara değil ızgaraya bağlı; 80 ms aralık; 1,5 sn güvenlik ağı */
{const SEL='#krG,.hk-g4,.bk-g,.uc-g,.bl-g,#hkPt,.k12-val-g,.st-g';
 const run=g=>{const k=[...g.children].filter(c=>c.matches('[data-rv]'));if(!k.length)return;
  k.forEach(c=>{try{ioIn.unobserve(c);ioOut.unobserve(c);}catch(e){}});
  const go=()=>{k.forEach((c,i)=>setTimeout(()=>c.classList.add('in'),i*80));setTimeout(()=>k.forEach(c=>c.classList.add('in')),1500);};
  const ob=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){ob.disconnect();go();}},{threshold:.12});ob.observe(g);g.classList.add('k15-grp');};
 const scan=()=>$$(SEL).forEach(g=>{if(!g.dataset.k15){g.dataset.k15='1';run(g);}});
 scan();setTimeout(scan,600);}
/* iş birlikleri logoları: çok açık (beyaz) logolar koyulaştırılır ki beyaz kutuda görünsün */
{const chk=im=>{try{const c=document.createElement('canvas'),w=c.width=32,h=c.height=32,x=c.getContext('2d');x.drawImage(im,0,0,w,h);const d=x.getImageData(0,0,w,h).data;let s=0,n=0;
  for(let i=0;i<d.length;i+=4){if(d[i+3]>40){s+=(d[i]*.299+d[i+1]*.587+d[i+2]*.114)/255;n++;}}if(n&&s/n>.8)im.closest('.pt-l,.k12-lg').classList.add('lg-light');}catch(e){}};
 const scan=()=>$$('.pt-l img,.k12-lg img').forEach(im=>{if(im.dataset.k15)return;im.dataset.k15='1';if(im.complete&&im.naturalWidth)chk(im);else im.addEventListener('load',()=>chk(im),{once:true});});
 scan();setTimeout(scan,1200);}
/* hücre: 8 sn dokunulmazsa kendiliğinden anlatım (oturumda bir kez); "Dokun" ipucu */
{const sec=$('#hucre'),st=$('#stage');
 if(sec&&st){const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const tip=document.createElement('span');tip.className='k15-dokun';tip.setAttribute('aria-hidden','true');tip.innerHTML='<i></i><b data-t="k15_dokun"></b>';tip.querySelector('b').textContent=tr('k15_dokun');st.appendChild(tip);
  const pn=document.createElement('aside');pn.className='k15-pn';pn.hidden=true;pn.setAttribute('aria-live','polite');
  pn.innerHTML='<div class="k15-pn-hd"><span data-t="k15_c_ey"></span><button type="button" class="k15-pn-x"><span aria-hidden="true">×</span></button></div><b class="k15-pn-h" data-t="k15_c_h"></b><ol>'
   +[1,2,3].map(i=>'<li><i>'+i+'</i><span data-t="k15_c'+i+'"></span></li>').join('')+'</ol><div class="k15-pn-bar"><i></i></div>';
  const txt=()=>{pn.querySelectorAll('[data-t]').forEach(e=>e.textContent=tr(e.dataset.t));pn.querySelector('.k15-pn-x').setAttribute('aria-label',tr('x_close'));tip.querySelector('b').textContent=tr('k15_dokun');};txt();IF.onLang.push(txt);
  st.appendChild(pn);
  let vis=false,idle=0,tm=[],auto=false,done=false;try{done=sessionStorage.getItem('if_c3auto')==='1';}catch(e){}
  const step=i=>pn.querySelectorAll('li').forEach((l,k)=>l.classList.toggle('on',k<=i));
  const stop=()=>{tm.forEach(clearTimeout);tm=[];auto=false;};
  const close=()=>{stop();pn.classList.remove('on');setTimeout(()=>{pn.hidden=true;},350);};
  pn.querySelector('.k15-pn-x').addEventListener('click',e=>{e.stopPropagation();close();});
  const start=()=>{if(done||IF.mode!=='public')return;done=true;try{sessionStorage.setItem('if_c3auto','1');}catch(e){}
   pn.hidden=false;st.classList.add('k15-acted');requestAnimationFrame(()=>pn.classList.add('on'));
   if(RM){step(2);pn.classList.add('static');return;}
   auto=true;step(0);pn.classList.add('run');if(window.IF.c3)IF.c3.emit();
   tm.push(setTimeout(()=>step(1),2800),setTimeout(()=>{step(2);if(window.IF.c3)IF.c3.emit();},5600),setTimeout(()=>{auto=false;},8400));};
  st.addEventListener('pointerdown',e=>{if(e.target.closest('.k15-pn'))return;idle=0;st.classList.add('k15-acted');if(auto)close();},true);
  new IntersectionObserver(es=>{vis=es[0].intersectionRatio>=.5;},{threshold:[0,.5,1]}).observe(st);
  setInterval(()=>{if(done||!vis||document.hidden||IF.overlay)return;const a=window.IF.c3&&IF.c3.info().acted;if(a){done=true;return;}idle+=500;if(idle>=8000)start();},500);}}
"""

_R15_CSS = r'''
/* ===================== Revize 15 ===================== */
/* 2 · renk tokenleri: tek kaynak; eski değişkenler takma ad */
:root{--k-d:#12365F;--k-dd:#0E2A4A;--k-a:#1E5AA8;--k-ah:#2468C2;--k-tx:#1A2B3C;--k-tx2:#5B6B7A;--k-t1:#1C9AA0;--k-t2:#17707A;--k-aq:#4CBDB4;--k-ice:#EAF2FB;--k-z:#F4F8FC;--k-cd:#F0EEE9;
 --navy:var(--k-d);--cobalt:var(--k-a);--ink:var(--k-d);--hdr-bg:var(--k-d);--iris:var(--k-t2);--mist-ink:var(--k-d);--teal:var(--k-t1);--deep:var(--k-d);--pri:var(--k-a);--pri-h:var(--k-ah);--aq:var(--k-aq);--tx2:var(--k-tx2)}
/* hücre bölümü: yalnız lacivert tonlar */
html body #hucre.band.dark{--bb:radial-gradient(55% 45% at 50% 38%,rgba(30,90,168,.26),transparent 72%),linear-gradient(172deg,var(--k-dd) 0%,var(--k-d) 100%)}
html body #hucre.band.dark .hs-h h2 em{color:var(--k-aq)}
/* özel üretim bandı: açık zemin */
html body .hs.pl{background:var(--k-ice)!important;color:var(--k-tx)}
html body .hs.pl .pl-ey{color:var(--k-t2)}
html body .hs.pl h2{color:var(--k-d)}
html body .hs.pl h2 em{color:var(--k-a)}
html body .hs.pl .pl-p{color:var(--k-tx2)}
html body .hs.pl .pl-cta{background:var(--k-a);border-color:var(--k-a);color:#fff}
html body .hs.pl .pl-cta:hover,html body .hs.pl .pl-cta:focus-visible{background:var(--k-ah)!important;border-color:var(--k-ah)!important;color:#fff!important}
/* footer */
html body .site-foot{background:var(--k-d)}

/* 1 · hero perdeleri (etkin slayta göre) */
html body .vh[data-veil=koyu] .vh-veil{background:linear-gradient(90deg,rgba(14,42,74,.78) 0%,rgba(14,42,74,.45) 38%,rgba(14,42,74,0) 62%)!important}
html body .vh[data-veil=acik] .vh-veil{background:linear-gradient(90deg,rgba(255,255,255,.85) 0%,rgba(255,255,255,0) 55%)!important}
html body .vh[data-veil=acik] .vh-copy :is(.big,.vk-h){color:var(--k-d)!important;text-shadow:none!important}
html body .vh[data-veil=acik] .vh-copy .big em{color:var(--k-a)!important}
html body .vh[data-veil=acik] .vh-copy .lede{color:var(--k-tx)!important}
html body .vh[data-veil=acik] .vh-copy .eyebrow{color:var(--k-t2)!important}
html body .vh[data-veil=acik] :is(.vh-arr,.vh-pp){color:var(--k-d);border-color:rgba(18,54,95,.3)}
@media (max-width:760px){
 html body .vh[data-veil=koyu] .vh-veil{background:linear-gradient(0deg,rgba(14,42,74,.82) 0%,rgba(14,42,74,.5) 40%,rgba(14,42,74,0) 70%)!important}
 html body .vh[data-veil=acik] .vh-veil{background:linear-gradient(0deg,rgba(255,255,255,.9) 0%,rgba(255,255,255,.6) 42%,rgba(255,255,255,0) 72%)!important}
}

/* 4 · Klinik Alanlar menüsü: liste + öne çıkan alanlar + alt link */
html body #nvUa.mg-g{display:grid!important;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr)!important;gap:64px!important;overflow:visible!important;width:min(100%,1280px)!important;align-items:start;padding:0!important}
html body #nvUa .mg-gl{width:auto}
html body #nvUa .mg-gl>li>a.mg-gi{padding:9px 12px!important;border-radius:12px;font-size:17px!important}
html body #nvUa .mg-gl>li>a.mg-gi:hover,html body #nvUa .mg-gl>li>a.mg-gi:focus-visible{background:var(--k-z)!important}
html body #nvUa .mg-gi i{color:var(--k-t1)}
html body #nvUa .mg-gi::after{content:"›";margin-inline-start:auto;color:#9FB4C9;font-size:18px;line-height:1}
html body #nvUa .mg-gi span{flex:1}
html body #nvUa .mg-pk{margin:0!important;max-width:none}
html body #nvUa .mg-pkg{grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
html body #nvUa .mg-c .mg-im{aspect-ratio:4/5!important;border-radius:18px!important;position:relative}
html body #nvUa .mg-c .mg-im img{object-position:50% 30%}
html body #nvUa .mg-no{position:absolute;left:12px;top:12px;background:rgba(255,255,255,.85);border-radius:8px;padding:3px 8px;font:600 12px/1.2 var(--f-m);color:var(--k-t2)}
html body #nvUa .mg-c .mg-tx{display:flex;flex-direction:column;gap:2px;margin-top:4px}
html body #nvUa .mg-c .mg-tx b{font:700 16px/1.25 var(--f-b);color:var(--k-d)}
html body #nvUa .mg-c .mg-tx small{font:400 13px/1.35 var(--f-b);color:var(--k-tx2)}
html body #mg-uzmanlik .mg-all{display:inline-flex!important;margin-top:26px!important;font-size:16px!important}
@media (max-width:1100px){html body #nvUa.mg-g{display:block!important}html body #nvUa .mg-gi::after{content:none}html body #nvUa .mg-gl>li>a.mg-gi{padding:0!important}}

/* 5 · hücre: "Dokun" ipucu ve anlatım paneli */
.k15-dokun{position:absolute;left:50%;top:50%;z-index:4;transform:translate(-50%,-50%);width:76px;height:76px;border-radius:50%;background:rgba(76,189,180,.92);color:#0E2A4A;display:grid;place-items:center;pointer-events:none;font:800 13px/1 var(--f-b);transition:opacity .4s}
.k15-dokun i{position:absolute;inset:0;border-radius:50%;animation:k15nb 2s ease-out infinite}
@keyframes k15nb{0%{box-shadow:0 0 0 0 rgba(76,189,180,.6)}100%{box-shadow:0 0 0 22px rgba(76,189,180,0)}}
#stage.k15-acted .k15-dokun,#stage.x-open .k15-dokun,html.stage-full .k15-dokun,.k15-pn.on~.k15-dokun{opacity:0}
.k15-pn{position:absolute;z-index:8;right:20px;top:20px;bottom:20px;width:300px;box-sizing:border-box;border-radius:24px;padding:24px;background:rgba(255,255,255,.82);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.85);box-shadow:0 18px 40px rgba(18,54,95,.14);color:var(--k-tx);opacity:0;transform:translateX(24px);transition:opacity .35s,transform .45s cubic-bezier(.2,.7,.2,1);display:flex;flex-direction:column;text-align:start}
[dir=rtl] .k15-pn{right:auto;left:20px;transform:translateX(-24px)}
.k15-pn.on{opacity:1;transform:none}
.k15-pn-hd{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;font:600 12px/1.2 var(--f-m);letter-spacing:.1em;text-transform:uppercase;color:var(--k-t2)}
.k15-pn-x{border:0;background:var(--k-ice);width:32px;height:32px;border-radius:50%;cursor:pointer;color:var(--k-d);font-size:18px;line-height:1;display:grid;place-items:center}
.k15-pn-h{display:block;font:700 22px/1.2 var(--f-d);color:var(--k-d);margin-bottom:16px}
.k15-pn ol{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:14px;flex:1}
.k15-pn li{display:flex;gap:12px;opacity:.45;transition:opacity .4s}
.k15-pn li.on{opacity:1}
.k15-pn li i{flex:none;width:28px;height:28px;border-radius:50%;background:var(--k-ice);color:var(--k-a);display:grid;place-items:center;font:800 12px/1 var(--f-b);font-style:normal;transition:background .4s,color .4s}
.k15-pn li.on i{background:var(--k-a);color:#fff}
.k15-pn li span{font-size:14px;line-height:1.5;color:#2B3D4C}
.k15-pn-bar{height:4px;background:#DBE7F3;border-radius:4px;overflow:hidden;margin-top:14px}
.k15-pn-bar i{display:block;height:100%;width:0;background:var(--k-a);border-radius:4px}
.k15-pn.run .k15-pn-bar i{animation:k15bar 8.4s linear forwards}
.k15-pn.static .k15-pn-bar i{width:100%}
@keyframes k15bar{to{width:100%}}
@media (max-width:760px){.k15-pn{left:10px;right:10px;top:auto;bottom:10px;width:auto;max-height:70%;overflow:auto;transform:translateY(24px)}.k15-pn.on{transform:none}}
@media (prefers-reduced-motion:reduce){.k15-dokun i{animation:none}.k15-pn{transition:none}}
/* hücre başlığının arkasında flakon-DNA videosu */
html body #hucre{position:relative;isolation:isolate}
.k15-hv{position:absolute;inset:0 0 auto 0;height:clamp(260px,32vw,420px);z-index:-1;overflow:hidden;opacity:.35;pointer-events:none;-webkit-mask-image:linear-gradient(180deg,#000 40%,transparent);mask-image:linear-gradient(180deg,#000 40%,transparent)}
.k15-hv video{width:100%;height:100%;object-fit:cover;mix-blend-mode:screen}
/* 6 · ızgaralar birlikte görünür */
.k15-grp>[data-rv]{transition-duration:.45s!important;transition-delay:0s!important}

/* 7 · Bilim ve Üretim */
.k15-bu{position:relative;overflow:hidden;isolation:isolate;padding:104px 0 96px;background:radial-gradient(60% 70% at 78% 40%,#fff 0%,rgba(255,255,255,0) 60%),linear-gradient(135deg,#E6F4F2 0%,#EAF2FB 55%,#DDEAF7 100%)}
.k15-w{max-width:1280px;margin-inline:auto;padding-inline:clamp(16px,4vw,56px);box-sizing:content-box}
.k15-bu-bg{position:absolute;inset:0 0 0 45%;z-index:-1;opacity:.55;-webkit-mask-image:linear-gradient(90deg,transparent,#000 45%);mask-image:linear-gradient(90deg,transparent,#000 45%)}
.k15-bu-bg video{width:100%;height:100%;object-fit:cover}
[dir=rtl] .k15-bu-bg{inset:0 45% 0 0;-webkit-mask-image:linear-gradient(270deg,transparent,#000 45%);mask-image:linear-gradient(270deg,transparent,#000 45%)}
.k15-bu-in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:40px;align-items:center}
.k15-bu .eyebrow{margin:0 0 12px}
.k15-bu .k13-h2{font-size:clamp(34px,3.6vw,50px);line-height:1.04;letter-spacing:-.03em;margin-bottom:20px}
.k15-p{margin:0 0 28px;max-width:470px;font-size:17px;line-height:1.65;color:#4A5B6C}
.k15-gl{background:rgba(255,255,255,.58);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.85);box-shadow:0 18px 40px rgba(18,54,95,.10);border-radius:18px}
.k15-nums{display:grid;grid-template-columns:1fr 1fr;gap:12px;max-width:480px}
.k15-nums .k15-gl{padding:18px}
.k15-nums b{display:block;font:800 30px/1.1 var(--f-d);letter-spacing:-.02em;color:var(--k-d)}
.k15-nums span{font-size:13px;color:var(--k-tx2)}
.k15-bu-v{position:relative;height:500px}
.k15-bottle{position:absolute;right:-8%;top:10px;width:112%;max-width:none;mix-blend-mode:multiply;opacity:.95}
.k15-bu-v .k15-gl{position:absolute;padding:14px 18px}
.k15-bu-v .k15-gl b{display:block;font-size:14px;color:var(--k-d)}
.k15-bu-v .k15-gl small{font-size:12px;color:var(--k-tx2)}
.k15-c1{inset-inline-start:0;top:36px;display:flex;gap:12px;align-items:center}
.k15-gmp{flex:none;width:40px;height:40px;border-radius:12px;background:#D8F0EE;color:var(--k-t2);display:grid;place-items:center;font:800 12px/1 var(--f-b)}
.k15-c2{inset-inline-end:2%;bottom:56px;max-width:230px}
.k15-c3{inset-inline-start:8%;bottom:20px}
.k15-ph{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:18px;margin-top:56px}
.k15-f{position:relative;height:300px;margin:0;border-radius:22px;overflow:hidden}
.k15-f img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.k15-f::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,90,168,0) 45%,rgba(18,54,95,.82) 100%)}
.k15-f figcaption{position:absolute;z-index:1;left:20px;right:20px;bottom:18px;color:#fff}
.k15-f b{display:block;font-size:18px}
.k15-f span{font-size:13px;color:#D9E7F5}
@media (max-width:900px){
 .k15-bu{padding:64px 0}
 .k15-bu-in{grid-template-columns:1fr}
 .k15-bu-bg{inset:auto 0 0 0;height:60%}
 .k15-bu-v{height:auto;display:flex;flex-direction:column;gap:10px;padding-top:8px}
 .k15-bottle{position:static;width:100%;max-width:420px;align-self:center;order:-1}
 .k15-bu-v .k15-gl{position:static;max-width:none}
 .k15-ph{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin-inline-end:calc(-1*clamp(16px,4vw,56px));padding-inline-end:clamp(16px,4vw,56px)}
 .k15-ph::-webkit-scrollbar{display:none}
 .k15-f{flex:0 0 78vw;height:240px;scroll-snap-align:start}
}

/* 8 · iş birlikleri logoları */
html body :is(.pt-l,.k12-lg) img{filter:grayscale(1) contrast(1.1);opacity:.75;transition:filter .3s,opacity .3s}
html body :is(.pt-l,.k12-lg):hover img{filter:none;opacity:1}
html body :is(.pt-l,.k12-lg).lg-light{background:var(--k-z)!important}
html body :is(.pt-l,.k12-lg).lg-light img{filter:grayscale(1) brightness(.35) contrast(1.2);opacity:.8}
html body :is(.pt-l,.k12-lg).lg-light:hover img{filter:brightness(.6);opacity:1}
'''


def revize15(h):
    # 1) hero slaytları
    h = _r15('<video class="vh-v" muted playsinline preload="none" poster="{{BASE}}media/video/uretim-poster.jpg" data-cap="v_cap3" data-lv="uretim"><source src="{{BASE}}media/video/uretim-loop.mp4" type="video/mp4"></video>', _VID, h)
    a = h.index('<div class="vh-media" aria-hidden="true">')
    b = h.index('</video>', a) + len('</video>')  # ilk slayttan sonra ikinci video slaytı: şırınga
    h = h[:b] + '\n        ' + _SIR + h[b:]
    h = _r15('<b id="vhNum">01 / 05</b>', '<b id="vhNum">01 / 06</b>', h)
    # 3) rakamlar
    old = ('<div><b data-n="15">15</b><span data-t="st1"></span></div>\n          <div><b data-n="20" data-suf="+">20+</b><span data-t="st2"></span></div>\n'
           '          <div><b data-n="39" data-auto="urun">39</b><span data-t="st3"></span></div>\n          <div><b data-n="35" data-suf="+">35+</b><span data-t="st4"></span></div>\n'
           '          <div><b data-n="200" data-suf="+">200+</b><span data-t="st5"></span></div>')
    new = ('<div><b data-n="15" data-rk="yil">15</b><span data-t="st1"></span></div>\n          <div><b data-n="20" data-suf="+" data-rk="alan">20+</b><span data-t="st2"></span></div>\n'
           '          <div><b data-n="38" data-rk="urun">38</b><span data-t="st3"></span></div>\n          <div><b data-n="34" data-suf="+" data-rk="ortak">34+</b><span data-t="st4"></span></div>\n'
           '          <div><b data-n="196" data-suf="+" data-rk="kongre">196+</b><span data-t="st5"></span></div>')
    h = _r15(old, new, h)
    m = re.search(r"\{const _P=\(window\.IFD&&IFD\.PRODS\)\|\|\[\],_s=\$\$\('\.st-g b\[data-n\]'\).*?\}\);\}", h)
    if not m:
        raise SystemExit('REVİZE 15: sayaç bloğu')
    h = h[:m.start()] + ("{const RK=window.IF_RAKAM=Object.assign({yil:'15',alan:'20+',urun:'38',ortak:'34+',kongre:'196+'},(window.IF_CMS&&IF_CMS.rakam)||{});"
                         "$$('.st-g b[data-rk]').forEach(b=>{const m=String(RK[b.dataset.rk]==null?'':RK[b.dataset.rk]).match(/^(\\d+)(.*)$/);if(m){b.dataset.n=m[1];b.dataset.suf=m[2];b.textContent=m[1]+m[2];}});}") + h[m.end():]
    h = _r15('<b class="k12-n" data-auto="urun">39</b>', '<b class="k12-n" data-rk="urun">38</b>', h)
    h = _r15('<b class="k12-n">20+</b>', '<b class="k12-n" data-rk="alan">20+</b>', h)
    h = _r15('<b class="k12-n">35+</b>', '<b class="k12-n" data-rk="ortak">34+</b>', h)
    h = _r15('<span class="k12-rz"><b>15</b>', '<span class="k12-rz"><b data-rk="yil">15</b>', h)
    h = _r15("{const n=document.querySelector('#vHakkimizda .k12-n[data-auto=urun]')", "{const n=null&&document.querySelector('#vHakkimizda .k12-n[data-auto=urun]')", h)
    # 4) Klinik Alanlar menüsü
    a = h.index("  /* Revize 10 · Klinik Alanlar:")
    b = h.index("  /* Revize 7 · Ürünler:", a)
    h = h[:a] + r"""  /* Revize 15 · Klinik Alanlar: solda 01–09 liste, sağda öne çıkan 3 alan (WordPress: IF_CMS.orn.oneAlan = alan anahtarları) */
  if(ua){const CA=D.CA[L]||D.CA.en,C2=(D.CA2||{})[L]||(D.CA2||{}).en||[],AK=Array.isArray(O.alanKart)?O.alanKart:[];
   const lst=document.createElement('ul');lst.className='mg-gl';
   CA.forEach((n,i)=>{const li=document.createElement('li'),a=document.createElement('a');a.className='mg-gi';a.href=IFU.alan(i);a.innerHTML='<i>'+String(i+1).padStart(2,'0')+'</i><span></span>';a.querySelector('span').textContent=n;li.appendChild(a);lst.appendChild(li);});
   const ONE=(Array.isArray(O.oneAlan)&&O.oneAlan.length?O.oneAlan:['ortopedi-fiziksel-tip','dermatoloji-medikal-estetik','oftalmoloji']).map(k=>IFU.AL.indexOf(k)).filter(i=>i>=0).slice(0,3);
   const pw=document.createElement('div');pw.className='mg-pk';pw.innerHTML='<p class="mg-h"></p><div class="mg-pkg"></div>';pw.firstChild.textContent=tr('k15_one');
   ONE.forEach(i=>{const c=card(IFU.alan(i),'',AK[i]||(UA_IMG[i]?B()+'media/brans/'+UA_IMG[i]+'-kart.webp':''));const no=document.createElement('span');no.className='mg-no';no.textContent=String(i+1).padStart(2,'0');c.querySelector('.mg-im').appendChild(no);
    const t=c.querySelector('.mg-tx');t.innerHTML='<b></b><small></small>';t.firstChild.textContent=CA[i];const k='k15_alt_'+IFU.AL[i],s=tr(k);t.lastChild.textContent=s&&s!==k?s:(C2[i]||'');pw.lastChild.appendChild(c);});
   ua.replaceChildren(lst,pw);}
""" + h[b:]
    h = _r15('<div class="mg-g" id="nvUa"></div><a class="mg-all" href="uzmanlik.html"><span data-t="mg_all"></span>',
             '<div class="mg-g" id="nvUa"></div><a class="mg-all" href="uzmanlik.html"><span data-t="k13_all"></span>', h)
    # Regenyal'in adamlı laboratuvar görseli ana sayfada (menü dahil) kullanılmaz
    h = _r15("nv_ozc:'genis/regenyal-laboratuvar.webp'", "nv_ozc:'genis/lab-tezgah.webp'", h)
    # 7) Bilim ve Üretim bölümü (Klinik Alanlar'dan sonra, Hücre'den önce) ve hücre başlığının arkasında video
    h = _r15('    <div class="cell-sec band dark" id="hucre">\n      <div class="hs-h" data-rv="rise">',
             _BU.lstrip('\n') + '\n    <div class="cell-sec band dark" id="hucre">' + _HV + '\n      <div class="hs-h" data-rv="rise">', h)
    # "34+ ortak" metni rakam kaynağından (HTML olarak yazılır)
    h = _r15("s.dataset.t='k13_pt_n';s.textContent=tr('k13_pt_n')", "s.dataset.t='k13_pt_n';s.innerHTML=tr('k13_pt_n')", h)
    # Revize 8 ipucu yeni hücre düğmesine (#emitBtn / IF.c3) bağlanır
    h = _r15("const e=$('#tourBtn'),p=sec.querySelector('.cell-poster button');", "const e=window.IF.c3?{click:()=>IF.c3.emit()}:$('#emitBtn'),p=sec.querySelector('.cell-poster button');", h)
    h = h.replace('html.tip-on #tourBtn', 'html.tip-on #emitBtn')
    # JS (v2c2 içinde, sondaki odak bloğundan önce)
    h = _r15("/* Revize 3 · görsel odak noktası:", _R15_JS.lstrip('\n') + "/* Revize 3 · görsel odak noktası:", h)
    # CSS: yeni kurallar + sabit renklerin tokene çevrilmesi
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 15: stil bloğu sayısı')
    a = h.index('<style>') + len('<style>')
    b = h.index('</style>')
    css = _colors(h[a:b] + _R15_CSS)
    return h[:a] + css + h[b:]
