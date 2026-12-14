# Üst menü (Revize 30 madde 8) — açık renk seçenekleri

**DURUM: MÜŞTERİ SEÇİMİ BEKLENİYOR. Seçim gelmeden Claude Code'a uygulatılmaz.**

Karar: üst menü açık (beyaz) olacak. Müşteriye 4 yerleşim × 2 font (Poppins, Inter) sunuldu; görseller Drive'da "Revize 30 - Ust Menu Analiz" klasöründe.

## Yerleşimler
1. **Ferah** — 84 px beyaz şerit, menü logonun yanında, altta 44 px beyazdan saydama silinme.
2. **Yüzen kapsül** — üstte 12 px boşlukla yüzen, köşeleri yuvarlak beyaz bant (96 px alan). Yer geniş olduğu için Pro düğmesi "Sağlık Profesyonelleri" tam adıyla görünür (sitenin kendi sığdırma kuralı).
3. **Ortalanmış iki satır** — 112 px; logo ortada üst satırda, menü alt satırda ortalı, dil / Pro / arama sağ üstte, iki satır arasında ince çizgi.
4. **Minimal** — 84 px; menü ortalı, büyük harf 12,5 px, harf aralığı .1em, alt menü okları gizli, Pro çerçeveli.

Ortak kurallar (hepsinde): her öğe şeridin dikey ortasında (`align-items:center`, üst boşluk yok); logo 1 px yukarı alınır (logo görselinde yazı alta yakın); lacivert yazı #12365F, aktif sayfa altında turkuaz 2 px çizgi; Pro düğmesi lacivert dolu (Minimal'de çerçeveli); mega menüler yeni yüksekliğin altından açılır (`.nv-m{top:<yükseklik>}`, `--hdr`).

## Koyu videolu sayfalar
Sayfa başı görselleri koyu menüye göre üretildi. Sayfaların çoğunun başı solda beyazdan sağa görsele geçiyor ve açık menüyle uyumlu; asıl risk **ana sayfanın koyu videosu**.
- **A. Beyazdan silinen:** videonun üst kenarında beyaz sis bandı oluşur.
- **B. Uyarlanır (öneri):** ana sayfada menü en üstte saydam, logo `filter:brightness(0) invert(1)` ile beyaz, yazılar beyaz, Pro beyaz dolu; hafif lacivert gölge geçişi. `#vh>.vh-media` ve `.vh-veil` `top:0` ile menünün altına uzanır. Kaydırınca (`header.site-top.scrolled`) beyaz şeride döner. Diğer sayfalarda her zaman beyaz. Videolar yeniden üretilmez.
- **C. Yüzen kapsül:** her zeminde aynı; yerleşim 2 ile gelir. Uygulamada ana sayfa videosu kapsülün arkasına, en üste uzatılmalı.

## Font
- **Poppins** (sitede şu an).
- **Inter** — lisans gerektirmeyen, Helvetica'ya en yakın modern aile; seçilirse latin + latin-ext woff2 dosyaları yerel olarak eklenir (Kiril dahil, Rusçada da kullanılabilir).

## Uygulama (seçimden sonra)
Referans CSS: `docs/ust-menu/secenek-css.json` (ekran görüntüsü için yazıldı; uygulamada `v2src/revize32.py` içinde aynı kurallar birebir eşleşmeyle yazılır). Kontrol: 1440, 1280, 390 px; 7 dil; Arapça RTL; mega menü açılışı; Pro geçişi.
