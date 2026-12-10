# Revize 30: müşteri geri bildirimi (10.12.2026)

Durum: **plan**. Font ve üst menü seçimi müşteriden gelmeden 7. ve 8. maddelere başlama.
Diğer maddeler, dosyaları geldikçe sırayla uygulanır; her madde ayrı commit, mesajda madde numarası.

## Görseller ve video

1. **Ürün görselleri.** Bütün ürünlerde yeni 3D görseller kullanılır; ana görsel açılı çekim.
   - Açı: kutunun yan yüzü solda, ön yüzü sağa doğru uzanır; kamera göz hizasına yakın, hafif yukarıdan (Inartro referansı).
   - Yeni açıyla 19 ürün yeniden render edilecek (Blender, Mac). Dosyalar gelince `media/urun/3d/<slug>.webp` (açılı) ve `media/urun/3d/on/<slug>.webp` (karşıdan) olarak eklenir; Revize 21 kancası bunları kendiliğinden kullanır.
   - 3D modeller (`media/urun/3d/glb/<slug>.glb`) web için ~2 MB'a küçültülerek eklenecek.
   - Slug eşleşmesi: `arthrys-2-mg` → sitedeki `arthrys`; `collygen-membran` → `collygen`; `lipocell-mini-svf`; `osblass`. `collpeak` sitede yok (müşteri sorusu açık).
2. **Hero 2. slayt ve Ürünler sayfası başı.** Şırınga videosu (`lab-siringa.mp4`) kalkar; yerine laboratuvar videosu gelir. Video Burcu tarafından Gemini'de üretilecek. Gelince: ≤ 2 MB, 1280×720 + dikey sürüm, WebP poster, Revize 23 kuralları.
3. **Hero 3. slayt, kit animasyonu.** `premium-loop.mp4` yeniden yapılır: yeni 3D kutular sırayla gelir, gerçek zemine oturur, oturduktan sonra tamamen sabit; temas gölgesi; döngü kutular dururken. Zemin rengi kararı bekleniyor.
4. **Tanıtım videosu.** İçerikler firmadan gelecek; ayrı görev.
5. **Markanıza Özel Üretim hero görseli.** Estetik marka yenilemesi gibi duruyor. Yerine bilimsel görsel: flakon, yeni nesil takviyeler, arkada şırınga.
6. **"Bizim uzmanlığımız, sizin markanız" bölümü.** Eski görsel kalkar; yeni 3D çekimlerden üç premium kitin (ArthroPlus, PlusFlex, Regenflex Kit) birlikte göründüğü görsel.

## Tasarım

7. **Font.** Mevcut başlık fontu (Schibsted Grotesk) fazla hareketli bulundu; Helvetica gibi klasik ve düz bir font isteniyor. Ücretsiz seçenekler müşteriye gönderildi: A Inter, B Arimo, C Roboto (üçü de Türkçe ve Kiril tam). Arapça için IBM Plex Sans Arabic kalır. **Seçim bekleniyor.** Uygulama: `--f-d` ve `--f-b` değişkenleri, fontlar `assets/fonts/` altına yerel.
8. **Üst menü.** Açık renk: beyazdan aşağıya doğru saydamlaşıp sayfayla kaynaşır. Dört versiyon gönderildi: 1 Ferah, 2 Yüzen kapsül, 3 Ortalanmış iki satır, 4 Minimal. **Seçim bekleniyor.** Mega menüler, mobil menü ve Pro üst menüsü seçilen versiyona göre uyarlanır.
9. **Numaralar.** Klinik alan ve ürün kartlarındaki 01, 02, 03 numaraları kaldırılır (ana sayfa kaydırıcısı, Klinik Alanlar, Ürünler, mega menü, Pro kütüphanesi).

## Hücre / eksozom bölümü

10. Alttaki 1-2-3 adım açıklamaları animasyonun üzerine taşınır.
    - Aşağı kaydırdıkça her sahne bir sonrakine geçer (özellikle mobilde).
    - Dokununca yalnız hücre titreşir ve açılır pencere açılır.
    - Pro geçişi ve mevcut animasyon korunur (CLAUDE.md). Plan önce gösterilir.

## Klinik alanlar

11. **Ana sayfa "Her Branşa Özel Çözüm" kaydırıcısı.** Görseller küçülür, aynı anda 3 alan görünür, kaydırma devam eder.
12. **Klinik Alanlar sayfası.** Baştaki hero görseli kalkar; bütün alanlar ilk ekrana sığar.
13. **Başlık eşitliği.** Alan sayısı değişmez ("20+" kalır). Alt başlık gibi görünen ikinci isim eşit ağırlıkta yazılır:
    - Ortopedi ve Travmatoloji · Fizik Tedavi ve Rehabilitasyon
    - Nöroloji · Beyin ve Sinir Cerrahisi
    - Dermatoloji ve Medikal Estetik · Plastik Cerrahi
    (Üroloji ve Androloji'deki mantık.)

## Kalite ve Belgeler

14. Yer tutucular kalkar. Onaylı dört kart: Üretim belgesi (GMP), Kalite yönetimi (ISO 13485:2016), Uygunluk işareti (CE), Ürün kaydı (ÜTS). Negatif (beyaz) logolarla.
    - ISO logosu kullanılmaz: belgeyi veren kuruluşun logosu ya da "ISO 13485:2016" yazılı sade rozet.
    - CE yanında onaylanmış kuruluş numarası; firmadan bekleniyor.
    - Her kartta bir satır kapsam açıklaması (firmadan gelecek); PDF'ler Pro Belgeler'de.

## Müşteriden beklenenler (bu revize için)
- Font ve üst menü seçimi.
- ISO belgesini veren kuruluş, belge numarası, geçerlilik; CE onaylanmış kuruluş numarası; kısa açıklamalar; PDF'ler.
- Hero kit animasyonu için zemin rengi (açık stüdyo önerilir).
- Laboratuvar videosu (Burcu, Gemini).

## Uygulama notları (10.12.2026)
- **Madde 1 (açı):** 18 ürün sağa dönük yeni açıyla `media/urun/3d/` altında. Ek geri bildirim "kutular çok küçük": render'lar kutuya göre kırpıldı (4:3, %10 pay, kenar yumuşatma), kartlardaki 18–24 px iç boşluk 3D render'lı kartlarda 2–4 px'e indi, büyük kart doluluğu %78 → %96.
- **Madde 7 (font):** müşteri seçimi Poppins (öncelikli tercih). Avenir Next ve Helvetica lisanslı olduğu için web'de kullanılamadı. Başlık ve metin Poppins (400–700); 800 kalınlık yüklenmez, başlıklar 700 ile çizilir. Sıkı harf aralıkları Poppins için açıldı. Rusça: Poppins'te Kiril yok, IBM Plex Sans kalır. Arapça değişmedi. Etiketlerdeki IBM Plex Mono değişmedi. Kod: `v2src/revize30.py`.
- **Madde 9 (numaralar):** klinik alan ve ürün numaraları gizlendi: menü listeleri, menüdeki alan görselleri, alan kartları, ana sayfa ürün grubu listesi, ürün kartları. Slayt sayaçları ("01 / 09") ve süreç adımları kaldı; eksozom adımları madde 10'da ele alınacak.
- **Madde 13 (çift başlık):** Ortopedi ve Travmatoloji / Fizik Tedavi ve Rehabilitasyon, Nöroloji / Beyin ve Sinir Cerrahisi, Dermatoloji ve Medikal Estetik / Plastik Cerrahi tek başlıkta, aynı punto ve kalınlıkta (7 dil). Alan sayısı aynı; Veteriner ve Diğer'deki açıklama satırları alt yazı olarak kaldı.
- **Madde 2 (laboratuvar videosu):** Gemini'de üretilen pipet ve flakon videosu (10 sn, 1280×720, sessiz, 412 KB) şırınga videosunun yerine geçti. Dosya adı aynı kaldı (`media/video/lab-siringa.mp4` ve poster), bu yüzden hero 2. slayt ve Ürünler sayfası başı kod değişmeden yeni videoyu gösteriyor. Dikey sürüm Gemini kapasite hatası yüzünden üretilemedi; mobilde de aynı video kullanılıyor. Kaynak: Mac `05_Videolar/lab-gemini-pipet.mp4`.
- **Madde 11 (kaydırıcı):** masaüstünde (> 1100 px) kart genişliği `(100vw − 528px) / 3,5` (220–340 px), yükseklik genişlik × 1,38 (en az 360 px). 1440'ta 261×360: 3 tam kart + yarım. Kart üstü "/ KLİNİK ALANLAR" ile, kart altı ilerleme çizgisiyle aynı hizada. Sol sütun küçüldü (başlık 30 px, metin 14 px, etiketler 11,5 px, oklar 42 px), kart başlığı 14 px. Kaydırma kodu değişmedi (kart genişliğini ölçüyor). Mobil değişmedi.
- **Madde 12 (Klinik Alanlar sayfası):** hero görseli kalktı; açık zeminli kısa başlık bandı (yol, başlık, tek satır metin). Kart görsel yüksekliği ekran yüksekliğine bağlı (`clamp(118px, (100vh − 486px)/2, 180px)`): 9 alan 1440×900 ve 1280×720'de ilk ekrana sığıyor.
- **Madde 5 (Markanıza Özel Üretim hero):** Gemini'de üretilen bilimsel görsel (beyaz tezgâhta flakonlar, şırınga, kapsüller, takviye şişesi; yazı ve logo yok) `media/genis/ozel-uretim-hero.webp` yerine geçti; odak noktası `74% 64%`. Kaynak: Mac `04_Gorseller/Gemini/ozel-uretim-hero-gemini.jpg`.
- **Madde 6 (Bizim uzmanlığımız, sizin markanız):** yeni 3D render, piramit dizilim (altta ArthroPlus ve PlusFlex, üstte Regenflex Kit; hiçbir ön yüz kapanmıyor), açık stüdyo zemin, `media/genis/premium-kitler.webp` 1600×1000. Blender sahnesi: Mac `3D-Urunler/_grup/premium_kitler_piramit.blend`.
