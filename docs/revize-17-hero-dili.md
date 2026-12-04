# Revize 17: iç sayfalarda tek hero dili, her sayfaya kendi görseli, yeni form

Sorun (Burcu, 04.12): iç sayfaların hero'ları birbirinden kopuk.
- Klinik Alanlar sayfası Ortopedi banner'ını kullanıyor.
- Ortopedi sayfası başka yükseklikte.
- Ürünler koyu lacivert ve bambaşka.
- Markanıza Özel Üretim'de hâlâ gri Regenyal temiz oda fotoğrafı var.
- Özel üretim formu (mesaj kutusu) iyi görünmüyor.

Önce kısa planı göster, onay al.
- **Kod:** `v2src/revize17.py` (revize 16 ve eklerinden sonra). Birebir eşleşme, eşleşmezse dur.
- **WordPress:** temayı da güncelle.
- **Dil:** yeni metinler yalnız TR.
- **Renkler:** `--k-*` tokenleri.

Yeni görsel (repoda): `media/genis/ozel-uretim-hero.webp`. Markasız beyaz ve buz mavisi takviye şişeleri, damlalıklı şişe, beyaz kutu, kapsüller; eldivenli el boş etiket yerleştiriyor. Nesneler sağda, sol %55 boş.

---

## 1. Tek iç sayfa hero bileşeni (`.pg-hero`)
Ana sayfa dışındaki **bütün** sayfaların girişi bu bileşene geçer: kurumsal, uzmanlık listesi, alan detay, ürünler, ürün detay, bilim, medya, SSS, iletişim, üretim, KVKK. Her sayfa ayrı hero CSS'i taşımasın.
- **Ölçü:** masaüstünde `height: 560px` (≥1100 px), tablet 480, mobil aşağıdaki gibi. Tüm sayfalarda aynı.
- **Zemin:** `linear-gradient(115deg,#fff 0%,#F2F8FE 45%,#E3EEF9 100%)`. **Koyu hero yok**; Ürünler'in lacivert hero'su da açık zemine geçer.
- **Görsel ya da video katmanı:**
  - Sağ %58'i kaplar, `object-fit:cover`, odak sayfaya göre (aşağıdaki tablo).
  - Sola doğru beyaza erir: `mask-image: linear-gradient(90deg, transparent 0%, #000 28%)`. Ya da üstüne `linear-gradient(90deg,#fff 0%,rgba(255,255,255,.85) 30%,rgba(255,255,255,0) 55%)` perdesi.
  - Altta 80 px beyaza geçiş.
- **Yazı:** solda, max 1280 kılavuzunda, dikey ortalı.
  - Breadcrumb (14 px)
  - Eyebrow (13 px, `--k-t2`, `.08em`)
  - Başlık: 56 px masaüstü / 36 px mobil, `--k-d`. İki tonlu başlık gereken sayfalarda 2. satır `--k-a`.
  - Açıklama: 18 px, `--k-tx2`, max 560 px.
  - İsteğe bağlı tek buton.
- **Video:** `autoplay muted loop playsinline preload="metadata"` ve poster. Ekran dışında durur, `prefers-reduced-motion`'da yalnız poster.
- **Mobil (≤760):** görsel üstte 16:10 (odak sağ yarı), yazı altında beyaz zeminde.

### Sayfa → görsel tablosu (hiçbiri tekrar etmez)
| Sayfa | Görsel / video | Odak |
|---|---|---|
| Kurumsal (hakkimizda) | `media/genis/hero-uretim.webp` (temiz oda) | 60% 50% |
| Klinik Alanlar listesi (uzmanlik.html) | **Kart yelpazesi** (aşağıda madde 2); fotoğraf değil | — |
| Alan detay (uzmanlik.html?alan=…) | her alanın kendi `media/brans/<key>-banner.webp` | IF_CMS odağı, yoksa 72% 42% |
| Ürünler (urunler.html) | `media/video/lab-siringa.mp4` + poster | 70% 50% |
| Ürün detay | ürün fotoğrafı, beyaz radius 28 kartta, sağda (maskesiz); zemin aynı degrade | — |
| Bilimsel Platform (bilim.html) | `media/video/lab-tezgah.mp4` + poster (revize 16'daki Bilim ve Üretim bloğu hero'nun hemen altında kalır) | 75% 50% |
| Markanıza Özel Üretim (uretim.html) | `media/genis/ozel-uretim-hero.webp` | 78% 50% |
| İletişim, SSS, Medya, KVKK | görselsiz sade sürüm: aynı zemin, yükseklik 360, sağda çok soluk `media/video/hero-mikro-poster.webp` (%18 opaklık) | — |

- Revize 16 madde 7'de alan bannerları için yazılan tam 21:9 hero, bu bileşenle **değişir**. Alan sayfaları da 560 px olur; banner sağ yarıyı kaplar, odak sağda.
- Banner'ların sol yarısı zaten boş olduğu için kırpma sorunu olmaz. Yine de 9 alanı tek tek kontrol et: yüz, organ ve iğne kesilmesin. Kesilen olursa o alanın odak noktasını IF_CMS'te ayarla.

## 2. Klinik Alanlar listesi hero'su: kart yelpazesi
- **Fotoğraf yerine:** sağ yarıda 3 alan kartı yelpaze gibi açılmış durur: Ortopedi, Nöroloji, Veteriner (`media/brans/*-kart.webp`).
  - Her kart 240×300, radius 22, beyaz 6 px kenar, gölge `0 24px 50px rgba(18,54,95,.18)`.
  - Ortadaki düz, soldaki -8°, sağdaki +8° döner, hafif üst üste biner.
- **Hareket:** Fareyle üstüne gelince kartlar biraz açılır (±12°, .4 s). Sayfa yüklenince kartlar alttan yelpaze gibi açılarak girer (.6 s, sırayla).
- **Alt etiket:** kartların altında küçük "9 klinik alan" etiketi (IF_CMS.rakam'dan değil, alan listesinin uzunluğundan).
- **Mobil:** yelpaze küçülür (kartlar 150×190), yazının üstünde durur.

## 3. Markanıza Özel Üretim formu: tek kompakt kart (Burcu onayladı)
Referans: kanvastaki **"Özel üretim · bilgi alma formu önerisi"** ekranı (https://claude.ai/artifact/UAsgyPwjed7Mq9fx3fuw6J). Birebir bu tasarım uygulanacak. Revize 16'daki iki ayrı sütun (sol süreç listesi + sağ form) ve madde 3'ün önceki hâli (gri zeminli alanlar) **iptal**; o hâliyle kontrastsız ve boşluklu kaldı.
- **Kapsayıcı:** sayfa zemini `#EEF3F8`, bölüm padding 64px 4vw. Tek kart: max 1120, ortalı, `grid-template-columns: .85fr 1.15fr`, radius 28, overflow hidden, beyaz, gölge `0 30px 70px rgba(18,54,95,.14)`.
- **Sol panel:** zemin `--k-d` (#12365F), beyaz yazı, padding 44px 40px, dikey flex, gap 28.
  - Eyebrow "/ PRIVATE LABEL": 12 px mono, `.12em`, #8FDCE0.
  - Başlık 32 px, 1.1: "Markanıza özel" / **"ürün fikrinizi anlatın"** (2. satır `--k-aq` #4CBDB4).
  - Alt metin 15 px #cfe0f2: "Başvurunuz doğrudan iş geliştirme ekibimize iletilir."
  - **3 adım:** 30 px numaralı daire + kalın başlık (15 px) + açıklama (13 px #a9c3dd).
    - 1. adımın dairesi `--k-aq` dolu, yazısı #0E2A4A.
    - 2. ve 3. adımın dairesi `rgba(255,255,255,.14)`, yazısı beyaz.
    - Adımlar: "Başvurunuz bize ulaşır", "Fikriniz değerlendirilir", "Size geri döneriz" (mevcut açıklamalarla).
  - **Görsel:** panelin alt %46'sında `media/genis/ozel-uretim-hero.webp` (object-position 80% 50%), üstüne `linear-gradient(180deg,#12365F 0%,rgba(18,54,95,.35) 45%,rgba(18,54,95,0) 100%)`. Görsel laciverte erir.
- **Sağ panel (form):** padding 44px 44px 40px, dikey flex, gap 16.
  - **Başlık satırı:** solda "Başvuru Formu" (24 px), sağda "* zorunlu alan" (13 px `--k-tx2`, yıldız `--k-a`). Dönüş süresi notu müşteri teyidi gelene kadar **gösterilmez**; IF_CMS'te boş bırakılabilir bir alan olsun, doluysa başlığın altında 14 px görünsün.
  - **Izgara:** 2 sütun, gap 14px 16px: Firma*, Ad soyad*, E-posta*, Telefon. Altında tam genişlik "Ürün fikriniz" textarea.
  - **Etiketler:** alanın üstünde, 13 px 700 `--k-d`, alanla arası 6 px. Zorunlu yıldız `--k-a`, kırmızı değil.
  - **Alanlar:**
    - Yükseklik 48, `border:1.5px solid #C5D3E2`, radius 12, beyaz zemin, padding 0 14, 15 px 500 `--k-d`, placeholder #8A9BAE.
    - **Odak:** kenar `--k-a` + `box-shadow:0 0 0 4px rgba(30,90,168,.14)`.
    - **Hata:** kenar #B4232F + alanın altında 12 px hata metni.
  - **Placeholder'lar:** "Firma adı", "Adınız soyadınız", "ornek@firma.com", "İsteğe bağlı", "Ürün türü, hedef kitle, tahmini adet… (isteğe bağlı)".
  - **Textarea:** yükseklik 96 (3 satır), padding 12px 14px, resize vertical.
  - **Alt satır:** üstte `1px solid #E6EEF6` çizgi, padding-top 18, flex space-between, wrap.
    - **Solda:** onay kutusu (18 px, `accent-color:#1E5AA8`) + "Aydınlatma Metni'ni okudum. Bilgilerim yalnızca bu talep için kullanılır." (13 px, max 340 px, link `--k-a`). Ayrı KVKK paragrafı kalkar.
    - **Sağda:** "Gönder →" butonu: dolu `--k-a`, 15 px 700, padding 15px 30px, hap, gölge `0 10px 24px rgba(30,90,168,.3)`.
  - **Gönderim durumları:** gönderiliyor (buton içinde spinner, devre dışı), başarılı (buton "Gönderildi ✓" + formun yerine kısa teşekkür mesajı), hata (butonun üstünde 13 px uyarı). Mevcut e-posta gönderim mantığı aynen kalır.
- **Konum:** kart, sayfa hero'sunun (madde 1 bileşeni) hemen altında. Hero ile kart arasında 0 boşluk; kart hero'nun alt geçişine 40 px bindirilebilir.
- **Mobil (≤860):** tek sütun. Sol panel üstte; görsel kısmı 160 px yükseklikte. Form alanları tek sütun, buton tam genişlik.
- **Ortak bileşen:** aynı kart bileşenini (renkler ve görsel parametreyle) iletisim.html formu ve numune/belge talep formlarında da kullan. Sol panelin başlığı, adımları ve görseli sayfaya göre değişir. İletişim sayfasında adımlar yerine adres, telefon ve e-posta yer tutucuları ([ADRES] vb.).

## 4. Kullanılmayacak görseller
- **Hiçbir sayfada hero olarak kullanılmaz:** `regenyal-laboratuvar.webp`, `uretim-loop.mp4` (gri temiz oda / cihaz klibi), `hero-laboratuvar.webp`.
- **Silme:** dosyaları silme.
- **Kontrol:** tüm sayfalarda bu dosyalara referans kalmadığını raporla (Pro hariç; Pro'ya dokunma).

## Yapma
- Pro alanı
- Prototip adresi
- Menü davranışları
- Dil dosyaları (yalnız yeni TR anahtarları)
- Ana sayfa hero'su (video slaytları aynen kalır)

## Kontrol
- **1440 ve 390 genişlikte ekran görüntüsü:**
  - hakkimizda, uzmanlik (yelpaze), 9 alan sayfası
  - urunler, bir ürün detayı
  - bilim, uretim: form boş, odaklı, hatalı ve gönderildi hâlleri
  - iletisim
- **Hero yüksekliği:** tüm hero'ların aynı yükseklikte olduğunu tek bir tabloyla raporla (sayfa → px).

Commit: "Revize 17: tek iç sayfa hero bileşeni, her sayfaya kendi görseli, Klinik Alanlar kart yelpazesi, iki panelli kompakt form kartı"
