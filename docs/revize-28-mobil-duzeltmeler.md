# Revize 28: mobil düzeltmeler (iç sayfalarda ana sayfa hero'su, hücre bölümü, mobil denetim)

Burcu (07.12, iPhone Safari, 4 ekran görüntüsü):
> "Mobil versiyon sıkıntılı. Hücre animasyonu da sıkıntılı, altta çok uzayan satırlar var; gerekirse mobil versiyonunda olmasın."

**Çalışma şekli:**
- Önce kısa planı göster, onay al.
- **Kod:** `v2src/revize28.py`, Revize 27'den sonra.
- **WordPress:** `WP-BEKLEYENLER.md`'ye ekle (tema 0.6.1).
- **Kapsam:** yalnız < 768 px. Masaüstü değişmez. Pro alanının işleyişi bozulmaz.

## 1. Kritik: mobilde bütün iç sayfaların en üstünde ana sayfa hero'su çıkıyor
**Belirti:** iPhone'da Ortopedi, Ürünler, Hakkımızda vb. açılınca en üstte ~650 px'lik boş lacivert alan, "Bilimin en küçük yapı taşından…" başlığı ve slayt kontrolleri; sayfanın kendi banner'ı bunun altında başlıyor.

**Sebep (tespit edildi):** Revize 26'daki kural
`html body #vHome #vh.vh{display:flex!important;…}` (`v2src/revize26.py`, satır 98),
iç sayfa görünümünde ana sayfa kabuğunu gizleyen
`.site.on-view #vHome>:not(.cell-sec){display:none}` kuralını eziyor. Poster de bu durumda bilerek yüklenmiyor (`hid()`), o yüzden alan boş lacivert.

**Çözüm:** Revize 26'daki mobil hero kuralları yalnız ana sayfa görünümünde geçerli olsun (`.site:not(.on-view)` ile kapsamla). Ya da `.site.on-view` iken `#vh` için açık `display:none!important` ekle.

**Doğrulama:** 390 px'te her görünümde `#vh` yüksekliği 0 olmalı: Ürünler, Klinik Alanlar, her `?alan=`, Hakkımızda, Bilim, Güncel, İletişim, Üretim, Yasal. Ana sayfada hero aynı kalmalı.

## 2. Hücre bölümü (ana sayfa, mobil): 2+ ekrandan 1 ekrana
**Bugün (390 px):** ~1450 px. Sırasıyla başlık, 5 satırlık giriş, "Hücreler arası iletişimin…" ipucu, hücre, "Hücreyi canlandır" butonu, 6 numaralı organel dairesi, kayan organel kartları, "Sağlık Profesyoneli Girişi" ve 3 satırlık "…tıklandığında" listesi. Dokunma talimatı üç ayrı yerde tekrarlanıyor.

**Burcu'nun kararı (07.12):** hücre mobilde **kalkmaz**, yalnız sadeleşir. Hücre animasyonu (eksozom tomurcuklanması, eksozoma dokununca içinin açılması) ve Pro geçişi (hücre bölünmesi) aynen kalır. Hareketsiz görsel seçeneği yok.

**Mobilde yeni hâl:**
- Kalkar: 3 satırlık "…tıklandığında" listesi; ayrı ipucu satırı ("Hücreler arası iletişimin…").
- Giriş metni yerine kısa sürüm (`c_lede_t`, en fazla 3–4 satır). Bunun son cümlesi zaten dokunma talimatı.
- Hücre: kare, ~300 px.
- Organel daireleri ve kartları: yatay tek satır kalır; kart yalnız daireye dokununca açılır. Varsayılan kapalı olsun.
- Eksozom bilgi kartı: alt sayfa (bottom sheet), en fazla %60 ekran, ✕ ile kapanır; bölümü uzatmaz.
- "Sağlık Profesyoneli Girişi" butonu en altta kalır.
- **Hedef:** ≤ 650 px.
- **1 ekrana sığmazsa:** önce organel daire/kart satırını mobilde kaldır, sonra hücreyi en fazla 260 px'e küçült. Animasyon ve dokunma etkileşimi hiçbir durumda kapatılmaz.
- **Dokunma:** Pro geçişindeki ve Pro'daki hücre aynı kalır. Sadeleştirmeden sonra Pro geçişini mobilde baştan sona dene (butona dokun → hücre bölünür → Pro açılır), ekran görüntüsüyle göster.

## 3. "Yukarı çık" düğmesi içeriğin üstüne biniyor
İkinci ekranda görünmeye başlıyor; kart başlıklarını kapatıyor (ör. "Göğüs Hastalıkları"). Revize 26 kuralı uygulanmamış:
- ilk ekranda gizli;
- 44 px;
- alt sekme çubuğunun 12 px üstünde.

Kapattığı metin varsa sağ kenardan 12 px içeride, yarı saydam beyaz zeminli olsun.

## 4. Bilimsel Danışma Kurulu (ana sayfa, mobil)
4 örnek hekim kartı 2×2 dizilmiş, ~1,8 ekran tutuyor. Mobilde yatay kaydırmalı tek satır olsun (kart genişliği %62, scroll-snap). Bölüm ≤ 1 ekran.

## 5. Ölçüp gerekirse sıkıştır (Revize 26 kuralı: bölüm ≤ 1 ekran)
| Bölüm | 390×844'te |
|---|---|
| `#urunler` (premium kit kartı + 9 grup + katalog) | 1209 px |
| `#kurul-ozet` | 1204 px (madde 4) |

Metinlere dokunma.

## 6. Burcu'ya sorulacak (uygulama, yalnız göster)
- **Butonlardaki içi boş turkuaz halka (`.b-pri .o`):** Revize 26'da 28 px olarak bırakıldı, masaüstünde gizli. Mobilde boş bir ikon gibi duruyor. Seçenekler: kalsın / kalksın / içine → ok.
- **İç sayfa banner'larının altı beyaza soluyor.** Seçenekler: kalsın / net kenar.

## 7. Kalıcı kontrol: mobil regresyon taraması
Bu hata, Revize 26 yalnız ana sayfada kontrol edildiği için kaçtı. Bundan sonra her revizenin sonunda:
- `v2src/mobil_tarama.py`: 390×664'te bütün görünümleri (ana sayfa, her `?alan=`, Ürünler, bir ürün sayfası, Hakkımızda, Bilim, Güncel, İletişim, Üretim, Pro girişi ve Pro ana ekranı) ekran ekran kaydırarak görüntüle.
- Her görünüm için tek şerit PNG üret. Bölüm yüksekliklerini ve `#vh` görünürlüğünü raporla.
- Şeritleri Burcu'ya göster.
- WebKit kurulabiliyorsa (`playwright install webkit`) taramayı WebKit'te de çalıştır; Safari'ye özgü sorunlar Chromium'da görünmüyor.

## Sonunda
- Önce/sonra mobil şeritler.
- GitHub Pages'te yayınla. Burcu iPhone Safari'de kontrol eder.
- `WP-BEKLEYENLER.md`'ye Revize 28'i ekle.
