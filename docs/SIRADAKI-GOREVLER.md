# Claude Code: sıradaki görevler (güncel: 07.12.2026)

Görevleri **bu sırayla** uygula; her biri ayrı commit.
- **Akış:** her görevde dosyadaki "plan göster" notuna uy. Uygula, kontrol et, ekran görüntülerini göster, GitHub Pages'te yayınla.
- **Commit mesajı:** hangi revize olduğunu yaz.

## Sıradakiler
0. **Kısa iş, önce bunu yap: yeni ürün görsellerini yayına al.**
   - **Durum:** `media/urun/` içine 5 yeni dekupe görsel eklendi (`easy-prp-kit`, `if-prp-kit`, `hipsafe` / `hip-safe`, `sw-abmc`, `mezenkimal-kok-hucre`). `build.py` bunları `IF_IMG`'ye otomatik alır ve eski sitedeki arka planlı görsellerin yerine geçer.
   - **Yapılacak:** `python3 v2src/build.py` çalıştır. Ürün listesinde, mega menüde ve ürün detayında görüntülerin doğru oturduğunu ekran görüntüsüyle kontrol et, yayınla.
   - **Ayrıntı:** `docs/urun-gorsel-durumu.md`.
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
