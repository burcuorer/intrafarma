# -*- coding: utf-8 -*-
"""Revize 55 (22.12.2026) — Ana sayfa Private Label görseli: IMAG kompozisyonu. Komut: KOMUT-revize-55-private-label-imag.md.
media/genis/imag-private-label.webp (2400×1600, açık gri zemin) premium-kitler.webp yerine; alt "IMAG takviye edici gıda"
(alt metin sabit, dil dosyasından gelmiyor); width/height eklendi. Kutu kırpması (cover) şişeleri kesmiyor: kontrol 1440 ve 390 px.
premium-kitler.webp silinmedi (yalnız bu bölümde kullanılıyordu; Revize 30'da eklendi)."""


def revize55(h):
    a = '<figure class="k16-pl-f"><img src="{{BASE}}media/genis/premium-kitler.webp" alt="ArthroPlus Kit, Regenflex Kit ve PlusFlex Kit" loading="lazy" decoding="async"></figure>'
    b = '<figure class="k16-pl-f"><img src="{{BASE}}media/genis/imag-private-label.webp" alt="IMAG takviye edici gıda" width="2400" height="1600" loading="lazy" decoding="async"></figure>'
    if h.count(a) != 1:
        raise SystemExit('revize55: görsel etiketi bulunamadı (%d)' % h.count(a))
    return h.replace(a, b)
