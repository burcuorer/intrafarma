# WordPress'e yansıtılacaklar (onaydan sonra tek seferde)

CLAUDE.md: GitHub'da onay gelene kadar WordPress tema paketi hazırlanmaz. Her revizyonda WordPress'i etkileyen değişiklikler buraya yazılır; onaydan sonra `v2src/wp` ve `build_wp.py` bu listeye göre güncellenir.

Çeviriler de onaydan sonra tek seferde: yeni metinler şimdilik yalnız TR'de (`v2keys.json` → `tr`); diğer dillerde site TR'ye düşer (`IF.tr`: dil → EN → TR).

## Revize 12 — Kurumsal sayfa
- Hakkımızda şablonu yeni bölümlerle: açık hero, binen 4 ikonlu kart, Biz kimiz, Vizyon/Misyon/Kalite kartları, değerler, adımlar, sertifika bandı, logo ızgarası, SSS, iş birliği CTA'sı. Medya bölümü bu sayfadan kalktı.
- Panelde düzenlenebilir olmalı:
  - Hero ve Biz kimiz görselleri (`media/genis/hero-uretim.webp`, `media/gorsel/regenyal-equipe.jpg`, `media/gorsel/regenyal-laboratuvar.jpg`)
  - CTA görseli (`media/brans/noroloji-banner.webp`)
  - "15 yıllık deneyim" rozetindeki sayı
  - Biz kimiz rakamları (39 ürün listesinden otomatik; 20+, 35+)
  - Sertifika kartları (ad, belge dosyası; şimdilik [GMP] [ISO] [CE] [ÜTS] yer tutucu)
  - SSS soru ve yanıtları (k12_q1–4, k12_a1–4)
- Hakkımızda başlığında artık video yok (`PGVID`'den çıktı): panelde Hakkımızda için video alanı gizlenmeli.
- Yeni metin anahtarları: `k12_*` (TR); çeviriler onaydan sonra.
- İş ortakları: sayfada sabit 5 sütunlu ızgara (`#hkPt`), ana sayfada kayan şerit. Veri aynı (iş ortakları listesi).
