# Revize 13: Burcu'nun yeni tasarımdan seçtikleri → mevcut site

Görsel referans: tasarım kanvasındaki **"Ana Sayfa"** ekranı (https://claude.ai/artifact/UAsgyPwjed7Mq9fx3fuw6J).
Burcu buradan beş şeyi seçti; yalnız bunları mevcut siteye uygula, başka bölümleri değiştirme. Kapsam 6 bölümde anlatılıyor; 6 numara dokunulmayacak yerlerin listesi.
Büyük görsel değişiklik olduğu için **önce kısa planı göster, onay bekle** (CLAUDE.md).
Kod: `v2src/revize13.py` (transform.py'de revize12 varsa ondan, yoksa revize11'den sonra). Birebir eşleşme; eşleşmezse dur. Aynı değişiklikleri WordPress temasına da (v2src/wp, build_wp.py) yansıt.

---

## 1. Ana renk: "Ürünleri İncele" butonunun mavisi
Sitenin ana etkileşim rengi **#1E5AA8** olsun (hover **#2468C2**, basılı **#184C8F**).
- **Nerede:** tüm dolu butonlar, metin linkleri ve "→" okları, iki tonlu başlıkların ikinci satırı, aktif menü alt çizgisi, form odak halkası, sayfalama/aktif sekme, kart ok daireleri.
- **Şimdi:** bunların çoğu `--navy:#104068` ya da #0E2235 / #12365F tonlarında. Bunları yeni bir değişkenle değiştir: `--pri:#1E5AA8; --pri-h:#2468C2`.
- **Koyu tonlar yalnız şuralarda kalır:**
  - Header ve footer zemini: **#12365F**
  - Sayfadaki tek koyu bant (madde 4)
  - Ana başlık metni: #12365F
  - Gövde metni: #1A2B3C
- **Teal (#1C9AA0 / #17707A)** yalnız küçük etiketler (eyebrow), numaralar ve onay işaretleri için.
- **Deneme anahtarı:** Burcu rengi "deneyelim" dedi. Header zeminini de bir değişkene bağla: `--hdr-bg:#12365F`. Tek satırla `#1E5AA8` yapılıp denenebilsin. Varsayılan #12365F; PR açıklamasında iki ekran görüntüsüyle göster (lacivert header / mavi header).
- **Kontrast:** #1E5AA8 üstünde beyaz yazı 4,5:1'i geçiyor. Açık zeminde #1E5AA8 link de geçiyor. #4CBDB4 üstünde yazı her zaman koyu (#0E2A4A) olmalı.

## 2. Header (tasarımdaki gibi)
Mevcut mega menü, kaydırınca küçülme, Pro geçişi, arama ve mobil menü **davranışları aynen kalır**; yalnız görünüm değişir.
- **Bar:** zemin `var(--hdr-bg)`, yükseklik 72 px (kaydırınca mevcut küçülme sürsün), yatay boşluk 4vw, max içerik 1280.
- **Logo:**
  - Beyaz bir "sekme"nin içinde, üstten sarkar: `background:#fff; border-radius:0 0 16px 16px; padding:18px 22px 14px; align-self:flex-start`.
  - Renkli logo kullanılır (beyaz değil).
  - Sekme bar'ın altına ~8 px taşabilir; header'a gölge verme, sekmeye çok hafif gölge olabilir.
- **Menü öğeleri:** beyaz, 15 px, 600, aralarında 26 px; her birinin sağında küçük ok (mevcut chevron). Aktif sayfada 2 px #4CBDB4 alt çizgi.
- **Sağ grup:**
  - Dil düğmesi: 40 px yuvarlak, 1 px rgba(255,255,255,.35) çerçeve, beyaz "TR"
  - "Sağlık Profesyonelleri": beyaz hap buton, #12365F yazı, 700, 14 px, padding 11px 20px
  - Arama: 40 px yuvarlak çerçeveli
- **Mobil (≤1100 px):** logo sekmesi küçülür (padding 12px 16px), menü hamburgerde kalır, Sağlık Profesyonelleri butonu menünün içine iner (bugünkü gibi).

## 3. Klinik Alanlar kartları: açıklama görselin altındaki beyaz bantta
Burcu'nun en önemli isteği: **görselin üstünde hiçbir yazı, perde ya da ikon olmayacak**. Organlar, lazer ve ışık tam görünsün.
- **Nerede:** ana sayfa `.ua` ve `uzmanlik.html` `.uz-g`, aynı bileşen.
- **Yapı:** kart = üstte görsel + altta beyaz açıklama bandı.
  - **Görsel:** `aspect-ratio:1/1`, `object-fit:cover`, `object-position:50% 38%` (IF_CMS odak noktası varsa o). Üstündeki `::after` degradesi, sol üstteki numara rozeti ve sol alttaki ikon dairesi **kalkar**.
  - **Bant:** padding 16px 18px 18px; flex, yatay. İçinde:
    - Solda üst satırda numara ("01", 12 px, 700, #1C9AA0), altında branş adı (16 px, 700, #12365F, satır yüksekliği 1.25, en fazla 2 satır)
    - Sağda 36 px ok dairesi (zemin #EAF2FB, ok #1E5AA8)
    - Alt başlık (örn. "Fizik Tedavi ve Rehabilitasyon") kalkar; uzmanlik.html'de istenirse adın altında 13 px #5B6B7A tek satır kalabilir.
  - **Kart:** zemin #fff, 1 px #E6EEF6 kenar, radius 22, gölge `0 6px 18px rgba(18,54,95,.06)`, overflow hidden.
- **Hover (hızlı):** kart 4 px yukarı ve gölge `0 18px 40px rgba(18,54,95,.16)` .35 s; görsel scale 1.04 .5 s; ok dairesi #1E5AA8 zemin + beyaz ok. Giriş animasyonu revize 11'deki gibi hızlı kalır.
- **Izgara:** masaüstü 4 sütun, gap 18; ≤900 px 2 sütun; ≤640 px 2 sütun, bant padding 12 px, ad 14 px.
- **Mega menü** Klinik Alanlar kartları zaten başlığı altta gösteriyor; dokunma.

## 4. Kalite ve Belgeler bandı (ana sayfaya yeni bölüm)
- **Konum:** Ürünler bölümünden sonra, Danışma Kurulu'ndan önce.
- **Tek koyu bant kuralı:** ana sayfada bu **tek koyu bant** olmalı. Başka koyu lacivert bölüm varsa (ör. rakamlar bandı) onu açık zemine (#F4F8FC ya da #F0EEE9) çevir. Header ve footer bu kurala dahil değil.
- **Zemin ve boşluk:** #12365F, padding 88px 4vw, max 1280; iki sütun, gap 48, ortada hizalı.
- **Sol sütun (flex 1 1 360px):**
  - Eyebrow "KALİTE VE BELGELER": 13 px, 700, #8FDCE0, harf aralığı .08em
  - Başlık 40 px, -0.025em, beyaz. 1. satır "Kaliteye Bağlılık,", 2. satır **#4CBDB4** "Hekime Güven"
  - Paragraf 16 px, #cfe0f2, max 460 px: "Ürünlerimiz ruhsat, CE ve ÜTS kayıtlarıyla izlenebilir; her parti belgeleriyle teslim edilir."
  - Buton: zemin #4CBDB4, yazı #0E2A4A, 700, hap. "Kalite Politikamız →" → hakkimizda.html#kalite
- **Sağ sütun (flex 1 1 520px):** 4 sütunlu ızgara, gap 16. Her öğe:
  - Kare oranlı daire: `border:1.5px solid rgba(143,220,224,.45); background:rgba(255,255,255,.04); border-radius:50%`
  - Ortada belge kısaltması (20 px, 700, beyaz) ve altında 12 px #8FDCE0 açıklama
  - Belgeler: GMP / Üretim, ISO / 13485, CE / İşaret, ÜTS / Kayıt
- **Belgeler gerçek değilse:** gerçek belgeler henüz yok. Daireleri Hakkımızda'daki "Belge yakında" verisinden besle. WordPress'te belge yüklenince daire, belgenin küçük görseline ya da logosuna dönüşsün. **Olmayan bir sertifikayı varmış gibi gösterme:** belge yoksa kısaltmanın altına "yakında" yaz.
- **Mobil:** iki sütun alt alta; daireler 2×2, max 120 px.
- **Metinler:** yalnız TR anahtarlarıyla eklenir (`ql_ey`, `ql_h1`, `ql_h2`, `ql_p`, `ql_cta`); diğer diller TR'ye düşer.

## 5. Bilimsel Danışma Kurulu (+ altında İş Birlikleri şeridi)
Mevcut `#kurul-ozet` bölümü tasarımdaki görünüme geçer; veri kaynağı (IF_CMS kurul listesi, "Prof. Dr. Ad Soyad" yer tutucuları) aynı kalır.
- **Başlık satırı:** solda eyebrow "BİLİMSEL DANIŞMA KURULU" (#17707A) + iki tonlu başlık "Alanında Öncü / **Hekimlerle**" (2. satır #1E5AA8, 42 px). Sağda alta hizalı metin link "Kurulun tamamı →" (bilim.html#kurul). Mevcut açıklama paragrafı başlığın altına 16 px #5B6B7A olarak inebilir.
- **Kartlar:** 4 sütun, gap 18. Her kart:
  - Zemin #F4F8FC, radius 22, overflow hidden
  - Üstte kare foto alanı (1:1). Fotoğraf yoksa `linear-gradient(160deg,#EAF2FB,#d3e4f5)` üstünde 72 px ince çizgili kişi silueti (#8aa6c4); bugünkü büyük gri yuvarlak yer tutucunun yerine.
  - Altta padding 16px 18px: ad (700, #12365F) ve branş (13 px, #5B6B7A)
  - Şu an ana sayfada kurul kartı ekranı kaplayacak kadar büyük görünüyor; bu düzen onu da çözer.
- **Altında Global İş Birliklerimiz** (revize 11'de buraya taşındı), tasarımdaki gibi:
  - **Başlık satırı:** "Global İş Birliklerimiz" (24 px, 700, #12365F); ortada 1 px #E6EEF6 uzayan çizgi; sağda "35+ ortak" (14 px #5B6B7A).
  - **Logo kutuları:** 170×84, radius 16, 1 px #E6EEF6 kenar, beyaz zemin; logo en fazla 120×44.
  - **Kayan şerit:** sürekli akış (28 s, linear). Fareyle üstüne gelince durur. `prefers-reduced-motion`'da durur. Mevcut "Hareketi durdur" düğmesi erişilebilirlik için kalsın.
  - Mevcut `#ptTrack` JS'i ve logo verisi aynen kullanılır; yalnız görünüm değişir.

## 6. Dokunulmayacaklar
- **Hücre bölümü** (WebGL hücre, eksozom) olduğu gibi kalır. Tasarım dosyasında yok ama sitede **kalacak**.
- Ana sayfa hero videoları ve premium kit slaytı.
- Pro alanı ve işleyişi.
- Prototip adresi.
- Dil dosyaları (yalnız yeni TR anahtarları).
- Kurumsal sayfa: bu ayrı bir görev, docs/revize-12-kurumsal.md.

## Kontrol
- 1440 ve 390 genişlikte ekran görüntüsü al:
  - header (normal + kaydırılmış + mega menü açık)
  - Klinik Alanlar (ana sayfa ve uzmanlik.html)
  - Kalite bandı
  - Kurul + iş birlikleri şeridi
- Header'ı `--hdr-bg:#1E5AA8` ile bir kez daha çek (deneme görüntüsü).
- Kontrast: menü yazısı, butonlar, bant metinleri 4,5:1.
- Diğer sayfalarda renk değişikliği bir şeyi bozmamış olmalı: ürün kartları, formlar, Pro giriş penceresi.

Commit: "Revize 13: ana renk #1E5AA8, yeni header, açıklaması altta branş kartları, kalite bandı, kurul ve iş birlikleri görünümü"
