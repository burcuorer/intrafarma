# Üst menü (Revize 30 madde 8) — açık renk seçenekleri

**DURUM: MÜŞTERİ SEÇTİ: P1 + B (15.12.2026), uygulandı.** Kod: `v2src/revize32.py` madde 1 (masaüstü 84 px, 1100 px altı 72 px beyaz şerit, renkli logo, lacivert yazı, 1 px alt çizgi, silinme yok; font Poppins).

Karar: üst menü açık (beyaz) olacak. Müşteriye 4 yerleşim × 2 font (Poppins, Inter) sunuldu; görseller Drive'da "Revize 30 - Ust Menu Analiz" klasöründe.

## Yerleşimler
1. **Ferah** — 84 px beyaz şerit, menü logonun yanında, altta 44 px beyazdan saydama silinme.
2. **Yüzen kapsül** — üstte 12 px boşlukla yüzen, köşeleri yuvarlak beyaz bant (96 px alan). Yer geniş olduğu için Pro düğmesi "Sağlık Profesyonelleri" tam adıyla görünür (sitenin kendi sığdırma kuralı).
3. **Ortalanmış iki satır** — 112 px; logo ortada üst satırda, menü alt satırda ortalı, dil / Pro / arama sağ üstte, iki satır arasında ince çizgi.
4. **Minimal** — 84 px; menü ortalı, büyük harf 12,5 px, harf aralığı .1em, alt menü okları gizli, Pro çerçeveli.

Ortak kurallar (hepsinde): her öğe şeridin dikey ortasında (`align-items:center`, üst boşluk yok); logo 1 px yukarı alınır (logo görselinde yazı alta yakın); lacivert yazı #12365F, aktif sayfa altında turkuaz 2 px çizgi; Pro düğmesi lacivert dolu (Minimal'de çerçeveli); mega menüler yeni yüksekliğin altından açılır (`.nv-m{top:<yükseklik>}`, `--hdr`).

## Ana sayfa slaytları ve logo kuralı
- **Logo her zaman firmanın renkli logosu.** Başlıkta beyaz/negatif logo kullanılmaz (Burcu, 14.12.2026).
- Ana sayfa başı 3 slayt: 1 koyu turkuaz mikro video, 2 açık laboratuvar videosu, 3 koyu lacivert premium kit. Menü slayta göre renk değiştirmez.
- "Uyarlanır" (saydam başlık, beyaz yazı ve logo) seçeneği **elendi**: açık slaytta okunmaz ve negatif logo gerektirir.
- **A. Beyazdan aşağı silinen:** açık slaytta doğal; koyu slaytlarda videonun üst kenarında gri sis bandı.
- **B. Düz beyaz şerit (öneri):** silinme yok, altta 1 px ince çizgi; video menünün hemen altından başlar (bugünkü gibi). Üç slaytta da temiz; videolar yeniden üretilmez. Açık zeminli diğer sayfalarda istenirse kısa silinme eklenebilir.
- **C. Yüzen kapsül:** her slaytta aynı; uygulamada ana sayfa videosu (`#vh>.vh-media`, `.vh-veil`) `top:0` ile kapsülün arkasına uzatılmalı, yoksa arkasında beyaz şerit kalır.

## Font
- **Poppins** (sitede şu an).
- **Inter** — lisans gerektirmeyen, Helvetica'ya en yakın modern aile; seçilirse latin + latin-ext woff2 dosyaları yerel olarak eklenir (Kiril dahil, Rusçada da kullanılabilir).

## Uygulama (seçimden sonra)
Referans CSS: `docs/ust-menu/secenek-css.json` (ekran görüntüsü için yazıldı; uygulamada `v2src/revize32.py` içinde aynı kurallar birebir eşleşmeyle yazılır). Kontrol: 1440, 1280, 390 px; 7 dil; Arapça RTL; mega menü açılışı; Pro geçişi.
