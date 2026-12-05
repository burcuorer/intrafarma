# Revize 23: Safari'de videolar ve play düğmeleri

Burcu (06.12, Safari / macOS): "play kısımları çalışmıyor, hero kısımda sorun var." "Tüm play tuşu mekaniği kontrol edilmeli."
- **Burada da görülüyor:** ana sayfa hücre bölümünde iki gri ▶ var (arka plandaki `k16-hv-lab` ve `k15-hv` videoları oynamamış; biri baloncuğun yanında, biri açılır pencerenin solunda).
- **Ekran görüntüsü:** Bilim sayfası girişi, sağdaki laboratuvar videosu oynamıyor. Ortasında Safari'nin kendi gri ▶ düğmesi çıkıyor ve tıklayınca çalışmıyor.
- **Teşhis:**
  - Chromium'da (Claude'un tarayıcısı) aynı video oynuyor, düğme yok. Sorun **Safari'ye özgü**.
  - Safari otomatik oynatmayı reddettiğinde (Düşük Güç Modu, sitede "Otomatik Oynatma: Asla" ayarı) videonun üstüne kendi oynatma düğmesini koyuyor.
  - Revize 19'daki CSS yalnız `::-webkit-media-controls-start-playback-button`'ı gizliyor. macOS Safari'nin gösterdiği `::-webkit-media-controls-overlay-play-button` gizlenmiyor; bu yalnız Kurumsal `k22-pv`'de var.
  - Düğmenin tıklaması çalışmıyor çünkü videonun üstündeki katmanlar (perde, kartlar) tıklamayı yutuyor.
- **Yaklaşım:** kısa iş, plan göstermeden uygula, sonunda özetle.
  - **Kod:** `v2src/revize23.py`.
  - **WordPress:** `WP-BEKLEYENLER.md`'ye ekle.

## 0. Önce envanter: sitedeki bütün video ve play noktaları
Kod yazmadan önce bütün sayfaları tara (Pro dahil, yalnız okuma). Bulgulardan bir tablo çıkar: `docs/video-envanteri.md`.

**Sütunlar:**
- sayfa / bölüm;
- seçici;
- tür (arka plan / bilinçli oynatma / YouTube);
- dosya ve boyutu;
- poster var mı;
- `preload`;
- kim başlatıyor (observer / tıklama);
- Chromium'da çalışıyor mu;
- WebKit'te çalışıyor mu;
- WebKit'te otomatik oynatma reddedilince ne görünüyor.

**Bilinen noktalar (eksiksiz değil):**
- ana sayfa hero 3 slayt (`vh-v`);
- hücre bölümü `k16-hv-lab`, `k15-hv`;
- Bilim girişi `k15-bu-bg`;
- Kurumsal film `k22-pv` ve ▶ / "Filmi İzleyin";
- Revize 19 Tanıtım Filmi kartı (`k19-fc`);
- ürün uygulama videoları `.yt`;
- "Eksozom salgılat";
- Özel Üretim ve alan sayfası videoları;
- `uretim-loop`, `bilim-loop`, `kurumsal-loop` (hâlâ kullanılıyor mu? kullanılmıyorsa sayfadan çıkar, dosyayı silme).

Düzeltmeden sonra tablonun "sonra" sütunlarını doldur.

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

## 4. Açılış hızı (Burcu: "bu ağırlaştırır mı, WordPress'te mümkün olduğunca hızlı açılmalı")
**Kurallar:**
- **İlk açılış:** yalnız ilk ekranda görünen hero'nun ilk slaytı yüklenir (poster hemen, video `preload="none"` ve görünür olunca). Diğer bütün videolar ve hücre (three.js, model, ortam) **ekrana yaklaşınca** yüklenir (IntersectionObserver, `rootMargin: 300px`).
- **Gizli olanlar:** gizli görünümdeki ve diğer hero slaytlarındaki videolar sayfa açılışında hiçbir bayt indirmez.
- **Posterler:** WebP, en fazla 1600 px ve 120 KB. Mobilde `-1200` sürümü.
- **Videolar:**
  - arka plan klipleri H.264, sessiz, en fazla 1.5–2 MB, 720p (masaüstü) / dikey 540p (mobil);
  - 2 MB'ı aşanları yeniden sıkıştır (`-preset veryfast`, crf 26–28, faststart);
  - orijinalleri sil değil, yalnız sitenin kullandığı sürümü küçült.
- **Hücre:** three.js modülü ve hücre betiği ana sayfada hücre bölümüne yaklaşınca dinamik `import()` ile yüklenir. Mümkünse diğer sayfalarda hiç yüklenmez.
- **Fontlar:** yalnız kullanılan ağırlıklar, `font-display: swap`, ilk ekrandaki 1–2 font `preload`.

**Ölç ve rapora yaz** (`docs/video-envanteri.md` sonuna):
- ana sayfa ve Bilim için ilk açılışta indirilen toplam KB ve istek sayısı;
- LCP;
- mobil Lighthouse performansı;
- önce ve sonra.

**Hedef:**
- mobil Lighthouse ≥ 85;
- ilk açılışta indirilen ≤ 1.5 MB (video hariç poster dahil);
- LCP < 2.5 sn (4G).

**WordPress notu:** `WP-BEKLEYENLER.md`'ye ekle.
- Aynı yükleme kuralları temada da geçerli.
- Panelden yüklenen videolarda boyut uyarısı olsun (> 4 MB uyar, > 25 MB reddet).
- Önbellek eklentisi önerisi kurulum notuna.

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

Commit: "Revize 23: video envanteri, Safari video düzeltmesi, açılış hızı (overlay play düğmesi gizlendi, otomatik oynatma reddinde poster + ilk etkileşimde yeniden deneme, gizli görünüm videoları durduruldu, play düğmeleri tek tıkla)"
