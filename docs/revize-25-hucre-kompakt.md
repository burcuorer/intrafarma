# Revize 25: hücre bölümü tek ekrana sığsın (iki sütun)

Burcu (06.12, Safari, dizüstü): "bu alan hâlâ çok büyük."
- **Sorun:** Revize 22'deki 560 px sınırı ve sonradan yapılan "sahne genişletildi" eki, dizüstü ekranında (görünür yükseklik yaklaşık 560–700 px) hücrenin bütün ekranı kaplamasına yol açıyor. Başlık, hücre, butonlar ve 3 adım kartı alt alta dizildiği için bölüm 2–3 ekran boyu tutuyor.
- **Karar:** masaüstünde iki sütunlu, kompakt düzen. Bölümün tamamı **tek ekrana sığar**.
- **Kapsam:**
  - Kısa iş, plan göstermeden uygula, sonunda özetle.
  - **Kod:** `v2src/revize25.py`, Revize 24'ten sonra.
  - **WordPress:** `WP-BEKLEYENLER.md`'ye ekle.
  - **Pro alanına dokunma:** Pro'daki hücre ve Pro geçişi aynı kalır.

## Masaüstü (≥ 1024 px)
- **Kapsayıcı:** max 1180 px, iki sütun `minmax(0,5fr) minmax(0,6fr)`, aralık 48 px, dikeyde ortalı.
- **Sol sütun** (yukarıdan aşağı):
  1. eyebrow "/ BİLİM"
  2. h2 "Hücreden hücreye mesaj." (`clamp(32px, 3.2vw, 48px)`)
  3. `c_lede` metni (17 px, max 480 px)
  4. imleç ikonlu yönlendirme satırı (sola hizalı)
  5. butonlar yan yana: "Sağlık Profesyoneli Girişi" · "▶ Eksozom salgılat"
  6. **3 adım:** kart değil, dikey kompakt liste. Her adımda ikon (32 px), kısa eyebrow, kalın başlık, tek satır açıklama. Aralık 14 px, aktif adımda sol kenarda aqua çizgi. Hepsi tam opak (Revize 22 kuralı).
- **Sağ sütun:** hücre sahnesi.
  - **Ölçü:** yükseklik `min(460px, 58vh)`, genişlik sütun kadar. Hücre sahne yüksekliğinin yaklaşık %62'si.
  - **Zemin:** şeffaf, kenarları maskeli (Revize 22).
  - **Eksozom açılır penceresi:** sahnenin içinde, baloncuğun yanında açılır. Max 300 px. Gerekirse sol sütunun üstüne taşar ama sayfa dışına taşmaz.
- **Bölüm:**
  - **İç boşluk:** üst ve alt 72 px.
  - **Yükseklik:** toplam `100vh`'yi geçmez. 1280×720 ve 1440×900'de başlıktan son adıma kadar her şey kaydırmadan görünür.
  - **Arka plan:** videolar aynı kalır (Revize 23 kuralları).

## Tablet ve telefon (< 1024 px)
- **Sıra:** tek sütun. Başlık ve metin, sonra sahne, sonra butonlar, sonra 3 adım (yatay kaydırmalı küçük kartlar ya da kompakt liste).
- **Sahne yüksekliği:** tablette 380 px, telefonda 300 px.

## Dokunma
- Hücrenin davranışı: otomatik oynatma, "Eksozom salgılat" ile açılır pencere, alıcı hücre.
- Metinler.
- Pro.

## Kontrol
- **Ekran görüntüleri:** 1280×720, 1440×900, 768×1024, 390×844.
  - Bölümün tamamı (masaüstünde tek ekranda olduğu görülsün).
  - Açılır pencere açıkken.
- **Öncesi ve sonrası:** yan yana.

Commit: "Revize 25: hücre bölümü iki sütun, tek ekrana sığar (sahne min(460px,58vh), adımlar kompakt liste)"
