# -*- coding: utf-8 -*-
"""Revize 32 (15.12.2026): müşteri cevapları — üst menü P1 + B, Kurumsal metinleri, Vizyon/Misyon, Değerler,
Kalite bandı, SSS cevabı, ana sayfa danışman hekim kartı. Birebir eşleşme; eşleşmezse durur.
Metinler 7 dilde K32 sözlüğünde (TR müşteriden; diğer diller taslak çeviri, docs/revize-31-ceviriler.md "Revize 32")."""
import json as _j32


def _r32(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 32: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css32(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


L32 = ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')
K32 = {}


def _k(key, *vals):
    if len(vals) != len(L32):
        raise SystemExit('REVİZE 32: %s için 7 dil gerekli' % key)
    K32[key] = dict(zip(L32, vals))


# ---- madde 2: Kurumsal sayfa başı metni (başlık ve düğme Revize 31'de)
_k('hk_lede',
   'Kas-iskelet sisteminden üreme sağlığına, göğüs hastalıklarından oftalmolojiye kadar geniş bir uzmanlık yelpazesinde bilimsel yenilikleri klinik uygulamalarla buluşturuyoruz.',
   'From the musculoskeletal system to reproductive health, from pulmonology to ophthalmology, we bring scientific innovation together with clinical practice across a broad range of specialties.',
   'من الجهاز العضلي الهيكلي إلى الصحة الإنجابية، ومن أمراض الصدر إلى طب العيون، نجمع بين الابتكارات العلمية والتطبيقات السريرية في طيف واسع من التخصصات.',
   'Dal sistema muscolo-scheletrico alla salute riproduttiva, dalla pneumologia all’oftalmologia, uniamo l’innovazione scientifica alla pratica clinica in un’ampia gamma di specialità.',
   'От опорно-двигательного аппарата до репродуктивного здоровья, от пульмонологии до офтальмологии — мы соединяем научные инновации с клинической практикой в широком спектре специальностей.',
   'Del sistema musculoesquelético a la salud reproductiva, de la neumología a la oftalmología, unimos la innovación científica con la práctica clínica en un amplio abanico de especialidades.',
   'Du système musculosquelettique à la santé reproductive, de la pneumologie à l’ophtalmologie, nous associons l’innovation scientifique à la pratique clinique dans un large éventail de spécialités.')


# ---- madde 3: Biz Kimiz metni ("üretici değil" cümlesi ve "[Kuruluş hikâyesi …]" notu kalkar)
_k('hk_pos_p',
   '2011 yılından bu yana rejeneratif tıp ve sağlık teknolojileri alanında faaliyet gösteren İntrafarma; uluslararası iş birlikleri, yenilikçi ürün portföyü ve markalara özel üretim çözümleriyle bilimsel gelişmeleri sağlık sektörüne kazandırmaktadır.',
   'Active in regenerative medicine and health technologies since 2011, Intrafarma brings scientific advances to the healthcare sector through international partnerships, an innovative product portfolio and private-label manufacturing solutions.',
   'تعمل إنترافارما منذ عام 2011 في مجال الطب التجديدي وتقنيات الرعاية الصحية، وتنقل التطورات العلمية إلى قطاع الرعاية الصحية من خلال شراكات دولية ومحفظة منتجات مبتكرة وحلول تصنيع خاصة بالعلامات التجارية.',
   'Attiva dal 2011 nella medicina rigenerativa e nelle tecnologie sanitarie, Intrafarma porta i progressi scientifici nel settore sanitario attraverso collaborazioni internazionali, un portafoglio di prodotti innovativi e soluzioni di produzione per conto terzi.',
   'Работая с 2011 года в области регенеративной медицины и медицинских технологий, Intrafarma внедряет научные достижения в здравоохранение благодаря международному сотрудничеству, инновационному портфелю продуктов и контрактному производству под марками партнёров.',
   'Activa desde 2011 en medicina regenerativa y tecnologías sanitarias, Intrafarma acerca los avances científicos al sector sanitario mediante colaboraciones internacionales, una cartera de productos innovadora y soluciones de fabricación para marcas propias.',
   'Active depuis 2011 dans la médecine régénérative et les technologies de santé, Intrafarma met les avancées scientifiques au service du secteur de la santé grâce à des partenariats internationaux, un portefeuille de produits innovants et des solutions de fabrication sous marque propre.')


def revize32(h):
    # madde 1: üst menü — müşteri seçimi P1 (Ferah) + ana sayfada B (düz beyaz şerit, silinme yok, 1 px alt çizgi).
    # Logo her zaman renkli; menü slayta göre renk değiştirmez; videolar --hdr'nin hemen altından başlar (mevcut kural).
    h = _css32(h, '''
/* ===== Revize 32 madde 1: üst menü beyaz (P1 Ferah + B) ===== */
@media (min-width:1101px){html:root{--hdr:84px}}
html body .site-top,html body .site-top.scrolled{background:#fff!important;box-shadow:0 1px 0 rgba(18,54,95,.10)!important}
html body .site-top.scrolled{box-shadow:0 1px 0 rgba(18,54,95,.08),0 8px 24px rgba(18,54,95,.06)!important}
html body .site.nav-open .site-top::before{background:#fff!important;border-bottom-color:rgba(18,54,95,.10)!important}
/* logo: sekme yok, şeridin dikey ortasında, 1 px yukarı */
html body .site-top>.logo-a,html body .site-top.scrolled>.logo-a{align-self:center!important;height:auto!important;padding:0!important;background:transparent!important;border-radius:0!important;box-shadow:none!important}
html body .site-top>.logo-a .logo{height:32px!important;transform:translateY(-1px)}
html body .site-top.scrolled>.logo-a .logo{height:28px!important}
@media (max-width:1100px){html body .site-top>.logo-a .logo{height:28px!important}}
/* yazılar ve düğmeler lacivert */
html body .site-top .pub-nav .nv-t,html body .site-top .pub-nav>a.nv-a,html body .site-top .nv-tg{color:#12365F!important}
html body .site-top .pub-nav .nv-t:hover,html body .site-top .nv:hover>.nv-t,html body .site-top .nv.open>.nv-t,html body .site-top .nv:focus-within>.nv-t,html body .site-top .nv-tg:hover,html body .site-top .nv.open>.nv-tg{color:var(--k-a)!important}
html body .site-top .nv.cur .nv-t{box-shadow:inset 0 -2px 0 var(--k-aq)!important}
html body .site-top .lsw-cur,html body .site-top .nv-srch,html body .site-top .nv-burger{background:transparent!important;border-color:rgba(18,54,95,.25)!important;color:#12365F!important}
html body .site-top .lsw.open .lsw-cur,html body .site-top .lsw-cur:hover,html body .site-top .nv-srch:hover,html body .site-top .nv-srch:focus-visible,html body .site-top .nv-burger:hover{background:var(--k-ice)!important;border-color:rgba(18,54,95,.35)!important;color:#12365F!important}
html body .site.nav-open .site-top .nv-burger{background:#12365F!important;border-color:#12365F!important;color:#fff!important}
html body .site-top>.hcp,html body .site-top .hcp.lg{background:#12365F!important;color:#fff!important;border:1px solid #12365F!important;box-shadow:none!important}
html body .site-top>.hcp::before{display:none!important}
html body .site-top>.hcp:hover,html body .site-top>.hcp:focus-visible{background:var(--k-a)!important;border-color:var(--k-a)!important;color:#fff!important}
html body .site-top .pub-nav>a.nv-ct{color:#12365F!important;border-color:rgba(18,54,95,.3)!important}
html body .site-top .pub-nav>a.nv-ct:hover,html body .site-top .pub-nav>a.nv-ct.cur{background:#12365F!important;border-color:#12365F!important;color:#fff!important}
''')
    # madde 3: Biz Kimiz — tek paragraf; yer tutucu not kalkar
    h = _r32('<p class="k12-p" data-t="hk_pos_p"></p><p class="k12-p2" data-t="k12_biz_p2"></p>', '<p class="k12-p" data-t="hk_pos_p"></p>', h)
    # metinler: Revize 31'den sonra, 7 dil
    by_lang = {l: {k: v[l] for k, v in K32.items()} for l in L32}
    h = _r32('const IF=window.IF=', 'for(const [l,o] of Object.entries(%s))Object.assign(T[l]=T[l]||{},o);\nconst IF=window.IF=' % _j32.dumps(by_lang, ensure_ascii=False), h)
    return h
