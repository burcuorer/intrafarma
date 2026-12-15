# -*- coding: utf-8 -*-
"""Revize 34 (15.12.2026): tasarım düzeltmeleri — satır aralığı, hero üst boşluğu, üst menü ölçüsü, mega menüler,
kalite bandı, Klinik Alanlar kartları, yeni premium kit videosu. Hücre/eksozom animasyonuna dokunulmaz; Pro alanı
(html.stage-full) bu kuralların dışında. Birebir eşleşme; eşleşmezse durur."""
import json as _j34


def _r34(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 34: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css34(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


L34 = ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')
K34 = {}


def _k(key, *vals):
    if len(vals) != len(L34):
        raise SystemExit('REVİZE 34: %s için 7 dil gerekli' % key)
    K34[key] = dict(zip(L34, vals))


# ---- madde 1: satır aralığı. Poppins'te İ/Ü/Ğ noktaları üst satıra değiyordu.
# Büyük başlıklar (masaüstünde 40 px ve üstü) 1.18; 18–36 px başlıklar ve kart başlıkları 1.25; gövde metni değişmez.
# Başlığın içindeki parçalar (span/em/b, kelime animasyonu) başlığın oranını alır. Hücre bölümü ve Pro alanı hariç.
_BIG34 = 'h1,h2,.big,.k12-h2,.k13-h2'
_MID34 = ('h3,h4,h5,.k12-n,.k15-gl b,.st-g b,.kb-tx b,.kb-sl,.uc-c b,.mg-tx,.k32-qx b,.k12-ce b,.k12-val-g h3,'
          '.ua-c b,.ua-c h3,.hp-l b,figcaption b')
_CSS1 = '''
/* Revize 34 madde 1: satır aralığı (Poppins aksanları üst satıra değmesin) */
html:not(.stage-full) body :is(%(big)s):not(#hucre *):not(.k17-hd h2){line-height:1.18!important}
html:not(.stage-full) body :is(%(big)s):not(#hucre *) :is(span,em,b,i,strong,a){line-height:inherit!important}
html:not(.stage-full) body :is(%(mid)s):not(#hucre *):not(.k15-f figcaption b):not(ol.hk-steps h3):not(ol.k12-steps h3){line-height:1.25!important}
@media (max-width:767px){html:not(.stage-full) body :is(%(big)s):not(#hucre *):not(.k17-hd h2){line-height:1.25!important}}
/* Arapça ve Kiril: aksan/harf yüksekliği daha fazla */
html[lang="ar"]:not(.stage-full) body :is(%(big)s):not(#hucre *):not(.k17-hd h2){line-height:1.35!important}
html[lang="ru"]:not(.stage-full) body :is(%(big)s):not(#hucre *):not(.k17-hd h2){line-height:1.2!important}
''' % {'big': _BIG34, 'mid': _MID34}


# ---- madde 3: üst menü — yazı 16 px (600), logo ~168×40, şerit 92 px. Sığmazsa sıra (JS html.nv-c1…c5 aynı):
# c1 boşluk → c2 "Pro" kısaltması → c3 ok işaretleri gizli → c4 yazı 15 px, logo 36 → c5 yazı 14 px, logo 32. Mobil menü (≤1100) değişmez.
_P34 = 'html.nv-c%d:root body .site-top .pub-nav .nv-t,html.nv-c%d:root body .site-top .pub-nav>a.nv-ct'
_CSS3 = """
/* Revize 34 madde 3: üst menü büyür — yazı 16 px, logo 40 px, şerit 92 px */
@media (min-width:1101px){
 html:root{--hdr:92px}
 html body .site-top .pub-nav .nv-t,html body .site-top .pub-nav>a.nv-ct{font-size:16px!important;font-weight:600!important;-webkit-text-stroke:0}
 html body .site-top>.logo-a .logo{height:40px!important;width:auto!important;transform:none}
 html body .site-top.scrolled>.logo-a .logo{height:34px!important}
 %(c1)s,%(c2)s,%(c3)s{font-size:16px!important}
 html.nv-c2:root body .site-top>.hcp{font-size:0!important;padding:0 18px!important;min-width:0}
 html.nv-c2:root body .site-top>.hcp::after{content:"Pro"!important;position:static!important;inset:auto!important;width:auto!important;height:auto!important;background:none!important;box-shadow:none!important;border:0!important;opacity:1!important;transform:none!important;color:inherit;font:600 15px/1 var(--f-b)}
 html.nv-c3:root body .site-top .nv-t::after{display:none!important}
 html.nv-c3:root body .site-top .nv-t{gap:0!important}
 %(c4)s{font-size:15px!important}
 html.nv-c4:root body .site-top>.logo-a .logo{height:36px!important}
 %(c5)s{font-size:14px!important}
 html.nv-c5:root body .site-top>.logo-a .logo{height:32px!important}
}
""" % {'c1': _P34 % (1, 1), 'c2': _P34 % (2, 2), 'c3': _P34 % (3, 3), 'c4': _P34 % (4, 4), 'c5': _P34 % (5, 5)}


# ---- madde 2: hero — metin menünün 104 px altından başlar (96–112 aralığı; hero Revize 33 ile ekran boyunda olduğu için üstten hizalı), oklarla çakışmaz (tüm slaytlar, premium dahil).
# Kısa ekranda (ör. 1280×600) metin kesilmesin diye hero en az 740 px; alt 112 px oklar/noktalar için boş.
_CSS2 = """
/* Revize 34 madde 2: hero üst boşluğu */
@media (min-width:768px){
 html body #vHome #vh.vh{align-items:flex-start!important;padding-top:calc(var(--hdr) + 104px)!important;padding-bottom:112px!important;min-height:740px!important;box-sizing:border-box!important}
 html body #vHome #vh .vh-copy.k18-c{margin-top:0!important;margin-bottom:0!important;align-self:flex-start!important}
}
"""


# ---- madde 4: mega menüler ~340 px (Bilimsel Platform ölçüsü), hiçbiri 60vh'ı geçmez.
# Klinik Alanlar: 9 başlık iki sütun (5 + 4); 3 kart basık görsel (3:2, ~140 px), tek satır kısa ad + kısa açıklama;
# "Tüm Klinik Alanlar" panelin sağ üstünde. Ürünler: kart görselleri 3:2, "Tümünü Görüntüle" sağ üstte.
_CSS4 = """
/* Revize 34 madde 4: mega menüler kısa */
@media (min-width:1101px){
 html body .site-top .nv-m{max-height:60vh!important;box-sizing:border-box!important;overflow-y:auto!important;overscroll-behavior:contain}
 html body .site-top :is(#mg-uzmanlik,#mg-urunler) .mg-in{position:relative!important}
 html body .site-top :is(#mg-uzmanlik,#mg-urunler) .mg-all{position:absolute!important;top:-4px!important;inset-inline-end:0!important;margin:0!important}
 /* Klinik Alanlar */
 html body .site-top #nvUa{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,580px)!important;gap:28px!important;align-items:start}
 html body .site-top #nvUa .mg-gl{display:block!important;column-count:2!important;column-gap:16px!important;margin:0!important;padding:0!important}
 html body .site-top #nvUa .mg-gl>li{break-inside:avoid;margin:0 0 2px!important}
 html body .site-top #nvUa .mg-gl>li:nth-child(6){break-before:column}
 html body .site-top #nvUa .mg-gi{padding:4px 8px!important;min-height:0!important;font-size:14px!important;line-height:1.28!important;align-items:flex-start!important}
 html body .site-top #mg-uzmanlik.nv-m{padding-top:24px!important;padding-bottom:18px!important}
 html body .site-top #nvUa .mg-gi i{flex:none}
 html body .site-top #nvUa .mg-pkg{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:14px!important}
 html body .site-top :is(#nvUa,#nvHp) .mg-c{padding:8px 8px 0!important;height:auto!important}
 html body .site-top :is(#nvUa,#nvHp) .mg-c .mg-im{width:100%!important;height:auto!important;aspect-ratio:3/2!important;max-height:140px}
 html body .site-top :is(#nvUa,#nvHp) .mg-c .mg-im img{width:100%!important;height:100%!important;object-fit:cover}
 html body .site-top #nvHp .mg-c .mg-im img{object-fit:contain!important}
 html body .site-top :is(#nvUa,#nvHp) .mg-tx{padding:10px 4px 12px!important;min-height:0!important}
 html body .site-top #nvUa .mg-tx b{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:15px!important;line-height:1.25!important}
 html body .site-top #nvUa .mg-tx small{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:2px}
 /* Ürünler */
 html body .site-top #nvHp .mg-gi{padding-block:5px!important}
}
"""


# ---- madde 5: kalite bandı (ana sayfa #kalite-belgeler ve Kurumsal Kaliteye Bağlılık aynı stil) — dolu turkuaz rozet,
# lacivert yazı; kart zemini bir ton açık; görünür olunca kartlar 120 ms arayla süzülür, rozet mühür gibi oturur, tek parlama.
_CSS5 = """
/* Revize 34 madde 5: kalite bandı — rozet, kart, giriş animasyonu */
html body :is(#vHome .k32-qc,#vHakkimizda .k31-cert3 .k12-ce){background:rgba(255,255,255,.08)!important;border:1px solid rgba(143,220,224,.5)!important}
html body :is(#vHome .k32-qr,#vHakkimizda .k31-cert3 .k12-cr){position:relative;overflow:hidden;background:#4CBDB4!important;color:#12365F!important;border:0!important;font-weight:700!important;box-shadow:0 0 0 3px rgba(76,189,180,.18)}
html body :is(#vHome .k32-qr,#vHakkimizda .k31-cert3 .k12-cr)::after{content:"";position:absolute;inset:-20% auto -20% -60%;width:45%;background:linear-gradient(100deg,rgba(255,255,255,0),rgba(255,255,255,.75),rgba(255,255,255,0));transform:skewX(-18deg);opacity:0;pointer-events:none}
@media (prefers-reduced-motion:no-preference){
 html body .k34-q :is(.k32-qc,.k12-ce){opacity:0;transform:translate(-14px,14px)}
 html[dir=rtl] body .k34-q :is(.k32-qc,.k12-ce){transform:translate(14px,14px)}
 html body .k34-q :is(.k32-qr,.k12-cr){transform:scale(.55);opacity:0}
 html body .k34-q.k34-in :is(.k32-qc,.k12-ce){opacity:1;transform:none;transition:opacity .55s ease,transform .6s cubic-bezier(.2,.7,.2,1);transition-delay:calc(var(--q,0) * 120ms)}
 html body .k34-q.k34-in :is(.k32-qr,.k12-cr){animation:k34Muhur .55s cubic-bezier(.3,1.4,.5,1) both;animation-delay:calc(var(--q,0) * 120ms + 220ms)}
 html body .k34-q.k34-in :is(.k32-qr,.k12-cr)::after{animation:k34Parla .9s ease-out 1 both;animation-delay:calc(var(--q,0) * 120ms + 700ms)}
}
@keyframes k34Muhur{0%{transform:scale(.55);opacity:0}70%{transform:scale(1.08);opacity:1}100%{transform:scale(1);opacity:1}}
@keyframes k34Parla{0%{left:-60%;opacity:0}15%{opacity:1}100%{left:130%;opacity:0}}
"""
_JS5 = ("\n/* Revize 34 madde 5: kalite bandı — görünür olunca bir kez oynar (sonsuz döngü yok; hareket azaltmada CSS kapalı) */\n"
        "{const G=[...document.querySelectorAll('#vHome #qlG,#vHakkimizda .k31-cert3')];if(G.length&&'IntersectionObserver' in window){"
        "G.forEach(g=>{[...g.children].forEach((c,i)=>c.style.setProperty('--q',i));g.classList.add('k34-q');});"
        "const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('k34-in');o.unobserve(e.target);}}),{threshold:.35});"
        "G.forEach(g=>o.observe(g));}}\n")


# ---- madde 6: Klinik Alanlar sayfası kartları + "Test sürümü" etiketi
_CSS6 = """
/* Revize 34 madde 6: Klinik Alanlar kartları — yumuşak lacivert gölge + 1 px açık kenar, hover'da hafif yükselme; eşit yükseklik, başlık en çok 3 satır */
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c{box-sizing:border-box;border:1px solid rgba(18,54,95,.09)!important;box-shadow:0 10px 30px rgba(18,54,95,.10)!important;transition:transform .35s cubic-bezier(.2,.7,.2,1),box-shadow .35s ease!important}
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c:hover,html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c:focus-visible{transform:translateY(-5px)!important;box-shadow:0 18px 42px rgba(18,54,95,.17)!important}
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c .ua-tt{min-height:calc(3 * 1.25 * 15.5px + 6px);align-self:flex-start}
html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c .ua-tt b{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3;overflow:hidden;line-height:1.25!important}
@media (prefers-reduced-motion:reduce){html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c:hover{transform:none!important}}
/* "Test sürümü" etiketi: küçük, sağ altta, yukarı ok düğmesinin solunda (çakışmaz); RTL'de ayna */
html body #draftChip.draft-chip{left:auto!important;right:84px!important;bottom:22px!important;transform:none!important;padding:5px 11px!important;font-size:11px!important;opacity:.8;max-width:min(300px,calc(100vw - 110px))}
html[dir=rtl] body #draftChip.draft-chip{right:auto!important;left:84px!important}
@media (max-width:640px){
 html body #draftChip.draft-chip{right:68px!important;bottom:calc(99px + env(safe-area-inset-bottom,0px))!important;padding:5px 9px!important;font-size:0!important}
 html[dir=rtl] body #draftChip.draft-chip{right:auto!important;left:68px!important}
 html body #draftChip.draft-chip.dc-hide{transform:translateY(8px)!important}
}
"""


def revize34(h):
    h = _css34(h, _CSS1)
    h = _css34(h, _CSS3)
    h = _css34(h, _CSS2)
    h = _css34(h, _CSS4)
    h = _css34(h, _CSS5)
    h = _css34(h, _CSS6)
    h = _r34("if(!window.IFU||IFU.page==='home')go(RM?1:0);", "if(!window.IFU||IFU.page==='home')go(RM?1:0);" + _JS5, h)
    h = _r34('<h2 id="qlH"><span data-t="ql_h1"></span><br><em data-t="ql_h2"></em></h2>', '<h2 id="qlH" data-t="k12_cert_h"></h2>', h)
    # Klinik Alanlar mega menü kartı: tek satır kısa ad (TR'de ana sayfa çipleriyle aynı kısa adlar; diğer dillerde ilk bölüm)
    h = _r34("t.firstChild.textContent=CA[i];const k='k15_alt_'",
             "{const sk='k13_s'+i,sv=L==='tr'?tr(sk):'';t.firstChild.textContent=sv&&sv!==sk?sv:String(CA[i]).split(/\\s[\\/&]\\s/)[0];}const k='k15_alt_'", h)
    return h
