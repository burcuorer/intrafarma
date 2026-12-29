# -*- coding: utf-8 -*-
"""Revize 95 (29.12.2026): genel taramada bulunanlar (KOMUT-revize-95.md).
 1 Duyurular boşken firmanın metni · 2 İletişim'deki Kongre ve Etkinlikler kartının görseli, Duyurular kartı aynı düzende
 3 klinik alan sayfalarındaki iki sorunun cevabı. Yalnız Türkçe değişir (CEVIRI-BEKLEYENLER.md)."""
import json as _json95


def _r95(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 95: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


CSS95 = r"""
/* ===== Revize 95 ===== */
/* etkinlik kartı doluyken yanındaki boş kart da aynı düzende (görsel alanı üstte) */
@media (min-width:761px){
 html body .k24-g:has(.k24-on) .k24-c:not(.k24-on){flex-direction:column;align-items:stretch}
 html body .k24-g:has(.k24-on) .k24-c:not(.k24-on) .k24-im{width:auto;aspect-ratio:16/10;margin:0;border-radius:0}
 html body .k24-g:has(.k24-on) .k24-c:not(.k24-on) .k24-ic{width:64px;height:64px}
}
"""


def revize95(h):
    tr = {
        'dy_soon': 'Şu anda güncel bir duyuru bulunmamaktadır. Yeni gelişmeler için bizi takipte kalın.',
        'k56_dy_p': 'Şu anda güncel bir duyuru bulunmamaktadır.',
    }
    # 2 · etkinlik görseli gizli sayfada henüz yüklenmediği için adresi boştu
    h = _r95("if(g){const i=document.createElement('img');i.src=g.currentSrc||g.src;",
             "const gs=g&&(g.currentSrc||g.getAttribute('src')||g.dataset.k80s);if(gs){const i=document.createElement('img');i.src=gs;", h)
    # 3 · klinik alan sayfaları: her soru kendi cevabına bağlı
    a = h.index('aria-labelledby="alFqH"')
    b = h.index('</section>', a)
    s = h[a:b]
    for n in (1, 4):
        s = _r95('data-t="fq%d"></summary><p data-t="fq_a">' % n, 'data-t="fq%d"></summary><p data-t="fq_a%d">' % (n, n), s)
    h = h[:a] + s + h[b:]

    i = h.rindex('</style>')
    h = h[:i] + CSS95 + h[i:]
    k = h.index('const IF=window.IF=')
    return h[:k] + ('/* ===== Revize 95 (29.12.2026) ===== */\n'
                    'Object.assign(T.tr,' + _json95.dumps(tr, ensure_ascii=False) + ');\n') + h[k:]
