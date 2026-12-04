# Revize 18: müşteri dosyası "Website Çalışması 3" (05.12.2026)

Kaynak: müşterinin üçüncü revizyon dosyası. Burcu: "istediklerini yapalım, sorularımı onayda sorarım".
Önce kısa planı göster, onay al.
- **Kod:** `v2src/revize18.py`, revize 17 ve eklerinden sonra. Birebir eşleşme, eşleşmezse dur.
- **WordPress:** temayı da güncelle.
- **Dil:** yeni metinler yalnız TR; diğer dillere çeviri ekleme. Mevcut çevirisi olan anahtarların TR'si değişiyorsa diğer diller şimdilik eski çeviride kalsın.
- **Renkler:** `--k-*` tokenleri.
- **Metinler:** müşterinin yazdığı metinler **harfi harfine** girilir (yalnız aşağıda belirtilen yazım düzeltmeleri hariç).
- **Veri:** yeni metinlerin hepsi IF_CMS / WordPress'te düzenlenebilir alan olsun.

Repoda hazır: `media/genis/intrafarma-bina.webp` (müşterinin mevcut sitesindeki Intrafarma logolu bina görseli, 810×559). Düşük çözünürlük; ileride Gemini'de yenilenecek, dosya adı aynı kalacak.

---

## 1. Ana sayfa hero'su: 3 slogan, 3 görüntü, 3 buton
Hero slayt sistemi 3 slayta iner, bu sırayla. Her slaytın kendi videosu, sloganı, kısa metni ve butonu var. Slayt geçişleri mevcut kontrollerle (oklar, noktalar, duraklat) çalışır.
- **Mevcut başlık/metin anahtarları:** hero'daki eski sloganlar kalkar.
- **Video kuralları:** revize 15'teki gibi (poster, ekran dışında dur, reduced-motion'da poster).

### Slayt 1: hücre
- **Video:** `media/video/hero-mikro.mp4` (mobil: `hero-mikro-dikey.mp4`).
- **Slogan (h1):** Bilimin en küçük yapı taşından, yaşamın en büyük değerine.
- **Metin:** Yaşamın temel yapı taşı olan hücreyi odağımıza alıyor, hücresel iletişim ve doğal yenilenme mekanizmalarından ilham alan teknolojilerle rejeneratif tıbbın gelişimine katkı sağlıyoruz.
- **Buton:** "Hücresel Tedavileri Keşfet" → ana sayfadaki hücre bölümüne kaydırır (#hucre). Hücre bölümü görünür olunca otomatik oynatma (madde 5) başlar.

### Slayt 2: bilim ve portföy
- **Video:** `media/video/lab-siringa.mp4` (açık zemin; yazı koyu `--k-d`, perde beyaz: `linear-gradient(90deg,rgba(255,255,255,.88),rgba(255,255,255,0) 58%)`).
- **Slogan:** Bilimden ilham alıyor, geleceğe değer katıyoruz.
- **Metin:** Dünyadaki bilimsel ve teknolojik gelişmeleri odağımıza alıyor, uluslararası iş birliklerimiz ve sürekli gelişen ürün portföyümüzle farklı uzmanlık alanlarına yenilikçi sağlık çözümleri sunuyoruz.
- **Buton:** "Ürün Portföyümüzü Keşfedin" → urunler.html.

### Slayt 3: premium kitler
- **Video:** mevcut `media/video/premium-loop.mp4` (kutuların girdiği video aynen kalır).
- **Üst etiket (eyebrow):** Premium Kitler
- **Slogan:** Bilimsel Birikimin Yeni İmzası
- **Alt başlık:** Özgün Protokolleri ile İntrafarma Ardışık Tedavi Platformu
  - Müşteri büyük harfle yazmış. Başlık stilimizle (Her Kelimenin Baş Harfi Büyük) yaz; isterlerse büyük harf `text-transform` ile yapılır.
- **Ürün satırı:** Plusflex Kit · ArthroPlus Kit · Regenflex Kit (ayraç orta nokta; ürün adları sitedeki yazımıyla).
- **Metin:** Farklı Klinik İhtiyaçlara Yönelik, Bilimsel Olarak Desteklenen Premium Kit Çözümleri
- **Buton:** mevcut "Premium Kitleri İnceleyin".
- **Ürünler bölümü:** ana sayfa Ürünler bölümündeki premium kart başlığı da aynı ("Bilimsel Birikimin Yeni İmzası"), değişmez.

## 2. Ana sayfa Ürünler bölümü
- **Eyebrow:** "/ Ürünler" kalır.
- **Başlık:** "Dokuz Grupta Ürün Portföyü" → **"Uzmanlığımızın Ürüne Dönüşen Yüzü"**
- **Alt başlık (yeni, başlığın altında 20 px `--k-a`):** "Kapsamlı Ürün Portföyümüz"
- **Kısa metin:** "Hücresel teknolojilerden ortobiyolojik ürünlere, takviye edici gıdalardan yenilikçi sağlık teknolojilerine uzanan kapsamlı ürün portföyümüzü keşfedin."
- **Liste:**
  - Ürün grubu listesindeki **01–09 numaraları kalkar**. Yerine küçük madde işareti gelir: 8 px `--k-aq` dolu daire.
  - Satır yapısı ve hover aynı kalır. Grupların sırası aynı.
- **Mega menü:** Ürünler mega menüsündeki numaralar **kalır**; müşteri yalnız ana sayfa bölümünü söyledi. Onayda soracağız.

## 3. Ürün görselleri: 3 boyutlu kutu görünümü (geçici CSS çözümü)
Müşteri ürünlerin yalnız ön yüzle değil, 3 boyutlu kutu olarak görünmesini istiyor; yansımalı geçiş olabilir. Gerçek 3D render'lar ileride Blender'da üretilecek. Şimdilik **CSS 3D kutu bileşeni** yap. Görsel dosyası değişince bileşen aynen kalsın.
- **Bileşen `.box3d`:** ürünün ön yüz fotoğrafı ön yüz olarak kullanılır.
  - **Yan yüz:** sağda, `rotateY(90deg)`, kutu derinliği ürün oranına göre, varsayılan ön genişliğin %22'si. Ön görselin sağ kenarından 1 px'lik dilim yatay uzatılarak (`background-size` ile) ya da ürünün baskın renginde degrade ile doldurulur, %18 koyulaştırılır.
  - **Üst yüz:** `rotateX(90deg)`, açık ton.
  - Kutu `perspective: 1200px` içinde `rotateY(-22deg) rotateX(6deg)` durur.
  - **Hover:** `rotateY(-10deg)` (.5 s).
  - **Yansıma:** altta yumuşak yansıma, `-webkit-box-reflect: below 2px linear-gradient(transparent 70%, rgba(255,255,255,.25))`, desteklenmiyorsa sahte yansıma katmanı.
- **Nerede:**
  - **Kutu ürünler:** premium kitler (hero slayt 3 dışındaki yerler), ana sayfa Ürünler kartı, ürün listesi kartları, ürün detay hero'su, mega menü premium kartları.
  - **Kutu olmayanlar:** şişe/flakon ürünler (MKH, eksozom vb.) kutu değil, bileşen uygulanmaz.
  - **Veri alanı:** her ürüne `kutu: true/false` alanı ekle. Varsayılan: adında "Kit" geçenler ve kutu fotoğrafı olanlar true.
- **Gerçek 3D render:** WordPress'te ürün başına isteğe bağlı bir "3D kutu görseli" alanı olsun. Doluysa CSS kutu yerine o görsel gösterilir.

## 4. Ana sayfa İletişim bölümü: Regenyal yerine Intrafarma binası
- **Görsel:** ana sayfanın iletişim bloğundaki Regenyal fotoğrafı kalkar; yerine `media/genis/intrafarma-bina.webp`.
  - `object-fit:cover`, `object-position: 40% 40%` (logo görünür kalsın).
  - Görsel küçük olduğu için alan genişliği 640 px'i geçmesin; gerekirse radius 24'lü kart içinde.
- **Alt yazı:** Intrafarma'nın kendi binası olarak gösterilir, müşteri istedi. "Üretim ortağımız" gibi bir alt yazı **kullanma**.
- **Değiştirilebilirlik:** WordPress'te bu görsel değiştirilebilir olsun (ileride yüksek çözünürlüklü sürüm gelecek).

## 5. Hücre ve eksozom animasyonu: metinler ve otomatik oynatma
### 5a. Metin değişiklikleri
- **Yönlendirme:** "İPUCU" yazısı ve kutusu kalkar.
  - **Yerine:** fare imleci ikonu (tıklama dalgası olan inline stroke SVG, `--k-aq`) + metin: **"Hücreler arası iletişimin görünmeyen dünyasını keşfedin."**
  - **Mobil:** ikon parmak/dokunma ikonuna döner, metin aynı.
- **Eksozom etiketleri:**
  - "Lipit zar" → **"Lipit Membran"**
  - Yeni etiket **"Sitokinler"**: mevcut 4 etikete (Proteinler, mRNA ve miRNA, Büyüme faktörleri) eklenir. Konumu eksozomun sol altı, diğer etiketlerle çakışmasın.
- **Eksozom açıklaması (yeni metin, harfi harfine):**
  > Eksozomlar, çift katmanlı lipit zarla çevrili, proteinler, RNA'lar ve çeşitli biyolojik sinyal molekülleri taşıyan 30-150 nm boyutunda veziküllerdir. Hücresel iletişimde, inflamatuvar süreçlerin modülasyonunda, doku onarımı ve rejenerasyonla ilişkili biyolojik mekanizmalarda rol oynamaktadır.

  (Metinde "lipit zar" geçiyor, etikette "Lipit Membran". Müşteriye onayda soracağız. Metni şimdilik müşterinin yazdığı gibi bırak.)
- **3 adımlı anlatım:** müşterinin gönderdiği ekran görüntüsündeki gibi. Revize 15'teki paneldeki 3 adımın yerine geçer.
  1. **Hücreye tıklandığında**: "Her mesaj bir hücrede başlar." / "Hücreden eksozomlar salınmaya başlar."
  2. **Eksozoma tıklandığında**: "Bir kesecikten çok daha fazlası." / "Eksozom büyüyerek içindeki moleküler bileşenleri gösterir."
  3. **Alıcı hücreyle etkileşim gerçekleştiğinde**: "Mesaj iletilir. İletişim başlar." / "Eksozomun alıcı hücreyle etkileşimi görselleştirilir."

  Her adımda solda küçük ikon (tıklama, genişletme, bağlantı), üstte küçük adım etiketi, altında kalın başlık ve açıklama. Aktif adım vurgulu, diğerleri soluk.

### 5b. Otomatik oynatma: hücreden kopan baloncuk ve üstünde eksozom pop-up'ı
Ziyaretçi etkileşmezse animasyon kendi kendine bütün hikâyeyi oynatsın.
- **Tetikleyici:**
  - Hücre bölümü ekranda en az %50 görünür hâldeyken 6 sn etkileşim olmazsa,
  - ya da hero slayt 1'deki "Hücresel Tedavileri Keşfet" butonuyla gelinince hemen.
- **Sıra** (toplam yaklaşık 14 sn, sonra döngü):
  1. **(0–3 sn) Hücre:** hücre hafifçe "nefes alır" (scale 1→1.03). Yüzeyinde bir tomurcuk büyür ve **yuvarlak saydam bir baloncuk (eksozom) hücreden kopar**. Aynı anda adım 1 vurgulanır.
  2. **(3–9 sn) Eksozom:** baloncuk hücreden 120–160 px uzaklaşıp durur ve büyür. **Baloncuğun hemen üstünde bir pop-up açılır:**
     - **Görünüm:** buzlu cam kart, beyaz %88, blur 14, radius 18, max 320 px.
     - **Konum:** baloncuğa ince bir çizgi/ok ile bağlı.
     - **İçerik:** başlık "Eksozom" ve madde 5a'daki eksozom açıklaması. Altında 5 küçük etiket hapı: Lipit Membran · Proteinler · mRNA ve miRNA · Büyüme Faktörleri · Sitokinler.
     - **Etiketler:** baloncuğun içinde eşzamanlı belirir (mevcut etiket çizgileri).
     - Adım 2 vurgulanır.
  3. **(9–13 sn) Alıcı hücre:** pop-up kapanır. Baloncuk alıcı hücreye doğru ilerler ve onunla birleşir; alıcı hücrede yumuşak bir ışıma dalgası çıkar. Adım 3 vurgulanır.
  4. **(13–14 sn) Döngü:** kısa duraklama, döngü başa döner.
- **Kullanıcı devralması:** ziyaretçi herhangi bir anda tıklarsa otomatik oynatma durur, kaldığı yerden manuel etkileşim devam eder. 20 sn hareketsizlikten sonra otomatik oynatma tekrar başlar.
- **Görünürlük:** bölüm ekrandan çıkınca durur. `prefers-reduced-motion`'da animasyon yok: hücre, eksozom ve etiketli pop-up statik gösterilir, 3 adım liste hâlinde.
- **Mobil:** pop-up baloncuğun altında, tam genişliğe yakın (ekran kenarından 16 px), metin 14 px.
- **Kapsam:** bu otomatik oynatma revize 15'teki "8 sn sonra açılan yan panel"in yerine geçer; yan panel kalkar.
- **Pro alanı:** Pro'daki hücre ve Pro geçişindeki hücre bölünmesi **etkilenmesin**.

## 6. Pro alanı giriş ekranı (beyan penceresi)
- **Başlık:** **Sağlık Profesyonellerine Özel Bilgi Platformu**
- **Metin (iki paragraf, harfi harfine):**
  > Bilimsel birikimi, yenilikçi sağlık teknolojileriyle buluşturan INTRAFARMA, sağlık profesyonellerine özel bir bilgi ve keşif alanı sunar.
  >
  > Bu platformda yer alan bilimsel ve teknik ürün bilgileri yalnızca sağlık profesyonellerine yöneliktir. Hasta bilgilendirmesi veya tavsiye yerine geçmez. İçeriklere erişmek için lütfen mesleki statünüzü beyan ediniz.
- **Etiket değişiklikleri:**

  | Mevcut | Yeni |
  |---|---|
  | Mesleğiniz | Mesleki Unvanınız |
  | Devam et | İntrafarma Pro'ya Giriş Yap |
  | Kurumsal siteye dön | Kurumsal Web Sitesine Dön |
  | Sağlık çalışanı / profesyoneli olduğumu beyan ederim. | Sağlık profesyoneli olduğumu ve içeriklere mesleki amaçlarla eriştiğimi beyan ederim. |

  Müşteri "Ünvan" yazmış; TDK yazımı "Unvan". **"Unvan"** kullan, onayda Burcu müşteriye belirtecek.
- **Meslek listesi:** bu sırayla, eskisinin yerine.
  1. Hekim
  2. Eczacı
  3. Hemşire / Ebe
  4. Fizyoterapist
  5. Sağlık Teknikeri
  6. Biyolog
  7. Diğer Sağlık Profesyoneli
- **"Diğer Sağlık Profesyoneli":** seçilince altında **"Unvanınızı yazınız"** metin alanı açılır (zorunlu olur, .25 s yumuşak açılma). Diğer seçeneklerde gizlenir.
- **Eski seçenekler:** listede olmayanlar (ör. Veteriner Hekim) kalkar. Onayda soracağız: veteriner alanı ayrı olduğu için müşteri "Veteriner Hekim" isteyebilir.
- **Ortak bileşen:** aynı beyan penceresi kullanılıyorsa (ürün sayfası onayı, Pro geçişi) hepsinde aynı metinler.
- **Beyan mantığı:** hatırlama süresi ve Pro'ya geçiş animasyonu **değişmez**.

## Yapma
- Pro alanının işleyişi (yalnız giriş penceresinin metinleri ve meslek listesi değişir)
- Prototip adresi
- Menü davranışları
- Diğer dillere çeviri

## Kontrol
- **1440 ve 390 ekran görüntüleri:**
  - hero'nun 3 slaytı
  - ana sayfa Ürünler (numarasız liste, yeni başlıklar)
  - 3D kutu: ürün kartı, ürün listesi, ürün detay; hover hâli
  - ana sayfa iletişim (bina)
  - hücre: otomatik oynatmanın 3 anı (kopma, baloncuk + pop-up, alıcı hücre) ve manuel tıklama
  - Pro giriş penceresi (Diğer seçili ve seçili değil)
- **Kırılma:** diğer sayfalar ve Pro bozulmamış olmalı.

## Onayda Burcu'nun müşteriye soracakları (kod işi değil, not)
1. 3D kutular için ürünlerin yan ve üst yüz fotoğrafları (gerçek render için).
2. Eksozom metninde "lipit zar" mı, "lipit membran" mı?
3. Meslek listesine "Veteriner Hekim" eklensin mi?
4. Ürünler mega menüsündeki numaralar da kalksın mı?
5. "Ünvan / Unvan" yazımı.

Commit: "Revize 18: müşteri dosyası 3 (hero 3 slogan, ürünler başlıkları ve numarasız liste, CSS 3D kutu, iletişimde Intrafarma binası, hücre metinleri ve otomatik eksozom anlatımı, Pro giriş penceresi)"
