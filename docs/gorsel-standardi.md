# Ürün görsel standardı (site + katalog)

Revize 29'da Regenflex Kit ile oturtuldu. Bütün ürünlere aynı kural uygulanır; sitede ve katalog PDF'inde aynı dosyalar kullanılır.

## Dosyalar (ürün başına 3)
| Ne | Yol | Biçim | Ölçü |
|---|---|---|---|
| Ana görsel: 3/4 açı | `media/urun/3d/<slug>.webp` | WebP, şeffaf zemin, gölge render'ın içinde | uzun kenar 1600 px'e kadar; sıkı kırpılmış |
| Karşıdan görsel | `media/urun/3d/on/<slug>.webp` | WebP, şeffaf zemin, aynı kırpma kuralı | 1600 px genişlik |
| 3D model | `media/urun/3d/glb/<slug>.glb` | glTF binary, kaplamalar en fazla 2048 px JPEG; Draco/KTX2 sıkıştırma yok | ~2 MB'ı geçmemeli |
| Kutu içeriği (isteğe bağlı, Revize 86) | `media/urun/3d/icerik/<slug>.webp` | 1200×900, saydam zemin, ortak kısa gölge; galeride üçüncü küçük görsel | dosya yoksa kare çıkmaz |

- `<slug>` ürün adresindeki ad: `urunler.html?urun=regenflex-kit` → `regenflex-kit`.
- Ürün adı dosyaya yazılmaz; kod slug'a bakar. Dosya varsa kendiliğinden devreye girer, yoksa eski görsel kalır.
- Model ürün verisinde `model3d` alanıyla da verilebilir. Alan boşsa `glb/<slug>.glb` aranır, o da yoksa 3D düğmesi çıkmaz.

## Nerede hangisi
- **3/4 görsel:** ana sayfa premium kit kaydırıcısı, mega menü kartı, Ürünler ve klinik alan kartları, arama sonucu, Pro ürün listesi, ürün sayfası ve Pro ürün penceresinde galerinin 1. karesi.
- **Karşıdan görsel:** ürün sayfası ve Pro ürün penceresinde galerinin 2. karesi; katalog PDF'inde ürün sayfası.
- **3D model:** yalnız ürün sayfası ve Pro ürün penceresi. Köşedeki "3D" düğmesine basınca yüklenir, kendiliğinden açılmaz.

## Yerleşim kuralları
- **Doluluk:** ürün kartın genişliğinin %78'i, ortada. Tek yerde tanımlı: CSS `--urun-doluluk: 78%`. Ürün başına sabit sayı yazılmaz.
- **Küçük resimler (Pro ürün listesi, arama sonucu):** ayrı değişken `--urun-doluluk-kucuk: 94%`; alt boşluk azaltılmış (üst %30, alt %35 oranında). Büyük kartlar %78'de kalır. Pro liste küçük resmi yatay (yaklaşık 2:1) olduğu için ürün yüksekliği doldurur, genişlikte ≈%77 görünür. Arama sonucundaki 48 px karede dolgu piksel olarak verilir (≈1 px), çünkü yüzde dolgu satır genişliğine göre hesaplanır.
- **Boşluk:** alt boşluk üst boşluktan biraz fazla (üst %30, alt %60 oranında), gölge kesilmez.
- **Ölçek:** ürünler gerçek boyutta değil, aynı doluluk oranıyla görünür (kutu genişliğe, şişe yüksekliğe göre).
- **Zemin:** kartın kendi açık zemini; görsel şeffaf.
- **Filtre yok:** görselin üstüne ek gölge, çerçeve, beyaz perde, maske ya da `filter` konmaz.

## Render notları (yeni ürün hazırlanırken)
- 3D modelde `tone-mapping="neutral"` ve `exposure="0.85"`: bu değerde modelin beyazı 3/4 render'ın beyazıyla aynı görünür (ölçüm: beyaz piksellerin ortancası render 236, 3D 237). Yeni ürünlerde de aynı ışık ve aynı değer kullanılır; render ışığı değişirse exposure yeniden ölçülür.
- Kamera 3/4 görselde yaklaşık 35° yan, 72° yükseklik (3D'nin başlangıç açısıyla aynı: `camera-orbit="35deg 72deg auto"`).
- Karşıdan görselde kamera tam ön yüze dik.
- Işık ve gölge iki görselde ve modelde aynı; zemin şeffaf.
- **Cam (Revize 85):** GLB dosyalarında `KHR_materials_transmission` kullanılmaz; cam `alphaMode: BLEND` (yarı saydam malzeme) ile yapılır. Transmission, saydam zeminli model-viewer'da camı bembeyaz patlatıyor, şişe boynunu kaybettiriyor ve kapağı havada bırakıyor.

## Katalog PDF'i
Aynı iki WebP kullanılır (baskı için gerekirse aynı render'dan yüksek çözünürlüklü PNG/TIFF alınır; açı ve kırpma değişmez). Ürün sayfasında karşıdan görsel, içindekiler ve liste sayfalarında 3/4 görsel.

## Yazı ailesi (Revize 88)
- Sitede tek yazı ailesi Poppins; yeni kurallarda mono font (IBM Plex Mono vb.) kullanılmaz. Rusça ve Arapça kendi fontunda kalır.
