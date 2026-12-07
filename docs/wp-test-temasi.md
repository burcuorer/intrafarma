# WordPress test teması (Revize 27'den sonra)

Burcu (05.12): eksik materyaller ve çeviriler tamamlanmadan WordPress uyumlu bir **test teması** hazırlanıp test.intrafarma.com.tr üzerinde denensin. Bu, CLAUDE.md akışındaki WordPress aşamasının başlangıcı; Burcu onay verdi.

- **Ne zaman:** Revize 24, 26 ve 27 uygulanıp GitHub Pages'te yayınlandıktan sonra başla.
- **Önce:** kısa planı göster, onay al.
- **Mevcut altyapı:** `v2src/wp/` ve `v2src/build_wp.py`. Sıfırdan yazma, bunları güncelle.
- **Bekleyen işler:** `docs/WP-BEKLEYENLER.md`'deki bütün maddeler (Revize 12–27) temaya işlenir.

## 1. Temel ilke: içerik serbest, tasarım kilitli
Müşteri ekibine **içerikte en geniş hareket özgürlüğü**, **tasarımda sıfır değişiklik izni**.

| Serbest (ekle / sil / değiştir) | Kilitli (göremez, değiştiremez) |
|---|---|
| Ürünler: ekle, sil, düzenle | Sayfa iskeleti, bölümlerin sırası ve yerleşimi |
| Yazılar (Bilimsel Platform, Güncel, hekim röportajları, makale özetleri): ekle, sil, düzenle | Renkler, fontlar, boşluklar, CSS |
| Bütün metinler (başlık, açıklama, buton yazıları) | Header ve footer yapısı, menü düzeni |
| Bölümlerin **görselleri, videoları, klipleri, posterleri** (yerleşim aynı kalır) | Tema değiştirme, tema/eklenti dosya düzenleyici |
| Soru-cevap maddeleri, iş ortağı logoları, kurul üyeleri, belgeler: ekle, sil | Özelleştirici (Customizer), widget'lar, sayfa şablonu seçimi |
| Rakamlar (15 / 20+ / 38 / 34+ / 196+) | Hücre animasyonu, Pro geçişi ve Pro'nun işleyişi |
| YouTube bağlantıları (tanıtım, basın, ürün uygulama videoları) | Eklenti kurma, kaldırma |
| İletişim bilgileri, sosyal medya, form alıcı e-postaları | Kullanıcı ve rol yönetimi |

Not: CLAUDE.md'de "büyük videolar kilitli" yazıyor. Burcu'nun son kararı: bölüm videoları değiştirilebilir, **yerleri değiştirilemez**. Bu kural geçerli.

## 2. Roller
- **Yönetici (Burcu):** her şey.
- **Yeni rol "Intrafarma Editör"** (müşteri ekibi). Yalnız 1. maddedeki serbest alanlara yetkisi var.
  - **Görünür menüler:** Intrafarma menüsü, Ortam (Medya), Yazılar, Talepler, Profil.
  - **Yetkisi olmayanlar:** `switch_themes`, `edit_themes`, `edit_theme_options`, `install_plugins`, `activate_plugins`, `edit_plugins`, `edit_users`, `manage_options`.
- **Sitede:** `wp-config` için `DISALLOW_FILE_EDIT` önerisi kurulum notuna yazılır (dosyayı Burcu ekler).
- **Sabit sayfalar** (Ana sayfa, Kurumsal, Klinik Alanlar, Ürünler, Bilim, Özel Üretim, İletişim) şablonla çizilir.
  - Blok düzenleyici bu sayfalarda kapalı.
  - Editör bu sayfaları silemez, şablonunu değiştiremez.

## 3. Panel ("Intrafarma" menüsü): ne düzenlenebilir
Mevcut alt menüler korunur; eksikler eklenir. Her alanda **"Varsayılana dön"** düğmesi olur. Boş bırakılan alan sitedeki varsayılanı gösterir.

1. **Ürünler:** liste ölçeklenir (~35+, sınırsız), arama ve klinik alana göre süzme.
   - **Ekle, sil, sürükleyerek sırala:** sıralama yalnız liste içinde, sayfa düzeni değil.
   - **Silme:** çöp kutusuna gider, geri alınabilir.
   - **Alanlar:**
     - ad;
     - kategori ve klinik alanlar (birden çok);
     - kurumsal kısa açıklama;
     - Pro detaylı açıklama;
     - ön fotoğraf;
     - `kutu`, `kutu3d` (isteğe bağlı 3D render);
     - uygulama videoları (YouTube, en fazla 6: başlık, bağlantı, süre, dil; Revize 20);
     - teknik belgeler (PDF, yalnız Pro'da).
2. **Yazılar:** WordPress'in kendi Yazılar ekranı.
   - **Kategoriler:** Bilimsel Platform, Güncel, Hekim Röportajı, Makale Özeti, Basında Biz.
   - **Sitede:** kartlar otomatik dolar; yazı yoksa mevcut "yakında" yer tutucusu görünür.
3. **Metinler:** mevcut ekran. Yeni anahtarlar (`k12_*` … `k22_*`) gruplarına eklenir.
4. **Bölüm görselleri ve videoları:** her bölüm için bir kart.
   - **Görsel:** küçük önizleme, odak noktası seçici (`--fp`), mobil için ayrı görsel (isteğe bağlı).
   - **Video:** MP4, en fazla 25 MB. Poster otomatik ya da yüklenen. Mobil dikey sürüm (isteğe bağlı).
   - **Hero slaytları:** 3 slayt; slayt ekleme ve silme yok (yerleşim). Her slaytın videosu, posteri, perdesi (koyu/açık) ve metinleri değişir.
   - **Doğrulama:** yanlış oran ya da çok küçük görselde uyarı (ör. banner için en az 2400 px genişlik önerilir).
5. **Listeler:** soru-cevap (sayfa başına), iş ortakları, danışma kurulu, kalite belgeleri.
   - **Düzenleme:** ekle, sil, sırala.
   - **Sitede:** kayan şeritler ve ızgaralar kendiliğinden güncellenir.
6. **Rakamlar:** tek "Rakamlar" alanı (`IF_CMS.rakam`).
7. **İletişim ve sosyal medya, form alıcıları:** mevcut.
   - Gerçek bilgiler repoya yazılmaz; panelden girilir.
   - Formlar e-postaya düşer; otomatik yanıt yok.
8. **Başlangıç ve yardım:** editör için kısa Türkçe kılavuz, ekran görüntülü.
   - "Ürün nasıl eklenir"
   - "Bölüm videosu nasıl değişir"
   - "Yazı nasıl yayımlanır"
   - "Neyi değiştiremezsiniz ve neden"

## 4. Dil
- **Şimdilik:** yalnız TR içerik. 7 dilli yapı (TR, EN, ES, FR, AR, IT, RU) ve Arapça RTL altyapısı temada **kalır**.
- **Panelde:** diğer dillerin alanları görünür, "çeviriler onaydan sonra eklenecek" notuyla. Boş dil TR'ye düşer (mevcut kural).
- Çeviri işi bu görevin kapsamında değil.

## 4b. Prototip ürün görselleri
- GitHub prototipindeki ürün görselleri iki kaynaktan geliyor:
  - `v2src/wp_urun_gorselleri.json`: eski canlı siteden bağlantılar;
  - `media/urun/`: Drive'daki telefon fotoğraflarından kırpılanlar.
- Bunlar yalnız fikir vermek içindir.
- **Temada:**
  - eski siteye (intrafarma.com.tr/wp-content) bağlantı **olmasın**;
  - ürün görseli panelden yüklenir;
  - boşsa sade, nötr bir yer tutucu gösterilir.
- **Gerçek görseller:** müşterinin stüdyo çekimleri gelince panelden eklenir.

## 5. Test sitesi ve kurulum
- **Çıktı:** `python3 v2src/build_wp.py <sürüm> dist`.
  - Paket: `dist/intrafarma-2026-<sürüm>.zip` (sürüm 0.6.0).
  - Zip repoya eklenmez; Burcu'ya dosya olarak verilir.
- **Kurulum notu:** `docs/wp-kurulum.md`, kısa.
  - Gerekli eklentiler (yalnız gerçekten gerekenler).
  - `wp-config` önerileri.
  - Editör kullanıcısı oluşturma.
  - Test sitesi ayarı: arama motorlarına kapalı, `noindex`.
- **Yükleme ve giriş bilgileri:** test.intrafarma.com.tr'ye yüklemeyi Burcu yapar ya da Burcu'nun açtığı oturumda yapılır. Giriş bilgileri hiçbir dosyaya yazılmaz.
- **Gizli veri:** Google Analytics, gerçek iletişim bilgileri ve takip kodları **eklenmez** (canlıya geçişte).

## 6. Test listesi (rapor: `docs/wp-test-raporu.md`)
1. **Görsel eşitlik:** her sayfa için GitHub Pages ile WordPress yan yana ekran görüntüsü (1440 ve 390). Fark varsa listele ve düzelt.
2. **İşleyiş:**
   - menüler ve mega menüler;
   - hero slaytları;
   - hücre (otomatik oynatma, Eksozom salgılat);
   - ürün sayfası sağlık profesyoneli onayı;
   - Pro girişi ve Pro geçişi;
   - Pro'da katalog/belge indirme;
   - formlar (talep panele ve e-postaya düşüyor mu);
   - çerez bandı ve KVKK.
3. **Editör rolüyle deneme** (test kullanıcısı):
   - **Yapabilmeli:**
     - ürün ekle, düzenle, sil, geri al;
     - yazı ekle ve sil;
     - hero slayt 2'nin videosunu değiştir;
     - Kurumsal tanıtım filmini YouTube bağlantısıyla değiştir;
     - soru-cevap maddesi ekle;
     - iş ortağı logosu ekle ve sil;
     - rakam değiştir.
   - **Yapamamalı:** tema değiştirme, CSS ekleme, Özelleştirici, menü düzeni, bölüm sırası, sabit sayfayı silme, eklenti kurma.
   - Her denemenin sonucu rapora tablo olarak yazılır.
4. **Varsayılana dönüş:** değiştirilen bir video ve bir metin "Varsayılana dön" ile eski hâline dönüyor mu?
5. **Performans:**
   - videolar ekran dışında yüklenmiyor mu, posterler var mı;
   - mobilde Lighthouse performans ve erişilebilirlik puanları rapora.
6. **Pro:** işleyiş ve kullanılabilirlik bozulmamış olmalı (CLAUDE.md).

## Yapma
- Prototip adresine (GitHub Pages) dokunma; GitHub sürümü aynen yayında kalır.
- Çeviri ekleme.
- Repoya şifre, erişim bilgisi, iletişim bilgisi, analitik kodu ekleme.
- Canlı alan adına (intrafarma.com.tr) kurulum.

Commit: "WordPress test teması 0.6.0: Revize 12–27 temaya işlendi, Intrafarma Editör rolü (içerik serbest, tasarım kilitli), bölüm medya yönetimi, kurulum notu ve test raporu"
