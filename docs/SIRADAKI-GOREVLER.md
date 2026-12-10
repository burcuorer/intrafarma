# Claude Code: sıradaki görevler (güncel: 10.12.2026)

Görevleri **bu sırayla** uygula; her biri ayrı commit.
- **Akış:** her görevde dosyadaki "plan göster" notuna uy. Uygula, kontrol et, ekran görüntülerini göster, GitHub Pages'te yayınla.
- **Commit mesajı:** hangi revize olduğunu yaz.

## Sıradakiler
00. **Revize 30: müşteri geri bildirimi** → `docs/revize-30-musteri-geri-bildirimi.md` (plan; font ve üst menü seçimi beklenirken 7–8'e başlama, diğer maddeler dosyaları geldikçe).
0. ~~Revize 28: mobil düzeltmeler~~ (uygulandı, 08.12.2026) → `docs/revize-28-mobil-duzeltmeler.md`
   - **Kritik:** mobilde bütün iç sayfaların tepesinde ana sayfa hero'su çıkıyor (Revize 26 kuralı, satır 98).
   - Hücre bölümü mobilde 1 ekrana sadeleşir; animasyon ve Pro geçişi aynen kalır.
   - "Yukarı çık" düğmesi, Danışma Kurulu yatay kaydırma, bölüm yükseklikleri.
   - Yeni kalıcı adım: her revizede mobil regresyon taraması (`v2src/mobil_tarama.py`).
   - Sonra WordPress tema 0.6.1.
0b. ~~Revize 29: Regenflex Kit 3D pilotu~~ (uygulandı, 08.12.2026) → `docs/revize-29-regenflex-3d.md` (Revize 28'den sonra)
   - Dosyalar repoda: `media/urun/3d/regenflex-kit.webp` (3/4), `media/urun/3d/on/regenflex-kit.webp` (karşıdan), `media/urun/3d/glb/regenflex-kit.glb`.
   - Sitede ve katalogda tek görsel standardı; kurumsal + Pro'da 9 yerin denetimi; ürün sayfası ve Pro penceresinde döndürülebilir 3D (`<model-viewer>`).
1. ~~Revize 26: mobil düzen~~ (uygulandı, fc19a38)
   - **Dosya:** `docs/revize-26-mobil.md`
   - **Kapsam:**
     - mobil yoğunluk (bölüm ≤ 1 ekran);
     - soldan açılan menü paneli;
     - video ikonu kuralı;
     - Regenyal bağlantısı;
     - hücre ilk boyama;
     - Pro mobil sıralama (Burcu onayladı).
2. ~~Revize 27: hücre bölümünde derinlik~~ (uygulandı, d11a78e) → `docs/revize-27-hucre-kontrast.md` (kısa iş; arka plan yavaş/bulanık, organeller canlı)
3. **WordPress test teması** → `docs/wp-test-temasi.md`
   - Revize 27 yayınlandıktan sonra.
   - Test sitesi: test.intrafarma.com.tr.
   - **Çıktı:** `intrafarma-2026-tema-0.6.0.zip`. Repoya ekleme; Burcu'ya dosya olarak ver.
   - **Eski sürümler:** Burcu'nun bilgisayarında 0.3.1–0.5.1 var (Kasım). Bunlar Revize 12 öncesi; yeni paket bunların yerine geçer. `docs/WP-BEKLEYENLER.md`'deki bütün maddeler (Revize 12–27) işlenmiş olmalı.

## Tamamlananlar
| Revize | Konu | Durum |
|---|---|---|
| 10–20 | Branş görselleri, kartlar, Kurumsal, tasarım seçimleri, Veteriner, video/renk, düzen, hero dili, müşteri dosyası 3, yerleşim, ürün videoları | uygulandı |
| 21 | CSS 3D kutu kaldırıldı | uygulandı (bceded6) |
| 22 | Hücre bölümü, Kurumsal film ve iş birlikleri, Klinik Alanlar, soru-cevap, Pro "Eksozom nedir?" | uygulandı (160feb5, 81d3fbd) |
| 23 | Video envanteri, Safari video, açılış hızı | uygulandı (676d209); envanter: `docs/video-envanteri.md` |
| 24 | İletişim'e Medya Merkezi bloğu | uygulandı (2f2dc95) |
| 25 | Hücre bölümü iki sütun, tek ekran | uygulandı (f724684) |

## Bekleyen dış girdiler (kod işi değil)
`docs/MUSTERIDEN-BEKLENENLER.md`:
- stüdyo ürün fotoğrafları (yan/üst yüz dahil);
- kesin 38 ürün listesi;
- sertifikalar;
- Vizyon/Misyon/Kalite metinleri;
- YouTube bağlantıları;
- katalog PDF;
- onay soruları.

Bunlar gelince ayrı görev yazılır.

## Ortak kurallar
- **Dil:** yeni metinler yalnız TR. Diğer dillere çeviri **ekleme**; tema onaylanınca tek seferde yapılacak (7 dil, Arapça RTL). Liste uzunlukları dillere göre kaymamalı.
- **Renkler:** yalnız `--k-*` tokenleri.
  - Ana #1E5AA8, hover #2468C2.
  - Derin #12365F (header, footer, tek koyu bant).
  - Aqua #4CBDB4 (vurgu), teal #1C9AA0 / #17707A (etiket).
  - Zeminler #F0EEE9 / #EAF2FB / #F4F8FC.
  - Metin #1A2B3C, ikincil #5B6B7A.
- **Rakamlar:** tek kaynak `IF_CMS.rakam`: 15 yıl / 20+ alan / 38 ürün / 34+ ortak / 196+ kongre.
- **Boşluk:**
  - Masaüstü: bölüm arası 96–112 px, radius 22–24, iki tonlu başlıklar, sayfada tek koyu bant.
  - Mobil: bölüm 56 px, her bölüm en fazla 1 ekran (Revize 26).
- **Video:** Revize 23 kuralları (poster, `preload="none"`, ekrana yaklaşınca yükle, Safari düğmesi gizli, play düğmeleri tek tıkla). Yeni video 2 MB'ı geçmesin.
- **Görseller:** branş görsellerinin üstüne perde koyma. Regenyal görselleri azaltıldı; Intrafarma'nın kendi görsellerini (bina, lobi, depo, ambalaj, eğitim) tercih et.
- **CLAUDE.md "Asla yapma" maddeleri:** prototip adresi, Pro işleyişi, gizli bilgi.
- **WordPress:** her görevde WordPress'i etkileyen değişikliği `docs/WP-BEKLEYENLER.md`'ye yaz. Tema paketi yalnız "WordPress test teması" görevinde üretilir.
