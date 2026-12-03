# Revize 15: yeni hero videosu, renk birliği ve eksikler

Görsel referans: tasarım kanvası https://claude.ai/artifact/UAsgyPwjed7Mq9fx3fuw6J. İlgili ekranlar:
- "Ana Sayfa"
- "Klinik Alanlar · açılır menü"
- "Ana sayfa · laboratuvar ve hücre bölümü önerisi"

Bu görevden önce **Revize 14'ü (veteriner, docs/revize-14-veteriner.md)** uygula; henüz yapılmamış, sitede hâlâ 01/08 görünüyor.
Her başlık ayrı bir adım. Önce kısa planı göster, onay al. Kod `v2src/revize15.py`; birebir eşleşme, eşleşmezse dur. WordPress teması da güncellenecek. Dil kuralı aynı: yeni metinler yalnız TR, çeviri yok.

Repoda hazır olanlar:
- `media/video/hero-mikro.mp4` (1280×720, 10 sn, sessiz): mikroskobik serum dünyası; eksozom küreleri, DNA, renkli lazerler.
- `media/video/hero-mikro-dikey.mp4` (720 genişlik, dikey kesit): mobil için.
- `media/video/hero-mikro-poster.webp`: poster karesi.
- `media/genis/lab-tezgah.webp`: aydınlık laboratuvar tezgâhı, cam petri kapları ve tüpler.
- `media/video/lab-tezgah.mp4` (+ `-poster.webp`, 10 sn): aynı tezgâh; kamera yaklaşıyor, pipet damlatıyor.
- `media/video/lab-siringa.mp4` (+ poster, 10 sn): aqua serumlu cam şırınga, küreler, renkli lazer kırılmaları; açık mavi zemin.
- `media/video/flakon-dna.mp4` (+ poster, 10 sn): tüpten yükselen sıvı DNA sarmalına dönüşüyor, küreler dağılıyor; koyu teal + pembe haze.
- `media/genis/lab-eldiven.webp`: eldivenli el, ışığa tutulmuş cam tüp; aydınlık laboratuvar.

### Video ve görsellerin yerleri
| Dosya | Nereye |
|---|---|
| hero-mikro.mp4 | Ana sayfa hero, Regenyal cihaz klibinin yerine (madde 1) |
| lab-siringa.mp4 | Ana sayfa hero'da ikinci video slaytı. Açık zemin olduğu için yazı koyu (`--k-d`), perde beyaz: `linear-gradient(90deg,rgba(255,255,255,.85),rgba(255,255,255,0) 55%)` |
| lab-tezgah.mp4 | "Bilim ve Üretim" bölümünün sağ yarısında arka plan videosu (madde 7'deki lab-tezgah.webp maskeli görselin yerine; görsel poster olarak kalır) |
| flakon-dna.mp4 | Hücre bölümünün başlık alanının arkasında yumuşak arka plan videosu (%35 opaklık, koyu zemine karışsın). Bilimsel Platform (bilim.html) hero'sunda da tam opak kullanılabilir. |
| lab-eldiven.webp | Bilim ve Üretim alt şeridinde "Kalite kontrol" kartı (lab-tezgah.webp yerine). Kurumsal sayfadaki "Biz kimiz" bölümünde de ikinci görsel olarak kullanılabilir. |

Videoların hepsi: `autoplay muted loop playsinline preload="metadata"`, poster zorunlu.
- Ekran dışındayken durdur (IntersectionObserver).
- `prefers-reduced-motion`'da yalnız poster göster.
- Mobilde arka plan videoları (lab-tezgah, flakon-dna) oynamasın, poster yeter. Hero videosu oynar.

---

## 1. Hero: Regenyal cihaz reklamı çıkıyor
- **Değişecek slayt:** ana sayfa hero slaytlarından `uretim-loop.mp4` kullananı (ekranında "C ▽ △ OK" yazan, kalitesiz Regenyal cihaz klibi). Yerine `hero-mikro.mp4` gelir. ≤640 px'te `hero-mikro-dikey.mp4` oynar.
  - `poster` özniteliği poster dosyasıyla doldurulur.
  - Video `autoplay muted loop playsinline preload="metadata"` ile oynar.
  - `prefers-reduced-motion`'da video oynamaz, poster kalır.
- **Okunabilirlik:** video tüm kareyi kapladığı için yazının olduğu sol tarafa perde ekle: `linear-gradient(90deg, rgba(14,42,74,.78) 0%, rgba(14,42,74,.45) 38%, rgba(14,42,74,0) 62%)`. Sağ taraf (küreler ve lazerler) açık kalır. Mobilde perde alttan yukarı uygulanır.
- `uretim-loop.mp4` dosyasını silme; yalnız ana sayfa slaytından çıkar.
- Diğer hero slaytlarına (premium kit vb.) dokunma.

## 2. Renk birliği (en önemli madde)
Şu an CSS'te **87 farklı mavi/lacivert hex** var. Ayrıca aynı değişken farklı değerlerle iki kez tanımlanmış:
- `--cobalt` hem #104068 hem #1E5AA8
- `--ink` hem #0E2235 hem #12365F
- `--hdr-bg` hem #0E2235 hem #12365F

Sonuç: her bölümde başka bir lacivert.
- **Tek kaynak:** revize 13'teki `--k-*` değişkenleri tek doğruluk kaynağı olsun.
  - `--k-d:#12365F`: koyu yüzey. Header, footer, koyu bantlar.
  - `--k-a:#1E5AA8` / `--k-ah:#2468C2`: tüm etkileşim (buton, link, aktif durum, iki tonlu başlığın 2. satırı).
  - `--k-tx:#1A2B3C` gövde metni, `--k-tx2:#5B6B7A` ikincil metin. Başlık metni: `--k-d`.
  - `--k-t1:#1C9AA0` / `--k-t2:#17707A`: yalnız etiketler, numaralar, onay ikonları.
  - `--k-aq:#4CBDB4`: tek vurgu (koyu bant üstündeki buton ve vurgu kelime).
  - Zeminler: `--k-ice:#EAF2FB`, `--k-z:#F4F8FC`, `--k-cd:#F0EEE9`, beyaz.
- **Eski değişkenler:** `--navy`, `--cobalt`, `--ink`, `--hdr-bg`, `--iris`, `--mist-ink`, `--teal` ve benzerlerini yukarıdakilere **takma ad** yap (`--navy: var(--k-d)` gibi). Böylece eski kurallar da aynı rengi alır.
- **Sabit hex'ler:** sabit yazılmış lacivert/mavi hex'leri (#104068, #0E2235, #0B2E4C, #183440, #183846, #28414C, #2B3D47, #2C424E, #293C44 vb.) en yakın tokene çevir. Grileşmiş mavi metin tonları (#5A6B75, #4A5C66, #425A65 vb.) `--k-tx2` olur.
- **Kapsam dışı:** ürün kategorisi renkleri (`--category-tab`) ve kırmızı hata rengi.
- **Koyu bantlar:** ana sayfada şu an 4 koyu blok var: hücre bölümü, Kalite bandı, parlak mavi "Bizim Uzmanlığımız. Sizin Markanız." bandı ve footer.
  - **Hücre bölümü:** koyu kalır (sürükleyici "hücre dünyası"). Ama degradesi yalnız `--k-d` ve onun koyu tonu #0E2A4A'dan oluşsun, teal-yeşil lacivert karışımı olmasın.
  - **Kalite ve Belgeler:** `--k-d` kalır.
  - **Özel üretim (Private Label) bandı:** açık zemine geçer: `--k-cd` ya da `--k-ice`, başlık `--k-d` + `--k-a`, buton dolu `--k-a`. Parlak mavi blok kalkar.
  - **Footer:** `--k-d`.
- **Kontrol:**
  - Değişiklik sonrası CSS'te kalan mavi/lacivert hex sayısını raporla. Hedef: tokenler dışında en fazla 5.
  - Tüm sayfalardan (ana sayfa, kurumsal, ürünler, ürün detay, uzmanlık, bilim, iletişim, Pro giriş) 1440 genişlikte ekran görüntüsü al.

## 3. Rakam tutarsızlığı
**Burcu teyit etti: doğru rakamlar ana sayfadaki rakamlar bandında yazanlar:**
- **15:** yıllık sektörel deneyim
- **20+:** klinik alan
- **38:** yenilikçi ürün
- **34+:** stratejik iş ortağı
- **196+:** kongre ve etkinlik

Sitede başka yerlerde geçen 39 / 35+ / 200+ yanlış. Örnekler: Kurumsal hero rozeti ve binen kart, "39 ürün / 9 grup", "35+ ortak" etiketleri, Klinik Alanlar ve Ürünler başlıkları, yeni Bilim ve Üretim cam kartları.
- Bu rakamları **tek bir IF_CMS kaynağından** (ör. `IF_CMS.rakam`) okut. Tüm sayfalar oradan beslensin, sabit yazılmış rakam kalmasın.
- Metin içinde geçenleri de ("Dokuz grupta 39 ürün" gibi) aynı kaynağa bağla.
- Tüm dosyalarda `39`, `35+`, `200+` ara ve rakam olarak kullanılanları düzelt.

## 4. Klinik Alanlar açılır menüsü: Ürünler menüsüyle aynı yapı
Referans: kanvastaki "Klinik Alanlar · açılır menü". Ürünler mega menüsünün bileşenini yeniden kullan.
- **Sol:** 01–09 numaralı alan listesi (veteriner dahil, Diğer en sonda). Satır üstüne gelince açık zemin; sağda küçük ok.
- **Sağ:** "ÖNE ÇIKAN ALANLAR" etiketi + 3 fotoğraflı kart (4:5, radius 18, sol üstte numara rozeti, altta ad ve tek satır alt başlık):
  - **01 Ortopedi ve Travmatoloji:** "Eklem, kıkırdak, tendon"
  - **05 Dermatoloji ve Estetik:** "Cilt yenilenmesi"
  - **07 Oftalmoloji:** "Göz yüzeyi ve görme"

  Bu üçü WordPress panelinden seçilebilsin (varsayılan bunlar).
- **Alt:** ortada "Tüm Klinik Alanlar ›" → uzmanlik.html.
- Revize 10'daki görsel kart dizisi bu yapıyla değişir; Intrafarma "tüm alanlar" kartı artık gerekmez, yerini alttaki link alır.
- Mobilde menü içinde yalnız liste ve en altta link.

## 5. Hücre: dokunulmazsa kendiliğinden anlatım
- **Tetikleme:** hücre bölümü ekranda en az %50 görünür durumdayken ziyaretçi **8 saniye** hücreye dokunmazsa:
  - Eksozom tomurcuklanma animasyonu kendiliğinden başlar.
  - Sağdan buzlu cam bir panel açılır.
- **Panel:**
  - **Konum ve görünüm:** sağda; masaüstünde 300 px genişlik, mobilde alttan açılan sayfa (bottom sheet). Görünüm: `rgba(255,255,255,.82)`, `backdrop-filter: blur(14px)`, radius 24.
  - **Başlık:** "Hücreler arası mesajcılar"
  - **3 adım**, animasyonla eşzamanlı sırayla vurgulanır:
    1. Kök hücre, içinde büyüme faktörleri taşıyan küçük kesecikler salar.
    2. Eksozom hücreden kopar ve hedef dokuya ilerler.
    3. Hedef hücreye ulaşıp onarım sinyallerini iletir.
  - **Altta:** animasyonla ilerleyen 4 px bir çubuk; kapat düğmesi (aria-label "Kapat").
- **Kurallar:**
  - Ziyaretçi herhangi bir anda hücreye ya da eksozoma dokunursa otomatik mod durur, normal etkileşim devam eder.
  - Otomatik oynatma oturumda bir kez olur (sessionStorage, try/catch).
  - `prefers-reduced-motion`'da animasyon yok, panel statik açılır.
  - Hücrenin ortasına nabız gibi atan bir "Dokun" ipucu ekle (Aqua Splash halka animasyonu).

## 6. Danışma Kurulu kartları: hepsi birlikte görünmeli
Şu an kartların bazıları giriş animasyonunda görünmüyor (data-rv sınıfı yalnız ekrana giren karta ekleniyor).
- IntersectionObserver'ı **tek tek kartlara değil, kart ızgarasına** bağla. Izgara ekrana girince 4 kartın hepsine sırayla `.in` ver (80 ms aralık, .45 s).
- **Güvenlik ağı:** 1,5 sn içinde herhangi bir sebeple `.in` almamış kart kalırsa hepsine ekle.
- Aynı düzeltmeyi aynı reveal deseni kullanan diğer ızgaralara da uygula (iş birlikleri logoları, değerler, ürün kartları).

## 7. Ana sayfaya laboratuvar ve bilim bölümü
Referans: kanvastaki "Ana sayfa · laboratuvar ve hücre bölümü önerisi", üst bölüm.
- **Yer:** Klinik Alanlar'dan sonra, Hücre bölümünden önce. Sayfa akışı: Hero → Klinik Alanlar → **Bilim ve Üretim** → Hücre → Ürünler → Kalite → Rakamlar → Kurul + İş birlikleri → Özel üretim → Footer.
- **Zemin:** `linear-gradient(135deg,#E6F4F2 0%,#EAF2FB 55%,#DDEAF7 100%)` + sağ üstte beyaz radyal ışık. Sağ yarıda `lab-tezgah.webp` yumuşak maskeyle (soldan sağa saydamdan opağa, %55 opaklık).
- **Sol:**
  - Eyebrow "/ BİLİM VE ÜRETİM"
  - İki tonlu başlık "Laboratuvarın / **Hassasiyeti, Kliniğe**"
  - Paragraf
  - Rakamlar IF_CMS.rakam'dan gelen 2 buzlu cam kartta: 15 yıl, 38 ürün
- **Sağ:**
  - Eksozom ürün şişesi (`media/genis/hero-urun.webp`, mix-blend-mode: multiply)
  - Üstünde 3 buzlu cam kart: "Temiz oda üretimi · Regenyal Laboratories, İtalya", "Parti izlenebilirliği", "Eksozom · Kök hücre · HA"
  - Buzlu cam: `rgba(255,255,255,.58)` + blur 14 + 1 px beyaz kenar
- **Alt:** 3 laboratuvar fotoğrafı yan yana (1.3fr 1fr 1fr, yükseklik 300, radius 22). Alttan mavi geçiş, beyaz başlık + alt satır:
  - "Temiz oda üretimi": hero-uretim.webp
  - "Kalite kontrol": lab-tezgah.webp
  - "Kliniğe hazır": regenyal-siringhe.webp
- **Regenyal görseli:** `regenyal-laboratuvar` (adamın olduğu Regenyal görseli) ana sayfada hiçbir yerde kullanılmasın.
- **Mobil:** iki sütun alt alta, fotoğraflar yatay kaydırılır.

## 8. İş birlikleri logoları
Bazı logolar beyaz ya da çok açık olduğu için beyaz kutuda görünmüyor (2. ve 5. logo gibi).
- Logolara `filter: grayscale(1) contrast(1.1)` ve en az %70 opaklık ver; üstüne gelince renkli.
- Açık renkli logolar için kutu zemini `--k-z` olsun.
- Görünmeyen logo kalmamalı.

## Yapma
- Pro alanı işleyişi, prototip adresi, menü davranışları
- Dil dosyaları (yalnız yeni TR anahtarları)
- Gerçek olmayan belge ya da rakam

## Kontrol
- **1440 ve 390 genişlikte ekran görüntüleri:**
  - hero (video + perde)
  - Klinik Alanlar menüsü
  - Bilim ve Üretim
  - Hücre: 8 sn bekleyince panel açılıyor mu?
  - Kalite
  - Rakamlar (tutarlı mı?)
  - Kurul (4 kart birlikte görünüyor mu?)
  - Logolar
  - Özel üretim (artık açık zemin)
  - Footer
- **Renk:** renk raporu (kalan hex sayısı).
- **Kırılma:** diğer sayfalarda bozulma olmamalı.

Commit: "Revize 15: mikroskobik dünya hero videosu, renk tokenleri birleştirildi, Klinik Alanlar menüsü, hücre otomatik anlatım, kurul reveal düzeltmesi, Bilim ve Üretim bölümü"
