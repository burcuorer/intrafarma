# Revize 21: CSS 3D kutuyu kaldır, ürün görselleri eski hâline dönsün

Burcu (05.12): Revize 18 madde 3'teki CSS 3D kutu (`.box3d`) kötü görünüyor.
- Açı yanlış.
- Yan yüz, ön görselin kenarından uzatılmış piksel şeridi gibi duruyor.
- Üst kapak eğri.
- Yansıma kirli.

Gerçek 3D render'lar Blender'da üretilip `media/urun/3d/` klasörüne gelecek. O zamana kadar ürün görselleri **Revize 18 öncesindeki hâline** döner. Müşteriden düzgün stüdyo çekimleri istenecek (`docs/MUSTERIDEN-BEKLENENLER.md`).

Kısa iş, plan göstermeden uygula, sonunda özetle.
- **Kod:** `v2src/revize21.py`.
- **WordPress:** temayı da güncelle.

## Yapılacak (Burcu 05.12: "görsellerin eski hali gelsin")
1. **Revize 18 madde 3 geri alınır:** ürün görselleri Revize 18'den önceki hâline döner (Revize 17 sonundaki görünüm). Yeni gölge, `multiply`, hover efekti vb. **ekleme**; birebir eski hâl.
   - `.box3d` katmanlarını üreten JS ve CSS (yan/üst yüz, perspective, dönüş, hover dönüşü, `-webkit-box-reflect`) devre dışı.
   - `img.dataset.b3` ile gizlenen/değiştirilen ön görseller eski yerinde, eski boyutunda görünür.
2. **Kalanlar:** ürün verisindeki `kutu` ve `kutu3d` alanları **kalsın** (ileride gerçek render için).
3. **Geçiş kuralı:** `kutu3d` alanı doluysa ya da `media/urun/3d/<slug>.webp` varsa o görsel normal ürün görseli gibi gösterilir; yoksa eski düz fotoğraf.
4. **Nerede kontrol:** ana sayfa Ürünler kartı, ürün listesi kartları, ürün detay hero'su, mega menü premium kartları.
5. **WP-BEKLEYENLER.md:** Revize 18 "3D kutu" maddesini "CSS kutu kaldırıldı; yalnız `kutu3d` görsel alanı kalır" diye güncelle.

## Kontrol
- Ekran görüntüleri (1440 ve 390): ana sayfa Ürünler kartı, ürün listesi, bir ürün detayı.
- Hiçbir yerde dönük ya da uzatılmış kutu kalmamalı.

Commit: "Revize 21: CSS 3D kutu kaldırıldı, ürün görselleri eski hâline döndü, 3D render geçiş kuralı"
