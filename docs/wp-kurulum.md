# WordPress teması 0.7.3: kurulum notu

**0.7.1 ya da 0.7.2 kurulu sitede 0.7.3'e geçiş (Revize 89–90):** 1) Temalar → Yeni ekle → Tema yükle → `intrafarma-2026-0.7.3.zip` → "Yüklenenle değiştir". 2) Ortam → Yeni ekle → `intrafarma-medya-0.7.3-guncelleme.zip` (yalnız yenilenen 77 görsel ve 3D dosya). 3) Intrafarma → Medya paketi → Paketi aç. 4) Önbelleği temizleyin. Kurulu içerik ve ayarlar değişmez.

Hedef: **test.intrafarma.com.tr**. Canlı alan adına kurulmaz. Test adresinde site arama motorlarına kapalıdır (`noindex`, kendiliğinden).

İki dosya var:
- `intrafarma-2026-0.7.3.zip` (≈ 2,5 MB): tema.
- `intrafarma-medya-0.7.3.zip` (≈ 84 MB): videolar, ürün görselleri ve 3D dosyaları (sıfırdan kurulumda).

## Kurulum (10 adım)
1. WordPress paneline yönetici olarak girin.
2. **Görünüm → Temalar → Yeni ekle → Tema yükle** → `intrafarma-2026-0.7.3.zip` → **Şimdi kur** → **Etkinleştir**.
3. **Ayarlar → Kalıcı bağlantılar → "Yazı adı"** → **Kaydet**.
4. Medya paketini yükleyin: **Ortam → Yeni ekle** → `intrafarma-medya-0.7.3.zip`. Sunucu bu büyüklükte dosya kabul etmezse hosting panelindeki **Dosya Yöneticisi** ile zip'i `wp-content/uploads/` klasörüne koyun (açmayın).
5. **Intrafarma → Medya paketi** → **Paketi aç**. "Durum: kurulu" yazmalı. Dosyalar `wp-content/uploads/intrafarma-medya/` altına açılır.
6. Siteyi açın: ana sayfa, ürünler, görseller ve videolar görünmeli. Bütün içerik (39 ürün, 10 hekim, 17 firma, 7 dilde metinler) hazır gelir.
7. **Intrafarma → Talepler** → talep e-posta adreslerini girin (genel adres ve "Pazarlama birimi" adresi). Formlar bu adreslere düşer; otomatik yanıt gönderilmez.
8. **Intrafarma → İletişim ve sosyal medya**: adres, telefon ve e-posta sitedeki hâliyle dolu gelir; katalog PDF'i gelince buradan yüklenir.
9. İçerik ekibi için **Kullanıcılar → Yeni ekle** → rol: **Intrafarma Editör** (içerik serbest, tasarım ve tema ayarları kapalı).
10. Aşağıdaki iki satır bloğunu hosting'deki `.htaccess` dosyasına ekletin (sıkıştırma ve uzun tarayıcı önbelleği; sunucuyu siz değiştirmezseniz hosting desteği ekler).

```apache
# Intrafarma: sıkıştırma
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml
</IfModule>
# Intrafarma: uzun tarayıcı önbelleği (tema dosyalarının adresinde sürüm eki var, güncellemede yenilenir)
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/css "access plus 1 year"
  ExpiresByType application/javascript "access plus 1 year"
  ExpiresByType image/webp "access plus 1 year"
  ExpiresByType image/jpeg "access plus 1 year"
  ExpiresByType image/png "access plus 1 year"
  ExpiresByType video/mp4 "access plus 1 year"
  ExpiresByType font/woff2 "access plus 1 year"
</IfModule>
```

## Tema güncellemesi
- Yeni tema zip'i 2. adımdaki gibi yüklenir; WordPress "mevcut temayı değiştir" diye sorar → **Değiştir**.
- 0.7.0'da **Ürünler** ya da **Hekimler** ekranında daha önce **Kaydet**'e basıldıysa o liste panelde kayıtlıdır ve sonradan eklenen hekimler görünmez. Panelde elle bir şey girilmediyse ekranın altındaki **İlk ürün listesine dön / İlk listeye dön** düğmesi güncel listeyi getirir.
- KVKK sayfasının metni panelde elle değiştirilmediyse temadaki güncel metne kendiliğinden geçer.
- Panelde girilen her şey (ürünler, hekimler, listeler, metinler, talepler) veritabanında durur, güncellemede silinmez.
- Medya paketi `uploads` klasöründe olduğu için güncellemede silinmez. Yeni medya paketi geldiğinde 4–5. adımlar tekrarlanır.
- Yeni çeviriler tema güncellemesiyle gelir; panelde değiştirilmiş bir metin varsa panelinki geçerli kalır.

## Bilinmesi gerekenler
- Eski siteden gelen adresler yeni sayfalara yönlenir (Görünüm → Özelleştir → **Intrafarma · Yönlendirme**). Testte geçici (302); "Kalıcı yönlendirme (301)" kutusu canlıya geçiş günü işaretlenir. Adı değişen ürünlerin eski adresleri (ör. `?urun=syncro-forte`) her zaman 301 ile yeni adrese gider.
- Google Analytics ve takip kodları bu pakette yok; canlıya geçişten sonra eklenir.
- Arama ve paylaşım etiketleri (Revize 80): her sayfada açıklama (`meta description`, en çok 155 karakter, sayfanın kendi giriş metninden) ve paylaşım etiketleri (`og:*`, `twitter:card`) var; paylaşım görseli `media/gorsel/paylasim.jpg` (1200×630). Ürün sayfalarında başlık ürün adıyla gelir.
- **Canlıya geçiş listesi:** prototipteki ve test adresindeki `noindex` kaldırılır (WordPress: **Ayarlar → Okuma → "Arama motorlarının bu siteyi dizinlemesini engelle"** kutusu boşaltılır; tema canlı alan adında `noindex` basmaz). Ardından paylaşım etiketlerindeki adresin canlı alan adını gösterdiği kontrol edilir.
- Şifre, e-posta, telefon veya API anahtarı pakette ve repoda yok.
- Paket üretimi (yazılımcı için): `python3 v2src/build_wp.py 0.7.3 dist` (CSS/JS küçültmesi için `esbuild` gerekir; `ESBUILD=` ile yolu verilir). Zip'ler repoya eklenmez.
