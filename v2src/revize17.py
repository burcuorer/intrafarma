# -*- coding: utf-8 -*-
"""Revize 17: iç sayfalarda tek hero dili (.k17-hero), her sayfaya kendi görseli,
Klinik Alanlar kart yelpazesi + 2 sütun liste, özel üretim formu yenilendi.
Birebir eşleşme; eşleşmezse durur."""


def _r17(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 17: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _view_pg(h, vid, new_cls):
    """vid görünümündeki ilk <section class="pg ..."> etiketine sınıf ekler."""
    i = h.index('<div class="view" id="%s"' % vid)
    j = h.index('<section class="pg ', i)
    k = h.index('"', j + len('<section class="'))
    return h[:k] + ' ' + new_cls + h[k:]


_HK = ('<section class="pg k17-hero" aria-labelledby="hkH"><div class="pg-in" data-rv="rise">'
       '<p class="eyebrow" data-t="k12_ey"></p><h1 id="hkH" data-t="k12_h"></h1><p data-t="hk_lede"></p>'
       '<div class="pg-act k17-act"><a class="k12-b k12-b1" href="#biz"><span data-t="k12_b1"></span> →</a>'
       '<a class="k12-b k12-b2" href="#kalite" data-t="nv_kal"></a></div></div>'
       '<figure class="k17-m" aria-hidden="true"><img src="{{BASE}}media/genis/hero-uretim.webp" alt="" decoding="async" fetchpriority="high" style="--fp:60% 50%"></figure></section>')

_FAN_C = [('ortopedi-fiziksel-tip', 'ortopedi'), ('noroloji', 'noroloji'), ('veteriner-hekimlik', 'veteriner')]
_FAN = ('<div class="k17-fan" aria-hidden="true"><div class="k17-fan-c">'
        + ''.join('<a class="k17-fc k17-fc%d" href="uzmanlik.html?alan=%s" tabindex="-1"><img src="{{BASE}}media/brans/%s-kart.webp" alt="" decoding="async"></a>' % (i + 1, k, f)
                  for i, (k, f) in enumerate(_FAN_C))
        + '</div><p class="k17-fan-l"><b id="k17FanN">9</b> <span data-t="k17_fan"></span></p></div>')

_BSUB = ('<nav class="sub k17-sub" aria-label="Bilim"><a href="index.html#hucre" data-t="nav_cell"></a>'
         '<a href="#kurul" data-t="nav_kurul"></a><a href="#sss" data-t="ft_sss"></a></nav>')

_R17_CSS = r"""
/* ===== Revize 17 · tek iç sayfa hero bileşeni ===== */
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero{--k17h:560px;position:relative!important;display:flex!important;flex-direction:row!important;align-items:center!important;box-sizing:border-box!important;height:calc(var(--hdr,72px) + var(--k17h))!important;min-height:0!important;max-height:none!important;padding:var(--hdr,72px) 0 0!important;margin:0!important;overflow:hidden!important;background:linear-gradient(115deg,#fff 0%,#F2F8FE 45%,#E3EEF9 100%)!important;color:var(--k-tx)!important}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero::before,html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero::after{display:none!important}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero.k17-sade{--k17h:360px}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero.k17-sade::after{content:""!important;display:block!important;position:absolute;top:var(--hdr,72px);right:0;bottom:0;width:58%;background:url("../media/video/hero-mikro-poster.webp") 70% 50%/cover no-repeat;opacity:.18;pointer-events:none;-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 40%)!important;mask-image:linear-gradient(90deg,transparent 0%,#000 40%)!important}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero :is(.k17-m,.pg-vid){position:absolute!important;top:var(--hdr,72px)!important;right:0!important;bottom:0!important;left:auto!important;width:58%!important;height:auto!important;margin:0!important;border-radius:0!important;background:none!important;z-index:0;-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important;-webkit-mask-composite:source-in!important;mask-image:linear-gradient(90deg,transparent 0%,#000 28%),linear-gradient(0deg,transparent 0,#000 80px)!important;mask-composite:intersect!important}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero :is(.k17-m,.pg-vid)::before,html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero :is(.k17-m,.pg-vid)::after{display:none!important}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero :is(.k17-m,.pg-vid) :is(img,video){position:absolute!important;inset:0!important;width:100%!important;height:100%!important;max-width:none!important;object-fit:cover!important;object-position:var(--fp,70% 50%)!important;opacity:1!important;transform:none!important;filter:none!important;border-radius:0!important}
/* alan bannerlarında kişiler sağ yarıda: masaüstünde sağa yaslı göster (yüzler kesilmesin) */
html body #vAlan>.pg.k17-hero.k17-hero .pg-vid img{object-position:100% 40%!important}
@media (max-width:760px){html body #vAlan>.pg.k17-hero.k17-hero .pg-vid img{object-position:var(--fpm,78% 40%)!important}}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero>.pg-in{position:relative!important;align-self:center!important;height:auto!important;z-index:2;flex:1 1 auto;width:100%!important;max-width:none!important;margin:0!important;padding:0 max(var(--px,clamp(16px,4vw,56px)),calc((100vw - 1280px) / 2))!important;box-sizing:border-box!important;text-align:start;background:none!important;transform:none!important}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero>.pg-in>*{max-width:600px}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero :is(.bc,.pg-crumbs,.crumbs) :is(a,span,li,ol){font-size:14px!important;color:var(--k-tx2)!important;text-shadow:none!important}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero .pg-back{color:var(--k-tx2)!important;font-size:14px!important}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero .eyebrow{font-size:13px!important;letter-spacing:.08em!important;color:var(--k-t2)!important;margin:14px 0 12px!important;text-shadow:none!important}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero h1{font-size:56px!important;line-height:1.06!important;letter-spacing:-.02em;color:var(--k-d)!important;margin:0 0 18px!important;text-shadow:none!important;max-width:640px}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero h1 em{font-style:normal;color:var(--k-a)}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero .pg-in>p:not(.eyebrow){font-size:18px!important;line-height:1.6!important;color:var(--k-tx2)!important;max-width:560px!important;margin:0!important;text-shadow:none!important}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero .pg-act{margin-top:28px!important;display:flex;gap:12px;flex-wrap:wrap}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero .k17-act .k12-b1{background:var(--k-a);color:#fff}
html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero .sub{margin-top:24px}
@media (min-width:761px) and (max-width:1099px){html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero{--k17h:480px}html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero.k17-sade{--k17h:320px}html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero h1{font-size:44px!important}}
@media (max-width:760px){
 html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero{height:auto!important;flex-direction:column!important;align-items:stretch!important;padding:var(--hdr,64px) 0 32px!important;background:#fff!important}
 html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero :is(.k17-m,.pg-vid){position:relative!important;top:auto!important;order:-1;flex:none!important;width:100%!important;height:calc(100vw * 10 / 16)!important;-webkit-mask-image:linear-gradient(0deg,transparent 0,#000 48px)!important;mask-image:linear-gradient(0deg,transparent 0,#000 48px)!important}
 html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero :is(.k17-m,.pg-vid) :is(img,video){object-position:var(--fpm,78% 40%)!important}
 html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero>.pg-in{padding:20px 16px 0!important}
 html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero h1{font-size:36px!important}
 html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero .pg-in>p:not(.eyebrow){font-size:16px!important}
 html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero.k17-sade{padding-top:calc(var(--hdr,64px) + 24px)!important;background:linear-gradient(115deg,#fff 0%,#F2F8FE 60%,#E3EEF9 100%)!important}
 html body :is(#vHakkimizda,#vUzmanlik,#vAlan,#vUrunler,#vUretim,#vYasal,#vIletisim,#vGuncel)>.pg.k17-hero.k17-hero.k17-sade::after{top:var(--hdr,64px);width:100%;opacity:.1}
}
/* Kurumsal: bindirmeli kart hero'nun altına yumuşak otursun */
html body #vHakkimizda .k12-feat-w{margin-top:-40px!important}

/* Klinik Alanlar listesi: kart yelpazesi */
html body #vUzmanlik>.pg.k17-hero .k17-fan{position:absolute;top:var(--hdr,72px);right:0;bottom:0;width:58%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;z-index:1}
html body .k17-fan-c{position:relative;display:flex;justify-content:center;align-items:flex-end;height:330px}
html body .k17-fc{position:relative;display:block;width:240px;height:300px;margin:0 -34px;border-radius:22px;border:6px solid #fff;background:#fff;box-shadow:0 24px 50px rgba(18,54,95,.18);overflow:hidden;transform-origin:50% 120%;transition:transform .4s cubic-bezier(.22,.61,.36,1);animation:k17fan .6s cubic-bezier(.22,.61,.36,1) both}
html body .k17-fc img{width:100%;height:100%;object-fit:cover;object-position:50% 25%;display:block}
html body .k17-fc1{--r:-8deg;--rh:-12deg;--x:0px;--xh:-18px;transform:rotate(var(--r));z-index:1;animation-delay:.05s}
html body .k17-fc2{--r:0deg;--rh:0deg;--x:0px;--xh:0px;transform:translateY(-14px);z-index:2;animation-delay:.18s}
html body .k17-fc3{--r:8deg;--rh:12deg;--x:0px;--xh:18px;transform:rotate(var(--r));z-index:1;animation-delay:.31s}
html body .k17-fan-c:hover .k17-fc1{transform:translateX(var(--xh)) rotate(var(--rh))}
html body .k17-fan-c:hover .k17-fc3{transform:translateX(var(--xh)) rotate(var(--rh))}
html body .k17-fan-c:hover .k17-fc2{transform:translateY(-22px)}
@keyframes k17fan{from{opacity:0;transform:translateY(60px) rotate(0)}}
html body .k17-fan-l{margin:0;display:inline-flex;align-items:center;gap:8px;padding:8px 16px;border-radius:999px;background:rgba(255,255,255,.85);border:1px solid #E6EEF6;font-size:13px;letter-spacing:.04em;color:var(--k-tx2)}
html body .k17-fan-l b{color:var(--k-d);font-size:15px}
@media (prefers-reduced-motion:reduce){html body .k17-fc{animation:none}}
@media (max-width:760px){
 html body #vUzmanlik>.pg.k17-hero .k17-fan{position:relative;top:auto;width:100%;order:-1;padding:24px 0 8px;gap:16px}
 html body .k17-fan-c{height:220px}
 html body .k17-fc{width:150px;height:190px;margin:0 -22px;border-width:4px;border-radius:18px}
}

/* Klinik Alanlar listesi: küçük kare kartlar, 2 satır (5 + 4, alt satır ortalı) */
html body #vUzmanlik section.uz{padding-block:clamp(40px,5vw,64px) clamp(56px,7vw,96px)!important}
html body #vUzmanlik #uzG.uz-g{grid-template-columns:repeat(10,minmax(0,1fr))!important;gap:28px 24px!important;max-width:1180px}
html body #vUzmanlik #uzG .ua-c{grid-column:span 2}
html body #vUzmanlik #uzG .ua-c:nth-child(6){grid-column:2/span 2}
html body #vUzmanlik #uzG .ua-c>img{aspect-ratio:1/1}
html body #vUzmanlik #uzG .ua-c .ua-n{margin:16px 16px 0}
html body #vUzmanlik #uzG .ua-c .ua-x{padding:6px 16px 16px!important;gap:8px}
html body #vUzmanlik #uzG .ua-c .ua-tt{min-height:40px}
html body #vUzmanlik #uzG .ua-c .ua-tt b{font-size:16px!important;line-height:1.3!important}
html body #vUzmanlik #uzG .ua-c .ua-tt small{font-size:12.5px!important;margin-top:4px}
html body #vUzmanlik #uzG .ua-c .ua-x>i{width:28px!important;height:28px!important;font-size:13px}
@media (max-width:1000px){html body #vUzmanlik #uzG.uz-g{grid-template-columns:repeat(6,minmax(0,1fr))!important}html body #vUzmanlik #uzG .ua-c:nth-child(6){grid-column:span 2}html body #vUzmanlik #uzG .ua-c:last-child{grid-column:3/span 2}}
@media (max-width:600px){html body #vUzmanlik #uzG.uz-g{grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:16px 12px!important}html body #vUzmanlik #uzG .ua-c:last-child{grid-column:2/span 2}html body #vUzmanlik #uzG .ua-c .ua-n{margin:12px 12px 0}html body #vUzmanlik #uzG .ua-c .ua-x{padding:4px 12px 12px!important}html body #vUzmanlik #uzG .ua-c .ua-tt small{display:none}html body #vUzmanlik #uzG .ua-c .ua-x>i{display:none}html body #vUzmanlik #uzG .ua-c .ua-tt b{font-size:15px!important}}

/* Bilim: girişin altında Hücre · Kurul · SSS bağlantıları */
html body #vBilim .k17-sub{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
html body #vBilim .k17-sub a{display:inline-flex;align-items:center;padding:10px 18px;border-radius:999px;background:rgba(255,255,255,.72);border:1px solid rgba(18,54,95,.1);color:var(--k-d);font-size:14px;font-weight:600;text-decoration:none;transition:background .3s,border-color .3s}
html body #vBilim .k17-sub a:hover{background:#fff;border-color:var(--k-a)}

/* ===== Revize 17 · madde 3: iki panelli kompakt form kartı (.k17-fc), Özel Üretim + İletişim ortak ===== */
html body :is(#vUretim,#vIletisim) .k17-band{position:relative;z-index:3;background:#EEF3F8!important;padding:0 4vw 64px!important;margin:0!important;max-width:none!important;width:auto!important}
html body #vUretim>.k17-band{margin-top:0!important}
html body #vIletisim>.pg-sec.k17-band>.il-g,html body #vIletisim>.pg-sec.k17-band>.il-soc{display:none!important}
html body #vIletisim>.pg-sec.k17-band>.ct-map{margin:24px auto 0!important;max-width:1120px}
html body :is(#vUretim,#vIletisim) .ct.k17-fc.k17-fc{display:grid!important;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr)!important;gap:0!important;height:auto!important;min-height:0!important;max-height:none!important;max-width:1120px!important;width:100%!important;margin:-40px auto 0!important;padding:0!important;border-radius:28px!important;overflow:hidden!important;background:#fff!important;box-shadow:0 30px 70px rgba(18,54,95,.14)!important;transform:none!important;top:auto!important;position:relative;align-items:stretch!important;flex-direction:initial!important}
html body .k17-fc>.ct-st.k17-fl{position:relative;display:flex!important;flex-direction:column;gap:28px;margin:0!important;padding:44px 40px!important;background:var(--k-d)!important;color:#fff!important;overflow:hidden;flex:none!important;width:auto!important;min-height:560px;box-sizing:border-box;border:0!important;border-radius:0!important}
html body .k17-fl>.k17-im{position:absolute;left:0;right:0;bottom:0;height:46%;width:100%;object-fit:cover;object-position:80% 50%;opacity:.9;margin:0;border-radius:0}
html body .k17-fl>.k17-veil{position:absolute;left:0;right:0;bottom:0;height:46%;background:linear-gradient(180deg,var(--k-d) 0%,rgba(18,54,95,.35) 45%,rgba(18,54,95,0) 100%)}
html body .k17-fl>.k17-tx,html body .k17-fl>.k17-ls{position:relative;z-index:1}
html body .k17-fl .k17-ey{margin:0 0 10px!important;font:600 12px/1.2 var(--mono,ui-monospace,monospace)!important;letter-spacing:.12em!important;color:#8FDCE0!important;text-transform:uppercase}
html body .k17-fl h2{margin:0 0 10px!important;font-size:32px!important;line-height:1.1!important;letter-spacing:-.02em;color:#fff!important;font-weight:700}
html body .k17-fl h2 em{font-style:normal;color:var(--k-aq)}
html body .k17-fl .k17-tx>p:last-child{margin:0!important;font-size:15px!important;line-height:1.6!important;color:#cfe0f2!important}
html body .k17-fl .k17-ls{list-style:none;margin:0!important;padding:0!important;display:flex;flex-direction:column;gap:16px}
html body .k17-fl .k17-ls li{display:flex!important;gap:14px;align-items:flex-start;padding:0!important;margin:0!important;border:0!important}
html body .k17-fl .k17-ls::before,html body .k17-fl .k17-ls::after,html body .k17-fl .k17-ls li::before,html body .k17-fl .k17-ls li::after{display:none!important}
html body .k17-fl .k17-no{flex:none;width:30px;height:30px;border-radius:50%;background:rgba(255,255,255,.14);color:#fff;display:grid;place-items:center;font-weight:800;font-size:13px}
html body .k17-fl .k17-ls li:first-child .k17-no{background:var(--k-aq);color:var(--k-dd)}
html body .k17-fl .k17-no svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:1.8}
html body .k17-fl .k17-ls b{display:block;font-size:15px;color:#fff}
html body .k17-fl .k17-ls span>span,html body .k17-fl .k17-ls span>span a{display:block;font-size:13px;line-height:1.5;color:#a9c3dd!important;text-decoration:none}
/* sağ panel */
html body .k17-fc>.ct-card.k17-fr{display:flex!important;flex-direction:column;gap:16px;margin:0!important;padding:44px 44px 40px!important;background:#fff!important;border:0!important;border-radius:0!important;box-shadow:none!important;flex:none!important;width:auto!important;min-width:0;box-sizing:border-box;color:var(--k-d);height:auto!important;max-height:none!important;overflow:visible!important}
html body .k17-fr .ct-pane{padding:0!important;margin:0!important}
html body .k17-fr .k17-hd{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap}
html body .k17-fr .k17-hd h2{margin:0!important;font-size:24px!important;letter-spacing:-.01em;color:var(--k-d)!important;font-weight:700}
html body .k17-fr .k17-rq{font-size:13px;color:var(--k-tx2)}
html body .k17-fr .k17-rq b,html body .k17-f .lb .rq{color:var(--k-a)!important;font-style:normal}
html body .k17-fr .k17-nt{margin:-8px 0 0!important;font-size:14px;color:var(--k-tx2)}
html body .k17-fr .k17-nt:empty{display:none}
html body .k17-f.if-fm-f{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:14px 16px!important;margin:0!important;padding:0!important}
html body .k17-f .full,html body .k17-f .k17-bar{grid-column:1/-1}
html body .k17-f .fld2{display:flex!important;flex-direction:column;gap:6px!important;margin:0!important}
html body .k17-f .lb{font-size:13px!important;font-weight:700!important;color:var(--k-d)!important;letter-spacing:0!important;text-transform:none!important;margin:0!important}
html body .k17-f .lb .op{display:none!important}
html body .k17-f :is(input[type=text],input[type=email],input[type=tel],select){width:100%;box-sizing:border-box;height:48px!important;padding:0 14px!important;border:1.5px solid #C5D3E2!important;border-radius:12px!important;background:#fff!important;font-size:15px!important;font-weight:500;color:var(--k-d)!important;box-shadow:none!important;outline:0;transition:border-color .2s,box-shadow .2s}
html body .k17-f textarea{width:100%;box-sizing:border-box;height:96px!important;min-height:96px!important;padding:12px 14px!important;border:1.5px solid #C5D3E2!important;border-radius:12px!important;background:#fff!important;font-size:15px!important;font-weight:500;line-height:1.5;color:var(--k-d)!important;resize:vertical;box-shadow:none!important;outline:0;transition:border-color .2s,box-shadow .2s}
html body .k17-f :is(input,textarea,select)::placeholder{color:#8A9BAE;opacity:1}
html body .k17-f :is(input,textarea,select):focus{border-color:var(--k-a)!important;box-shadow:0 0 0 4px rgba(30,90,168,.14)!important}
html body .k17-f :is(input,textarea,select).err{border-color:#B4232F!important}
html body .k17-f .f-er{font-size:12px!important;color:#B4232F!important;margin:0!important}
html body .k17-f .f-pr{display:none!important}
html body .k17-f .k17-bar{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;margin-top:4px;padding-top:18px;border-top:1px solid #E6EEF6}
html body .k17-f .k17-bar .chk{display:flex!important;gap:10px;align-items:center;font-size:13px!important;line-height:1.5;color:#2B3D4C!important;max-width:340px;margin:0!important;padding:0!important}
html body .k17-f .k17-bar .chk input{appearance:auto!important;-webkit-appearance:checkbox!important;width:18px!important;height:18px!important;flex:none;margin:0!important;accent-color:var(--k-a)}
html body .k17-f .k17-bar .chk input::after{display:none!important}
html body .k17-f .k17-bar .chk a{color:var(--k-a)!important}
html body .k17-f .k17-bar .chk.err{color:#B4232F!important}
html body .k17-f .if-fm-a{display:flex!important;flex-direction:column;align-items:flex-end;gap:8px;margin:0 0 0 auto!important;grid-column:auto!important}
html body .k17-f .if-fm-a .b-pri{position:relative;display:inline-flex!important;align-items:center;justify-content:center;gap:10px;width:auto!important;height:auto!important;min-height:0!important;padding:15px 30px!important;border:0!important;border-radius:999px!important;background:var(--k-a)!important;color:#fff!important;font-size:15px!important;font-weight:700!important;box-shadow:0 10px 24px rgba(30,90,168,.3)!important;cursor:pointer;transform:none!important;margin:0!important;transition:background .25s}
html body .k17-f .if-fm-a .b-pri:hover{background:var(--k-ah)!important}
html body .k17-f .if-fm-a .b-pri .o{display:none!important}
html body .k17-f .if-fm-a .b-pri::after{content:"→";font-weight:700}
html body .k17-f .if-fm-a .b-pri:disabled{cursor:progress;opacity:.9}
html body .k17-f .if-fm-a .b-pri:disabled::after{content:"";width:15px;height:15px;border-radius:50%;border:2px solid rgba(255,255,255,.4);border-top-color:#fff;animation:k17sp .8s linear infinite}
html body .k17-f.k17-done .if-fm-a .b-pri::after,html body .k17-f.k17-done .if-fm-a .b-pri:disabled::after{content:"✓";border:0;width:auto;height:auto;animation:none}
@keyframes k17sp{to{transform:rotate(360deg)}}
html body .k17-f .if-fm-m{order:-1;margin:0!important;font-size:13px!important;color:#B4232F!important;text-align:end;max-width:320px}
html body .k17-f .if-fm-m:empty{display:none}
html body .k17-f .b-pri:disabled~.if-fm-m,html body .k17-f .if-fm-a:has(.b-pri:disabled) .if-fm-m{color:var(--k-tx2)!important}
/* gönderildi: alanlar yerine kısa teşekkür */
html body .k17-f.k17-done>:not(.k17-bar){display:none!important}
html body .k17-f.k17-done .k17-bar{border-top:0;padding-top:0;flex-direction:column;align-items:flex-start}
html body .k17-f.k17-done .k17-bar .chk{display:none!important}
html body .k17-f.k17-done .if-fm-a{align-items:flex-start;margin:0!important}
html body .k17-f.k17-done .if-fm-m{order:-1;max-width:none;text-align:start;font-size:17px!important;line-height:1.55;color:var(--k-d)!important;font-weight:600;padding:20px 22px;border-radius:16px;background:var(--k-ice);margin-bottom:12px!important;background-image:none!important;border:0!important}
html body .k17-f.k17-done .if-fm-m::before{display:none!important}
/* İletişim: sekmeler sağ panelin başlığı */
html body #vIletisim .k17-fr .ct-tabs{margin:0 0 4px!important;padding:4px!important;border:0!important;border-radius:14px!important;background:var(--k-z)!important;display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:4px!important;overflow:visible!important;width:auto!important}
html body #vIletisim .k17-fr .ct-tabs button{display:flex!important;align-items:center;justify-content:center;text-align:center;min-width:0!important;width:auto!important;margin:0!important;padding:10px 8px!important;border:0!important;border-radius:10px!important;background:none!important;box-shadow:none!important;white-space:normal!important;line-height:1.3!important;font-size:13px!important;font-weight:600!important;color:var(--k-tx2)!important}
html body #vIletisim .k17-fr .ct-tabs button::after{display:none!important}
html body #vIletisim .k17-fr .ct-tabs button:is(.on,[aria-selected=true]){background:#fff!important;color:var(--k-d)!important;box-shadow:0 2px 8px rgba(18,54,95,.1)!important}
html body #vIletisim .k17-fr .ct-lede{margin:0 0 16px!important;font-size:14px!important;color:var(--k-tx2)!important}
@media (max-width:860px){
 html body :is(#vUretim,#vIletisim) .k17-band{padding:0 16px 48px!important}
 html body :is(#vUretim,#vIletisim) .ct.k17-fc.k17-fc{grid-template-columns:1fr!important;margin-top:-24px!important;border-radius:22px!important}
 html body .k17-fc>.ct-st.k17-fl{order:-1!important;min-height:0;padding:28px 22px 132px!important;gap:18px}
 html body #vIletisim .k17-fr .ct-tabs button{font-size:12px!important;padding:9px 4px!important}
 html body .k17-fl>.k17-im,html body .k17-fl>.k17-veil{height:120px}
 html body .k17-fl h2{font-size:27px!important}
 html body .k17-fc>.ct-card.k17-fr{padding:28px 20px 24px!important}
 html body .k17-f.if-fm-f{grid-template-columns:1fr!important}
 html body .k17-f .k17-bar{flex-direction:column;align-items:stretch}
 html body .k17-f .k17-bar .chk{max-width:none}
 html body .k17-f .if-fm-a{align-items:stretch;margin:0!important}
 html body .k17-f .if-fm-a .b-pri{width:100%!important}
 html body .k17-f .if-fm-m{text-align:start}
}
"""

_R17_JS = r"""
/* ===== Revize 17 ===== */
/* iç sayfa hero görselleri (tek bileşen .k17-hero); ana sayfa hero'su ayrı, dokunulmaz */
{const B=window.IF_BASE||'',RM=matchMedia('(prefers-reduced-motion: reduce)').matches||!!(navigator.connection&&navigator.connection.saveData);
 const M={urunler:{v:'lab-siringa',fp:'70% 50%'},uretim:{i:'genis/ozel-uretim-hero.webp',fp:'78% 50%'}};
 const pg=document.querySelector('.view:not([hidden])>.pg.k17-hero'),key=(document.documentElement.dataset.page||'').toLowerCase(),o=M[key];
 if(pg&&o&&!pg.querySelector('.k17-m')){const f=document.createElement('figure');f.className='k17-m';f.setAttribute('aria-hidden','true');
  if(o.v){const po=B+'media/video/'+o.v+'-poster.webp';
   if(RM){f.innerHTML='<img src="'+po+'" alt="" decoding="async">';}
   else{const v=document.createElement('video');v.muted=true;v.defaultMuted=true;v.loop=true;v.playsInline=true;v.autoplay=true;v.preload='metadata';v.poster=po;
    ['muted','playsinline','autoplay','loop'].forEach(a=>v.setAttribute(a,''));v.src=B+'media/video/'+o.v+'.mp4';f.appendChild(v);
    new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){const p=v.play();if(p&&p.catch)p.catch(()=>{});}else v.pause();});}).observe(f);}}
  else f.innerHTML='<img src="'+B+'media/'+o.i+'" alt="" decoding="async" fetchpriority="high">';
  f.firstElementChild.style.setProperty('--fp',o.fp);pg.appendChild(f);pg.classList.add('k17-has');}
 /* Klinik Alanlar yelpazesi: alan sayısı listedeki karttan */
 const n=document.getElementById('k17FanN'),g=document.getElementById('uzG');
 if(n&&g){const up=()=>{const c=g.querySelectorAll('.ua-c').length;if(c)n.textContent=c;};up();new MutationObserver(up).observe(g,{childList:true});}
 /* madde 3: iki panelli kompakt form kartı (.k17-fc). Gönderim mantığı aynen; yalnız düzen ve görünüm */
 const ub=document.querySelector('#vUretim .ur-band');if(ub)ub.remove();
 const T=k=>esc2(tr(k)),IC={tel:'<path d="M5 4h3l2 5-2 1a11 11 0 0 0 6 6l1-2 5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',mail:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',pin:'<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>'};
 const PH={kurum:'k17_ph_firma',ad:'k17_ph_ad',eposta:'k17_ph_mail',tel:'k17_ph_tel'};
 const fForm=(f,isUr)=>{if(!f||f.classList.contains('k17-f'))return;f.classList.add('k17-f');
  f.querySelectorAll('input[name],textarea[name]').forEach(x=>{const k=PH[x.name];if(k){x.placeholder=tr(k);x.dataset.tp=k;}});
  const ta=f.querySelector('textarea');if(ta){ta.rows=3;if(isUr){ta.placeholder=tr('k17_ph_fikir');ta.dataset.tp='k17_ph_fikir';const l=ta.closest('.fld2');const s=l&&l.querySelector('.lb>span[data-t]');if(s){s.dataset.t='k17_fikir';s.textContent=tr('k17_fikir');}}}
  const chk=f.querySelector('.chk'),act=f.querySelector('.if-fm-a');if(chk&&act){const s=chk.querySelector('span[data-t]');if(s){s.dataset.t='k17_onay';s.innerHTML=tr('k17_onay');}
   const bar=document.createElement('div');bar.className='k17-bar';act.before(bar);bar.appendChild(chk);bar.appendChild(act);act.classList.remove('full');}
  const m=f.querySelector('.if-fm-m'),b=f.querySelector('button[type=submit]');
  if(m&&b){const bs=b.querySelector('span[data-t]');new MutationObserver(()=>{const ok=m.classList.contains('ok');f.classList.toggle('k17-done',ok);if(bs){bs.dataset.t=ok?'k17_sent':'f_send';bs.textContent=tr(bs.dataset.t);}if(ok)b.disabled=true;}).observe(m,{attributes:true,attributeFilter:['class']});
   f.addEventListener('input',()=>{if(f.classList.contains('k17-done')){m.classList.remove('ok');m.textContent='';b.disabled=false;}});}};
 const card=(ct,o)=>{if(!ct||ct.classList.contains('k17-fc'))return;ct.classList.add('k17-fc');const st=ct.querySelector('.ct-st'),cc=ct.querySelector('.ct-card');if(!st||!cc)return;
  st.classList.add('k17-fl');st.removeAttribute('data-rv');cc.classList.add('k17-fr');cc.removeAttribute('data-rv');
  st.innerHTML='<img class="k17-im" src="'+(window.IF_BASE||'')+'media/'+o.img+'" alt="" loading="lazy" decoding="async"><div class="k17-veil"></div>'
   +'<div class="k17-tx"><p class="k17-ey" data-t="'+o.ey+'">'+T(o.ey)+'</p><h2 data-t="'+o.h+'">'+tr(o.h)+'</h2><p data-t="'+o.p+'">'+T(o.p)+'</p></div>'
   +'<ol class="k17-ls">'+o.ls.map((r,i)=>'<li><span class="k17-no" aria-hidden="true">'+(r.ic?'<svg viewBox="0 0 24 24">'+IC[r.ic]+'</svg>':(i+1))+'</span><span><b data-t="'+r.b+'">'+T(r.b)+'</b><span data-t="'+r.t+'">'+tr(r.t)+'</span></span></li>').join('')+'</ol>';
  if(o.hd){const C=(window.IF_CMS&&IF_CMS.formNot)||'';cc.insertAdjacentHTML('afterbegin','<div class="k17-hd"><h2 data-t="k17_fm_h">'+T('k17_fm_h')+'</h2><span class="k17-rq"><b>*</b> <span data-t="k17_zor">'+T('k17_zor')+'</span></span></div>'+(C?'<p class="k17-nt">'+esc2(C)+'</p>':''));}
  cc.querySelectorAll('.if-fm-f').forEach(f=>fForm(f,o.ur));
  const band=ct.closest('section');if(band)band.classList.add('k17-band');};
 const ur=document.querySelector('#vUretim .ur-ct');
 if(ur){const cta=ur.closest('.ur-cta'),hero=document.querySelector('#vUretim>.pg.k17-hero');if(cta&&hero){hero.after(cta);}
  card(ur,{ur:1,hd:1,img:'genis/ozel-uretim-hero.webp',ey:'k17_ur_ey',h:'k17_ur_h',p:'ur_sp',ls:[1,2,3].map(i=>({b:'ur_s'+i,t:'ur_s'+i+'p'}))});}
 const ic=document.querySelector('#vIletisim .ct:not(.ur-ct)');
 if(ic)card(ic,{img:'genis/lab-eldiven.webp',ey:'k17_il_ey',h:'k17_il_h',p:'ct_sp',ls:[{ic:'pin',b:'k17_adr',t:'il_av'},{ic:'tel',b:'k17_tel',t:'il_tv'},{ic:'mail',b:'k17_mail',t:'il_mv'}]});
 IF.onLang.push(()=>{document.querySelectorAll('.k17-fc [data-t]').forEach(e=>{const k=e.dataset.t;if(/^(k17_ur_h|k17_il_h|k17_onay|il_av|il_tv|il_mv)$/.test(k))e.innerHTML=tr(k);else e.textContent=tr(k);});document.querySelectorAll('.k17-f [data-tp]').forEach(x=>x.placeholder=tr(x.dataset.tp));});}
"""


def revize17(h):
    # 0) eski sayfa hero medyası (PGVID / PGI döngüleri) kapanır; alan detay banner'ı ayrı kodla gelir
    h = _r17("function pgVideo(){if(!curView)return;", "function pgVideo(){return;if(!curView)return;", h)
    # 1) tek hero bileşeni
    for vid in ('vUrunler', 'vAlan', 'vUretim'):
        h = _view_pg(h, vid, 'k17-hero')
    for vid in ('vUzmanlik', 'vYasal', 'vIletisim', 'vGuncel'):
        h = _view_pg(h, vid, 'k17-hero k17-sade')
    # Kurumsal: kendi hero'su yerine aynı bileşen
    i = h.index('<section class="k12-hero" aria-labelledby="hkH">')
    j = h.index('</section>', i) + len('</section>')
    h = h[:i] + _HK + h[j:]
    # 2) Klinik Alanlar listesi: yelpaze
    # (yelpaze Burcu'nun isteğiyle kaldırıldı; liste girişi sade sürüm)
    # Bilim: girişin altına Hücre · Kurul · SSS bağlantıları
    i = h.index('<div class="view" id="vBilim"')
    k = h.index('</div><div class="k15-bu-v">', i)
    h = h[:k] + _BSUB + h[k:]
    # JS + CSS
    h = _r17("/* Revize 3 · görsel odak noktası:", _R17_JS.lstrip('\n') + "/* Revize 3 · görsel odak noktası:", h)
    if h.count('</style>') != 1:
        raise SystemExit('REVİZE 17: stil bloğu sayısı')
    return h.replace('</style>', _R17_CSS + '</style>')
