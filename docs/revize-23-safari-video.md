# Revize 23: Safari'de videolar ve play düğmeleri

Burcu (06.12, Safari / macOS): "play kısımları çalışmıyor, hero kısımda sorun var."
- **Ekran görüntüsü:** Bilim sayfası girişi, sağdaki laboratuvar videosu oynamıyor. Ortasında Safari'nin kendi gri ▶ düğmesi çıkıyor ve tıklayınca çalışmıyor.
- **Teşhis:**
  - Chromium'da (Claude'un tarayıcısı) aynı video oynuyor, düğme yok. Sorun **Safari'ye özgü**.
  - Safari otomatik oynatmayı reddettiğinde (Düşük Güç Modu, sitede "Otomatik Oynatma: Asla" ayarı) videonun üstüne kendi oynatma düğmesini koyuyor.
  - Revize 19'daki CSS yalnız `::-webkit-media-controls-start-playback-button`'ı gizliyor. macOS Safari'nin gösterdiği `::-webkit-media-controls-overlay-play-button` gizlenmiyor; bu yalnız Kurumsal `k22-pv`'de var.
  - Düğmenin tıklaması çalışmıyor çünkü videonun üstündeki katmanlar (perde, kartlar) tıklamayı yutuyor.
- **Yaklaşım:** kısa iş, plan göstermeden uygula, sonunda özetle.
  - **Kod:** `v2src/revize23.py`.
  - **WordPress:** `WP-BEKLEYENLER.md`'ye ekle.

## 1. Arka plan videoları: Safari düğmesi hiçbir yerde görünmesin
- **Kapsam:** bütün `video:not([controls])`, bütün görünümler (ana sayfa hero slaytları, Bilim girişi, hücre bölümü arka planları, Kurumsal, Özel Üretim, alan bannerları).
- **Gizlenecekler:** `::-webkit-media-controls`, `-panel`, `-start-playback-button`, `-overlay-play-button`, `-enclosure` → `display:none !important; -webkit-appearance:none; opacity:0`.
- **Tıklama:** arka plan videolarına `pointer-events:none`.

## 2. Otomatik oynatma reddedilirse
- **Poster:** her arka plan videosunun `poster`'ı olsun. Eksikse ekle, hepsini kontrol et ve listele. Reddedilince poster durağan görüntü olarak kalır; boş ya da gri kutu görünmez.
- **Yeniden deneme:** `play()` reddedilirse videoya `.k23-blocked` sınıfı ver. Sayfadaki ilk kullanıcı etkileşiminde (`pointerdown`, `touchstart`, `keydown`) ekranda görünen bütün `.k23-blocked` videolar için `play()` yeniden denenir. Safari bu jestle izin verir.
- **Gizli görünümler:** Tek sayfa yapısında gizli görünümdeki videolar (ör. Bilim açıkken `#vHome` içindekiler) oynatılmasın ve yüklenmesin. Test sırasında bunlar görünür sayıldı (yükseklik 471 px). IntersectionObserver yalnız aktif görünümdeki videoları izlesin; görünüm değişince eskiler `pause()`.

## 3. Bilinçli play düğmeleri (Safari'de de tek tıkla çalışmalı)
- **Kapsam:**
  - Kurumsal tanıtım filmi ▶ ve "Filmi İzleyin" (Revize 22);
  - ürün uygulama videoları (`.yt`, Revize 20);
  - hücredeki "▶ Eksozom salgılat";
  - sitedeki diğer ▶ düğmeleri.
- **Tıklama işleyicisinde, aynı jest içinde ve `await`'ten önce:**
  1. `src` yoksa ver.
  2. `muted=false; controls=true; playsInline=true;`
  3. `play()`.
- **Sesli oynatma reddedilirse:** `muted=true` ile tekrar dene, kontrolleri göster.
- **Düğmenin konumu:** düğme en üst katmanda (`z-index`). Üstünde tıklamayı yutan perde ya da kart olmasın.
- **YouTube kutuları:** tıklayınca iframe `autoplay=1&playsinline=1` ile açılır.

## Kontrol
- **Otomatik test:** Playwright **WebKit** ile.
  - Senaryo 1: otomatik oynatma reddi (`play()`'i reddeden bir başlatma betiği).
  - Senaryo 2: normal.
  - Ekran görüntüleri: Bilim girişi, ana sayfa hero'nun 3 slaytı, hücre bölümü, Kurumsal film.
  - Hiçbir yerde gri ▶ olmamalı; bilinçli ▶ düğmeleri tek tıkla oynatmalı.
- **Burcu'nun Safari kontrolü:** Burcu kendi Safari'sinde kontrol eder.
  - (a) normal;
  - (b) Safari > Ayarlar > Web Siteleri > Otomatik Oynatma > burcuorer.github.io = "Asla Otomatik Oynatma".
- **Kırılma:** Pro ve hücre bozulmamalı.

Commit: "Revize 23: Safari video düzeltmesi (overlay play düğmesi gizlendi, otomatik oynatma reddinde poster + ilk etkileşimde yeniden deneme, gizli görünüm videoları durduruldu, play düğmeleri tek tıkla)"
