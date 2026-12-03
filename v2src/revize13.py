import re
# Revize 13 (03.12.2026): tasarım seçimleri — docs/revize-13-tasarim-secimleri.md
# 1) ana renk #1E5AA8 (--cobalt / --pri), 2) header görünümü, 3) ana sayfa Klinik Alanlar: solda başlık + sağda kayan şerit,
# 4) Kalite ve Belgeler bandı (ana sayfadaki tek koyu lacivert bant), 5) Danışma Kurulu + İş Birlikleri görünümü.
# PRIVATE LABEL bandı ana maviye geçti (Burcu, 03.12: "a"). Hücre bölümü, hero videoları, Pro işleyişi aynı.
# Yeni metinler yalnız TR (k13_*, ql_*); diğer dillerde TR'ye düşer. WordPress teması onaydan sonra (docs/WP-BEKLEYENLER.md).
# transform.py'nin sonunda revize12'den sonra uygulanır. Eşleşmezse derleme durur.


def _r13(old, new, h, count=1):
    n = h.count(old)
    if n != count:
        raise SystemExit('REVİZE 13 EŞLEŞMEDİ (%d): %s' % (n, old[:100]))
    return h.replace(old, new)


_ARW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5"/></svg>'

_UA = ('<section class="hs ua k13-ua" id="uzmanlik" aria-labelledby="uaH">\n'
       '      <div class="k13-ua-l"><div class="k13-ua-top"><p class="eyebrow" data-t="ua_ey"></p><h2 id="uaH" class="k13-h2" data-t="k13_ua_h"></h2><p class="k13-ua-p" data-t="ua_p"></p>'
       '<div class="k13-chips" id="uaChips" role="group"></div><a class="k13-all" href="uzmanlik.html"><span data-t="k13_all"></span> ' + _ARW + '</a></div>'
       '<div class="k13-nav"><button type="button" class="k13-ar k13-prev" id="uaPrev" data-tl="v_prev"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3 5 8l5 5"/></svg></button>'
       '<button type="button" class="k13-ar k13-next" id="uaNext" data-tl="v_next">' + _ARW + '</button>'
       '<span class="k13-cnt" aria-live="polite"><b id="uaCur">01</b> / <span id="uaTot">08</span></span></div>'
       '<div class="k13-prog" aria-hidden="true"><i id="uaBar"></i></div></div>\n'
       '      <div class="ua-g k13-strip" id="uaG"></div>\n'
       '    </section>')

_QL = ('\n    <section class="k13-ql" id="kalite-belgeler" aria-labelledby="qlH"><div class="k13-ql-in">'
       '<div class="k13-ql-t"><p class="k13-ql-ey" data-t="ql_ey"></p><h2 id="qlH"><span data-t="ql_h1"></span><br><em data-t="ql_h2"></em></h2><p class="k13-ql-p" data-t="ql_p"></p>'
       '<a class="k13-ql-b" href="hakkimizda.html#kalite"><span data-t="ql_cta"></span> →</a></div>'
       '<div class="k13-ql-g" id="qlG">' + ''.join(
           '<div class="k13-ql-c" data-i="%d"><span class="k13-ql-r"><b>%s</b><small data-t="ql_soon"></small></span></div>' % (i, k)
           for i, k in enumerate(['GMP', 'ISO', 'CE', 'ÜTS'])) + '</div></div></section>')

_R13_JS = r"""
/* ===== Revize 13 ===== */
/* ana sayfa Klinik Alanlar: kayan şerit — oklar, haplar, sayaç, ilerleme; otomatik oynatma yok */
{const sec=$('#uzmanlik.k13-ua'),g=sec&&$('#uaG'),ch=$('#uaChips');
 if(sec&&g&&ch){const step=()=>{const c=g.querySelector('.ua-c');if(!c)return 288;const s=getComputedStyle(g);return c.getBoundingClientRect().width+(parseFloat(s.columnGap||s.gap)||18);};
  const cards=()=>[...g.querySelectorAll('.ua-c')],rtl=()=>document.documentElement.dir==='rtl';
  let sel=-1;const idx=()=>Math.max(0,Math.min(cards().length-1,Math.round(Math.abs(g.scrollLeft)/step())));
  const go=i=>{const n=cards().length;i=Math.max(0,Math.min(n-1,i));g.scrollTo({left:(rtl()?-1:1)*i*step(),behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});};
  const chips=()=>{const D=window.IFD;if(!D)return;const L=IF.lang||'tr',CA=D.CA[L]||D.CA.en;ch.innerHTML='';
   CA.forEach((n,i)=>{const b=document.createElement('button');b.type='button';b.className='k13-chip';const k='k13_s'+i,s=L==='tr'?tr(k):'';b.textContent=s&&s!==k?s:n;b.addEventListener('click',()=>{sel=i;go(i);});ch.appendChild(b);});sync();};
  const sync=()=>{const n=cards().length,i0=idx(),end=Math.abs(g.scrollLeft)+g.clientWidth>=g.scrollWidth-4,i=end&&sel>i0?sel:i0,vis=Math.max(1,Math.min(n,Math.round(g.clientWidth/step())));
   $('#uaCur').textContent=String(i+1).padStart(2,'0');$('#uaTot').textContent=String(n).padStart(2,'0');
   $('#uaBar').style.width=Math.min(100,Math.round((Math.min(n,i+vis))/Math.max(1,n)*100))+'%';
   [...ch.children].forEach((b,k)=>b.setAttribute('aria-pressed',String(k===i)));
   $('#uaPrev').disabled=i<=0;$('#uaNext').disabled=Math.abs(g.scrollLeft)+g.clientWidth>=g.scrollWidth-4;};
  $('#uaPrev').addEventListener('click',()=>{sel=-1;go(idx()-1);});$('#uaNext').addEventListener('click',()=>{sel=-1;go(idx()+1);});g.addEventListener('pointerdown',()=>{sel=-1;},{passive:true});
  let t=0;g.addEventListener('scroll',()=>{cancelAnimationFrame(t);t=requestAnimationFrame(sync);},{passive:true});addEventListener('resize',sync);
  const flat=()=>cards().forEach(c=>{c.removeAttribute('data-rv');c.classList.add('in');});/* şeritte giriş efekti yok (yatayda yanlış tetikleniyordu) */
  new MutationObserver(()=>{flat();chips();}).observe(g,{childList:true});
  flat();chips();IF.onLang.push(()=>setTimeout(chips,0));}}
/* Kalite ve Belgeler bandı: WordPress'te belge yüklenince daire belgenin görseline döner (IF_CMS.orn.belge[i].img); yoksa "yakında" */
{const G=$('#qlG');if(G){const B=(window.IF_CMS&&IF_CMS.orn&&Array.isArray(IF_CMS.orn.belge))?IF_CMS.orn.belge:[];
 G.querySelectorAll('.k13-ql-c').forEach(c=>{const b=B[+c.dataset.i]||{};if(b.img){const r=c.querySelector('.k13-ql-r');r.classList.add('has-img');r.innerHTML='<img src="'+esc2(b.img)+'" alt="'+esc2(b.ad||r.querySelector('b').textContent)+'">';}
  else if(b.var){const s=c.querySelector('small');s.dataset.t='ql_d'+(+c.dataset.i+1);s.textContent=tr(s.dataset.t);}});}}
/* İş birlikleri başlık satırı: "35+ ortak" */
{const h=$('#kurul-ozet .pt-head');if(h&&!h.querySelector('.k13-pt-n')){const s=document.createElement('span');s.className='k13-pt-n';s.dataset.t='k13_pt_n';s.textContent=tr('k13_pt_n');h.appendChild(s);}}
"""

_R13_CSS = r'''
/* ===================== Revize 13: tasarım seçimleri ===================== */
/* 1 · ana renk: etkileşim rengi #1E5AA8 (Pro görünümü eski renginde kalır) */
:root{--pri:#1E5AA8;--pri-h:#2468C2;--pri-a:#184C8F;--cobalt:#1E5AA8;--ink:#12365F;--hdr-bg:#12365F;--deep:#12365F;--aq:#4CBDB4}
.pro,#cat,#zoom,.pro-top{--cobalt:#104068;--ink:#0E2235}
html body .eyebrow{color:var(--iris,#17707A)}
html body :is(.b-pri,.g-go,.ck-b.ck-pri):not(.pro .b-pri){background:var(--pri)!important;color:#fff!important;border-color:transparent!important;box-shadow:0 10px 22px rgba(30,90,168,.22)!important}
html body :is(.b-pri,.g-go,.ck-b.ck-pri):not(.pro .b-pri):is(:hover,:focus-visible){background:var(--pri-h)!important}
html body :is(.b-pri,.g-go,.ck-b.ck-pri):not(.pro .b-pri):active{background:var(--pri-a)!important}
html body .uc-box.lock .b-pri{background:#fff!important;color:var(--ink)!important;border-color:rgba(16,22,46,.12)!important;box-shadow:var(--sh-1)!important}
html body .if-fm-f :is(input,textarea,select):focus{outline-color:var(--pri)!important}
html body .big em,html body .hs-h h2 em,html body .k13-h2 em{color:var(--pri)}

/* 2 · header: #12365F bar 72 px, logo üstten sarkan beyaz sekmede, aktif çizgi #4CBDB4 */
:root{--hdr:72px}
html body .site-top{min-height:72px}
html body .site-top .logo-a{align-self:flex-start!important;background:#fff!important;border-radius:0 0 16px 16px!important;padding:18px 22px 14px!important;margin-top:0!important;box-shadow:0 6px 16px rgba(8,22,40,.12)!important;height:auto!important;transform:translateY(0)}
html body .site-top .logo-a .logo{height:34px!important}
html body .site-top.scrolled .logo-a{padding:12px 18px 10px!important}
html body .site-top.scrolled .logo-a .logo{height:28px!important}
html body .site-top .pub-nav .nv-t,html body .site-top .pub-nav>a.nv-a{font-size:15px;font-weight:600}
html body .site-top .nv.cur>.nv-t::after,html body .site-top .nv-t[aria-current]::after,html body .site-top .pub-nav>a[aria-current]::after{background:var(--aq)!important;height:2px!important}
html body .site-top :is(.lsw-cur,.nv-srch){width:40px!important;height:40px!important;border-radius:50%!important;border:1px solid rgba(255,255,255,.35)!important;background:transparent!important;color:#fff!important}
html body .site-top>.hcp{background:#fff!important;color:var(--deep)!important;font:700 14px/1 var(--f-b)!important;padding:11px 20px!important;border-radius:999px!important;border:0!important;box-shadow:none!important}
html body .site-top>.hcp:hover{background:#EAF2FB!important}
@media (max-width:1100px){html body .site-top .logo-a{padding:12px 16px!important}html body .site-top .logo-a .logo{height:28px!important}}

/* 3 · ana sayfa Klinik Alanlar: solda başlık, sağda sayfa kenarına taşan kayan şerit */
html body .hs.ua.k13-ua{display:grid;grid-template-columns:340px minmax(0,1fr);gap:48px;align-items:stretch;max-width:none!important;margin:0!important;
 padding:96px 0 96px max(4vw,calc((100vw - 1280px)/2))!important;background:linear-gradient(180deg,#EAF2FB 0%,#fff 55%)!important;box-sizing:border-box}
html[dir=rtl] body .hs.ua.k13-ua{padding:96px max(4vw,calc((100vw - 1280px)/2)) 96px 0!important}
.k13-ua-l{display:flex;flex-direction:column;justify-content:space-between;min-width:0;padding:8px 0}
.k13-ua .eyebrow{margin:0 0 12px}
.k13-h2{margin:0 0 18px;font:800 42px/1.06 var(--f-d);letter-spacing:-.025em;color:var(--deep)}
.k13-h2 em{font-style:normal}
.k13-ua-p{margin:0 0 26px;font-size:16px;line-height:1.65;color:#4A5B6C}
.k13-chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:28px}
.k13-chip{border:1px solid #D3E4F5;background:#fff;color:var(--deep);border-radius:999px;padding:7px 12px;font:600 12.5px/1.2 var(--f-b);cursor:pointer;transition:background .2s,color .2s,border-color .2s}
.k13-chip:hover{border-color:var(--pri);color:var(--pri)}
.k13-chip[aria-pressed=true]{background:var(--pri);border-color:var(--pri);color:#fff}
.k13-all{display:inline-flex;align-items:center;gap:6px;font:700 15px/1.3 var(--f-b);color:var(--pri);text-decoration:none}
.k13-all svg,.k13-ar svg{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.k13-all:hover{color:var(--deep)}
[dir=rtl] .k13-all svg,[dir=rtl] .k13-ar svg{transform:scaleX(-1)}
.k13-nav{display:flex;align-items:center;gap:14px;margin-top:32px}
.k13-ar{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;cursor:pointer;transition:background .2s,opacity .2s}
.k13-prev{border:1.5px solid #C9DCF0;background:#fff;color:var(--deep)}
.k13-next{border:0;background:var(--pri);color:#fff;box-shadow:0 10px 22px rgba(30,90,168,.3)}
.k13-next:hover{background:var(--pri-h)}
.k13-ar:disabled{opacity:.4;cursor:default}
.k13-ar svg{width:18px;height:18px}
.k13-cnt{font:600 14px/1 var(--f-b);color:#5B6B7A}
.k13-cnt b{color:var(--deep)}
.k13-prog{height:3px;background:#DBE7F3;border-radius:3px;margin-top:18px;overflow:hidden}
.k13-prog i{display:block;height:100%;width:0;background:var(--pri);border-radius:3px;transition:width .5s cubic-bezier(.2,.7,.2,1)}
html body .ua .ua-g.k13-strip{display:flex!important;gap:18px!important;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;scrollbar-width:none;padding:8px 0 22px!important;margin:0!important;grid-template-columns:none!important;
 padding-inline-end:4vw!important;scroll-padding-inline-start:0}
html body .ua .ua-g.k13-strip::-webkit-scrollbar{display:none}
html body .ua .k13-strip .ua-c{flex:0 0 270px;width:270px;height:338px!important;aspect-ratio:auto!important;scroll-snap-align:start;border-radius:22px;opacity:1!important;filter:none!important;transform:none;box-shadow:0 10px 26px rgba(18,54,95,.12)}
html body .ua .k13-strip .ua-c:hover{transform:translateY(-4px)}
html body .ua .k13-strip .ua-c>img{object-position:var(--fp,50% 30%)!important}
html body .ua .k13-strip .ua-c .ua-tt b{font-size:17px!important}
html body .ua .k13-strip .ua-c .ua-x>i{width:34px;height:34px}
html body .ua .k13-strip .ua-c .ua-n{font-size:12px}
@media (max-width:1100px){
 html body .hs.ua.k13-ua{grid-template-columns:1fr;gap:28px;padding:72px 0 72px 4vw!important}
 html[dir=rtl] body .hs.ua.k13-ua{padding:72px 4vw 72px 0!important}
 .k13-ua-l{padding-inline-end:4vw}
}
@media (max-width:640px){
 html body .hs.ua.k13-ua{padding:56px 0 56px 16px!important}
 html[dir=rtl] body .hs.ua.k13-ua{padding:56px 16px 56px 0!important}
 .k13-ua-l{padding-inline-end:16px}
 .k13-h2{font-size:32px}
 .k13-chips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin-inline-end:-16px;padding-inline-end:16px}
 .k13-chips::-webkit-scrollbar{display:none}
 .k13-chip{flex:none}
 .k13-ar{display:none}
 .k13-nav{margin-top:20px}
 html body .ua .k13-strip .ua-c{flex-basis:78vw;width:78vw;height:calc(78vw * 1.25)!important}
}

/* 4 · Kalite ve Belgeler bandı (ana sayfadaki tek koyu lacivert bant) */
html body .k13-ql{position:relative;z-index:2;background:var(--deep);color:#fff;padding:88px 4vw!important;max-width:none!important;margin:0!important}
.k13-ql-in{max-width:1280px;margin:0 auto;display:flex;flex-wrap:wrap;gap:48px;align-items:center}
.k13-ql-t{flex:1 1 360px;min-width:0}
.k13-ql-ey{margin:0 0 12px;font:700 13px/1.3 var(--f-b);letter-spacing:.08em;text-transform:uppercase;color:#8FDCE0}
.k13-ql h2{margin:0 0 16px;font:800 40px/1.1 var(--f-d);letter-spacing:-.025em;color:#fff}
.k13-ql h2 em{font-style:normal;color:var(--aq)}
.k13-ql-p{margin:0 0 26px;max-width:460px;font-size:16px;line-height:1.65;color:#CFE0F2}
.k13-ql-b{display:inline-flex;align-items:center;gap:6px;min-height:50px;padding:0 26px;border-radius:999px;background:var(--aq);color:#0E2A4A;font:700 15px/1 var(--f-b);text-decoration:none}
.k13-ql-b:hover{background:#6FD0C8}
.k13-ql-g{flex:1 1 520px;min-width:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.k13-ql-r{aspect-ratio:1;border-radius:50%;border:1.5px solid rgba(143,220,224,.45);background:rgba(255,255,255,.04);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;text-align:center}
.k13-ql-r b{font:700 20px/1 var(--f-b);color:#fff}
.k13-ql-r small{font-size:12px;color:#8FDCE0}
.k13-ql-r.has-img{background:#fff;padding:18%;box-sizing:border-box}
.k13-ql-r img{max-width:100%;max-height:100%;object-fit:contain}
@media (max-width:900px){html body .k13-ql{padding:64px 16px 72px!important}.k13-ql h2{font-size:32px}.k13-ql-g{grid-template-columns:repeat(2,minmax(0,120px));justify-content:start}}

/* PRIVATE LABEL bandı: ana mavi (tek koyu lacivert bant kalite bandı) */
html body .hs.pl{background:var(--pri)!important}
html body .hs.pl .pl-cta:hover,html body .hs.pl .pl-cta:focus-visible{color:var(--pri)!important}

/* 5 · Danışma Kurulu + İş Birlikleri */
html body #kurul-ozet{grid-template-columns:minmax(0,1fr) auto;align-items:end}
html body #kurul-ozet>.hs-h h2{font:800 42px/1.08 var(--f-d)!important;letter-spacing:-.025em;color:var(--deep)}
html body #kurul-ozet>.hs-h h2 em{font-style:normal;color:var(--pri)}
html body #kurul-ozet>.hs-h p:not(.eyebrow){font-size:16px;color:#5B6B7A}
html body #kurul-ozet .kr-cta{background:none!important;border:0!important;padding:0!important;min-height:0!important;color:var(--pri)!important;font:700 15px/1.3 var(--f-b)!important;align-self:end;margin-bottom:20px}
html body #kurul-ozet .kr-cta:hover{color:var(--deep)!important}
html body #krG{display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:18px!important}
html body #krG figure{margin:0;background:#F4F8FC!important;border-radius:22px!important;overflow:hidden;border:0!important;box-shadow:none!important;padding:0!important}
html body #krG .mk-av{aspect-ratio:1!important;height:auto!important;border-radius:0!important;background:linear-gradient(160deg,#EAF2FB,#D3E4F5)!important;display:grid;place-items:center;margin:0!important}
html body #krG .mk-av svg{width:72px!important;height:72px!important;position:static!important;inset:auto!important}
html body #krG .mk-av svg :is(circle,path){fill:none!important;stroke:#8AA6C4!important;stroke-width:2.2!important}
html body #krG figcaption{padding:16px 18px!important;display:flex;flex-direction:column;gap:4px}
html body #krG figcaption b{font:700 16px/1.3 var(--f-b);color:var(--deep)}
html body #krG figcaption span{font:500 13px/1.4 var(--f-b)!important;color:#5B6B7A!important;letter-spacing:0!important;text-transform:none!important}
@media (max-width:900px){html body #krG{grid-template-columns:repeat(2,minmax(0,1fr))!important}html body #kurul-ozet{grid-template-columns:1fr}html body #kurul-ozet>.hs-h h2{font-size:32px!important}html body #kurul-ozet .kr-cta{justify-self:start;margin-bottom:0}}
html body #kurul-ozet .pt-head{display:flex;align-items:center;gap:20px;margin-bottom:22px}
html body #kurul-ozet .pt-head .eyebrow{display:none}
html body #kurul-ozet .pt-head h2{margin:0;flex:none;font:700 24px/1.2 var(--f-d)!important;color:var(--deep)}
html body #kurul-ozet .pt-head h2 em{font-style:normal;color:inherit}
html body #kurul-ozet .pt-head::after{content:"";order:1;flex:1;height:1px;background:#E6EEF6}
html body #kurul-ozet .k13-pt-n{order:2;flex:none;font-size:14px;color:#5B6B7A}
html body #kurul-ozet .pt-track{animation-duration:28s!important}
html body #kurul-ozet .pt-l{width:170px!important;height:84px!important;border-radius:16px!important;border:1px solid #E6EEF6!important;background:#fff!important;box-shadow:none!important;padding:12px!important}
html body #kurul-ozet .pt-l img{max-width:120px!important;max-height:44px!important}
'''


def revize13(h):
    # 3) ana sayfa Klinik Alanlar bölümü: iki sütun
    old_ua = ('<section class="hs ua" id="uzmanlik" aria-labelledby="uaH">\n'
              '      <div class="hs-h" data-rv="rise"><p class="eyebrow" data-t="ua_ey"></p><h2 id="uaH" data-t="ua_h"></h2><p data-t="ua_p"></p></div>\n'
              '      <div class="ua-g" id="uaG"></div>\n'
              '    </section>')
    h = _r13(old_ua, _UA, h)
    # 4) Kalite ve Belgeler bandı: Ürünler bölümünden sonra
    a = h.index('<section class="hs hp band tint" id="urunler"')
    b = h.index('</section>', a) + len('</section>')
    h = h[:b] + _QL + h[b:]
    # 5) kurul başlığı iki tonlu
    h = _r13('<h2 id="krH" data-t="kr_h"></h2>', '<h2 id="krH" data-t="k13_kr_h"></h2>', h)
    # JS (v2c2 içinde, sondaki odak bloğundan önce)
    h = _r13("/* Revize 3 · görsel odak noktası:", _R13_JS.lstrip('\n') + "/* Revize 3 · görsel odak noktası:", h)
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 13: stil bloğu sayısı')
    return h.replace('</style>', _R13_CSS + '</style>')
