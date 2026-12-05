# Revize 21: CSS 3D kutu efektini kapat (Blender render'ları gelene kadar)

Burcu (05.12): Revize 18 madde 3'teki CSS 3D kutu (`.box3d`) kötü görünüyor.
- Açı yanlış.
- Yan yüz, ön görselin kenarından uzatılmış piksel şeridi gibi duruyor.
- Üst kapak eğri.
- Yansıma kirli.

Gerçek 3D render'lar Blender'da üretilip `media/urun/3d/` klasörüne gelecek. O zamana kadar ürünler **düz ön fotoğraf** olarak, temiz bir "ürün çekimi" diliyle gösterilsin.

Kısa iş, plan göstermeden uygula, sonunda özetle.
- **Kod:** `v2src/revize21.py`.
- **WordPress:** temayı da güncelle.

## Yapılacak
1. **`.box3d` görünümü kapanır:**
   - Yan ve üst yüz katmanları, `perspective` / `rotateX` / `rotateY` dönüşleri ve hover dönüşü kaldırılır.
   - `-webkit-box-reflect` ile sahte yansıma katmanı kaldırılır.
   - Bileşen ve `kutu` / `3D kutu görseli` veri alanları **kalsın** (ileride render'lar için).
2. **Ürün görseli (düz) yeni dili:**
   - **Görsel:** ön fotoğraf `object-fit: contain`, kart içinde ortalı, kartın %78 genişliğinde (uzun kutularda %82).
   - **Gölge:** altında yumuşak yer gölgesi; görselin altında eliptik bir `::after`:
     ```css
     .prod-shot{position:relative}
     .prod-shot::after{content:"";position:absolute;left:12%;right:12%;bottom:-6%;height:14%;
       background:radial-gradient(50% 50% at 50% 50%,rgba(18,54,95,.22),rgba(18,54,95,0) 70%);
       filter:blur(6px);z-index:-1}
     ```
   - **Zemin:** kart içinde `--k-z` ya da çok hafif buz degradesi; ürünün arkası düz, gürültüsüz.
   - **Hover:** görsel `translateY(-6px)` ve gölge biraz açılır (.35 s). Dönme yok.
   - **Fotoğraf arka planı:** ürün fotoğraflarının çoğu açık gri stüdyo zeminli. Görsel kenarları kart zemine sert bir dikdörtgen olarak düşmesin; dekupe edilmiş (şeffaf) sürüm varsa onu kullan. Yoksa görsele `mix-blend-mode: multiply` ver (açık gri zemin karta karışır).
3. **Nerede:**
   - ana sayfa Ürünler kartı (premium kit slaytı)
   - ürün listesi kartları
   - ürün detay hero'su
   - mega menü premium kartları
4. **Geçiş kuralı:** ürünün `3D kutu görseli` alanı dolu ya da `media/urun/3d/<slug>.webp` dosyası varsa o render gösterilir. Render şeffaf PNG/WebP; yalnız yer gölgesi eklenir, `multiply` uygulanmaz.

## Kontrol
- Ekran görüntüleri (1440 ve 390): ana sayfa Ürünler kartı, ürün listesi, bir ürün detayı.
- Hiçbir yerde dönük ya da uzatılmış kutu kalmamalı.

Commit: "Revize 21: CSS 3D kutu kapatıldı, düz ürün çekimi dili (yer gölgesi, multiply), 3D render geçiş kuralı"
