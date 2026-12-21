# -*- coding: utf-8 -*-
"""Revize 53 (22.12.2026) — tanıtım filmi + Hakkımızda açılış videosu. Komut: KOMUT-revize-53-tanitim-filmi.md (madde 1–3).
1) Tanıtım filmi: media/video/intrafarma-tanitim-filmi.mp4 (58 sn, sesli). Hakkımızda › Tanıtım Filmi kartı ve
   Medya Merkezi › Basında Biz kartı aynı dosyayı oynatır. Otomatik oynatma yok; tıklanınca sesli ve kontrollü.
   Kaynak tek sabitte: window.IF_FILM_SRC (YouTube adresi yazılırsa YouTube nocookie gömme). Panelde
   IF_CMS.orn.tanitim doluysa o önceliklidir. Sessiz önizleme ve telefonda 9:16 dikey film kaldırıldı (16:9).
2) Hakkımızda açılışı: sağ yarıdaki bina videosu yerine hakkimizda-acilis-loop.mp4 (sessiz, kesintisiz döngü).
   Açık tonlu düzen korunur (Burcu, 22.12.2026: "Önerilerle uygula" — seçenek 1a). Telefonda da oynar;
   hareket azaltma / veri tasarrufu açıksa yalnız poster.
+) Biz Kimiz sayacı "34+/35+ global ortak" → iş ortakları listesinden (17), Revize 50 ile aynı anahtar (ptn)."""


def _r53(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize53: beklenen %d, bulunan %d: %s' % (n, c, a[:90]))
    return h.replace(a, b)


_PO53 = '{{BASE}}media/video/intrafarma-tanitim-filmi-poster.webp'
_FC53 = ('<div class="k19-fc" data-k53 data-po="%s"><img src="%s" alt="" loading="lazy" decoding="async">'
         '<button type="button" aria-label="Tanıtım filmini oynat"><i aria-hidden="true"></i></button></div>' % (_PO53, _PO53))

JS53 = r"""/* Revize 53 · tanıtım filmi: kaynak tek sabitte (YouTube'a geçişte yalnız bu satır değişir) */
 window.IF_FILM_SRC=window.IF_FILM_SRC||'media/video/intrafarma-tanitim-filmi.mp4';
 document.querySelectorAll('.k19-fc[data-k53]').forEach(fc=>{const b=fc.querySelector(':scope>button');if(!b||fc.k53)return;fc.k53=1;
  b.addEventListener('click',()=>{if(fc.classList.contains('on'))return;fc.classList.add('on');
   const fs=String(window.IF_FILM_SRC||''),yt=String(((window.IF_CMS&&IF_CMS.orn)||{}).tanitim||'').trim()||fs,
    id=(yt.match(/(?:youtu\.be\/|v=|\/shorts\/|\/embed\/)([\w-]{11})/)||[])[1]||(/^[\w-]{11}$/.test(yt)?yt:'');
   if(id){fc.insertAdjacentHTML('beforeend','<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&playsinline=1&rel=0" title="'+esc2(tr('k35_film'))+'" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe>');return;}
   const v=document.createElement('video');v.setAttribute('aria-label',tr('k35_film'));v.controls=true;v.preload='none';v.playsInline=true;v.setAttribute('playsinline','');v.muted=false;
   v.poster=fc.dataset.po;v.src=/^(https?:)?\/\//.test(fs)?fs:B+fs;fc.appendChild(v);const p=v.play();if(p&&p.catch)p.catch(()=>{});});});
 const fc=null;"""

CSS53 = r"""
/* Revize 53 · tanıtım filmi kartı: turkuaz oynat düğmesi (hücredeki gibi), her ekranda 16:9 */
html body .k19-fc[data-k53]>button i{background:#1B7A76!important;box-shadow:0 14px 36px rgba(8,24,46,.35)!important}
html body .k19-fc[data-k53]>button i::before{border-color:transparent transparent transparent #fff!important}
html body .k19-fc[data-k53]>button:is(:hover,:focus-visible) i{background:#15625F!important}
html body .k19-fc[data-k53]>video{object-fit:contain!important;background:#000}
@media (max-width:600px){html body #vHakkimizda .k22-film .k19-fc{aspect-ratio:16/9!important;max-height:none!important}}
#basinda-biz .k53-bw{max-width:960px}
#basinda-biz .k19-fc{position:relative;aspect-ratio:16/9;border-radius:24px;overflow:hidden;background:#0B1B2E;box-shadow:0 30px 70px rgba(18,54,95,.18)}
#basinda-biz .k19-fc>img,#basinda-biz .k19-fc>video,#basinda-biz .k19-fc>iframe{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border:0;display:block}
#basinda-biz .k19-fc>button{position:absolute;inset:0;z-index:3;display:grid;place-items:center;width:100%;border:0;padding:0;cursor:pointer;background:linear-gradient(0deg,rgba(14,42,74,.35),rgba(14,42,74,0) 60%)}
#basinda-biz .k19-fc>button i{display:grid;place-items:center;width:76px;height:76px;border-radius:50%;transition:transform .3s cubic-bezier(.2,.7,.2,1),background .3s}
#basinda-biz .k19-fc>button i::before{content:"";margin-inline-start:6px;border-style:solid;border-width:15px 0 15px 24px}
#basinda-biz .k19-fc>button:is(:hover,:focus-visible) i{transform:scale(1.07)}
#basinda-biz .k19-fc>button:focus-visible{outline:3px solid #fff;outline-offset:-6px}
#basinda-biz .k19-fc.on>button,#basinda-biz .k19-fc.on>img{display:none}
#basinda-biz .k53-cap{margin:14px 0 0;font:600 15px/1.4 var(--f-b);color:var(--k-d,#12365F)}
@media (max-width:760px){#basinda-biz .k19-fc{border-radius:20px}#basinda-biz .k19-fc>button i{width:64px;height:64px}}
/* Revize 53 · Hakkımızda açılış videosu ortalanmış kırpılır */
/* RTL: açılış videosu sola alınır, yandan geçiş aynalanır (Arapça başlıkla çakışmaz) */
@media (min-width:761px){html[dir=rtl] body #vHakkimizda>.pg.k17-hero.k17-hero .k17-m{left:0!important;right:auto!important;-webkit-mask-image:linear-gradient(270deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important;mask-image:linear-gradient(270deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important}}
html body #vHakkimizda .k17-m video.k19-bv{object-position:50% 50%!important}
"""


def revize53(h):
    # 1 · Hakkımızda film kartı: yeni poster, kaynak sabitte; sessiz önizleme ve dikey sürüm yok
    a = h.index('<div class="k19-fc" data-src="{{BASE}}media/video/acilis.mp4"')
    b = h.index('</button></div>', a) + len('</button></div>')
    h = h[:a] + _FC53 + h[b:]
    # 1 · Basında Biz: "yakında" kartı yerine aynı film kartı
    h = _r53('<h2 id="bsH" data-t="nv_bas"></h2></div><p class="pend-card"><i aria-hidden="true"></i><span data-t="bs_soon"></span></p></section>',
             '<h2 id="bsH" data-t="nv_bas"></h2></div><div class="k53-bw" data-rv="up">' + _FC53 +
             '<p class="k53-cap" data-t="k35_film"></p></div></section>', h)
    # 1 · tıklama: eski tek kart işleyicisi yerine iki kartı da bağlayan işleyici
    h = _r53("const fc=document.querySelector('#vHakkimizda .k19-fc');\n if(fc){const yt", JS53 + "\n if(fc){const yt", h)
    # 2 · açılış videosu: yeni döngü, telefonda da (yalnız hareket azaltma / veri tasarrufunda poster)
    h = _r53('<figure class="k17-m" aria-hidden="true"><img src="{{BASE}}media/video/intrafarma-bina-poster.webp" alt="" decoding="async" fetchpriority="high" style="--fp:72% 40%"></figure>',
             '<figure class="k17-m" aria-hidden="true"><img src="{{BASE}}media/video/hakkimizda-acilis-poster.webp" alt="" decoding="async" fetchpriority="high" style="--fp:50% 50%"></figure>', h)
    old = ("if(fm&&!still&&!fm.querySelector('video')){const v=document.createElement('video');v.dataset.k19once=1;v.preload='metadata';v.poster=B+'media/video/intrafarma-bina-poster.webp';\n"
           "  v.src=B+'media/video/intrafarma-bina.mp4';v.style.setProperty('--fp','72% 40%');v.className='k19-bv';\n"
           "  v.addEventListener('timeupdate',()=>{if(v.duration&&v.duration-v.currentTime<.6)v.classList.add('k19-fd');});\n"
           "  v.addEventListener('ended',()=>{v.currentTime=0;const p=v.play();if(p&&p.catch)p.catch(()=>{});setTimeout(()=>v.classList.remove('k19-fd'),60);});\n")
    new = ("if(fm&&!(matchMedia('(prefers-reduced-motion: reduce)').matches||!!(navigator.connection&&navigator.connection.saveData))&&!fm.querySelector('video')){const v=document.createElement('video');v.preload='metadata';v.poster=B+'media/video/hakkimizda-acilis-poster.webp';\n"
           "  v.muted=true;v.loop=true;v.autoplay=true;v.playsInline=true;['muted','loop','autoplay','playsinline'].forEach(x=>v.setAttribute(x,''));\n"
           "  v.src=B+'media/video/hakkimizda-acilis-loop.mp4';v.style.setProperty('--fp','50% 50%');v.className='k19-bv';\n")
    h = _r53(old, new, h)
    # + · Biz Kimiz sayacı listeden (17)
    h = _r53('<b class="k12-n" data-rk="ortak">34+</b><small data-t="k12_s3"></small>',
             '<b class="k12-n" data-rk="ptn">17</b><small data-t="k12_s3"></small>', h)
    i = h.rindex('</style>')
    return h[:i] + CSS53 + h[i:]
