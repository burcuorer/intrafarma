# Revize 10 — Branş görselleri (Claude Code görev dosyası)

Bu dosya Claude Code içindir. Önce CLAUDE.md kurallarını oku, bu görev için kısa planı göster, onaydan sonra uygula.

## Amaç
Mevcut sitede (bu repo, burcuorer.github.io/intrafarma) Klinik Alanlar kartlarını, branş sayfası bannerlarını ve açılır menülerin görsel dilini yeni onaylı görsellerle düzenlemek. Görseller repoya yüklendi: `media/brans/`.

## Görseller
Kartlar 4:5 (1200×1500 webp), bannerlar 21:9 (2400×1018 webp). Banner kompozisyonu: kişiler sağda, sol %50 yazı için boş.

| Sıra | Branş | Anahtar | Kart | Banner |
| --- | --- | --- | --- | --- |
| 01 | Ortopedi ve Travmatoloji | ortopedi | media/brans/ortopedi-kart.webp | media/brans/ortopedi-banner.webp |
| 02 | Nöroloji | noroloji | media/brans/noroloji-kart.webp | media/brans/noroloji-banner.webp |
| 03 | Üroloji ve Androloji | uroloji | media/brans/uroloji-kart.webp | media/brans/uroloji-banner.webp |
| 04 | Kadın Doğum ve Üreme Sağlığı | kadin-sagligi | media/brans/kadin-sagligi-kart.webp | media/brans/kadin-sagligi-banner.webp |
| 05 | Dermatoloji ve Medikal Estetik | estetik | media/brans/estetik-kart.webp | media/brans/estetik-banner.webp |
| 06 | Göğüs Hastalıkları | gogus | media/brans/gogus-kart.webp | media/brans/gogus-banner.webp |
| 07 | Oftalmoloji | oftalmoloji | media/brans/oftalmoloji-kart.webp | media/brans/oftalmoloji-banner.webp |
| 08 | Diğer | diger | media/brans/diger-kart.webp | media/brans/diger-banner.webp |

## Yapılacaklar
1. Kart ızgarası (ana sayfa Klinik Alanlar ve uzmanlik.html): 8 kartın hepsi fotoğraflı olsun. Şu an Göğüs, Oftalmoloji ve Diğer yalnız ikonlu (`UA_IMG` dizisinde `null`). Kaynaklar: `v2src/revize7.py` içindeki `UA_IMG`, `v2src/v2c2.js` içindeki `media/alan/` img şablonu.
2. Kart oranı: yeni görseller dikey 4:5. Kart kutusunu 4:5'e çek ya da `object-fit:cover; object-position:50% 30%` ile yüzler kesilmeyecek şekilde yerleştir. Mobilde kartlar tek sütun yatay olacaksa `object-position` ile yüz ve hologram görünür kalsın.
3. Kart üstündeki koyu degrade en fazla alt %35'i kaplasın (görseller zaten alt %20'yi başlık için sade bırakıyor).
4. Branş sayfası hero'ları: `PGI.uzmanlik` listesi ve branş detayındaki `media/banner/'+UA_IMG[i]+'.webp` yolu yeni `media/brans/<anahtar>-banner.webp` dosyalarını kullansın. Hero perdesi yalnız sol tarafta, en fazla %45 opaklıkta; sağdaki kişiler perdesiz kalsın.
5. Eski `media/alan`, `media/alan-genis`, `media/banner` dosyalarını silme (geri dönüş için kalsın); yalnız referansları değiştir.
6. CMS geçersiz kılmaları (`IF_CMS.orn.alan`) mevcut davranışıyla kalsın.

## Açılır menüler (mega menü)
7. **Klinik Alanlar menüsü:** Şu an yalnız ikon dizisi. Diğer menülerdeki gibi görselli kart dizisine çevir: her branş için küçük kart, görsel olarak `media/brans/<anahtar>-kart.webp` (kartın üst %60'ı görünecek şekilde `object-position:50% 25%`). Dizinin **son kartı branş görseli değil, "Intrafarma" kartı** olsun: Intrafarma'nın kendi görseliyle (şimdilik intrafarma.com.tr'deki bir görsel; dosya gelince `media/brans/intrafarma-kart.webp` olarak eklenecek, o zamana kadar Aqua Splash / teal tonlu düz kutu ve logo), üzerinde "Tüm Klinik Alanlar" ve ok; uzmanlik.html'e gider. Kart sayısı tek satıra sığmazsa yatay kaydırılabilir şerit (scroll-snap) olsun; ayrıca alttaki "Tümünü Görüntüle" metin linki kalkabilir.
8. **Boş görsel kutuları:** Bilimsel Platform menüsündeki 3 kart (Bilimsel Danışma Kurulu, Bilimsel Kütüphane, Sıkça Sorulan Sorular) ve varsa diğer menülerdeki boş görsel yer tutucuları doldurulsun. Şimdilik repodaki mevcut görsellerden uygun olanları kullan (`media/genis/hero-bilim.webp`, `media/genis/regenyal-laboratuvar.webp`, `media/genis/hero-laboratuvar.webp`, `media/brans/*-banner.webp` kırpımları). Hepsini tek tek listele, hangi kutuya hangi görseli koyduğunu commit açıklamasına yaz. Boş kalan kutu olmasın.
9. Tüm menü kartlarında aynı görsel dili: köşe yarıçapı aynı, görseller koyu perde olmadan, başlık kartın altında.

## Uygulama yolu
- Değişiklikleri `v2src/revize10.py` olarak yaz ve `transform.py` sonunda revize9'dan sonra çağır (revize9 ile aynı kalıp). Sonra: `cd v2src && python3 transform.py && python3 build.py`.
- Commit mesajı: `Revize 10: branş kartları ve bannerları yeni görsellerle`.

## Yapma
- Dil dosyalarına dokunma; yeni metin ekleme. Çeviriler tema onayından sonra tek seferde yapılacak.
- Pro alanının işleyişine, hücre modülüne ve hero videolarına dokunma.
- Prototip adresini değiştirme.

## Kontrol
Masaüstü (1440) ve mobil (390) ekran görüntüsü al: ana sayfa Klinik Alanlar, uzmanlik.html, bir branş detay hero'su ve her açılır menü (Kurumsal, Klinik Alanlar, Ürünler, Bilimsel Platform, Markanıza Özel Üretim, İletişim). Yüzler ve organ hologramları kesilmemiş olmalı.
