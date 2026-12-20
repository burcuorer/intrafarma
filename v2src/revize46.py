# -*- coding: utf-8 -*-
"""Revize 46 (20.12.2026) — klinik alan sayfası (uzmanlik.html?alan=…), komut: KOMUT-revize-46-klinik-mobil-v2.md
madde 1: mobilde (≤1023 px) başlık bloğu görselin üzerinde, alt degrade ana sayfa açılışıyla aynı; breadcrumb mobilde gizli; masaüstü değişmez
madde 2: ürün grubu başlıkları Poppins 600, cümle düzeni (büyük harfe çevirme yok → Ö/Ü sorunu kalkar), 20/17 px lacivert
madde 3: grup başlığı altındaki kartlarda tekrar eden grup adı satırı gizli (grupsuz listelerde kalır)
madde 4: iptal (değişiklik yok). Yalnız CSS; Pro ve ürün onay akışına dokunulmaz."""

CSS46 = r"""
/* ===== Revize 46 madde 1: klinik alan — mobilde başlık görselin üzerinde ===== */
@media (max-width:1023px){
 html body #site .pg.al-ph.k19-hh{position:relative;display:flex!important;flex-direction:column;justify-content:flex-end;
  min-height:max(560px,82svh)!important;height:auto!important;box-sizing:border-box;margin:0!important;padding:0 var(--gut,20px) 30px!important;
  background:linear-gradient(155deg,#12365F 0%,#16486F 55%,#2A8C93 100%)!important;overflow:hidden}
 html body #site .pg.al-ph.k19-hh>.pg-vid.k19-hm.k19-hm.k19-hm{position:absolute!important;inset:0!important;width:auto!important;height:auto!important;margin:0!important;
  aspect-ratio:auto!important;border-radius:0!important;translate:none!important;scale:none!important;z-index:0}
 html body #site .pg.al-ph.k19-hh>.pg-vid img.al-img{object-position:var(--fp46,85% 50%)!important}
 /* alan başına odak (yüzler kesilmesin) */
 html body #site .pg.al-ph.k19-hh>.pg-vid img.al-img[src*="uroloji"]{object-position:100% 50%!important}
 html body #site .pg.al-ph.k19-hh>.pg-vid img.al-img[src*="gogus"]{object-position:58% 50%!important}
 html body #site .pg.al-ph.k19-hh>.pg-vid.k19-hm.k19-hm.k19-hm{-webkit-mask-image:none!important;mask-image:none!important}
 html body #site .pg.al-ph.k19-hh>.pg-vid.k19-hm.k19-hm.k19-hm::after{content:""!important;display:block!important;position:absolute!important;inset:0!important;z-index:2!important;pointer-events:none;opacity:1!important;
  background:linear-gradient(0deg,rgba(18,54,95,.94) 0%,rgba(18,54,95,.86) 40%,rgba(18,54,95,.62) 62%,rgba(18,54,95,0) 86%)!important}
 html body #site .pg.al-ph.k19-hh>.pg-in{position:relative;z-index:1;flex:none!important;min-height:0!important;height:auto!important;display:block!important;width:auto!important;max-width:640px;margin:0!important;padding:0!important;text-align:start}
 html body #site .pg.al-ph.k19-hh>.pg-in .bc,html body #site .pg.al-ph.k19-hh>.pg-in .pg-back{display:none!important}
 html body #site .pg.al-ph.k19-hh.k19-hh>.pg-in.k19-ht.k19-ht>.eyebrow{color:#8FE9DE!important;margin:0 0 10px!important}
 html body #site .pg.al-ph.k19-hh.k19-hh>.pg-in.k19-ht.k19-ht>h1{color:#fff!important;font:800 clamp(30px,9.2vw,40px)/1.1 var(--f-d)!important;letter-spacing:-.012em;margin:0 0 12px!important;
  font-size:var(--h46,clamp(30px,9.2vw,40px))!important;text-shadow:0 1px 18px rgba(8,25,48,.35)}
 html body #site .pg.al-ph.k19-hh.k19-hh>.pg-in.k19-ht.k19-ht>h1+p{color:rgba(255,255,255,.92)!important;font-size:16px!important;line-height:1.55!important;margin:0!important;max-width:none!important;
  display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3;overflow:hidden}
 html body #site .pg.al-ph.k19-hh+.hs.al{padding-top:28px!important;margin-top:0!important}
}
/* ===== Revize 46 madde 2: ürün grubu başlıkları — cümle düzeni, Poppins 600 ===== */
html body .al-g>h3,html body .al-side>h3{font:600 20px/1.3 var(--f-d)!important;text-transform:none!important;letter-spacing:0!important;color:#12365F!important}
@media (max-width:1023px){html body .al-g>h3,html body .al-side>h3{font-size:17px!important}}
/* ===== Revize 46 madde 3: grup başlığı altındaki kartlarda grup adı tekrar etmez ===== */
html body .al-g .uc-c .uc-t,html body #site .al-g .uc-g .uc-c.uc-c .uc-t.uc-t,html body #site .al-g .uc-g .uc-c.uc-c.has-img .uc-t.uc-t,html body #site .al-g .uc-g .uc-c.uc-c.no-img .uc-t.uc-t{display:none!important}
"""


JS46 = r"""
/* ===== Revize 46 madde 1: mobilde klinik alan başlığı en fazla 3 satır — kesmek yerine yazı boyu küçülür (en az 24 px) ===== */
{const fit=()=>{const h=document.querySelector('#site .pg.al-ph.k19-hh>.pg-in>h1');if(!h)return;h.style.removeProperty('--h46');
  if(!matchMedia('(max-width:1023px)').matches)return;let fs=parseFloat(getComputedStyle(h).fontSize);
  for(let k=0;k<16;k++){const lh=parseFloat(getComputedStyle(h).lineHeight)||fs*1.1;if(h.scrollHeight<=lh*3+2||fs<=24)break;fs-=1;h.style.setProperty('--h46',fs+'px');}};
 const go=()=>requestAnimationFrame(fit);addEventListener('resize',go);(window.IF&&IF.onLang||[]).push(go);
 if(document.fonts&&document.fonts.ready)document.fonts.ready.then(go);setTimeout(go,60);setTimeout(go,800);
 new MutationObserver(go).observe(document.getElementById('alH')||document.body,{childList:true,characterData:true,subtree:true});}
"""


def revize46(h):
    i = h.rindex('</style>')
    h = h[:i] + CSS46 + h[i:]
    k = '</script>\n\n<script type="importmap">'
    if h.count(k) != 1:
        raise SystemExit('revize46: JS yeri')
    return h.replace(k, JS46 + k)
