# Video envanteri (Revize 23)

Tarama tarihi: 06.12.2026. Kaynak: `v2src/app.html` ve derlenen 9 sayfa (Pro dahil, yalnız okuma).

**Test ortamı:** Playwright WebKit bu ortamda indirilemedi. Bu yüzden testler Chromium ile yapıldı. Safari'nin otomatik oynatma reddi şöyle taklit edildi: kullanıcı etkileşimi olmadan yapılan her `play()` çağrısı `NotAllowedError` ile reddedildi. "WebKit" sütunları koda göre beklenen davranıştır. Gerçek Safari kontrolü en alttaki listeyle yapılmalı.

## Sitede kullanılan videolar

| Sayfa / bölüm | Seçici | Tür | Dosya (boyut) | Poster | preload | Kim başlatıyor | Önce: Chromium / red durumu (WebKit) | Sonra: Chromium / red durumu (WebKit) |
|---|---|---|---|---|---|---|---|---|
| Ana sayfa · hero 1. slayt | `#vh .vh-v[data-lv=mikro]` | arka plan, sessiz | `hero-mikro.mp4` 1,8 MB (1280×720); telefonda `hero-mikro-dikey.mp4` 1,1 MB (720×1284) | `hero-mikro-poster.webp` 51 KB | none → ilk slaytta auto | hero betiği `go(0)` | Çalışıyor. Telefonda önce yatay video da iniyordu (+1 MB). Red: siyah/boş kare, gri ▶, yeniden deneme yok | Çalışıyor. Telefonda yalnız dikey video iner. Red: poster görünür, ilk dokunuşta oynar |
| Ana sayfa · hero 2. slayt | `.vh-v[data-lv=siringa]` | arka plan | `lab-siringa.mp4` 733 KB | `lab-siringa-poster.webp` 24 KB | none, ama açılışta metadata | `go()` (slayt geçişi) | Açılışta poster ve metadata iniyordu | Açılışta 0 bayt. Poster 3 sn sonra, video slayt açılınca |
| Ana sayfa · hero 3. slayt | `.vh-v[data-lv=premium]` | arka plan | `premium-loop.mp4` 576 KB (1920×1080) | `premium-poster.jpg` 105 KB | none | `go()` | Açılışta poster iniyordu (105 KB) | Açılışta 0 bayt. Poster WebP oldu: `premium-poster.webp` 25 KB |
| Ana sayfa · hücre bölümü (lab) | `.k16-hv-lab video.k15-bgv` | arka plan | `lab-tezgah.mp4` 732 KB | `lab-tezgah-poster.webp` 29 KB | none | k15 gözlemcisi (görünürken) | Çalışıyor. Poster her sayfada iniyordu. Red: gri ▶ | Poster ve video bölüme 300 px kala iner. Red: poster + ilk etkileşimde oynar |
| Ana sayfa · hücre bölümü (flakon) | `.k15-hv video.k15-bgv` | arka plan | `flakon-dna.mp4` 1,7 MB | `flakon-dna-poster.webp` 29 KB | none | k15 gözlemcisi | aynı | aynı |
| Bilim · giriş | `#vBilim .k15-bu-bg video.k15-bgv` | arka plan | `lab-tezgah.mp4` 732 KB | `lab-tezgah-poster.webp` | none | k15 gözlemcisi | Çalışıyor. Poster her sayfada iniyordu. Red: gri ▶ | Poster yalnız Bilim'de iner (CSS'ten hemen). Red: poster + ilk etkileşimde oynar |
| Ürünler · sayfa başı | `.k17-m video` (JS ile oluşur) | arka plan, autoplay | `lab-siringa.mp4` | `lab-siringa-poster.webp` | metadata | autoplay + gözlemci | Çalışıyor. Red: gri ▶ | Red: poster + ilk etkileşimde oynar |
| Kurumsal · sayfa başı (bina) | `.k17-m video.k19-bv` (JS, yalnız masaüstü) | arka plan | `intrafarma-bina.mp4` 803 KB | `intrafarma-bina-poster.webp` 53 KB | metadata | Revize 19 gözlemcisi | Çalışıyor. Red: gri ▶ | Red: poster + ilk etkileşimde oynar |
| Kurumsal · Tanıtım filmi önizleme | `.k19-fc video.k22-pv` (JS) | sessiz döngü | `intrafarma-bina.mp4` | `fc.dataset.po` | none | gözlemci (görünürken) | Poster her sayfada iniyordu | Poster yalnız ekrana gelince iner |
| Kurumsal · Tanıtım filmi ▶ / "Filmi İzleyin" | `.k19-fc>button`, `.k22-fb` | kasıtlı, sesli, kontrollü | `intrafarma-bina.mp4` (panelde YouTube linki varsa youtube-nocookie) | aynı | — | tıklama | Çalışıyor. Ses reddedilirse sessizce durur | Tek tıkla sesli oynar. Ses reddedilirse sessiz oynar. YouTube `autoplay=1&playsinline=1` |
| Ürün detayı / Pro · ürün videosu kutusu | `.vplay` (`data-vk` mp4 / yt / vimeo) | kasıtlı | panel verisi (şu an boş, YouTube) | kutu görseli | — | tıklama | mp4: yalnız `autoplay` niteliği, `play()` yok. YouTube'da playsinline yok | mp4: aynı tıklamada `play()`, red olursa sessiz. YouTube / Vimeo `autoplay=1&playsinline=1` |
| Hücre · "Eksozom salgılat" | `.b-tour` | WebGL animasyonu (video değil) | — | — | — | tıklama | Çalışıyor | Değişmedi. Hücre modülü artık bölüme 300 px kala yükleniyor (önce 700 px) |

**Pro alanı:** `<video>` yok. Pro ürün görünümü kanvas ve görsellerle çalışıyor. Ürün videoları yukarıdaki `.vplay` kutusu üzerinden geliyor.
**Diğer sayfalar** (Klinik Alanlar, Özel Üretim, Güncel, İletişim, KVKK): bu sayfalara ait video yok.

## Kullanılmayan dosyalar
`uretim-loop.mp4`, `bilim-loop.mp4`, `kurumsal-loop.mp4` ve posterleri (`*-poster.jpg`) hiçbir sayfada gösterilmiyor. Bunları çağıran `pgVideo()` Revize 15'ten beri ilk satırda `return` ile kapalı. Sayfada görünmüyorlar ve dosyalar silinmedi.

## Dosya denetimi
- Tüm kullanılan videolar H.264, sessiz ve faststart (moov başta). Hiçbiri 2 MB'ı aşmıyor, yeniden kodlama gerekmedi. Özgün dosyalar olduğu gibi duruyor.
- `premium-loop.mp4` 1920×1080, ama 576 KB olduğu için bırakıldı.
- Posterlerin tümü 1280×720 ve ≤ 53 KB. Ayrı bir `-1200` sürümü kazanç sağlamıyor, bu yüzden üretilmedi.
- Tek JPEG poster vardı (`premium-poster.jpg`, 1920×1080, 105 KB). WebP'ye çevrildi: `premium-poster.webp`, 1280×720, 25 KB. JPEG dosyası duruyor.

## Açılış ölçümü (Chromium, yerel; önce → sonra)
Masaüstü 1440×900. Mobil: iPhone 13 öykünmesi, 4× CPU yavaşlatma. Bayt değerleri sıkıştırılmamış dosya boyutudur. GitHub Pages gzip ile gönderdiği için metin dosyaları yaklaşık 3,5 kat küçük iner. Tahmini gerçek aktarım ayrı sütunda.

| Sayfa | İstek | Video hariç (ham) | Video hariç (gzip tahmini) | Video | LCP |
|---|---|---|---|---|---|
| Masaüstü ana sayfa | 42 → 35 | 3,8 MB → 2,3 MB | ≈ 2,8 MB → ≈ 1,6 MB | 3,6 MB → 2,8 MB (yalnız `hero-mikro`) | 0,2 s → 0,2 s |
| Masaüstü Bilim | 34 → 30 | 2,2 MB → 1,9 MB | ≈ 1,4 MB → ≈ 1,2 MB | 733 KB → 733 KB | 0,3 s → 0,4 s |
| Mobil ana sayfa | 36 → 32 | 2,3 MB → 2,1 MB | ≈ 1,5 MB → ≈ 1,4 MB | 2,9 MB → 2,1 MB (yalnız dikey video) | 0,2 s → 0,3 s |
| Mobil Bilim | 31 → 27 | 2,1 MB → 1,9 MB | ≈ 1,3 MB → ≈ 1,1 MB | 0 → 0 | ≈ 0,9 s → ≈ 1,0 s |

- Masaüstü ana sayfadaki en büyük kazanç `three.module.js` (1,2 MB ham, 250 KB gzip). Artık açılışta değil, hücreye yaklaşınca iniyor.
- Önceki mobil LCP değerlerinin bir kısmı yanıltıcıydı. Gizli ana sayfa kabuğundaki hero posteri ölçüme giriyordu. Şimdi gerçek ilk görsel ölçülüyor: Kurumsal'da bina görseli, Bilim'de giriş posteri. 4× CPU'da ≈ 1 s.
- Lighthouse bu ortamda yok. Mobil Lighthouse puanı canlı adreste PageSpeed Insights ile ölçülmeli.
- **Kalan (video dışı):** gizli görünümlerdeki birkaç hemen yüklenen `<img>` her sayfada iniyor. Toplam ≈ 330 KB, en büyüğü `portfolio-regenflex-studio.jpg` 280 KB. Bu, görseller revizesinde ele alınabilir.

## Safari'de elle kontrol
GitHub Pages: https://burcuorer.github.io/intrafarma

Her iki durumda da kontrol edilecek sayfa ve bölümler: ana sayfa hero (3 slayt), hücre bölümü, `bilim.html` giriş, `urunler.html` sayfa başı, `hakkimizda.html` bina videosu ve Tanıtım filmi.

1. **Normal Safari (Mac ve iPhone):** videolar kendiliğinden oynar. Hiçbir yerde gri ▶ görünmez.
2. **Safari > Ayarlar > Web Siteleri > Otomatik Oynatma > "Asla":**
   - İlk açılışta posterler görünür, gri ▶ görünmez.
   - Sayfada ilk tıklama, dokunma ya da tuşta görünen videolar başlar.
   - Tanıtım filmi ▶ tek tıkla oynar.
