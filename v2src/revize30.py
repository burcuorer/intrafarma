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
