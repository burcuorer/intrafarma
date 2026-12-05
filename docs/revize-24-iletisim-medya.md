# Revize 24: İletişim sayfasına "Medya Merkezi" bloğu

Burcu (06.12): İletişim menüsündeki Medya Merkezi başlıkları (Basında Biz, Haberler, Videolar) İletişim sayfasına girildiğinde görünmüyor.
- **Sebep:** bu bağlantılar `guncel.html`'e gidiyor; İletişim sayfasında medyaya ait bir şey yok.
- **Karar (Burcu onayı):** yalnız **İletişim sayfasının sonuna bir Medya Merkezi bloğu** eklenir.
  - **Değişmeyenler:** menü bağlantıları, Güncel sayfasının adı ve içeriği, İletişim'deki formlar.

Kısa iş, plan göstermeden uygula, sonunda özetle.
- **Kod:** `v2src/revize24.py`, Revize 23'ten sonra.
- **WordPress:** `WP-BEKLEYENLER.md`'ye ekle.
- **Metinler:** yalnız TR.

## Blok
- **Yer:** `#vIletisim` içinde, son form bölümünden (`#yan-etki`) sonra, footer'dan önce. `id="medya-merkezi"`.
- **Başlık satırı:** sitenin başlık dili, sol hizalı.
  - eyebrow "/ MEDYA MERKEZİ";
  - h2 "Basında ve Gündemde Intrafarma" (iki tonlu: "Intrafarma" `--k-a`);
  - sağda "Tümünü Görüntüle →" (`guncel.html`).
- **3 kart, yan yana** (tablet 2+1, telefon alt alta):
  1. **Basında Biz** → `guncel.html#basinda-biz`
  2. **Haberler** → `guncel.html#haberler`
  3. **Videolar** → `guncel.html#videolar`
- **Kart içeriği:**
  - üstte 16:10 görsel alanı;
  - küçük etiket (kategori adı);
  - başlık: en son içeriğin başlığı;
  - tarih;
  - "Devamını Oku →" (Videolar'da "İzle →").
- **İçerik kaynağı:** her kart, Güncel sayfasındaki ilgili listenin **en son öğesini** gösterir (aynı veri; ayrı veri kopyası yok).
- **Liste boşsa** (şu anki durum), kart yer tutucu olarak görünür:
  - **Görsel:** açık buz zemin (`--k-ice`) ve ortada ince çizgili ikon. Basında Biz için gazete, Haberler için duyuru, Videolar için ▶ (dekoratif, tıklanmaz; Revize 23'teki play kurallarıyla çakışmasın).
  - **Başlık:** kategori adı.
  - **Metin:**
    - Basında Biz: "Basında yer alan haberlerimiz yakında burada."
    - Haberler: "Kurumsal haberlerimiz yakında burada."
    - Videolar: "Tanıtım ve eğitim videolarımız yakında burada."
  - Kart yine ilgili bölüme bağlanır.
- **Kart dili:** Revize 19'daki kart dili (radius 22–24, hafif gölge, hover'da 4 px yükselme).
- **Boşluklar:** bölüm üst/alt 96–112 px; zemin beyaz ya da `--k-z`, üstteki form bölümünden ayrışacak şekilde.
- **Menü:** İletişim mega menüsündeki "Tümünü Görüntüle" (şu an `iletisim.html`) değişmez.

## WordPress
- Kartlar, Yazılar'daki "Basında Biz", "Haberler" ve "Videolar" kategorilerinin en son yazısından otomatik dolar (`docs/wp-test-temasi.md` madde 3.2).
- Videolar kategorisinde kapak, YouTube küçük resmi olabilir.
- Blok, sabit şablonun parçası: editör kartların içeriğini yazı ekleyerek değiştirir, bloğu silemez ya da taşıyamaz.

## Kontrol
- **Ekran görüntüleri (1440 ve 390):** İletişim sayfasının sonu (boş hâli). Bir de test için geçici bir örnek içerikle dolu hâl (örnek içeriği commit'leme).
- **Bağlantılar:** 3 kart ve "Tümünü Görüntüle" doğru yere gidiyor.
- **Kırılma:** İletişim formları ve Pro bozulmamış.

Commit: "Revize 24: İletişim sayfasına Medya Merkezi bloğu (Basında Biz, Haberler, Videolar; en son içerik veya yer tutucu)"
