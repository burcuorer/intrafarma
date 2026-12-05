# Revize 22: hücre bölümü, Kurumsal video ve iş birlikleri, Klinik Alanlar, soru-cevap

Burcu (05.12), ekran görüntüleriyle.
- **Önce:** kısa planı göster, onay al.
- **Kod:** `v2src/revize22.py`, Revize 21'den sonra.
- **WordPress:** `docs/WP-BEKLEYENLER.md`'ye ekle.
- **Kurallar:**
  - Renkler `--k-*`.
  - Yeni metin yalnız TR.
  - **Pro alanına dokunma:** Pro'daki hücre ve Pro geçişi aynı kalır. Tek istisna madde 5'teki metin bloğu; hücrenin davranışı ve Pro geçişi yine değişmez.

---

## 1. Ana sayfa hücre bölümü
### 1a. Başlık bloğu ("/ BİLİM · Hücreden hücreye mesaj."), Burcu onayladı
- **Kaldır:** Şu an büyük buzlu cam kart var; sol üstü boş, başlık sol altta, metin sağda. Bu kart kalkar.
- **Yeni düzen:** başlık bloğu kartsız, doğrudan bölüm arka planının üstünde.
  - Kapsayıcı: max 1180 px, iki sütun.
  - Sol: eyebrow ve h2, üstten hizalı.
  - Sağ: `c_lede` metni, max 520 px.
  - Boşluklar: üstte 96 px, hücre sahnesine 40 px.
- **Okunurluk:** arka plan videosu açıksa yazının arkasına yalnız hafif bir degrade perde (yazı tarafında %55'ten %0'a).
- **Beyaz bant:** Ekran görüntüsünde header ile bölüm arasında yaklaşık 100 px beyaz bir bant var (önceki bölümün sonu ya da Revize 19'daki hero çekilme efekti). Kaynağını bul ve kaldır.

### 1b. Eski yönlendirmeler kalksın
- **Kaldır:**
  - hücrenin ortasındaki **"Dokun"** dairesi (`k15_dokun`);
  - sahnenin üstündeki **"Hücreye tıklayın"** hapı (`c_hint`).
- **Kalan tek yönlendirme:** Revize 18'deki imleç ikonlu "Hücreler arası iletişimin görünmeyen dünyasını keşfedin." satırı.

### 1c. "▶ Eksozom salgılat" butonu açılır pencereyi açsın
- **Tıklayınca:** Revize 18 madde 5b'deki hikâyenin tamamı bir kez oynar.
  1. Hücreden baloncuk kopar.
  2. Baloncuk büyür ve **üstünde eksozom açılır penceresi** açılır (başlık, 30–150 nanometre, açıklama, 5 etiket, "Eksozom ürünleri").
  3. Alıcı hücreyle birleşme.
- **Şu anki durum:** buton yalnız eksozom salgılatıyor.
- **Açılır pencere:** kendiliğinden kapanmaz. ✕ ile kapanır ya da ziyaretçi hücreye tıklayınca kapanır.
- **Etkileşimsiz otomatik oynatma:** aynı kalır.

### 1d. Hücre sahnesinin arka planı şeffaf olsun (Revize 19'da istenmişti, uygulanmamış)
- **Şu an:** el/imleç işaretinin olduğu hücre sahnesi kutusunun içi opak koyu petrol.
- **İstenen:** sahnenin kendi zemini **%15 opaklık**. Böylece bölümün arka plan videosu sahnenin içinden de görünür.
  - WebGL canvas: `alpha:true`, `setClearColor(..., 0)`.
  - Kutunun CSS zemini: `rgba(18,54,95,.15)`.
- **Kalsın:** kenar çizgisi ve köşe yarıçapı.
- **Ölçüt:** ekran görüntüsünde videodaki laboratuvar tüpleri sahnenin içinden seçilebilmeli.

### 1f. Hücre sahnesi küçülsün, "çizgi film" görüntüsü azalsın
Burcu: hücre çok yer kaplıyor, çizgi film gibi duruyor. Sitenin bir parçası gibi hissettirmeli.
**Bu madde yalnız kurumsal taraf için.** Hücre modeli ve materyali Pro ile ortaksa ayarları kurumsal sahneye özel parametreyle ver, Pro'daki görünüm değişmesin.

**Boyut ve yerleşim**
- **Yükseklik:** sahne masaüstünde **max 560 px** (ya da `62vh`, hangisi küçükse). Şu an neredeyse tam ekran. Mobilde 420 px.
- **Hücrenin boyu:** sahne yüksekliğinin yaklaşık %70'i, ortalı.
- **Çerçeve kalkar:** sahnenin beyaz kenar çizgisi ve kutu görünümü kalkar. Madde 1d'deki şeffaf zeminle hücre doğrudan bölümün içinde durur; kenarlarda yalnız yumuşak bir maske (radial, kenara doğru saydamlaşan).
- **Hizalama:** başlık bloğu (1a), sahne ve 3 adım kartı (1e) aynı 1180 px kapsayıcıda hizalı. Bölüm tek parça okunur.
- **Uzunluk:** bölümün toplam yüksekliği başlık, sahne ve kartlarla birlikte 1440×900 ekranda yaklaşık bir buçuk ekranı geçmesin.

**Görsel dil (daha klinik, daha az oyuncak)**
- **Renkler:** organel renklerinin doygunluğunu yaklaşık %35 düşür. Pembe ve sarıyı sitenin paletine yaklaştır: pembe → `#D9A3B0` civarı, sarı → `#E6D3A0`, mavi tonlar `--k-aq` / `--k-a` ailesi.
- **Parlama:** speküler parlama ve bloom yaklaşık %40 azalsın; yüzey daha mat, cam gibi değil buzlu.
- **Yüzen baloncuklar:** sayı yarıya insin, boyları küçülsün (max 48 px), opaklık %60.
- **Hareket:** "nefes" ve dönme hızı %30 yavaşlasın.
- **Etiketler ve açılır pencere:** sitenin kart diliyle aynı (font, radius 18, `--k-*` renkleri). Mono font yalnız eyebrow'larda kalsın.
- **Ölçüt:** yan yana bakıldığında hücre bölümü ile üstteki/alttaki bölümler aynı sitenin parçası gibi durmalı (renk, ölçek, boşluk).

### 1e. Alttaki 3 adım kartı hep belirgin
- **Şu an:** aktif olmayan kartlar soluk (opacity düşük).
- **İstenen:** 3 kart **her zaman tam opak**, metinler tam okunur.
- **Aktif adım:** yalnız aqua kenar çizgisi ve ikon kutusunun dolu olmasıyla ayrışır. Soluklaştırma yok.
- **Uzun başlık:** 3. kartta eyebrow ("ALICI HÜCREYLE ETKİLEŞİM GERÇEKLEŞTİĞİNDE") iki satıra kırılıyor. Diğer kartlarla hizalı kalsın: başlıklar aynı satırdan başlamalı (eyebrow için `min-height` ver).

## 2. Kurumsal (hakkimizda.html)
### 2a. Tanıtım filmi alanı küçülsün, yanına yazı
- **Şu an:** bina videosu neredeyse tam genişlik ve çok yüksek.
- **Yeni düzen:** iki sütun, kapsayıcı max 1180 px.
  - **Sol (yaklaşık 7/12):** video kartı.
    - Ölçü: 16:9, radius 24, max yükseklik yaklaşık 400 px.
    - Oynatma: muted, loop, autoplay. Kontroller gizli; Revize 19'daki WebKit kuralı burada da geçerli.
    - Üzerinde ortada beyaz yuvarlak ▶ düğmesi. Tıklayınca kontroller açılır ve sesle baştan oynar.
  - **Sağ (5/12):** metin.
    - Eyebrow: "/ TANITIM FİLMİ".
    - h2: "Intrafarma'yı Yakından Tanıyın".
    - Kısa paragraf: "Üretimden kaliteye, bilimden iş birliklerine Intrafarma'nın yolculuğu."
    - Buton: "Filmi İzleyin" (video düğmesiyle aynı işi yapar).
    - Metinler yalnız TR, `k22_film_*`.
- **Mobil:** video üstte, metin altta.
- **YouTube:** Revize 19 4a'daki YouTube seçeneği aynı kalır; kart boyutu aynı.

### 2b. Global İş Birliklerimiz: kayan, dönüşümlü, ince şerit
- **Şu an:** sabit 5 sütunlu büyük logo ızgarası (`#hkPt`, Revize 12). Hem yer kaplıyor hem duruyor.
- **İstenen:** eski kayan hat geri gelsin.
  - **Satırlar:** **3 satır, dönüşümlü yön:** 1. satır sağa, 2. satır sola, 3. satır sağa.
  - **Logo kutuları:** küçük, 140×60 (mobil 116×52); radius 12, ince kenar, gri logo, hover'da renkli.
  - **Aralık:** satır arası 12 px, kutu arası 12 px.
  - **Hız:** satır başına 34–40 sn döngü; satırlar farklı hızda.
  - **Durma:** fare üstündeyken durur, `prefers-reduced-motion`'da durur.
  - **Döngü:** sonsuz, JS klonları `aria-hidden`.
- **Veri:** logolar aynı listeden, satırlara sırayla dağıtılır.
- **Başlık satırı** ("Global İş Birliklerimiz · 34+ üretici ve iş ortağı") aynı kalır.
- **Hedef:** bölümün toplam yüksekliği başlık dahil yaklaşık 380 px'i geçmesin.
- **Ana sayfa:** ana sayfadaki tek satırlık kayan şerit değişmez.

## 3. Klinik Alanlar listesi (uzmanlik.html): 2 satıra dönsün, küçülsün
- **Şu an:** Revize 19'daki 3×3 kural (`#uzG.uz-g` `repeat(3, …)`). Firmanın isteğinde yok, **kaldırılır**.
- **Yeni düzen:**
  - **Masaüstü:** Revize 17'deki gibi **2 satır, 5 + 4**; alt satır ortalı.
  - **Kart:** genişliği yaklaşık 200 px, görsel kare, alan adı altında.
  - **Kart dili:** Revize 19'daki gölge ve opaklık dili kalabilir; yalnız ölçü küçülür.
  - **Tablet:** 3 sütun. **Telefon:** 2 sütun.
- **Ölçüt:** liste 1440 genişlikte tek ekrana sığmalı (hero altında).

## 4. Soru-cevap bölümleri: tek düzen (Bilim sayfasındaki gibi)
- **Örnek:** Bilim sayfasındaki "/ SORU VE CEVAP · Endikasyonlar ve Tedaviler" bölümü (Burcu'nun son görseli).
  - **Sol (yaklaşık 4/12):** eyebrow ve büyük h2; masaüstünde `position: sticky; top: 120px`.
  - **Sağ (8/12):** akordeon.
    - **Satır:** üstte ve altta ince çizgi; satır iç boşluğu 32 px dikey.
    - **Soru:** 24–26 px, `--k-d`, kalın.
    - **Buton:** sağda 44 px yuvarlak + düğmesi; açıkken − olur.
    - **Yanıt:** 17 px, satır yüksekliği 1.7, max 720 px; açılış .3 s.
  - **Bölüm boşluğu:** üst ve alt 120 px (mobil 72 px). Çevresinde başka kutu veya zemin yok, beyaz zemin "nefes alır".
- **Nerede:** sitedeki bütün soru-cevap bölümleri tek bileşene geçer.
  - Kurumsal SSS (`k12-sss`);
  - ana sayfa ve ürün sayfalarındaki SSS'ler (varsa);
  - Bilim sayfası (örnek, aynı kalır).
  - Pro'daki SSS'ye dokunma.
- **Sıkışık örnekler:** Bir bölümün iki yanında başka kutu varsa, sağ tarafı daraltan kart ya da zemin varsa bunları kaldır.

## 5. Pro "Genel bakış": hücrenin önündeki "Eksozom nedir?" metni
Pro ana ekranında sağdaki eksozom hücresinin altında bir metin var.
- **Sorun:**
  - Metin hücrenin alt kenarına biniyor, ortalı ve sağ sütuna sıkışmış ("yığılmış").
  - Font küçük ve ince, açık zeminde zor okunuyor.
- **Yerleşim:**
  - Metin hücrenin **üstüne binmesin**. Hücreyle arasında en az 24 px boşluk olsun; gerekiyorsa hücre sahnesi biraz küçülsün ya da yukarı kaysın.
  - Alttaki 3 karta (Ürün kütüphanesi · Teknik belgeler · Bilimsel kanıt) en az 40 px kalsın.
  - Metin bloğu **sola hizalı**, ortalı değil.
  - Sağ sütunun sol kenarından başlar ("Lipit çift katman" etiketinin hizası).
  - Max 560 px.
- **Zemin:** okunurluk için hafif buzlu cam kart.
  - `rgba(255,255,255,.6)`, `backdrop-filter: blur(12px)`
  - radius 18, iç boşluk 20×24, ince `rgba(18,54,95,.08)` kenar.
- **Tipografi:** sitenin ana yazı fontu; mono değil.
  - **Başlık** "Eksozom nedir?": 22 px, 700, `--k-d`.
  - **Metin:** 17 px, 400, satır yüksekliği 1.6, `--k-tx`.
  - Ortalı ve italik değil.
- **Mobil:** metin hücrenin altında tam genişlikte, 16 px.
- **Metin:** aynı kalır.
- **Etiketler:** hücre etrafındaki etiketlere (Lipit çift katman, Parakrin sinyal, EV · 30–150 nm, Canlı zar) dokunma.

## Kontrol
- **Pro Genel bakış:** 1440 ve 390 ekran görüntüsü (metin hücreye binmiyor, sola hizalı ve okunur).

- **1440 ve 390 ekran görüntüleri:**
  - ana sayfa hücre bölümü: başlık, sahne (video içinden görünüyor mu, boyu, renkler), 3 kart; öncesi ve sonrası yan yana;
  - "Eksozom salgılat" tıklanınca açılır pencere;
  - Kurumsal: tanıtım filmi ve iş birlikleri (hareketin 2 anı);
  - Klinik Alanlar listesi;
  - Kurumsal ve Bilim soru-cevap.
- **Kırılma:** Pro'daki hücre ve Pro geçişi bozulmamış olmalı.

Commit: "Revize 22: hücre başlığı kartsız, Dokun/ipucu kalktı, Eksozom salgılat açılır pencereyi açar, sahne %15 şeffaf, adım kartları hep belirgin; Kurumsal film iki sütun, iş birlikleri 3 satır dönüşümlü kayan şerit; Klinik Alanlar 2 satır; soru-cevap tek düzen"
