# Revize 27: hücre bölümünde derinlik (sakin arka plan, canlı hücre)

Burcu (07.12):
- Hücrenin arkasındaki videolar çok hareketli ve hızlı; görüntüyü beğeniyor, hızını değil.
- Organeller çok solmuş. Düşük opaklıktaki arka plan videosu ile hücre arasında yeniden kontrast olmalı.

**Karar (Burcu onayı):** arka plan yavaş, bulanık, soluk; hücre canlı, net, önde.

- **Kapsam:**
  - Kısa iş, plan göstermeden uygula, sonunda özetle.
  - **Kod:** `v2src/revize27.py`, Revize 26'dan sonra.
  - **WordPress:** `WP-BEKLEYENLER.md`'ye ekle.
  - Ana sayfa hücre bölümü ve aynı hücreyi kullanan kurumsal yerler (Bilim).
  - **Pro'ya dokunma:** Pro'daki hücre ve Pro geçişi aynı kalır. Materyal ortaksa ayarı kurumsal sahneye özel parametreyle ver (Revize 22 1f'deki gibi).

## 1. Arka plan videoları sakinleşsin
Hücre bölümündeki arka plan videoları (`k16-hv-lab` / lab-tezgah, `k15-hv` / flakon-dna ve varsa diğerleri):
- **Hız:** `playbackRate = 0.4`. Her `play()` ve döngü başında yeniden ata (Safari bazen sıfırlıyor).
- **Bulanıklık:** `filter: blur(3px)`, mobilde `blur(2px)`.
  - Kenarda açılan boşluğu gizlemek için videoyu `transform: scale(1.04)` ile hafif büyüt.
  - Mobilde performans düşerse blur'u kaldır, yalnız opaklık kalsın.
- **Opaklık:** video katmanı %35 (bugünkü değer ne ise ona göre ayarla; hedef: laboratuvar seçilir ama dikkat çekmez).
- **Karartma (vinyet):** kenarlara doğru koyulaşan radial katman. Merkez saydam, kenarlarda `rgba(18,54,95,.35)`. Göz ortaya, hücreye gider.
- **Hareket azaltma:** `prefers-reduced-motion` ve Revize 23'teki otomatik oynatma reddi durumunda poster gösterilir; poster de aynı blur, opaklık ve vinyetle.
- **Yedek plan:** bunlardan sonra video hâlâ hareketli görünürse video yerine posterle yavaş zoom kullan.
  - Ayar: `scale 1 → 1.05`, 20 s, ileri-geri, `ease-in-out`.
  - Bu yedek bir CSS sınıfı (`.k27-still`) olarak hazır dursun. Varsayılan yavaşlatılmış video; ekran kaydında ikisini de göster, Burcu seçecek.

## 2. Organeller renklerini geri alsın
Revize 22 1f'de organellerin doygunluğu yaklaşık %35 düşürülmüştü.
- **Doygunluk:** düşüşü **%10–15'e indir**. Pembe, sarı ve mavi tonlar canlansın.
- **Renk ailesi:** Revize 22'deki palete yakın kalsın; pembe `#D98FA3` civarı, sarı `#E8C97A`, mavi/mor tonlar `--k-a` ailesi.
- **Parlama** (speküler ve bloom): Revize 22'deki azaltılmış hâlinde **kalsın**. Yüzey mat ve buzlu; "çizgi film" parlaklığına dönülmesin.
- **Hücre zarı:**
  - Zar kenarı hafif koyulaşsın (fresnel ya da kenar rengi yaklaşık %15 daha koyu), organellerle zar arasında ayrışma artsın.
  - Zarın içi şeffaf kalsın; organeller net görünsün.
- **Revize 22 ek** ("hücre daha parlak") ile çelişirse: genel ışık seviyesi aynı kalır, değişen yalnız renk doygunluğu ve kenar kontrastı.

## 3. Hücre ile video arasında ayrım katmanı
- **Hale:** hücrenin hemen arkasında yumuşak bir hale.
  - `radial-gradient(closest-side, rgba(76,189,180,.12), rgba(76,189,180,0))`
  - Boyut: hücrenin yaklaşık 1.4 katı.
  - Hücre nefes aldıkça hale de çok hafif büyüyüp küçülsün (aynı ritim).
- **Katman sırası:**
  1. video
  2. vinyet
  3. hale
  4. hücre (canvas)
  5. etiketler ve açılır pencere
- **Eksozom baloncukları ve açılır pencere:** değişmez.

## Kontrol
- **Ekran görüntüleri:** 1440×900 ve 390×844, öncesi/sonrası yan yana.
- **Ekran kayıtları:** 10 saniyelik; (a) yavaşlatılmış video, (b) yedek durağan zoom.
- **Safari:** WebKit ile `playbackRate` döngüde korunuyor mu?
- **Performans:** mobilde kare hızı düşmüyor (blur kapatma kuralı).
- **Kırılma:** Pro'daki hücre değişmemiş.

Commit: "Revize 27: hücre arka planı yavaş/bulanık/soluk, organeller yeniden canlı, zar kontrastı, hale katmanı"
