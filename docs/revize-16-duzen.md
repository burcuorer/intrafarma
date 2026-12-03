# Revize 16: düzen düzeltmeleri (Burcu'nun 04.12 ekran görüntüleri)

Önce kısa planı göster, onay al. Kod: `v2src/revize16.py` (transform.py'de en son revizeden sonra). Birebir eşleşme; eşleşmezse dur.
- **WordPress:** temayı da güncelle.
- **Dil:** yeni metinler yalnız TR.
- **Renkler:** revize 15'teki `--k-*` tokenleri; yeni sabit hex yazma.

---

## 1. Ana sayfa: Ürünler bölümü beyaz zemin
- **Zemin:** teal zemin (`hs hp band tint`) kalkar, beyaz olur.
- **Premium kit kartı:** `--k-z` (#F4F8FC) zemin, radius 24, gölge `0 18px 40px rgba(18,54,95,.08)`.
- **9 grup listesi:**
  - Aynı kalır; çizgiler 1 px `#E6EEF6`.
  - Üstüne gelince yalnız yazı ve ok `--k-a` olur, satır 4 px sağa kayar (.25 s).
- **Katalog butonu:** "Ürün kataloğu" dolu `--k-a`.

## 2. İş birlikleri şeridi ve Özel Üretim (Private Label) bandı
- **Logo şeridi:**
  - **Başlık satırı:** soldan "Global İş Birliklerimiz" (24 px, 700, `--k-d`), ortada uzayan 1 px çizgi, sağda "34+ ortak". Rakam IF_CMS.rakam'dan.
  - **Boşluk:** üst/alt 64 px.
  - **Bitişiklik:** şerit bir önceki bölüme yapışık durmasın.
- **Özel Üretim bandı:** tam genişlik blok yerine max 1280 içinde yuvarlak köşeli bir kutu.
  - **Kutu:** radius 28, zemin `--k-cd` (#F0EEE9), padding 56.
  - **Sol (flex 1.2):**
    - Eyebrow "PRIVATE LABEL" (`--k-t2`)
    - Başlık 44 px, iki ton: "Bizim Uzmanlığımız. / **Sizin Markanız.**"
    - Açıklama 16 px
    - Normal boy hap buton "Birlikte Geliştirelim →", dolu `--k-a` (tam genişlik çubuk kalkar)
  - **Sağ (flex 1):** ürün/ambalaj görseli, radius 22, kutunun sağ kenarına taşabilir. Mevcut özel üretim görseli varsa onu kullan, yoksa `media/genis/portfolio-regenflex-studio.webp`.
  - **Mobil:** alt alta.

## 3. Ana sayfa Klinik Alanlar şeridi: daha uzun kartlar ve akış hissi
- **Kart boyutu:** masaüstünde yaklaşık 360×480 (4:5), gap 20. Kart stili aynı kalır (numara rozeti, alttan degrade, başlık, ok).
- **Hizalama:** Sol sütun (başlık, haplar, "Tüm Klinik Alanlar", oklar, sayaç, ilerleme çizgisi) `display:flex; flex-direction:column; justify-content:space-between` olsun. Okların bulunduğu alt satır kartların alt kenarıyla aynı hizaya otursun; kart yüksekliğini sol sütun da alsın.
- **Devamı var hissi:**
  - Şerit sayfanın sağ kenarına kadar taşar. Masaüstünde 3 tam kart + 4. kartın yaklaşık %40'ı görünür; sağ kenarda 80 px beyaza solan yumuşak bir geçiş olur.
  - **Otomatik kayma:** 4 sn'de bir kendiliğinden bir kart kayar (.6 s, `cubic-bezier(.2,.7,.2,1)`). Fare şeridin üstündeyken, sekme görünmezken ve `prefers-reduced-motion`'da durur.
  - **Sürükleme:** fareyle sürükleyerek kaydırma, imleç `grab` / `grabbing`. Dokunmatikte scroll-snap.
  - **Giriş hareketi:** bölüm ilk kez görününce kartlar sağdan sola 40 px kayarak sırayla girer (60 ms aralık).
  - **İlerleme:** ilerleme çizgisi ve "01 / 09" sayacı kaymayla senkron.
  - **Sonsuz döngü:** sonda başa sarmak yerine akış sürsün (klonlarla). Ekran okuyucu için klonlar `aria-hidden`.

## 4. "Bilim ve Üretim" bloğu ana sayfadan Bilimsel Platform'a taşınır
- **Yer:** Revize 15 madde 7'deki blok (cam kartlar, şişe, 3 laboratuvar fotoğrafı) ana sayfada değil, **bilim.html'in girişinde** olsun: hero'nun hemen altında ya da hero'nun yerine.
- **Şişe görseli:** beyaz zemini yüzünden kutu gibi duruyor. Zemini şeffaf bir sürüm kullan; yoksa görseli radius 24'lü beyaz bir kartın içine koy, çevresi degradeye karışsın. Çıplak beyaz dikdörtgen kalmasın.
- **Ana sayfadaki laboratuvar hissi:** hücre bölümüne bağlanır.
  - Hücre bölümünün başlık alanının arkasında `media/video/lab-tezgah.mp4` %25 opaklıkla oynar (koyu zemine karışacak şekilde). Mobilde yalnız poster.
  - Ardından `flakon-dna.mp4` (revize 15'teki yerleşim) aynı bölümde kalır.
  - Böylece ana sayfada ayrı bir blok olmadan laboratuvardan hücreye tek akış olur.
- **Revize 15 ile çakışma:** Revize 15 uygulanmadıysa madde 7'yi doğrudan bilim.html'e uygula.

## 5. Kurumsal: Vizyon / Misyon / Kalite, fotoğraf + sekmeler (A seçeneği)
Üç renkli kare kart kalkar. Yerine tek bölüm, max 1280, iki sütun, gap 64, ortalı:
- **Sol (flex 1):** `media/genis/lab-eldiven.webp` (eldivenli el, ışığa tutulmuş tüp), radius 28, yükseklik 460, object-fit cover, object-position `70% 50%`.
- **Sağ (flex 1):**
  - Eyebrow "/ BİZİ YÖNLENDİREN İLKELER" ve iki tonlu başlık "Vizyon, Misyon / **ve Kalite**".
  - **Sekme çubuğu:**
    - Üç sekme: Vizyon · Misyon · Kalite Politikası. Yazı 16 px 700.
    - Aktif sekme `--k-a` yazı ve 2 px `--k-a` alt çizgi; pasif `--k-tx2`. Çubuğun altında 1 px `#E6EEF6` çizgi.
  - **İçerik:** sekmenin metni (mevcut yer tutucular). Metin değişirken .25 s yumuşak geçiş (fade + 6 px yukarı).
  - **Kalite sekmesi:** altında "Sertifikalar ve belgeler →" linki (#kalite bandına).
- **Erişilebilirlik:** `role="tablist"`, `role="tab"`, `aria-selected`, ok tuşlarıyla gezinme.
- **Mobil:** fotoğraf üstte (yükseklik 260), sekmeler yatay kayar.

## 6. Markanıza Özel Üretim sayfası (uretim.html) düzeni
- **Giriş alanı:**
  - Başlık header'ın altında kesiliyor. Giriş alanının üst padding'ini header yüksekliği + 56 px yap.
  - Başlık 48 px, max 1280 içinde sola hizalı. Alt metin 18 px, max 560 px.
  - Arka plan fotoğrafı sağda kalsın, solda beyaz geçiş.
- **Form kartı:** şu an girişin üstüne biniyor (negatif margin), bindirme kalkar.
  - Girişin altında, max 1280 içinde iki sütun, gap 48, `align-items:start`. Solun ve sağın üst kenarları aynı hizada.
  - **Sol (flex 0.8):** "Süreç nasıl işler?" başlığı ve adımlar (mevcut dikey çizgili liste).
  - **Sağ (flex 1.2):** form kartı. Beyaz, radius 24, 1 px `#E6EEF6` kenar, padding 40.
  - Form alanları iki sütun (Firma / Ad soyad, E-posta / Telefon), mesaj tam genişlik, onay kutusu, gönder butonu.
- **Ölçü:** sayfa genelinde bölüm aralığı 96 px.
- **Mobil:** tek sütun, form adımlardan sonra.

## 7. Alan sayfası bannerları kırpılmasın (uzmanlik.html?alan=…)
Bannerlar 21:9 (3168×1344) üretildi ve sol %50–55'leri yazı için boş. Şu an alan, yazı sütunuyla bölündüğü için üstten ve alttan kırpıyor: yüzler ve iğne kesiliyor.
- **Hero yapısı:**
  - Tam genişlik, `aspect-ratio: 21/9; max-height: 680px; min-height: 460px`. Görsel `object-fit:cover; object-position: 70% 40%` (alan bazında IF_CMS odak noktası varsa o).
  - Görselin tamamı ya da tamamına yakını görünür.
- **Yazı:** banner'ın boş sol yarısının üstünde.
  - **İçerik:** breadcrumb, "/ KLİNİK ALAN", alan adı (48–56 px, `--k-d`), alt başlık (`--k-a`), açıklama (max 520 px).
  - **Okunabilirlik:** sol tarafa `linear-gradient(90deg, rgba(255,255,255,.92) 0%, rgba(255,255,255,.75) 32%, rgba(255,255,255,0) 55%)`.
  - **Alt kenar:** 80 px beyaza geçiş; "Bu Alandaki Ürünler" bölümüne yumuşak bağlansın.
- **Mobil (≤760 px):** banner 16:10 oranında üstte, odak sağ yarı (`object-position: 78% 40%`). Yazı banner'ın altında beyaz zeminde.
- **Kontrol:** 9 alanın hepsini (veteriner dahil) 1440 ve 390'da ekran görüntüsüyle kontrol et. Hiçbir yüz, organ ya da iğne kesilmesin.

## Yapma
Pro alanı, prototip adresi, menü davranışları, dil dosyaları (yalnız yeni TR anahtarları).

## Kontrol
- **Masaüstü (1440):**
  - ana sayfa Ürünler, İş birlikleri ve Özel Üretim kutusu
  - Klinik Alanlar şeridi: hizalama, otomatik kayma, sürükleme
  - bilim.html girişi
  - Kurumsal sekmeler: üçü de tıklanmış hâlde
  - uretim.html
  - 9 alan sayfası
- **Mobil (390):** hepsinin mobil ekran görüntüsü.
- **Kırılma:** diğer sayfalar bozulmamış olmalı.

Commit: "Revize 16: düzen düzeltmeleri (beyaz ürünler, özel üretim kutusu, uzun ve akan alan şeridi, bilim bloğu bilim sayfasına, kurumsal sekmeler, üretim sayfası, tam görünen alan bannerları)"
