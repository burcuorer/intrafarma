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
@media (max-width:760px){html body #vIletisim>.pg-sec{margin-top:0!important;padding-top:24px!important}html body #vIletisim>.pg-sec>.ct{margin-top:0!important;top:auto!important}}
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

/* Özel Üretim formu */
html body #vUretim .ur-cta{margin-top:72px!important}
html body #vUretim .ur-ct{margin-top:0!important}
html body #vUretim .ur-ct>.ct-card{background:#fff!important;border-radius:24px!important;border:1px solid #E6EEF6!important;box-shadow:0 18px 40px rgba(18,54,95,.06)!important;padding:40px!important}
html body #vUretim .k17-fm-h{margin:0 0 6px;font-size:24px;line-height:1.25;color:var(--k-d)}
html body #vUretim .k17-fm-n{margin:0 0 28px;font-size:14px;line-height:1.5;color:var(--k-tx2)}
html body #vUretim .ur-ct .if-fm-f .fld2{display:flex;flex-direction:column;gap:8px;margin:0!important}
html body #vUretim .ur-ct .if-fm-f .lb{font-size:14px!important;font-weight:600!important;color:var(--k-d)!important;letter-spacing:0;text-transform:none}
html body #vUretim .ur-ct .if-fm-f .lb .op{font-size:13px!important;font-weight:400;font-style:normal;color:var(--k-tx2)!important;margin-inline-start:4px}
html body #vUretim .ur-ct .if-fm-f .lb .rq{color:var(--k-a)!important;font-style:normal;margin-inline-start:2px}
html body #vUretim .ur-ct .if-fm-f :is(input[type=text],input[type=email],input[type=tel],textarea){width:100%;box-sizing:border-box;height:52px;padding:0 16px!important;border:1px solid transparent!important;border-radius:14px!important;background:var(--k-z)!important;font-size:16px!important;color:var(--k-tx)!important;box-shadow:none!important;outline:0;transition:background .2s,border-color .2s,box-shadow .2s}
html body #vUretim .ur-ct .if-fm-f textarea{height:auto;min-height:120px;padding:14px 16px!important;resize:vertical;line-height:1.5}
html body #vUretim .ur-ct .if-fm-f :is(input,textarea):focus{background:#fff!important;border-color:var(--k-a)!important;box-shadow:0 0 0 4px rgba(30,90,168,.12)!important}
html body #vUretim .ur-ct .if-fm-f :is(input,textarea).err{border-color:#C2412D!important;background:#fff!important}
html body #vUretim .ur-ct .if-fm-f .f-er{font-size:13px;color:#C2412D}
html body #vUretim .ur-ct .if-fm-f .chk{display:flex!important;align-items:flex-start;gap:12px;font-size:14px!important;line-height:1.5;color:var(--k-tx);margin-top:4px}
html body #vUretim .ur-ct .if-fm-f .chk input{appearance:none;-webkit-appearance:none;flex:none;width:20px;height:20px;margin:1px 0 0;border-radius:6px;border:1.5px solid #B9CCE0;background:#fff;display:grid;place-content:center;cursor:pointer;transition:background .2s,border-color .2s}
html body #vUretim .ur-ct .if-fm-f .chk input::after{content:"";width:10px;height:6px;border:2px solid #fff;border-top:0;border-right:0;transform:rotate(-45deg) translate(1px,-1px);opacity:0}
html body #vUretim .ur-ct .if-fm-f .chk input:checked{background:var(--k-a);border-color:var(--k-a)}
html body #vUretim .ur-ct .if-fm-f .chk input:checked::after{opacity:1}
html body #vUretim .ur-ct .if-fm-f .chk input:focus-visible{box-shadow:0 0 0 4px rgba(30,90,168,.15)}
html body #vUretim .ur-ct .if-fm-f .chk.err input{border-color:#C2412D}
html body #vUretim .ur-ct .if-fm-f .f-pr{font-size:13px!important;color:var(--k-tx2)!important;margin:0!important}
html body #vUretim .ur-ct .if-fm-a{display:flex!important;flex-direction:row-reverse;align-items:center;justify-content:flex-start;gap:16px;margin-top:8px!important;flex-wrap:wrap}
html body #vUretim .ur-ct .if-fm-a .b-pri{position:relative;display:inline-flex!important;align-items:center;gap:10px;width:auto!important;height:auto!important;padding:16px 32px!important;border:0!important;border-radius:999px!important;background:var(--k-a)!important;color:#fff!important;font-size:16px!important;font-weight:600;box-shadow:0 10px 24px -12px rgba(30,90,168,.6)!important;cursor:pointer;transition:background .25s,transform .25s;transform:none!important;margin:0!important}
html body #vUretim .ur-ct .if-fm-a .b-pri:hover{background:var(--k-ah)!important}
html body #vUretim .ur-ct .if-fm-a .b-pri .o{display:none!important}
html body #vUretim .ur-ct .if-fm-a .b-pri:disabled{opacity:.85;cursor:progress}
html body #vUretim .ur-ct .if-fm-a .b-pri:disabled::after{content:"";width:16px;height:16px;border-radius:50%;border:2px solid rgba(255,255,255,.4);border-top-color:#fff;animation:k17sp .8s linear infinite}
@keyframes k17sp{to{transform:rotate(360deg)}}
html body #vUretim .ur-ct .if-fm-m{margin:0!important;font-size:14px;color:#C2412D;flex:1 1 200px;text-align:end}
html body #vUretim .ur-ct .if-fm-m:empty{display:none}
html body #vUretim .ur-ct .ct-card:has(.b-pri:disabled) .if-fm-m{color:var(--k-tx2)}
html body #vUretim .ur-ct .if-fm-m.ok{background:none!important;border:0!important;padding:0!important;display:flex;align-items:center;gap:10px;justify-content:flex-end;color:var(--k-t2)!important;font-weight:600}
html body #vUretim .ur-ct .if-fm-m.ok::before{content:"✓";display:grid;place-items:center;width:24px;height:24px;border-radius:7px;background:var(--k-t2);color:#fff;font-size:14px}
/* süreç adımları */
html body #vUretim .ur-ct .ct-st ol{position:relative;list-style:none;padding:0!important;margin:28px 0 0!important}
html body #vUretim .ur-ct .ct-st li{position:relative;padding:0 0 26px 44px!important;margin:0!important;border:0!important}
html body #vUretim .ur-ct .ct-st li::before{content:""!important;position:absolute;left:0;top:0;width:24px;height:24px;border-radius:50%;border:2px solid var(--k-t2)!important;background:#fff!important;box-sizing:border-box;z-index:1;display:block!important}
html body #vUretim .ur-ct .ct-st li:first-child::before{background:var(--k-t2)!important;box-shadow:inset 0 0 0 4px #fff}
html body #vUretim .ur-ct .ct-st li::after{content:""!important;position:absolute;left:11px;top:26px;bottom:2px;width:2px;background:#D3E4F5!important;display:block!important}
html body #vUretim .ur-ct .ct-st li:last-child::after{display:none!important}
@media (max-width:760px){html body #vUretim .ur-cta{margin-top:48px!important}html body #vUretim .ur-ct>.ct-card{padding:24px!important}html body #vUretim .ur-ct .if-fm-a{flex-direction:column;align-items:stretch}html body #vUretim .ur-ct .if-fm-a .b-pri{justify-content:center}html body #vUretim .ur-ct .if-fm-m,html body #vUretim .ur-ct .if-fm-m.ok{text-align:start;justify-content:flex-start}}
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
 /* Özel üretim: gri fotoğraflı bant kalkar, form kartına başlık ve not */
 const ub=document.querySelector('#vUretim .ur-band');if(ub)ub.remove();
 const cc=document.querySelector('#vUretim .ur-ct>.ct-card');
 if(cc&&!cc.querySelector('.k17-fm-h')){cc.insertAdjacentHTML('afterbegin','<h2 class="k17-fm-h" data-t="k17_fm_h">'+esc2(tr('k17_fm_h'))+'</h2><p class="k17-fm-n" data-t="k17_fm_n">'+esc2(tr('k17_fm_n'))+'</p>');}
 const ta=document.querySelector('#vUretim .ur-ct textarea');if(ta)ta.rows=4;}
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
