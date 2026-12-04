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

## 3. Markanıza Özel Üretim formu (mesaj kutusu)
Revize 16'daki iki sütun düzeni kalır; formun görünümü yenilenir.
- **Form kartı:** beyaz, radius 24, 1 px `#E6EEF6` kenar, gölge `0 18px 40px rgba(18,54,95,.06)`, padding 40.
  - **Başlık:** "Başvuru Formu" (24 px, `--k-d`)
  - **Not satırı:** başlığın altında 14 px `--k-tx2`: "[Dönüş süresi müşteriden teyit edilecek, örn. 1 iş günü içinde dönüş yapıyoruz.]" (köşeli parantezli yer tutucu kalsın).
- **Alanlar:**
  - Kalın çerçeve kalkar. Zemin `--k-z` (#F4F8FC), 1 px `transparent` kenar, radius 14, yükseklik 52, padding 0 16, yazı 16 px.
  - **Odak:** zemin beyaz, kenar `--k-a`, `box-shadow:0 0 0 4px rgba(30,90,168,.12)`.
  - **Etiketler:** 14 px 600 `--k-d`; "(isteğe bağlı)" 13 px `--k-tx2`; zorunlu yıldız `--k-a`, kırmızı değil.
- **Mesaj alanı:** `rows=4` (yaklaşık 120 px), `resize: vertical`.
- **Onay kutusu:** siyah kare kalkar; 20 px, radius 6, işaretlenince `--k-a` dolgu ve beyaz tik (`accent-color` ya da özel stil). Metin 14 px.
- **Gönder butonu:**
  - Dolu `--k-a` hap; masaüstünde sağa hizalı, normal boy (padding 16px 32px).
  - Altta yarım görünmesin; kartın içinde tam görünür.
  - **Gönderim durumları:** gönderiliyor (spinner), başarılı (yeşil değil `--k-t2` onay kutucuğu), hata.
- **Sol sütundaki süreç adımları:** daireler `--k-t2` çerçeveli. Aktif ilk adım dolu. Adımlar arası çizgi 2 px `#D3E4F5`.
- **Hero:** madde 1'deki bileşen ve yeni `ozel-uretim-hero.webp`. Gri Regenyal fotoğrafı ve sayfanın kendi büyük başlığı kalkar.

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

Commit: "Revize 17: tek iç sayfa hero bileşeni, her sayfaya kendi görseli, Klinik Alanlar kart yelpazesi, özel üretim formu yenilendi"
