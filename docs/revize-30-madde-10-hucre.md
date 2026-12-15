# Revize 30 madde 10: eksozom animasyonu, çalışma planı

Tarih: 14.12.2026. Durum: **PLAN, onay bekliyor. Kod yazılmadı.**

Müşteri isteği (Revize 30, madde 10):
- Alttaki 1-2-3 adım açıklamaları animasyonun üzerine taşınır.
- Aşağı kaydırdıkça her sahne bir sonrakine geçer (özellikle mobilde).
- Dokununca yalnız hücre titreşir ve açılır pencere açılır.
- Pro geçişi ve mevcut animasyon korunur.

Kapsam: ana sayfadaki `#hucre` bölümü. Pro alanındaki hücre ve Pro geçişi değişmez. Kod `v2src/revize32.py` (ya da onaylanan revize numarası) dosyasına yazılır. Mevcut WebGL hücre ve eksozom çizimi aynen kullanılır, yeni animasyon üretilmez.

## 1. Sahne sırası

| Sahne | Animasyonda görünen | Üstteki adım metni (mevcut anahtarlar) |
|---|---|---|
| 0 · Giriş | Hücre sakin, yavaş döner. Sol sütunda başlık, metin ve "Sağlık Profesyoneli Girişi" düğmesi. | yok (başlık ve `c_lede`) |
| 1 · Hücre | Hücre eksozom salgılamaya başlar (bugün tıklamayla başlayan animasyon). | `k18_c1_e` / `k18_c1_h` / `k18_c1_p`: "Her mesaj bir hücrede başlar." |
| 2 · Eksozom | Bir eksozom büyür, içindeki bileşenler (protein, mRNA, büyüme faktörü) görünür. | `k18_c2_e` / `k18_c2_h` / `k18_c2_p`: "Bir kesecikten çok daha fazlası." |
| 3 · Alıcı hücre | Eksozom alıcı hücreye ulaşır, etkileşim gösterilir. | `k18_c3_e` / `k18_c3_h` / `k18_c3_p`: "Mesaj iletilir. İletişim başlar." |

Sahne 3'ten sonra bölüm sabitliği biter ve sayfa normal akışına döner. Geri kaydırınca sahneler ters sırayla geri gelir.

## 2. Adım metni animasyonun üzerinde

- Bugünkü 3 adımlı dikey liste (sol sütunun altı) kalkar. Metinler sahnenin üstünde tek bir **adım kartında** gösterilir: küçük üst etiket, kalın başlık, tek satır açıklama.
- **Masaüstünde** kart sahnenin sol alt köşesinde durur (en fazla 360 px). **Mobilde** sahnenin altında, tam genişlikte durur. Hücreyi örtmez.
- Kart değişirken kısa bir geçiş olur (opaklık ve 8 px kayma, 250 ms).
- Kartın yanında 3 noktalı ilerleme göstergesi vardır (1/3, 2/3, 3/3). Noktalar tıklanınca o sahneye kaydırır.
- Zemin yarı saydam koyu lacivert, yazı beyaz. Kontrast en az 4.5:1 (Revize 27 kuralı).

## 3. Aşağı kaydırma ile sahne geçişi

Yöntem: yerel kaydırma ve `position: sticky`. Fare tekerleği veya dokunma olayı yakalanmaz, kaydırma "kilitlenmez". Bölümün yüksekliği sahne sayısı kadar uzar. İçerik ekrana sabitlenir, kaydırma oranı sahneyi seçer.

**Masaüstü (≥ 1024 px)**
- Bölüm yüksekliği yaklaşık 4 × 100vh (giriş + 3 sahne). İç kapsayıcı `sticky`, üstten üst menü yüksekliği kadar aşağıda.
- İki sütunlu düzen (Revize 25) korunur: solda başlık ve düğmeler sabit, sağda sahne ve üstünde adım kartı.
- Sahne eşikleri %0–25 giriş, %25–50 sahne 1, %50–75 sahne 2, %75–100 sahne 3. Eşiklerde ±%3 tolerans vardır, sınırda titreme olmaz.

**Mobil (< 1024 px)**
- Bölüm yüksekliği yaklaşık 3,5 × 100svh. İç kapsayıcı `sticky`, `100svh` yüksekliğinde (adres çubuğu açılıp kapanınca zıplamaz).
- Düzen yukarıdan aşağı: kısa başlık, sahne (ekranın yaklaşık %50'si), adım kartı, "Sağlık Profesyoneli Girişi" düğmesi. `c_lede` metni sabit alanın dışına, bölümün başına alınır.
- Alt gezinme çubuğu (mb-bar) adım kartını örtmez; alt boşluk çubuk yüksekliği kadar bırakılır.

**Ortak**
- Kaydırma `requestAnimationFrame` ile okunur. Bölüm ekranda değilse WebGL çizimi durur (bugünkü kural).
- Sahnenin başında "Animasyonu geç" bağlantısı vardır (klavye ve ekran okuyucu için). Bağlantı bölüm sonuna atlar.
- "Eksozom salgılat" düğmesi kalkar; sahne 1'deki işi kaydırma yapar. Onay verilirse "Baştan oynat" olarak kalabilir.

## 4. Dokunma: yalnız hücre titrer ve açılır pencere açılır

- Hücreye dokunulunca/tıklanınca **yalnız hücre** kısa süre titrer (yaklaşık 300 ms, küçük ölçek ve konum salınımı). Sahne değişmez, sayfa kaymaz.
- Ardından bugünkü "Eksozom nedir?" açılır penceresi (`ex_h` / `ex_p`) açılır. Konumu ve kapatma düğmesi aynı kalır.
- Eksozoma dokunma davranışı (iç bileşen etiketleri) aynı kalır.

## 5. Pro geçişi aynen korunur

- "Sağlık Profesyoneli Girişi" düğmesi aynı öğe ve aynı `data-gate` davranışıyla kalır. Onay penceresi, ülke ve meslek seçimi, Pro'ya geçiş ve Pro'daki hücre değişmez.
- Kontrol listesi: ana sayfadan Pro'ya giriş, Pro'dan çıkış, Pro açıkken sayfa yenileme, mobil menüdeki Pro düğmesi, alt çubuktaki "Pro giriş". Hepsi bugünkü gibi çalışmalı.

## 6. "Hareket azaltılsın" ayarı (prefers-reduced-motion)

- Bölüm sabitlenmez, normal yükseklikte durur. Kaydırma sahne değiştirmez.
- Hücre durağan çizilir (dönmez, eksozom salgılamaz).
- 3 adım metni sahnenin altında sıralı liste olarak görünür.
- Dokununca titreme olmaz; yalnız açılır pencere açılır.
- Veri tasarrufu açık cihazlarda da aynı sabit görünüm kullanılır (bugünkü kural).

## 7. 7 dil ve sağdan sola (RTL) kontrol listesi

- [ ] `k18_c1_e … k18_c3_p` anahtarları bugün **yalnız Türkçe**. Diğer 6 dile çevrilir ve `docs/` altında müşteri kontrolüne listelenir.
- [ ] Uzun dillerde (Rusça, Fransızca, İspanyolca) adım kartı en fazla 4 satır. Taşarsa yazı boyutu 1 kademe küçülür.
- [ ] Arapça: adım kartı masaüstünde sahnenin **sağ** alt köşesine geçer, ilerleme noktaları sağdan sola sayar, üst etiket ve metin sağa hizalı.
- [ ] Arapça: titreme ve geçiş yönleri aynalanmaz, yalnız yerleşim aynalanır.
- [ ] Arapça ve Rusça yazı tipleri (Arapça mevcut, Rusça IBM Plex Sans) adım kartında doğru yüklenir.
- [ ] "Animasyonu geç" ve ilerleme noktalarının erişilebilir adları 7 dilde var.
- [ ] Ekran görüntüsü kontrolü: 1440×900, 1280×720, 768×1024, 390×844; TR, EN, AR, RU; her sahne ayrı.

## 8. Kontrol ve teslim

- Kaydırırken her sahnenin ekran görüntüsü (masaüstü ve mobil), titreme anı, açılır pencere açıkken.
- Pro geçişi kontrol listesi (bölüm 5).
- `mobil_tarama.py` ile mobil gerileme taraması.
- Hareket azaltılmış görünümün ekran görüntüsü.

## Onay için sorular

1. "Eksozom salgılat" düğmesi tamamen kalksın mı, yoksa son sahneden sonra "Baştan oynat" olarak kalsın mı?
2. Masaüstünde de kaydırmayla sahne geçişi istensin mi, yoksa yalnız mobilde mi? (Plan ikisini de içeriyor. Masaüstünde sabitleme bölümü yaklaşık 3 ekran uzatır.)

## Müşteri cevabı (15.12.2026) — yalnız not, kodda henüz uygulanmadı
- Kaydırınca sahne değişmesi **yalnızca mobilde**.
- "Eksozom salgılat" yerine **"Keşife Başla"** düğmesi.
- Revize 32 kapsamında animasyona ve "Eksozom salgılat" düğmesine dokunulmadı; bu cevaplar hücre revizesi başladığında plana işlenecek.

