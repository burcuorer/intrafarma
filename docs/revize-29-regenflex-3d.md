# Revize 29: Regenflex Kit 3D (pilot ürün): sitede her yerde aynı düzen + döndürülebilir 3D

Burcu (08.12):
> "Bu Regenflex Kit'in tüm alanlardaki konumlandırmasını oturtalım. Sitede görmek istiyorum. Kurumsal ve Pro alanında nasıl? Hem site hem katalog için aynı düzenler kullanılmalı; sitede 3 boyutlu döndürülebilir hâlini de koyacağız."

**Kapsam:** yalnız Regenflex Kit (pilot). Onaylanınca aynı düzen bütün ürünlere uygulanacak; kodu buna göre genel yaz (ürün adına bağlama, slug'a bağla).

**Çalışma şekli:**
- Önce plan ve ekran görüntüleri, sonra onay.
- **Kod:** `v2src/revize29.py`, Revize 28'den sonra.
- Pro alanının işleyişi bozulmaz. Ürün sayfaları sağlık profesyoneli onayı olmadan açılmaz kuralı aynen geçerli.

## 0. Gelen dosyalar (repoya eklendi)
Kaynak: müşterinin 6 yüz fotoğrafından Blender'da yapılan kutu (Cycles, şeffaf zemin, gölge dahil).

| Dosya | Ne | Boyut |
|---|---|---|
| `media/urun/3d/regenflex-kit.webp` | 3/4 açı, sıkı kırpılmış, şeffaf + yumuşak gölge | 1600 px genişlik |
| `media/urun/3d/on/regenflex-kit.webp` | tam karşıdan, aynı kırpma kuralı | 1600 px genişlik |
| `media/urun/3d/glb/regenflex-kit.glb` | döndürülebilir 3D model (kaplamalar 2048 px JPEG) | ~2 MB |

**Revize 21 geçiş kuralı:** `media/urun/3d/<slug>.webp` varsa o görsel ürün görseli olarak kullanılır. Bu yüzden 3/4 görsel derlemeden sonra otomatik devreye girer; önce bunu doğrula.

## 1. Tek görsel standardı (site + katalog aynı)
Bütün ürün görselleri aynı kurala uyar:
- **Ana görsel = 3/4 açı.** Liste kartları, ana sayfa premium kit kaydırıcısı, mega menü kartı, ilgili ürünler, arama sonuçları.
- **Karşıdan görünüm.** Ürün sayfası galerisinde 2. kare, katalog PDF'inde ürün sayfası.
- **Kart içinde ürün:** genişlikte %78, ortada. Alt boşluk üst boşluktan biraz fazla, gölge kesilmesin. Zemin kartın kendi zemini (görsel şeffaf).
- **Ölçek:** ürünler kendi aralarında gerçek boyut değil, aynı doluluk oranıyla görünür (kutu genişliğe göre, şişe yüksekliğe göre). Bu kuralı CSS'te tek yerde tanımla (`--urun-doluluk` gibi), ürün başına sabit sayı yazma.
- **Filtre yok:** görselin üstüne ek gölge, çerçeve, beyaz perde ya da `filter` koyma. Gölge render'ın içinde.

## 2. Regenflex Kit'in göründüğü her yer: denetim ve düzen
Önce sitede Regenflex Kit görselinin çıktığı **bütün** yerleri bul ve listele, her biri için önce/sonra ekran görüntüsü al (masaüstü 1440 ve mobil 390). Beklenen yerler:

**Kurumsal:**
1. Ana sayfa "Ürünler" bölümü / premium kit kaydırıcısı (ArthroPlus Kit'in olduğu kart).
2. Üst menü → Ürünler mega menüsü (premium ürün kartları).
3. Ürünler sayfası: grup listesi ve ürün kartı.
4. Klinik alan sayfaları (ör. Ortopedi) → "Bu alandaki ürünler" listesi.
5. Ürün sayfası / ürün penceresi (sağlık profesyoneli onayından sonra).
6. Arama sonuçları.

**Pro:**
7. Pro ürün listesi / kartları.
8. Pro ürün açılır penceresi (uygulama videosu olan).
9. Pro katalog indirme alanı (kapak/ürün küçük görseli varsa).

Her yerde madde 1'deki standart uygulanır. Kırpılma, taşma, gölgenin kesilmesi ya da yanlış oran varsa düzelt.

## 3. Döndürülebilir 3D (ürün sayfası ve Pro ürün penceresi)
- **Bileşen:** Google `<model-viewer>`. Kütüphane `assets/vendor/` altına konur; dış CDN'e bağlanma.
- **Nerede:** kurumsal ürün sayfası (onaydan sonra) ve Pro ürün penceresi. Galerinin ilk karesi 3/4 görsel; köşede küçük "3D" düğmesi. Dokununca aynı alanda 3D model açılır.
  - Varsayılan otomatik açılmaz; 2 MB'lık model ancak düğmeye basılınca yüklenir. Revize 23 hız kuralı.
- **Ayarlar:**
  - `camera-controls`, `touch-action="pan-y"` (mobilde sayfa kaydırması bozulmasın)
  - `auto-rotate` yavaş, kullanıcı dokununca durur
  - `shadow-intensity="0.6"`, `exposure="1"`
  - `environment-image="neutral"`, `interaction-prompt="none"`
  - başlangıç açısı 3/4 görselle aynı: `camera-orbit="35deg 72deg auto"`
- **Sınırlar:** yakınlaştırma sınırlı (`min-camera-orbit`/`max-camera-orbit`); kutu kadrajdan çıkmaz, alttan bakılamaz.
- **Zemin:** kartın açık zemini; model şeffaf.
- **Erişilebilirlik:** `alt="Regenflex Kit 3D model"`. `prefers-reduced-motion` ise auto-rotate kapalı.
- **Hata/eski tarayıcı:** model yüklenemezse 3/4 görsel kalır, düğme gizlenir.
- **Veri:** ürün verisine `model3d` alanı ekle. Boşsa `media/urun/3d/glb/<slug>.glb` var mı diye bak (Revize 21'deki gibi derleme anında listele). Model yoksa 3D düğmesi hiç çıkmaz.

## 4. Katalog
Katalog PDF'i için şimdilik kod yok. Yalnız `docs/gorsel-standardi.md` adında kısa bir sayfa yaz: madde 1'deki kurallar, dosya adları, boyutlar. Katalog tasarımında aynı dosyalar kullanılacak.

## 5. WordPress notu
`WP-BEKLEYENLER.md`'ye ekle:
- ürün alanlarına "3D görsel (3/4)", "Karşıdan görsel", "3D model (.glb)" yükleme alanları;
- editör rolü bunları yükleyebilir;
- `.glb` dosya türüne yükleme izni.

## Sonunda
- 9 yerin önce/sonra ekran görüntüleri (masaüstü + mobil).
- 3D'nin iPhone Safari'de ve masaüstünde çalıştığını gösteren kısa kayıt ya da ekran görüntüleri.
- GitHub Pages'te yayınla; Burcu kontrol edecek.
