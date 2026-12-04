# Revize 19: yerleşim düzeltmeleri, görsel dili, Regenyal görsellerini azaltma

Burcu'nun 05.12 ekran görüntülerinden.
- **Sıra:** Revize 18'den **sonra** uygula.
- **Plan:** önce kısa planı göster, onay al.
- **Kod:** `v2src/revize19.py`; birebir eşleşme, eşleşmezse dur.
- **WordPress:** temayı da güncelle.
- **Dil:** yeni metinler yalnız TR.
- **Renk:** `--k-*` tokenleri.

Bu görev "kaba yerleşim" turu. **05.12 itibarıyla aşağıdaki Intrafarma görsellerinin hepsi repoda hazır** (her biri 2400 px ve `-1200.webp` sürümüyle): intrafarma-bina, intrafarma-bina-gece, intrafarma-lobi, intrafarma-depo, intrafarma-ambalaj (üretim hattı + kalite uzmanı), intrafarma-flakon-paket, intrafarma-egitim. Bina videosu da hazır: `media/video/intrafarma-bina.mp4` (10 sn, 1280×720, sessiz; kamera binanın köşesinde kavis çizip tabelaya yaklaşıyor) + `media/video/intrafarma-bina-poster.webp`. Tüm `<img>`'lerde `srcset="… 1200w, … 2400w"` kullan. Yeni görseller ve videolar Gemini'de ayrıca üretilecek ve aşağıdaki **dosya adlarıyla** repoya gelecek. Kod bu adları şimdiden kullansın; dosya yoksa belirtilen yedek görsele düşsün. Yedeği `onerror` ya da derleme anında `os.path.exists` ile seç; derleme anı tercih.

---

## 1. Özel Üretim / İletişim form kartı inceltmeleri
- **"/ PRIVATE LABEL" etiketi** sol panelin en üstüne sıkışmış. Sol panelin üst padding'i 56 px olsun; etiketle başlık arası 14 px.
- **İngilizce terimlerde Türkçe büyük harf hatası:** "PRİVATE" yazıyor; noktalı İ yanlış. Sebebi, `lang="tr"` sayfada `text-transform: uppercase` kullanılması.
  - **Kural:** İngilizce terimler (Private Label, Pro, Premium, Regenflex vb.) büyük harfe çevrilen her yerde `<span lang="en">` içinde olsun.
  - **Alternatif:** veride doğrudan büyük harfle yazılsın ve `text-transform` almasın.
  - **Kapsam:** sitenin tamamında `text-transform: uppercase` olan eyebrow/etiketleri tara; İngilizce terim geçenlerin hepsini düzelt. "PREMİUM KİTLER" → "PREMIUM KİTLER" ("Kitler" Türkçe, İ doğru); "PRİVATE LABEL" → "PRIVATE LABEL".
  - **Rapor:** düzeltilen yerleri listele.
- **Renk:** "* zorunlu alan" notu, alan etiketlerindeki yıldızlar ve "Aydınlatma Metni" linki **aynı dilde, lacivert** (`--k-d`). Link: altı çizili, 600 ağırlık; hover'da `--k-a`. Teal link rengi kalkar.
- **Onay kutusu:** hâlâ siyah kare görünüyor. Özel stil yap.
  - **Boş:** 20×20, 1.5 px `#9FB4C9` kenar, radius 6, beyaz.
  - **İşaretli:** `--k-d` dolgu ve beyaz tik.
  - **Odak:** halka.
  - `accent-color` tek başına Safari'de yetmiyor.
- **Beyaz form paneli, koyu panelin üstüne binsin:**
  - **Kart yapısı:** tamamı lacivert (`--k-d`) bir zemin olur.
  - **Sol:** yazılar ve adımlar.
  - **Sağ:** beyaz form kartı ayrı bir kart olarak koyu zeminin üstünde durur:
    - radius 24, dört köşesi görünür
    - koyu zeminin içinde üst/alt/sağ 20 px boşluk
    - sol kenarı koyu alanın içine 40 px taşar
  - **Gölge:** `0 24px 60px rgba(8,24,46,.35), 0 2px 8px rgba(8,24,46,.18)`.
  - **Şişe görseli:** koyu panelin altında kalır, beyaz kartın arkasına doğru uzanır.
  - **Mobil:** beyaz kart koyu panelin altına iner, aynı gölge ve radius.

## 2. Hero videoları oynamıyor (Ürünler sayfasında ortada ▶ simgesi)
Safari autoplay'i reddediyor ve kendi oynat düğmesini gösteriyor. Tüm hero ve arka plan videolarında:
- **Öznitelikler:** `<video autoplay muted loop playsinline preload="metadata" poster="…" disablepictureinpicture>`. `muted` hem öznitelik hem JS'te `v.muted = true` olarak verilsin.
- **Oynatma:** IntersectionObserver ile görünür olunca `v.play().catch(()=>{})`. Reddedilirse poster kalsın, oynat simgesi **görünmesin**:
  ```css
  video::-webkit-media-controls-start-playback-button{display:none!important;-webkit-appearance:none}
  video::-webkit-media-controls{display:none!important}
  ```
- **Dosya yolları:** urunler.html'in `lab-siringa.mp4` yolu doğru mu kontrol et (göreli yol, GitHub Pages alt dizini `/intrafarma/`).
- **Kontrol:** Safari (WebKit) ile test et: Playwright webkit.

## 3. Hero görsellerinde kaydırma efekti: yukarı hafif çekilme ve küçülme
Tüm sayfaların hero görselleri ve videoları, aşağı kaydırıldıkça bir sonraki bölüm geliyormuş hissi versin. Kapsam: ana sayfa hero slaytları, iç sayfa `.pg-hero` görsel katmanı, alan bannerları.
- **Kaydırmaya bağlı hareket:** hero yüksekliğinin ilk %100'ü boyunca:
  - görsel/video katmanı `translateY(0 → -6%)` ve `scale(1 → .94)`
  - köşeleri `border-radius: 0 → 28px`
  - yazı katmanı `translateY(0 → -24px)`, `opacity(1 → .85)`
- **Uygulama:** CSS scroll-driven animation (`animation-timeline: view()`) desteklenen tarayıcılarda; desteklemeyenlerde `requestAnimationFrame` ile tek bir scroll dinleyici, transform ve opacity dışında özellik değiştirme.
- **Kısıtlar:** `prefers-reduced-motion`'da kapalı. Mobilde (≤760) yalnız scale `.97` ve translate `-3%`, köşe yuvarlama yok.

## 4. Regenyal görsellerini azalt, Intrafarma'nın kendi görselleri
Şu an sitenin pek çok yerinde aynı laborant (beyaz tulumlu) ve Regenyal görselleri var: `regenyal-laboratuvar.jpg`, `regenyal-equipe.jpg`, `hero-uretim.webp`, `uretim-loop.mp4`. Regenyal yalnız üretim ortağı.
- **Kural:** Regenyal görselleri sitede **yalnız bir yerde** kalsın: Kurumsal sayfadaki "Üretim ortağımız Regenyal Laboratories" bloğu (bina + laboratuvar). Başka hiçbir yerde kullanılmasın.
- **Yeni dosya adları** (Gemini'de üretilecek, şimdiden kullan, yoksa yedek):

| Yer | Yeni dosya | Yedek (yoksa) |
|---|---|---|
| Kurumsal hero (`.pg-hero`) | `media/video/intrafarma-bina.mp4` + poster `media/video/intrafarma-bina-poster.webp` (**hazır**) | `media/genis/intrafarma-bina.webp` |
| Ana sayfa İletişim bloğu | `media/genis/intrafarma-bina.webp` (Revize 18) | — |
| Kurumsal "Biz kimiz" 1. görsel | `media/genis/intrafarma-lobi.webp` (bina girişi ve lobi) | `media/genis/intrafarma-bina.webp` |
| Kurumsal "Biz kimiz" 2. görsel | `media/genis/intrafarma-depo.webp` (soğuk zincir depo ve sevkiyat) | `media/genis/lab-eldiven.webp` |
| Mega menü "Markanıza Özel Üretim" kart 1 | `media/genis/ozel-uretim-hero.webp` | — |
| Mega menü "Markanıza Özel Üretim" kart 2 | `media/genis/intrafarma-ambalaj.webp` (ambalaj ve etiket tasarımı masası) | `media/genis/lab-tezgah.webp` |
| İletişim sayfası hero | `media/genis/intrafarma-bina-gece.webp` (binanın akşam ışıklı hâli) | `media/genis/intrafarma-bina.webp` |
| Medya / Basında Biz hero | `media/genis/intrafarma-egitim.webp` (hekim eğitimi ve seminer salonu) | `media/video/hero-mikro-poster.webp` |
| Kurumsal "Nasıl çalışıyoruz" bölümü (4 adımın yanında/üstünde görsel) | `media/genis/intrafarma-flakon-paket.webp` (temiz odada flakon paketleme) | `media/genis/lab-eldiven.webp` |
| Ürün detay sayfası alt bandı "Kaliteli üretim, güvenli tedarik" (varsa; yoksa ekleme) | `media/genis/intrafarma-flakon-paket.webp` | — |

- **Kalkacak yerler:** Mega menüde, iletişimde, üretim sayfasında, bilim sayfasında ve ana sayfada `regenyal-*` ve `hero-uretim` / `uretim-loop` görünmesin.
- **Rapor:** her dosyanın hangi sayfalarda kaldığını tablo hâlinde ver.


### 4a. Bina videosunun yerleri (`media/video/intrafarma-bina.mp4`)
1. **Kurumsal sayfa hero'su (hakkimizda.html, `.pg-hero`):** sağ yarıda arka plan videosu.
   - Oynatma: autoplay muted loop playsinline, poster `intrafarma-bina-poster.webp`.
   - Odak: `object-position: 72% 40%`; tabela görünür kalsın, sol perdeyle kesilmesin.
   - Döngü: video 10 sn ve sonu başına bağlanmıyor. Döngü geçişini yumuşatmak için son 0,6 sn'de opaklığı %85'e indirip başa dön (JS `timeupdate` ile) ya da `loop` yerine `ended` → `currentTime=0` + kısa fade.
   - Madde 3'teki kaydırma efekti bu videoya da uygulanır.
2. **Kurumsal sayfada "Tanıtım Filmi" alanı (yeni, Biz kimiz bölümünün altında):**
   - Başlık "Intrafarma'yı Yakından Tanıyın" (TR).
   - Geniş, radius 28 bir video kartı: poster + ortada büyük oynat düğmesi (`--k-a` dolu daire, beyaz üçgen). Tıklanınca aynı kartta sesli/kontrollü oynar (`controls`).
   - Şimdilik `intrafarma-bina.mp4` oynar. Tanıtım filmi hazır olunca dosya `media/video/intrafarma-tanitim.mp4` olacak; kod önce onu arasın, yoksa bina videosuna düşsün.
   - WordPress'te bu alana YouTube linki de girilebilsin; link doluysa YouTube embed kullanılsın (proje kuralı: şirket videoları YouTube embed).
   - Müşterinin "tanıtım videosu" bu alanın yerine geçecek. Ana sayfaya **koyma** (proje kuralı).
3. **İletişim sayfası hero'su:** video değil, `intrafarma-bina-gece.webp` (madde 4 tablosu).
4. **Ana sayfa İletişim bloğu:** video değil, `intrafarma-bina.webp` (Revize 18).
5. **Mobil:** Kurumsal hero'da video oynamaz, yalnız poster (veri tasarrufu). Tanıtım Filmi kartı mobilde de tıklanınca oynar.

## 5. Hücre bölümünün arka planı: koyu perde %15
Hücre bölümündeki koyu mavi katman çizgili ve bantlı görünüyor; arkadaki video gözükmüyor.
- **Perde:** perde ve degrade katmanının opaklığı yaklaşık **%15**'e insin: `rgba(14,42,74,.15)` ya da eşdeğeri. Degrade bantlaşmasını önlemek için varsa çok duraklı degradeyi tek renk + hafif `backdrop-filter: blur(2px)` yap.
- **Video:** arkadaki arka plan videosu (`lab-tezgah` / `flakon-dna`, Revize 15–16) belirgin görünsün.
- **Okunabilirlik:** hücre ve etiketler okunaklı kalsın. Gerekirse yalnız yazıların arkasına (başlık ve 3 adım paneli) yerel, yumuşak koyu bir zemin ver (`rgba(14,42,74,.55)`, blur 12, radius 18). Tüm bölümü karartma.
- **Kartın kenarı:** hücre kartının çerçevesi ince beyaz (`rgba(255,255,255,.25)`) kalsın.

## 6. Kart ve görsel dili (Klinik Alanlar sayfası ve tüm görselli kartlar)
Klinik Alanlar sayfasındaki kartlarda görseller beyazın içinde kayboluyor. Sitedeki bütün görselli kartlar için tek bir dil:
- **Kart:** zemin `--k-z` (#F4F8FC), kenar yok, radius 22. Gölge `0 14px 34px rgba(18,54,95,.10)`; hover'da `0 22px 48px rgba(18,54,95,.16)` ve `translateY(-4px)`.
- **Görsel alanı:**
  - kartın üstünde, 12 px iç boşlukla, radius 16
  - görselin altına `inset 0 -40px 40px -20px rgba(14,42,74,.18)` (yumuşak alt gölge)
  - görsele hafif canlılık: `filter: saturate(1.06) contrast(1.03)`
- **Yazı alanı:** padding 16px 18px 20px. Numara 12 px `--k-t2`, başlık 18 px 700 `--k-d`, alt başlık 14 px `--k-tx2`. Ok dairesi `--k-a` çerçeveli; hover'da dolu.
- **Kapsam:** Klinik Alanlar sayfası, ürün kartları, bilim yayın kartları, medya kartları, mega menü kartları.
- **Izgara:** Klinik Alanlar sayfasında 5+4 dağılım kalkar; masaüstünde 3 sütun, 9 kart (3×3). Tablet 2, mobil 1 sütun.

## 7. Düşük çözünürlüklü görsel kullanımı (alan bannerları)
Kadın Doğum sayfası gibi bazı yerlerde bannerın düşük çözünürlüklü eski hâli görünüyor (pikselli).
- **Bannerlar:** tüm alan hero'ları yalnız `media/brans/<key>-banner.webp` (2400 px) kullansın. `media/alan/`, `media/alan-genis/`, `media/banner/` altındaki eski dosyalara referans kalmasın. Dosyaları silme. IF_CMS.orn override'ları eski yolu gösteriyorsa yeni yola çevir.
- **srcset:** `srcset` ile 1200w ve 2400w ver. Derleme sırasında 1200 px sürümünü üret: `<key>-banner-1200.webp`.
- **Tarama:** sitenin tamamında genişliği gösterildiği alanın 1,5 katından küçük olan görselleri tara ve raporla (sayfa, görsel, doğal boyut, gösterim boyutu). Bunlar Gemini'de yeniden üretilecek.

## Yapma
- Pro alanı
- Prototip adresi
- Menü davranışları
- Diğer dillere çeviri
- Dosya silme

## Kontrol
- **Ekran görüntüleri (1440 ve 390):**
  - form kartı: boş, işaretli
  - ürünler hero'su: video oynuyor mu
  - hero kaydırma efekti: kaydırmadan önce, yarıda, sonra
  - hücre bölümü: arka plan videosu görünüyor mu
  - Klinik Alanlar sayfası
  - kadın doğum hero'su: keskin mi
  - mega menü Markanıza Özel Üretim
- **Raporlar:**
  - madde 1: İngilizce terim düzeltmeleri
  - madde 4: Regenyal görselleri tablosu
  - madde 7: düşük çözünürlük taraması
- **Safari:** WebKit ile video testi.

Commit: "Revize 19: form kartı inceltmeleri, video autoplay düzeltmesi, hero kaydırma efekti, Regenyal görselleri azaltıldı, hücre perdesi %15, kart görsel dili, yüksek çözünürlüklü bannerlar"
