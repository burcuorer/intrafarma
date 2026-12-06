# Revize 26: mobil yoğunluk, menü, video ikonu, Regenyal bağlantısı, Pro hücre

Burcu (06.12, iPhone Safari, 10 ekran görüntüsü):
> "Bölümler yukarıdan aşağı tüm mobil ekranı kaplıyor; sıkışıklıkları görselden anla. Hamburger menü tüm ekranı kaplamasın. Video ikonu kalıyor. Regenyal'e bağlantı. Pro'daki hücre sıkışmış."

**Çalışma şekli:**
- Önce kısa planı göster, onay al.
- **Kod:** `v2src/revize26.py`, Revize 25'ten sonra.
- **WordPress:** `WP-BEKLEYENLER.md`'ye ekle.
- **Ölçüm ekranları:** 390×844 ve 375×667. Gerçek iPhone'da Safari'nin alt adres çubuğu da yer kaplıyor; görünür yükseklik yaklaşık 650 px.
- **Kapsam:** masaüstü değişmez.

## 1. Genel mobil yoğunluk (< 768 px)
Bugün neredeyse her bölüm bir ya da birkaç ekran boyu tutuyor. Hedef: tipik bir bölüm **en fazla bir ekran**, liste/kart bölümleri yatay kaydırmalı ya da 2 sütun.

**Tek kural seti (sitenin tamamı, Pro hariç):**
- **Bölüm boşluğu:** dikey 56 px (bugün 96–120). Bölüm başlığından içeriğe 20 px.
- **Başlık ve metin:**
  - h2: `clamp(28px, 7.4vw, 34px)`, satır yüksekliği 1.1. Hero h1: `clamp(32px, 9vw, 40px)`.
  - Gövde metni: 16 px, satır yüksekliği 1.55. Metinlere dokunma (kısaltma, `line-clamp` yok); yalnız font ve boşluk küçülür.
- **Butonlar:** yükseklik 48 px. Tam genişlik değil, içerik kadar. Yanındaki halka ikonu 28 px.

**Ekran ekran:**
| Bölüm (ekran görüntüsü) | Bugün | Mobilde yeni hâl |
|---|---|---|
| Ana sayfa hero, premium kit slaytı | Metin kit kutularının üstüne biniyor, okunmuyor; kontroller iri | Görsel üstte (16:10, ~220 px), metin altta, düz zemin. Kontroller (‹ • › ❚❚) 40 px ve tek satır, metnin altında sağa yaslı. Hero toplam ≤ 1 ekran |
| Ürünler listesi (9 grup) | Her satır 2 satırlık iri başlık, liste 1,5 ekran | Satır 52 px, başlık 17 px tek satır (taşarsa 2), nokta + ok aynı kalır. "Ürün kataloğu" butonu listenin altında |
| Kalite ve Belgeler (koyu bant) | 4 dev daire, 2 sütun, sağ taraf boş | 4 belge tek satırda 4 küçük daire (68 px) ya da 2×2 hap. Bant ≤ 1 ekran |
| Kurumsal: 4 adım (01–04) | Her adım ortalı, dev daire, alt alta 2 ekran | 2×2 kompakt ızgara: numara 32 px daire solda, başlık ve tek satır açıklama sağda, sola hizalı |
| Kurumsal: Değerlerimiz | Her değer tam genişlik dev kart, 3+ ekran | Yatay kaydırmalı kartlar (genişlik %72, scroll-snap) ya da 2×2 küçük kart. İkon 40 px, ortalı değil sola hizalı |
| Kurumsal: 4 ikonlu kart (Avrupa Üretimi…) | 2×2, iri ikon ve boşluk | 2×2 kalır. İkon kutusu 40 px, iç boşluk 16 px, metin 15 px |
| Kurumsal: Biz kimiz rakamları | İyi | Aynı kalır |
| Tanıtım filmi | İyi (ikon sorunu madde 3) | Video 16:9, metin altında. Boşluklar genel kurala uyar |

**Alt sabit öğeler (bütün mobil sayfalar):**
- **Alt sekme çubuğu** (Ürünler · Klinik Alanlar · Ara · Pro giriş) içeriğin üstüne biniyor.
  - Sayfanın altına çubuk yüksekliği kadar boşluk (`padding-bottom: calc(76px + env(safe-area-inset-bottom))`).
  - Çubuk 64 px, ikon 22 px, yazı 12 px.
- **"TEST" rozeti** "/ KLİNİK ALANLAR" başlığının üstüne biniyor. Mobilde sağ üst köşede, header'ın altında küçük (yükseklik 22 px) ya da yalnız ilk ekranda görünsün.
- **"Yukarı çık" düğmesi:**
  - 44 px, alt çubuğun 12 px üstünde.
  - İçeriği kapatmasın.
  - İlk ekranda gizli, 1 ekran kaydırılınca görünsün.

## 2. Hamburger menü: tam ekran değil, soldan açılan panel
- **Bugün:** menü bütün ekranı kaplıyor.
- **Yeni:** soldan kayan panel.
  - **Ölçü:** genişlik `min(86vw, 360px)`.
  - **Konum:** üstte header'ın altından başlar, altta ekranın 16 px üstünde biter.
  - **Köşeler:** sağ üst ve sağ alt köşe 24 px yuvarlak; soldan ekrana yapışık.
  - **Görünüm:** beyaz zemin, gölge `0 24px 60px rgba(18,54,95,.25)`.
- **Arka plan:** sağda kalan alan `rgba(18,54,95,.35)` ve hafif blur. Dokununca menü kapanır.
- **Açılma:** `.3s cubic-bezier(.2,.7,.2,1)` ile soldan kayar. Kapanması ✕ ve Esc ile; kaydırarak (sola sürükle) kapanırsa güzel olur.
- **İçerik:**
  - **Satırlar:** aynı başlıklar, ama satırlar 52 px (bugün ~90 px). Alt menüler akordeon olarak panel içinde açılır.
  - **Dil düğmeleri:** 7 dil tek satırda 36 px daire. Sığmazsa yatay kaydırma.
  - **"Sağlık Profesyonelleri" butonu:** panelin en altında tam genişlik.
- **RTL (Arapça):** panel sağdan açılır, köşeler tersine.
- **Erişilebilirlik:** odak panel içinde kalır, açılınca sayfa kaydırması kilitlenir.

## 3. Video play ikonu: video başlayınca kalsın mı?
**Sorun:** Tanıtım filmi kartında (Kurumsal) ve benzer yerlerde video arkada sessiz oynamaya başlıyor ama ortadaki büyük ▶ ikonu duruyor. Kullanıcı videonun durduğunu sanıyor.

**Kural:**
- **Arka planda sessiz önizleme oynuyorsa:** ikon küçülür ve köşeye geçer. Sağ altta 44 px yuvarlak, "🔊 Sesli izle" anlamında: ▶ ve küçük ses çizgisi; `aria-label` "Filmi sesli izle". Ortadaki büyük ikon yalnız video **oynamıyorken** (poster duruyorsa) görünür.
- **Tıklanınca:** Revize 23 madde 3. Sesli, kontroller açık, baştan oynar. Ardından ikon tamamen gizlenir.
- **Kapsam:** önizlemesi olan bütün ▶ noktaları (Revize 23 envanterindeki "bilinçli oynatma" satırları).

## 4. "Üretim ortağımız Regenyal Laboratories" hapına bağlantı
- **Yer:** Kurumsal, "Biz kimiz" üstündeki aqua hap (iki küçük fotoğraf ve yazı).
- **Bağlantı:** hapın tamamı tıklanabilir.
  - **Hedef:** `https://www.regenyal.eu`, yeni sekme (`target="_blank" rel="noopener"`).
  - **Görünüm:** sağ uca küçük ↗ ikonu. Hover ve dokunmada hafif koyulaşma.
- **WordPress:** bağlantı adresi panelden düzenlenebilir (`IF_CMS.orn.ortakUrl`). Hapın metni ve görselleri de düzenlenebilir.

## 5. Mobilde hücre: önce eski koyu zemin görünüp sonra yeni hâle geçiyor
- **Sorun:** sayfa açılınca hücre sahnesi bir an eski opak koyu zeminle görünüyor; betik yüklenince Revize 22'deki şeffaf (%15) hâle geçiyor.
- **Sebep tahmini:** yeni görünüm JS ile sonradan eklenen bir sınıfa ya da geç yüklenen bir `<style>`'a bağlı.
- **Çözüm:**
  - Son görünüm temel CSS'te ve ilk boyamada geçerli olsun.
  - Eski opak zemin kuralları silinsin (üstüne yazılmasın).
  - Canvas hazır olana kadar sahne yalnız poster ya da boş şeffaf alan göstersin.
- **Kontrol:** yavaş ağ (4G) taklidiyle ilk 2 saniyenin ekran kaydı ya da kare kare ekran görüntüsü.

## 6. Pro "Genel bakış" (mobil): hücre sıkışmış ve amaçsız
Bugün hücre dar bir alanda, alt yarısı "Eksozom nedir?" kartının arkasında kalıyor.
- **Hücre:** mobilde tam görünür, nefes alsın.
  - **Ölçü:** sahne yüksekliği 300 px, hücre bunun %70'i, ortalı.
  - **Kart ile ilişki:** "Eksozom nedir?" kartı hücrenin **altında** başlasın; üstüne binmesin, arada 16 px.
  - **Hareket:** hücrenin "nefes" animasyonu (scale 1→1.03, 4 s) mobilde de açık.
- **Kart ve yazılar** (Revize 22 madde 5'in mobil hâli):
  - Kart zemini daha şeffaf: `rgba(255,255,255,.45)`, blur 10.
  - Başlık 20 px, metin 15 px.
  - Kart ile "/ PROFESYONEL ÇALIŞMA ALANI" başlığı arasında 32 px.
- **Pro'nun işleyişi** (giriş, sekmeler, arama, katalog, Pro geçişi) değişmez. Yalnız bu bölümün mobil yerleşimi.
- **Sıra:** başlık önce gelsin, hücre ve kart sonra.
  - **Burcu onayladı (06.12):** mobilde ilk ekranda "/ PROFESYONEL ÇALIŞMA ALANI", "Bilim, bir tık yakınınızda.", kısa metin ve arama görünür. Hücre ve "Eksozom nedir?" kartı aramanın (ve Ürün kataloğu kartının) altına iner. Masaüstü sırası değişmez.

## Kontrol
- **Ekranlar:** her madde için 390×844 öncesi/sonrası ekran görüntüleri.
  - Bölümler: ana sayfa (hero, ürünler, kalite), Kurumsal (4 kart, adımlar, değerler, film, Regenyal hapı), açık menü, Pro genel bakış.
  - Ek olarak 375×667'de ana sayfa ve Kurumsal.
- **Bölüm yükseklikleri:** önce/sonra piksel olarak bir tabloda (hedef: ≤ 1 ekran).
- **Kırılma:** masaüstü görünüm değişmemeli. Pro'nun işleyişi bozulmamalı.

Commit: "Revize 26: mobil yoğunluk, soldan açılan menü paneli, video ikonu kuralı, Regenyal bağlantısı, hücre ilk boyama düzeltmesi, Pro mobil hücre"
