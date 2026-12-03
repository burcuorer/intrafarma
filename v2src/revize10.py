import re
# Revize 10 (03.12.2026): branş kartları ve bannerları yeni görsellerle (docs/revize-10-brans-gorselleri.md).
# Kartlar media/brans/<anahtar>-kart.webp (4:5), bannerlar media/brans/<anahtar>-banner.webp (21:9, kişiler sağda).
# Eski media/alan, media/alan-genis, media/banner dosyaları geri dönüş için duruyor; yalnız referanslar değişti.
# transform.py'nin sonunda revize9'dan sonra uygulanır. Eşleşmezse derleme durur.

BRANS = ['ortopedi', 'noroloji', 'uroloji', 'kadin-sagligi', 'estetik', 'gogus', 'oftalmoloji', 'diger']


def _r10(old, new, h, count=1):
    n = h.count(old)
    if n != count:
        raise SystemExit('REVİZE 10 EŞLEŞMEDİ (%d): %s' % (n, old[:100]))
    return h.replace(old, new)


_R10_CSS = r'''
/* ===================== Revize 10: branş görselleri ===================== */
/* kart ızgarası (ana sayfa + uzmanlik.html): hepsi fotoğraflı, yaklaşık 1:1,15; telefonda 4:5 */
html body .ua .ua-c,html body .uz-g .ua-c{height:auto!important;aspect-ratio:1/1.15}
@media (max-width:640px){html body .ua .ua-c,html body .uz-g .ua-c{aspect-ratio:4/5;height:auto!important}}
html body .ua-c>img{position:absolute;inset:0;width:100%!important;height:100%!important;object-fit:cover!important;object-position:var(--fp,50% 28%)!important}
html body .ua .ua-c::after,html body .uz-g .ua-c::after,html body .ua-c::after{background:linear-gradient(180deg,rgba(14,34,53,0) 65%,rgba(14,34,53,.38) 80%,rgba(14,34,53,.8) 100%)!important}
html body .ua-c .ua-tt small{-webkit-line-clamp:2}

/* branş hero'ları (uzmanlik.html ve branş sayfası): açık zemin, görsel tam genişlikte; perde yalnız solda, en fazla %45 */
html body #vUzmanlik>.pg.has-vid,html body #vAlan>.pg.has-vid{background:#F4F7F9!important}
html body #vUzmanlik>.pg.has-vid .pg-vid,html body #vAlan>.pg.has-vid .pg-vid{left:0!important;right:0!important;width:100%!important}
html body #vUzmanlik>.pg.has-vid .pg-vid img,html body #vAlan>.pg.has-vid .pg-vid img{object-fit:cover!important;object-position:var(--fp,72% 16%)!important}
html body #vUzmanlik>.pg.has-vid .pg-vid::after,html body #vAlan>.pg.has-vid .pg-vid::after{background:linear-gradient(90deg,rgba(255,255,255,.45) 0%,rgba(255,255,255,.32) 30%,rgba(255,255,255,0) 50%)!important}
html body #vUzmanlik>.pg.has-vid::before,html body #vAlan>.pg.has-vid::before{display:none!important}
html body #vUzmanlik>.pg.has-vid :is(h1,.al-h2),html body #vAlan>.pg.has-vid :is(h1,.al-h2){color:#0E2235!important;text-shadow:none!important}
html body #vUzmanlik>.pg.has-vid .pg-in>p,html body #vAlan>.pg.has-vid .pg-in>p{color:#2B3D4C!important;text-shadow:none!important}
html body #vUzmanlik>.pg.has-vid .eyebrow,html body #vAlan>.pg.has-vid .eyebrow{color:#17707A!important}
html body #vUzmanlik>.pg.has-vid :is(.crumbs,.pg-crumbs,nav[aria-label]) :is(a,span,li),html body #vAlan>.pg.has-vid :is(.crumbs,.pg-crumbs,nav[aria-label]) :is(a,span,li){color:#2B3D4C!important}
html body #vUzmanlik>.pg.has-vid .pg-back,html body #vAlan>.pg.has-vid .pg-back{color:#0E2235!important}

/* telefonda kişiler yazının altında ayrı bir bantta (yazı görselin üstüne binmesin) */
@media (max-width:760px){
 html body #vUzmanlik>.pg.has-vid,html body #vAlan>.pg.has-vid{padding-bottom:calc(46vw + 20px)!important;min-height:0!important}
 html body #vUzmanlik>.pg.has-vid .pg-vid,html body #vAlan>.pg.has-vid .pg-vid{top:auto!important;bottom:0!important;height:46vw!important}
 html body #vUzmanlik>.pg.has-vid .pg-vid img,html body #vAlan>.pg.has-vid .pg-vid img{object-position:var(--fp,78% 22%)!important}
 html body #vUzmanlik>.pg.has-vid .pg-vid::after,html body #vAlan>.pg.has-vid .pg-vid::after{background:linear-gradient(180deg,#F4F7F9 0%,rgba(244,247,249,0) 22%)!important}
}
/* mega menü: aynı görsel dili — tek köşe yarıçapı, koyu perde yok, başlık kartın altında */
html body .site-top .mg-im{border-radius:var(--r1)!important}
html body .site-top .mg-im::after,html body .site-top .mg-im::before{display:none!important}
/* Klinik Alanlar: fotoğraflı kart şeridi; son kart Intrafarma (tüm alanlar). Sığmazsa yatay kaydırılır. */
#mg-uzmanlik .mg-all{display:none!important}
@media (min-width:1101px){
 html body #nvUa.mg-g{display:flex!important;gap:12px!important;overflow-x:auto;scroll-snap-type:x mandatory;justify-content:flex-start!important;padding-bottom:6px;scrollbar-width:thin;width:min(100%,1240px)}
 html body #nvUa.mg-g>.mg-c{flex:1 0 116px;max-width:150px;scroll-snap-align:start}
}
html body #nvUa .mg-c .mg-im{aspect-ratio:4/3}
html body #nvUa .mg-c .mg-im img{object-position:50% 25%}
.mg-c.mg-if .mg-im{display:grid;place-items:center;background:linear-gradient(150deg,#1F8F98,#17707A 55%,#104068)!important}
.mg-c.mg-if .mg-im .logo{width:72%;height:auto;aspect-ratio:342/83;filter:brightness(0) invert(1);opacity:.96}
.mg-c.mg-if .mg-tx{display:inline-flex;align-items:center;justify-content:center;gap:6px}
.mg-c.mg-if .mg-tx svg{width:12px;height:12px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;transition:transform var(--d1)}
html body .site-top .nv-m a.mg-c.mg-if:hover .mg-tx svg{transform:translateX(3px)}
[dir=rtl] .mg-c.mg-if .mg-tx svg{transform:scaleX(-1)}
@media (max-width:1100px){html body #nvUa.mg-g{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:14px 12px!important}}
'''


def revize10(h):
    # 1) kart ve banner anahtarları (8 alan, hepsi fotoğraflı)
    h, n = re.subn(r"const UA_IMG=\[[^\]]*\];", "const UA_IMG=%s;" % str(BRANS).replace(' ', ''), h)
    if n != 1:
        raise SystemExit('REVİZE 10: UA_IMG')
    h = _r10("""'media/alan/'+UA_IMG[i]+'.webp'+'" alt="" loading="lazy" decoding="async" width="800" height="755">'""",
             """'media/brans/'+UA_IMG[i]+'-kart.webp'+'" alt="" loading="lazy" decoding="async" width="1200" height="1490">'""", h)
    # branş sayfası hero'su (WordPress'teki IF_CMS.orn.alan önce gelir, davranış aynı)
    h = _r10("""(UA_IMG[i]?(window.IF_BASE||'')+'media/banner/'+UA_IMG[i]+'.webp':'')""",
             """(UA_IMG[i]?(window.IF_BASE||'')+'media/brans/'+UA_IMG[i]+'-banner.webp':'')""", h)
    # uzmanlik.html hero döngüsü
    h, n = re.subn(r"uzmanlik:\['banner/ortopedi\.webp'[^\]]*\]",
                   "uzmanlik:[%s]" % ','.join("'brans/%s-banner.webp'" % k for k in BRANS), h)
    if n != 1:
        raise SystemExit('REVİZE 10: PGI.uzmanlik')
    # Diğer bannerında hasta alt sağda: odak biraz aşağıda (WordPress'teki odak noktası alanı bunun üzerine yazar)
    h = _r10("const IF_ODAK={'premium-poster':'72% 50%'}", "const IF_ODAK={'premium-poster':'72% 50%','diger-banner':'74% 62%'}", h)
    # 2) mega menü: boş görsel kutuları (Bilimsel Platform)
    h = _r10("{const MG_IMG={nv_urg:'genis/regenyal-laboratuvar.webp',",
             "{const MG_IMG={nav_kurul:'genis/kurul-hekim.webp',nv_yay:'genis/hero-bilim.webp',ft_sss:'genis/hero-laboratuvar.webp',nv_urg:'genis/regenyal-laboratuvar.webp',", h)
    # 3) Klinik Alanlar menüsü: ikon dizisi yerine fotoğraflı kartlar + Intrafarma kartı
    a = h.index("  /* Revize 7 · Klinik Alanlar:")
    b = h.index("  /* Revize 7 · Ürünler:", a)
    h = h[:a] + r"""  /* Revize 10 · Klinik Alanlar: fotoğraflı kart şeridi (WordPress: IF_CMS.orn.alanKart); son kart Intrafarma → tüm alanlar */
  if(ua){const CA=D.CA[L]||D.CA.en,AK=Array.isArray(O.alanKart)?O.alanKart:[];
   const kids=CA.map((n,i)=>card(IFU.alan(i),n,AK[i]||(UA_IMG[i]?B()+'media/brans/'+UA_IMG[i]+'-kart.webp':'')));
   const f=document.createElement('a');f.className='mg-c mg-if';f.href=IFU.alan(-1);
   f.innerHTML='<span class="mg-im" aria-hidden="true"><span class="logo"></span></span><span class="mg-tx"><span></span><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5"/></svg></span>';
   f.querySelector('.mg-tx span').textContent=tr('all_areas');kids.push(f);ua.replaceChildren(...kids);}
""" + h[b:]
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 10: stil bloğu sayısı')
    return h.replace('</style>', _R10_CSS + '</style>')
