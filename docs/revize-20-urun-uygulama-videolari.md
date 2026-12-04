# Revize 20: ürün uygulama videoları (YouTube) için alan ve yer tutucu

Müşteri her ürünün **uygulama/kullanım yöntemini** gösteren YouTube videoları koyacak. Şimdi alanı ve yer tutucuyu hazırlıyoruz; linkler sonra WordPress panelinden girilecek.
- **Sıra:** Revize 18 ve 19'dan **sonra** uygula.
- **Plan:** önce kısa planı göster, onay al.
- **Pro alanı:** işleyişi bozulmamalı; yalnız yeni bölüm eklenir.
- **Kod:** `v2src/revize20.py`; WordPress temasını da güncelle.
- **Dil:** yeni metinler yalnız TR.

## 1. Veri modeli
- **Alan:** her ürüne `videolar` listesi (IF_CMS ürün verisi + WordPress ürün alanı, tekrarlanabilir alan / repeater):
  - `baslik` (örn. "Diz eklemine uygulama")
  - `youtube` (tam link ya da video ID; `youtu.be/…`, `youtube.com/watch?v=…`, `/shorts/…` biçimlerinin hepsi kabul edilir, ID'ye çevrilir)
  - `sure` (isteğe bağlı, örn. "3:40")
  - `alan` (isteğe bağlı, klinik alan anahtarı; Revize 14'teki anahtarlar)
  - `dil` (isteğe bağlı, varsayılan TR)
- **Sınır:** ürün başına 0–6 video.
- **Örnek veri:** prototipte her üründe 2 boş kayıt olsun (başlıklar "Uygulama videosu 1", "Uygulama videosu 2", link boş). Böylece yer tutucu görünür.

## 2. Gösterim: mevcut YouTube kutusu (`.yt`) yeniden kullanılır
Sitede zaten çerez onaylı, tıklayınca yüklenen bir YouTube kutusu var (`.yt`, `.yt-play`; metinler `yt_p`, `yt_once`, `yt_always`, `yt_open`). Yeni bileşen bunu kullanır.
- **Video doluysa:**
  - **Kapak:** `https://i.ytimg.com/vi/<ID>/hqdefault.jpg` (çerez onayı yoksa da kapak gösterilebilir mi? Mevcut `.yt` davranışı neyse o). Üstünde oynat düğmesi, başlık ve süre.
  - **Oynatma:** tıklanınca mevcut onay akışı → `youtube-nocookie.com/embed/<ID>`.
- **Video boşsa: yer tutucu kart.** Kırık kutu görünmesin.
  - aynı oranda (16:9) kart, zemin `--k-z`, radius 18
  - ortada soluk oynat ikonu (`--k-tx2` %40)
  - başlık + küçük etiket **"Uygulama videosu yakında"**
  - tıklanamaz (`aria-disabled="true"`)
- **Kart:** radius 18, gölge `0 10px 26px rgba(18,54,95,.10)`. Başlık 15 px 700 `--k-d`, süre 12 px `--k-tx2`.

## 3. Nerede
1. **Pro alanı ürün penceresi/ürün sayfası:** asıl yer.
   - **Bölüm:** yeni bölüm "Uygulama Videoları", ürün açıklamasının altında, belgeler/katalog bölümünün üstünde.
   - **Düzen:** masaüstünde 2 sütun; 3+ videoda yatay kaydırma (scroll-snap). Mobilde 1 sütun.
   - **Pencere:** ürün penceresi (modal) ise video kutusu pencere içinde oynar. Pencere kapanınca video durur (iframe kaldırılır).
2. **Kurumsal ürün detay sayfası (sağlık profesyoneli onaylı):** videolar **gösterilmez**. Yerine tek bir kilitli kart:
   - **Bulanık kapak:** üründe dolu video varsa ilk videonun kapağı, yoksa ürün görseli.
   - **Kilit ikonu** + metin: "Uygulama videoları Pro alanında" + buton "İntrafarma Pro'ya Giriş Yap" (Revize 18'deki metin) → Pro girişi.
   - **Kural:** hiç video yoksa (hepsi boş) bu kart da gösterilmez.
3. **Klinik alan sayfası (uzmanlik.html?alan=…):** isteğe bağlı küçük şerit.
   - **Başlık:** "Bu alandaki uygulama videoları": `alan` alanı bu alanla eşleşen videolar (Pro'ya yönlendiren kilitli kartlar olarak).
   - **Kural:** eşleşen dolu video yoksa şerit hiç görünmez.

## 4. WordPress
- **Panel:** ürün düzenleme ekranında "Uygulama Videoları" tekrarlanabilir alan grubu (başlık, YouTube linki, süre, alan seçimi). Müşteri ekibi kendisi ekleyip silebilsin.
- **Link kontrolü:** link doğrulaması (geçersiz linkte uyarı); kaydederken ID'ye çevrilsin.
- **Proje kuralı:** büyük videolar siteye yüklenmez; yalnız YouTube embed.

## Yapma
- Pro alanının giriş/geçiş işleyişini değiştirme
- Prototip adresi
- Çeviri
- Gerçek olmayan video linki uydurma (yer tutucu boş kalır)

## Kontrol
- **Ekran görüntüleri (1440 ve 390):** Pro ürün penceresi (boş yer tutucularla); test için bir üründe geçici dolu bir ID ile kapak ve oynat akışı, ardından ID'yi boşa geri al; kurumsal ürün detayında kilitli kart.
- **Çerez onayı akışı:** reddet / izin ver.

Commit: "Revize 20: ürün uygulama videoları alanı (YouTube, Pro'da oynatma, kurumsalda kilitli kart, yer tutucular)"
