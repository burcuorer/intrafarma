# WordPress test teması: kurulum notu (0.6.0, ön deneme)

Hedef: **test.intrafarma.com.tr**. Canlı alan adına (intrafarma.com.tr) kurulmaz.

## 1. Paket
- Üretme: `python3 v2src/build_wp.py 0.6.0 dist` → `dist/intrafarma-2026-0.6.0.zip` (≈ 33 MB).
- Zip repoya eklenmez (`.gitignore`: `dist/`).
- Ürün görselleri pakette yok (madde 4b). Ürün görselleri panelden yüklenir; görsel yoksa nötr bir yer tutucu görünür. Eski siteye (`intrafarma.com.tr/wp-content`) bağlantı da yok; derleme bunu denetler.

## 2. Yükleme
1. **Görünüm → Temalar → Yeni ekle → Tema yükle** → zip → **Etkinleştir**.
2. Sunucu 33 MB'lık dosyayı kabul etmezse temayı FTP ile `wp-content/themes/intrafarma-2026/` altına açın.
3. **Ayarlar → Kalıcı bağlantılar → "Yazı adı"** → Kaydet.
4. Tema etkinleşince şunlar kendiliğinden oluşur:
   - sabit sayfalar;
   - 7 yazı kategorisi: Bilimsel Platform, Güncel, Hekim Röportajı, Makale Özeti, Basında Biz, Haberler, Videolar;
   - **Intrafarma Editör** rolü.

## 3. Eklentiler (yalnız gerekenler)
- **Zorunlu eklenti yok.** Tema tek başına çalışır.
- **E-posta:** formların e-postaya ulaşması için bir SMTP eklentisi önerilir (ör. WP Mail SMTP). Sunucu e-postası çoğu zaman spam'e düşer.
  - Alıcı adresi: **Intrafarma → İletişim ve sosyal medya**.
  - Talep kayıtları her durumda **Intrafarma → Talepler**'de durur.
- **Önbellek (isteğe bağlı):** WP Super Cache ya da LiteSpeed Cache.
  - JS birleştirme ve erteleme kapalı olmalı.
  - Tema dosyaları bu işlemlerden zaten hariç tutuluyor.

## 4. wp-config.php önerileri (dosyaya Burcu ekler)
```php
define('DISALLOW_FILE_EDIT', true);   // tema/eklenti dosya düzenleyicisi kapalı
define('WP_POST_REVISIONS', 10);
```

## 5. Editör kullanıcısı
1. **Kullanıcılar → Yeni ekle**.
2. Rol: **Intrafarma Editör**.
3. Şifreyi kullanıcıya doğrudan iletin; hiçbir dosyaya yazmayın.

Editör şu menüleri görür: Intrafarma, Yazılar, Ortam, Profil. Talepler, Intrafarma menüsünün altındadır.

## 6. Test sitesi ayarı
- **Ayarlar → Okuma → "Arama motorlarının siteyi dizine eklemesini engelle"** işaretli olsun.
- Tema `test.` ile başlayan adreste ayrıca `noindex, nofollow` ekler.
- Google Analytics, takip kodları ve gerçek iletişim bilgileri **eklenmez**; bunlar canlıya geçişte eklenir.

## 7. Güncelleme
Yeni zip'i aynı yolla yükleyin ve **"Yüklenenle değiştir"**i seçin. Panelde girilen içerik veritabanında durur, kaybolmaz.
