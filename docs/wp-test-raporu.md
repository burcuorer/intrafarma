# WordPress test teması 0.6.0: test raporu (ön deneme, 07.12.2026)

## Ortam ve sınırlar
- **Yerel test sitesi:**
  - WordPress 6.5 + SQLite, PHP 8.3 yerleşik sunucu;
  - WordPress npm paketinden alındı (`@wp-playground/wordpress-builds`), çünkü wordpress.org bu ortamdan kapalı.
- **Bu pakette yönetim panelinin CSS ve JS dosyaları yok.** Bu yüzden iki şey burada sınanamadı; ikisi test.intrafarma.com.tr'de bakılacak:
  - panelin görünümü (ekran görüntüleri);
  - WordPress ortam kütüphanesi penceresi (dosya seç/yükle).
- **Panel davranışları** (arama, çöp kutusu, sıralama, video satırları) jQuery eklenerek denendi.
- **Medya değiştirme:** seçim penceresi yerine dosya doğrudan yüklenip aynı kayıt yolu kullanıldı.
- **Denenemeyenler:**
  - Safari/iPhone (ortamda WebKit yok);
  - e-postanın gerçekten ulaşması (yerelde SMTP yok).

## 1. Görsel eşitlik (GitHub Pages ↔ WordPress)
- **Yöntem:** her sayfada görünen bölümlerin yükseklikleri karşılaştırıldı ve ekran görüntüsü alındı.

| Sayfa | 1440 px | 390 px |
|---|---|---|
| Ana sayfa | aynı (5252) | aynı bölüm yapısı, ürün görseli alanı 39 px kısa (aşağıda) |
| Kurumsal | aynı (6651) | aynı (8120) |
| Klinik Alanlar | aynı (1429) | aynı (3039) |
| Ürünler | aynı (4239) | aynı (7791) |
| Bilim | aynı (2931) | aynı (4220) |
| Özel Üretim | aynı (2241) | aynı (4648) |
| Güncel | aynı (2819) | aynı (3323) |
| İletişim | aynı (2704) | aynı (5010) |
| KVKK | aynı (3719) | aynı (6695) |

- **Tek fark beklenen bir sonuç (madde 4b):**
  - GitHub'da ana sayfa "Ürünler" alanında prototip ürün görselleri dönüyor.
  - Temada bu görseller yok; temanın kendi stüdyo görseli (Regenflex) görünüyor. Bu görsel Bölüm medyası → Ana sayfa'dan değişir.
  - Ürün kartlarında görsel yerine nötr yer tutucu var.
  - Ürün görselleri gelince panelden eklenecek.
- **Konsol ve ağ:** hiçbir sayfada sayfa hatası ya da 404 yok.

## 2. İşleyiş
| Test | Sonuç |
|---|---|
| Menü ve mega menüler (masaüstü, tablet, telefon, klavye, Arapça RTL), 24 kontrol | ✓ 24/24 |
| Hero slaytları: açılışta yalnız 1. slayt videosu iner, tüm videoların posteri var | ✓ |
| Pro girişi ve Pro geçişi (4 geçiş + dönüş) | ✓ |
| Formlar: talep WordPress'e kaydoluyor (Talepler, ref IF-2026-…) | ✓ |
| Formlar: e-posta | yerelde denenemedi (SMTP yok); test sitesinde bakılacak |
| Özel Üretim ve İletişim form kartı (masaüstü + telefon) | ✓ |
| Çerez bandı | ✓ (görünüyor, "Tamam" çalışıyor) |
| KVKK sayfası | ✓ |
| Ürün sayfası sağlık profesyoneli onayı | tema prototiple aynı kodu kullanıyor; test sitesinde elle bakılacak |
| Pro'da katalog / belge indirme | katalog PDF'i panelde boş; PDF yüklenince test sitesinde bakılacak |

## 3. Intrafarma Editör rolüyle deneme
### Yapabilmeli
| Deneme | Sonuç |
|---|---|
| Girişte Intrafarma başlangıç sayfası açılır | ✓ |
| Görünen menüler: Intrafarma, Yazılar, Ortam, Profil (Talepler Intrafarma altında) | ✓ |
| Intrafarma alt sayfalarının hepsi açılır (9 ekran, PHP hatası yok) | ✓ |
| Ürün ekle (+ YouTube uygulama videosu), kaydet | ✓ sitede görünüyor, video kimliğe çevrildi |
| Ürün sil → çöp kutusu; çöpten geri al | ✓ silinen ürün sitede görünmüyor, geri alınınca dönüyor |
| Ürün arama ve grup süzgeci | ✓ |
| Yazı ekle (Haberler, öne çıkan görselle) | ✓ Güncel → Haberler kartı ve İletişim → Medya Merkezi kartı doldu |
| Yazı sil | ✓ kart yer tutucuya döndü. Silme betikle yapıldı; editörün silme yetkisi (`delete_others_posts`) var. |
| Hero slayt 2 videosunu değiştir, perdeyi değiştir | ✓ sitede yeni video ve perde |
| Kurumsal tanıtım filmini YouTube bağlantısıyla değiştir | ✓ çerezsiz YouTube oynatıcısı açılıyor |
| Rakam değiştir (34+ → 40+) | ✓ sayaç 40+ |
| Metin değiştir | ✓ |
| İş ortağı logosu ekle / sil | ekran ve kayıt mevcut (0.5'ten); logo seçimi ortam penceresi gerektirdiği için test sitesinde bakılacak |
| Soru-cevap maddesi ekle | ✗ şimdilik yok: soru-cevaplar Metinler'den düzenleniyor, sayıları sabit. Sonraki turda liste olarak eklenecek. |

### Yapamamalı (hepsi 403 "Kapalı bölüm")
| Deneme | Sonuç |
|---|---|
| Özelleştirici (CSS ekleme dahil) | ✓ kapalı |
| Tema değiştirme, tema dosya düzenleyici | ✓ kapalı |
| Menü düzeni, bileşenler | ✓ kapalı |
| Eklenti kurma / etkinleştirme / düzenleme | ✓ kapalı |
| Kullanıcılar, Ayarlar | ✓ kapalı |
| Sayfalar listesi, sabit sayfa silme | ✓ kapalı (yönetici için de sabit sayfa çöpe atılamıyor) |
| Bölüm sırası | ✓ panelde böyle bir alan yok; sıra temada sabit |
| Yetkiler (`switch_themes`, `edit_themes`, `edit_theme_options`, `install_plugins`, `activate_plugins`, `edit_plugins`, `edit_users`, `manage_options`, `customize`, `unfiltered_html`) | ✓ hepsi hayır |

## 4. Varsayılana dönüş
| Deneme | Sonuç |
|---|---|
| Değiştirilen slayt videosu, kartta "Varsayılana dön" | ✓ tema videosu geri geldi |
| Değiştirilen metin, satırda "İlk haline dön" | ✓ |
| Rakamlar ve ürün listesi, sayfa düzeyinde "varsayılana döndür" | ✓ |

## 5. Performans (mobil Lighthouse, yerel sunucu, simüle yavaş ağ)
| Sayfa | Performans | Erişilebilirlik | Not |
|---|---|---|---|
| WP ana sayfa | 56 | 95 | GitHub sürümü: 54 / 95 (aynı düzey) |
| WP Ürünler | 56 | 90 | |

- Videolar ekran dışında yüklenmiyor; açılışta yalnız ilk slayt videosu iniyor.
- Gerçek sunucuda (gzip ve önbellek açıkken) puanlar yeniden ölçülmeli.

## 6. Pro
Pro geçişi, dönüşü ve hücre davranışı GitHub sürümüyle aynı. Pro koduna dokunulmadı; tema derlenmiş prototip kodunu aynen kullanıyor.

## Bu sürümde kapsam dışı / sonraki tur
- **Soru-cevap listesi:** ekle/sil yok; şimdilik Metinler'den düzenleniyor.
- **Bölüm medyası:** "mobil için ayrı görsel" alanı yok. Hero 1. slaytın dikey videosu ayrı bir satır olarak var.
- **Yönetim kılavuzu:** ekran görüntüleri yok; panel görünümü test sitesinde çekilip eklenecek.
- **Yazının kendi sayfası** (tek yazı, kategori arşivi): şimdilik sade şablon.
- **Revize 27:** durağan yedek görünüm (`k27-still`) temada yalnız adres parametresiyle (`?k27=still`) açılıyor; Burcu seçince tek görünüm kalacak.
- **Çeviriler:** yok (görev dışı). Diğer dil sekmelerinde "çeviriler onaydan sonra" notu var.
