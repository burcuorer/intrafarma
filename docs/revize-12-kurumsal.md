# Revize 12: Kurumsal (hakkimizda.html), MediCare Pharma dili

Görsel referans: tasarım kanvasındaki **"Kurumsal · Hakkımızda"** ekranı (https://claude.ai/artifact/UAsgyPwjed7Mq9fx3fuw6J). Burcu'nun seçtiği 2. mockup (MediCare Pharma) dilinde. Kurallar: docs içindeki "Nefes alan tasarım kuralları" ve renk paleti.
Bu büyük bir yapı değişikliği: **önce kısa planı göster, onay bekle** (CLAUDE.md).

## Sayfa akışı (yukarıdan aşağı) ve mevcut bölümle eşleşme
1. **Hero** (şimdiki .pg band, koyu video perdeli): koyu perde ve video kalkıyor. Zemin `linear-gradient(115deg,#fff,#F2F8FE 45%,#D3E6FA)`.
   - Solda: breadcrumb, eyebrow "KURUMSAL", iki tonlu başlık (1. satır #12365F, 2. satır #1E5AA8), mevcut giriş paragrafı, iki buton (dolu #1E5AA8 + beyaz çerçeveli).
   - Sağda: `media/genis/hero-uretim.webp`, sağa taşan, sol köşeleri 32 px yuvarlak, yükseklik 440.
   - Görselin sol üst köşesine binen 128 px yuvarlak rozet: "15 / yıllık deneyim" (#1E5AA8, 10 px beyaz halka).
   - Görselin altında küçük beyaz etiket: "GMP temiz oda · Regenyal Laboratories, İtalya".
2. **Hero'ya binen beyaz kart** (yeni; margin-top −92 px, radius 24, büyük yumuşak gölge). İçinde 4 sütun; her sütunda renkli ikon karesi, başlık ve tek satır:
   - Avrupa Üretimi
   - Mevzuat ve ÜTS
   - Eğitim ve Destek
   - Güvenli Tedarik
   İkon zeminleri sırayla: #EAF2FB, #E1F4F2, #F0EEE9, #E6EEFB.
3. **Biz kimiz** (hk-pos): solda asimetrik iki görsel.
   - Büyük görsel: `media/gorsel/regenyal-equipe.jpg` (Regenyal binası).
   - Küçük görsel: `regenyal-laboratuvar.jpg`, beyaz 8 px çerçeveyle büyüğün üstüne biner.
   - Üstüne "Üretim ortağımız Regenyal Laboratories" etiketi gelir. **Intrafarma'nın binası olarak sunma.**
   - Sağda iki tonlu başlık, metin, 3 rakam (39 / 20+ / 35+) ince çizgiler arasında, ardından "İş Ortaklarımız" butonu.
4. **Vizyon / Misyon / Kalite** (hk-viz ve hk-kal metni): 3 renkli bilgi kartı yan yana:
   - Vizyon: #1E5AA8, beyaz yazı
   - Misyon: #E1F4F2
   - Kalite: #F0EEE9 (Cloud Dancer)
   Her kartta "01 · VİZYON" gibi bir etiket bulunur. Mevcut kalite maddeleri kalite kartına ya da koyu banda taşınır.
5. **Değerlerimiz** (hk-val): #F4F8FC zemin, 4 beyaz kart. Her kartta ortada 64 px yuvarlak ikon (#EAF2FB) ve metin.
6. **Nasıl çalışıyoruz** (hk-how): mevcut 4 adım kalır, ana sayfadaki numaralı daire ve kesikli çizgi diline geçer.
7. **Koyu lacivert sertifika bandı** (sertifika ızgarası): #12365F, sayfadaki TEK koyu bant.
   - 4 cam kart; her kartta Aqua Splash halkalı yuvarlak rozet, belge adı ve "Belge yakında".
   - Mevcut "Belge yakında" yer tutucularını kullan.
8. **Global İş Birliklerimiz** (hk-pt): 5 sütunlu logo ızgarası (96 px yüksek, radius 18, ince kenar). Kayan şerit ana sayfada kalır.
9. **SSS akordeonu** (yeni, bilim.html #sss bileşeni yeniden kullanılabilir):
   - Solda başlık ve "Bize ulaşın".
   - Sağda 4 soru; ilki açık. Açık sorunun ikon dairesi dolu #1E5AA8 olur.
   - Yanıtı onaysız olanlar yer tutucu olarak kalır.
10. **İş birliği CTA'sı** (hk-end): #1E5AA8→#12365F degrade kutu. Solda metin ve Aqua Splash buton (iletisim.html#isbirligi), sağda `media/brans/noroloji-banner.webp`.
11. hk-med (medya) bölümü bu sayfadan kalkar; Medya Merkezi menüde zaten var.

## Ölçüler
- Bölüm arası 96–112 px, max-width 1280, köşe 22–24 px.
- Başlık 42 px, -0.025em; eyebrow 13 px, 700, #17707A, harf aralığı .08em.
- Mobil (390): hero görseli yazının altına iner ve rozet küçülür. Binen kart 2×2 olur. Bilgi kartları, değerler ve logolar 1–2 sütuna iner. Biz kimiz görselleri üst üste değil, alt alta durur.

## Dil
Yeni metinleri yalnız TR olarak ekle; diğer diller TR'ye düşsün. Çeviri tema onayından sonra tek seferde yapılacak.

## Uygulama
`v2src/revize12.py` (transform.py'de revize11'den sonra), birebir eşleşme ve eşleşmezse durma kuralıyla. WordPress tema dosyalarını (v2src/wp, build_wp.py) aynı yapıya göre güncelle.

## Yapma
Pro alanı, prototip adresi, menü yapısı, dil dosyaları. Gerçek olmayan rakam ya da belge ekleme; yer tutucular köşeli parantezli kalır.

## Kontrol
1440 ve 390 ekran görüntüsü (hero, binen kart, sertifika bandı, SSS açık/kapalı). Ana sayfa ve diğer sayfalar bozulmamış olmalı.

Commit: "Revize 12: Kurumsal sayfa MediCare Pharma dilinde (açık hero, binen kart, bilgi kartları, sertifika bandı, SSS)"
