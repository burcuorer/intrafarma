# -*- coding: utf-8 -*-
"""Revize 30 (10.12.2026): müşteri geri bildirimi — docs/revize-30-musteri-geri-bildirimi.md
Madde 7: yazı ailesi Poppins (müşterinin öncelikli tercihi; Avenir Next ve Helvetica lisanslı, web'de ücretsiz kullanılamaz).
- Başlık (--f-d) ve metin (--f-b) Poppins; Poppins'te olmayan harfler için yedek IBM Plex Sans.
- Rusça: Poppins'te Kiril yok -> başlık ve metin IBM Plex Sans kalır.
- Arapça: IBM Plex Sans Arabic kalır (değişmedi).
- Etiketlerdeki tek aralıklı yazı (--f-m, IBM Plex Mono) bu adımda değişmedi.
Birebir eşleşme; eşleşmezse durur."""


def _r30(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 30: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def revize30(h):
    P = '"Poppins","IBM Plex Sans",ui-sans-serif,system-ui,sans-serif'
    h = _r30('  --f-d:"Schibsted Grotesk",ui-sans-serif,system-ui,sans-serif;\n  --f-b:"IBM Plex Sans",ui-sans-serif,system-ui,sans-serif;',
             '  --f-d:' + P + ';\n  --f-b:' + P + ';', h)
    h = _r30('html:lang(ru){--f-d:"IBM Plex Sans",ui-sans-serif,system-ui,sans-serif}',
             'html:lang(ru){--f-d:"IBM Plex Sans",ui-sans-serif,system-ui,sans-serif;--f-b:"IBM Plex Sans",ui-sans-serif,system-ui,sans-serif}', h)
    # madde 1 ek (10.12.2026, müşteri: "kutular çok küçük"): render'lar kutuya göre kırpıldı (media/urun/3d),
    # büyük kart doluluğu 78% -> 96%; küçük resimler (94%) aynı kalır
    h = _r30(':root{--urun-doluluk:78%;--urun-doluluk-kucuk:94%}', ':root{--urun-doluluk:96%;--urun-doluluk-kucuk:94%}', h)
    # ürün kartı (Ürünler, Klinik Alan listeleri): 3D render kartın görsel alanını doldurur; render'ın kendi payı yeterli
    k = h.rindex('</style>')
    h = h[:k] + ("\n/* ===== Revize 30 · 3D render kartta büyük ===== */\n"
                 "html body .uc-g .uc-c.uc-c .uc-art.has-u3d .uc-ci.uc-ci.u3d,html body .al-g .al-cards .uc-c.uc-c .uc-art.has-u3d .uc-ci.uc-ci.u3d"
                 "{inset:2px 4px!important;width:calc(100% - 8px)!important;height:calc(100% - 4px)!important}\n") + h[k:]
    # madde 9: klinik alan ve ürün numaraları (01/02/03) kaldırılır. Slayt sayaçları ("01 / 03") ve süreç adımları kalır.
    k = h.rindex('</style>')
    h = h[:k] + ("\n/* ===== Revize 30 madde 9 · klinik alan / ürün numaraları yok ===== */\n"
                 "html body .mg-gi>i,html body .mg-im .mg-no,html body .ua-c .ua-n,html body .hp-l li a>i,html body .uc-t>i{display:none!important}\n"
                 "html body .hp-l li a,html body #urunler .hp-l li a{grid-template-columns:1fr auto!important}\n") + h[k:]
    # madde 13: çift adlı alanlar eşit ağırlıkta tek başlık (Ortopedi ve Travmatoloji / Fizik Tedavi ve Rehabilitasyon vb.).
    # Alan sayısı ve sırası değişmez. Veteriner ve Diğer'deki açıklama satırları (CA2) alt yazı olarak kalır.
    import json as _j30, re as _re30b
    mca = _re30b.search(r'\nconst CA=(\{.*?\});\nconst CA2=(\{.*?\});\n', h)
    if not mca:
        raise SystemExit('REVİZE 30: CA / CA2 verisi bulunamadı')
    CA, CA2 = _j30.loads(mca.group(1)), _j30.loads(mca.group(2))
    ikili = 0
    for L in CA:
        for i in (0, 1, 4):
            s2 = (CA2.get(L) or [''] * 9)[i]
            if s2 and s2 not in CA[L][i]:
                CA[L][i] = CA[L][i] + ' / ' + s2
                CA2[L][i] = ''
                ikili += 1
    if ikili < 3:
        raise SystemExit('REVİZE 30: çift başlık uygulanamadı (%d)' % ikili)
    h = h[:mca.start()] + '\nconst CA=' + _j30.dumps(CA, ensure_ascii=False) + ';\nconst CA2=' + _j30.dumps(CA2, ensure_ascii=False) + ';\n' + h[mca.end():]
    LOG.append('Revize 30: çift başlık %d' % ikili)
    # madde 11: ana sayfa "Her Branşa Özel Çözüm" şeridi. Masaüstünde 3 tam + yarım kart görünür; kart üstü eyebrow'la,
    # altı ilerleme çizgisiyle hizalı; sol sütun yazı ve boşlukları kart yüksekliğine göre küçülür. Kaydırma kodu kart
    # genişliğini ölçtüğü için davranış aynı kalır. <= 1100 px (tek sütun) değişmez.
    k = h.rindex('</style>')
    h = h[:k] + ("\n/* ===== Revize 30 madde 11 · klinik alan şeridi 3,5 kart ===== */\n"
      "@media (min-width:1101px){"
      "html body .hs.ua.k13-ua{--k30w:clamp(220px,calc((100vw - 528px) / 3.5),340px);--k30h:max(360px,calc(var(--k30w) * 1.38))}"
      "html body .ua .k13-strip .ua-c{flex:0 0 var(--k30w)!important;width:var(--k30w)!important;height:var(--k30h)!important;border-radius:18px}"
      "html body .k13-ua .k13-ua-l{height:var(--k30h)}"
      "html body .k13-ua .eyebrow{margin-bottom:10px}"
      "html body .k13-ua .k13-h2{font-size:30px!important;line-height:1.08!important;margin-bottom:10px}"
      "html body .k13-ua .k13-ua-p{font-size:14px;line-height:1.5;margin-bottom:12px}"
      "html body .k13-ua .k13-chips{gap:5px;margin-bottom:12px}"
      "html body .k13-ua .k13-chips .k13-chip{font-size:11.5px!important;padding:5px 10px!important}"
      "html body .k13-ua .k13-all{font-size:14px}"
      "html body .k13-ua .k13-ar{width:42px!important;height:42px!important}"
      "html body .k13-ua .k13-prog{margin-top:10px}"
      "html body .ua .k13-strip .ua-c .ua-x{left:14px!important;right:14px!important;bottom:14px!important;gap:8px!important}"
      "html body .hs.ua.k13-ua .k13-strip .ua-c.ua-c .ua-tt b{font-size:14px!important;line-height:1.22!important}"
      "html body .ua .k13-strip .ua-c .ua-i,html body .ua .k13-strip .ua-c .ua-x>i{width:28px!important;height:28px!important}"
      "html body .ua .k13-strip .ua-c .ua-i{padding:5px!important}"
      "}\n") + h[k:]
    # madde 12: Klinik Alanlar sayfası. Baştaki hero görseli kalkar; başlık kısa bir bant olur ve 9 alan ilk ekrana sığar.
    k = h.rindex('</style>')
    S = 'html body #vUzmanlik>.pg.k17-hero.k17-hero'
    h = h[:k] + ("\n/* ===== Revize 30 madde 12 · Klinik Alanlar: hero görseli yok, alanlar ilk ekranda ===== */\n"
      + S + " :is(.k17-m,.pg-vid)," + S + ".k17-sade::after," + S + "::before{display:none!important}"
      + S + "{min-height:0!important;height:auto!important;background:var(--k-bg,#f5f8fb)!important;padding:calc(var(--hdr,72px) + 22px) 0 6px!important}"
      + S + " .pg-in{padding-top:0!important;padding-bottom:0!important;min-height:0!important}"
      + S + " .eyebrow{display:none!important}"
      + S + " h1{font-size:clamp(28px,2.6vw,36px)!important;line-height:1.1!important;margin:6px 0 4px!important}"
      + S + " .pg-in>p:not(.eyebrow){font-size:15px!important;line-height:1.5!important;margin:0!important;max-width:720px!important}"
      "html body #vUzmanlik>.hs.uz{padding-top:18px!important}"
      "@media (min-width:1101px){html body #vUzmanlik #uzG.uz-g{row-gap:18px!important}"
      "html body #vUzmanlik #uzG.uz-g .ua-c.ua-c{height:auto!important}"
      "html body #vUzmanlik #uzG.uz-g{margin-top:0!important;padding-top:0!important}"
      "html:not([data-page=home]) body #vUzmanlik#vUzmanlik>section.hs.hs.hs.uz.uz{padding-top:18px!important}"
      "html body #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c::after{aspect-ratio:auto!important;height:clamp(118px,calc((100vh - 486px) / 2),180px)!important}"
      "html body #vUzmanlik #uzG.uz-g .ua-c.ua-c>img{aspect-ratio:auto!important;height:clamp(118px,calc((100vh - 486px) / 2),180px)!important;object-fit:cover!important}}\n") + h[k:]
    # madde 5: Markanıza Özel Üretim hero görseli yenilendi (aynı dosya adı, media/genis/ozel-uretim-hero.webp);
    # nesneler sağ altta olduğu için odak noktası aşağı alınır
    h = _r30("uretim:{i:'genis/ozel-uretim-hero.webp',fp:'78% 50%'}", "uretim:{i:'genis/ozel-uretim-hero.webp',fp:'74% 64%'}", h)
    # madde 6: "Bizim uzmanlığımız, sizin markanız" bölümünde üç premium kit (ArthroPlus, Regenflex Kit, PlusFlex; hiçbiri diğerinin önünü kapatmaz)
    h = _r30('<figure class="k16-pl-f"><img src="{{BASE}}media/genis/portfolio-regenflex-studio.webp" alt=""',
             '<figure class="k16-pl-f"><img src="{{BASE}}media/genis/premium-kitler.webp" alt="ArthroPlus Kit, Regenflex Kit ve PlusFlex Kit"', h)
    # tuval üzerindeki yazılar (hücre etiketleri) aynı aileyi kullanır
    h = _r30("const FD='\"Schibsted Grotesk\", Arial, sans-serif'", "const FD='\"Poppins\", Arial, sans-serif'", h)
    # Poppins geniş bir aile: eski başlık yazısı için verilen sıkı harf aralıkları yarıdan fazla açılır
    import re as _re30
    ESLE = {'-.035em': '-.012em', '-.03em': '-.01em', '-.025em': '-.008em', '-.02em': '-.006em', '-.01em': '-.003em'}
    n = [0]
    def _ls(m):
        n[0] += 1
        return 'letter-spacing:' + ESLE[m.group(1)]
    h = _re30.sub(r'letter-spacing:\s*(-\.035em|-\.03em|-\.025em|-\.02em|-\.01em)\b', _ls, h)
    if n[0] < 20:
        raise SystemExit('REVİZE 30: harf aralığı beklenenden az (%d)' % n[0])
    LOG.append('Revize 30: yazı ailesi Poppins, harf aralığı %d yerde açıldı' % n[0])
    return h
