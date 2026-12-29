# -*- coding: utf-8 -*-
"""Revize 94 (29.12.2026): firmanın 29 Aralık cevapları ve küçük düzeltmeler (KOMUT-revize-94.md).
 1 broşürü olmayan üründe düğme talep formunu açar · 2 telefonda menü satırları en az 48 px · 3 Biyodekontaminasyon yazımı
 4 Veteriner Hekimlik metni sadeleşti · 5 iş ortağı adları logodaki gibi, renkli TissYou logosu · 6 talepler pazarlama ekibine
Eski deneme sayfası intrafarma.html ayrıca silinir. Yalnız Türkçe değişir (CEVIRI-BEKLEYENLER.md)."""
import json as _json94


def _r94(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 94: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


CSS94 = r"""
/* ===== Revize 94 ===== */
a.k36-bro{text-decoration:none;box-sizing:border-box}
@media (max-width:760px){html body .k36-cta .k36-bro{line-height:1.25;padding-block:10px;text-align:start}}
/* madde 2 · telefon menüsü: dokunma alanları */
@media (max-width:1100px){
 html body .site.nav-open .site-top .nv-m a.mg-l.mg-l,
 html body .site.nav-open .site-top .nv-m a.mg-h.mg-h{min-height:48px!important;box-sizing:border-box!important}
 html body .site.nav-open .site-top .nv-m .mg-gl>li>a.mg-gi.mg-gi.mg-gi{min-height:48px!important}
 html body .site.nav-open .site-top #nvUa .mg-gl>li>a.mg-gi.mg-gi.mg-gi.mg-gi{min-height:48px!important;box-sizing:border-box!important}
 html body .site.nav-open .site-top .nv-m .mg-sbt.mg-sbt{width:48px;height:48px;border:0!important;border-radius:50%!important;background:none!important}
 html body .site.nav-open .site-top .nv-m .mg-sbt.mg-sbt:focus-visible{outline:2px solid #1E5AA8;outline-offset:-4px}
 html body .site.nav-open .site-top .nv-m .mg-sub.mg-sub a{min-height:46px!important;display:flex!important;align-items:center}
 html body .site.nav-open .site-top .nv .nv-tg.nv-tg{width:52px!important}
 html body .site.nav-open .site-top .nv-m a.mg-all.mg-all{min-height:48px!important}
 html body .site.nav-open .site-top .lsw-m.lsw-m{gap:4px!important}
 html body .site.nav-open .site-top .lsw-m.lsw-m button{flex:1 1 0!important;min-width:0!important;width:auto!important;height:44px!important;min-height:44px!important}
 html body .site.nav-open .site-top .nv-m a.mg-h.mg-h{border:0!important;padding-inline-start:0!important}
 html body .site-top .nv-burger.nv-burger{min-height:44px!important}
}
/* telefonda koyu görselin üstündeki alt başlık (Köpek, Kedi ve At Ortopedisi) başlıkla aynı renk */
html body #site #vAlan #alH .al-h2.al-h2{color:inherit!important}
"""


def revize94(h):
    tr = {
        # 3 · tek yazım: Biyodekontaminasyon
        'k58_bd_h': 'Biyodekontaminasyon Sistemleri',
        'k58_bd_ohp': 'Hidroksil radikallerinin (•OH) oksidatif özelliklerinden yararlanan bu teknoloji, çevresel mikrobiyal yükün azaltılmasına yönelik geliştirilmiş bir biyodekontaminasyon yaklaşımıdır. Geleneksel filtrasyon yöntemlerinden farklı olarak, oksidatif reaksiyon mekanizmasını temel alan bir çalışma prensibine sahiptir.',
        'k81_fark_nuvohla': 'Hava ve yüzey biyodekontaminasyonu sağlayan, ayarlanabilir çalışma modlarına sahip, klinik, ofis ve kişisel yaşam alanlarına yönelik cihazdır.',
        'k81_fark_nuvohla_lift': 'Aynı biyodekontaminasyon teknolojisini kullanan, asansörler ve yoğun insan trafiğine sahip ortak alanlarda kullanıcı müdahalesi olmadan çalışmak üzere tasarlanmış cihazdır.',
        # 4
        'al_p7': 'Eklem sağlığı ile kas ve iskelet sistemi fonksiyonlarına odaklanan, veteriner hekimliğe özel ürünler.',
        # 6 · bütün talepler aynı adrese gider; ürün, bilgi ve belge talepleriyle pazarlama ekibi ilgilenir
        'ct_sp': 'Ürün, bilgi ve doküman talepleriniz pazarlama ekibimize iletilir.',
        'm_body': 'Talebiniz pazarlama ekibimize iletilir; kullanım kılavuzu ve teknik dosyaları e-posta adresinize gönderiyoruz.',
        'fq_a3': 'Sağlık profesyonelleri alanına girip “Bilgi talebi” formunu doldurmanız yeterlidir. Talebiniz pazarlama ekibimize iletilir ve en kısa sürede sizinle iletişime geçilir. Klinik eğitimler ve atölye çalışmaları için aynı formu kullanabilirsiniz.',
        'ur_sp': 'Başvurunuz doğrudan ekibimize iletilir.',
    }
    yeni = {'k94_bro': 'Broşür hazırlanıyor, talep edin', 'k94_bro_pre': 'Broşür talebi: {n}'}

    # 1 · dosyası olan üründe düğme aynen kalır; olmayan üründe talep formuna gider (broşür panelden eklenince kendiliğinden döner)
    h = _r94("""+'<button type="button" class="k36-bro"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7.5 10.5 12 15l4.5-4.5M5 19.5h14"/></svg><span>'+esc2(tr('k36_bro'))+'</span></button></div>');""",
             """+((p.docs||[]).some(d=>d&&+d.ty===2&&d.url)?'<button type="button" class="k36-bro"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7.5 10.5 12 15l4.5-4.5M5 19.5h14"/></svg><span>'+esc2(tr('k36_bro'))+'</span></button>'
   :'<a class="k36-bro k94-t" href="'+esc2((U=>U+(U.includes('?')?'&':'?'))((window.IF_URLS&&IF_URLS.iletisim)||'iletisim.html')+'urun='+encodeURIComponent(p.n)+'&konu=brosur#form')+'"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16v12H4zM4.500 6.500 12 13l7.500-6.500"/></svg><span>'+esc2(tr('k94_bro'))+'</span></a>')+'</div>');""", h)
    h = _r94("const bro=info.querySelector('.k36-bro');", "const bro=info.querySelector('button.k36-bro');", h)
    h = _r94("t.value=(T0.k36_num_pre||'Bilgi talebi: {n}')",
             "t.value=(new URLSearchParams(location.search).get('konu')==='brosur'?T0.k94_bro_pre||'Broşür talebi: {n}':T0.k36_num_pre||'Bilgi talebi: {n}')", h)
    # 3 · ürün grubu adı (Türkçe liste)
    h = _r94('"Bio-Dekontaminasyon Sistemleri"', '"Biyodekontaminasyon Sistemleri"', h)
    # 5 · adlar logodaki gibi (dosya adları değişmez)
    for a, b in (('"ERL Group"', '"ERL Grup"'), ('"Vida Srl"', '"Vida Pharma"'), ('"Biosan"', '"BiosanBio"'), ('"Tissyou"', '"TissYou"'),
                 ('"Airtecnics Air Curtains"', '"Airtècnics"'), ('"Seawon"', '"Seawon Meditech"'), ('"STR Biyoteknoloji"', '"STR Biyoteknolojileri"')):
        h = _r94(a, b, h)

    i = h.rindex('</style>')
    h = h[:i] + CSS94 + h[i:]
    k = h.index('const IF=window.IF=')
    return h[:k] + ('/* ===== Revize 94 (29.12.2026) ===== */\n'
                    'Object.assign(T.tr,' + _json94.dumps(tr, ensure_ascii=False) + ');\n'
                    'for(const l of Object.keys(T))Object.assign(T[l],' + _json94.dumps(yeni, ensure_ascii=False) + ');\n') + h[k:]
