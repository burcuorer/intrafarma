# WordPress'e yansıtılacaklar (onaydan sonra tek seferde)

**Durum (07.12.2026):** bu listedeki maddeler WordPress test teması 0.6.0'a işlendi (ön deneme). Ayrıntı ve eksikler: `docs/wp-test-raporu.md`, kurulum: `docs/wp-kurulum.md`.

CLAUDE.md: GitHub'da onay gelene kadar WordPress tema paketi hazırlanmaz. Her revizyonda WordPress'i etkileyen değişiklikler buraya yazılır; onaydan sonra `v2src/wp` ve `build_wp.py` bu listeye göre güncellenir.

Çeviriler de onaydan sonra tek seferde: yeni metinler şimdilik yalnız TR'de (`v2keys.json` → `tr`); diğer dillerde site TR'ye düşer (`IF.tr`: dil → EN → TR).

## Revize 12 — Kurumsal sayfa
- Hakkımızda şablonu yeni bölümlerle: açık hero, binen 4 ikonlu kart, Biz kimiz, Vizyon/Misyon/Kalite kartları, değerler, adımlar, sertifika bandı, logo ızgarası, SSS, iş birliği CTA'sı. Medya bölümü bu sayfadan kalktı.
- Panelde düzenlenebilir olmalı:
  - Hero ve Biz kimiz görselleri (`media/genis/hero-uretim.webp`, `media/gorsel/regenyal-equipe.jpg`, `media/gorsel/regenyal-laboratuvar.jpg`)
  - CTA görseli (`media/brans/noroloji-banner.webp`)
  - "15 yıllık deneyim" rozetindeki sayı
  - Biz kimiz rakamları (39 ürün listesinden otomatik; 20+, 35+)
  - Sertifika kartları (ad, belge dosyası; şimdilik [GMP] [ISO] [CE] [ÜTS] yer tutucu)
  - SSS soru ve yanıtları (k12_q1–4, k12_a1–4)
- Hakkımızda başlığında artık video yok (`PGVID`'den çıktı): panelde Hakkımızda için video alanı gizlenmeli.
- Yeni metin anahtarları: `k12_*` (TR); çeviriler onaydan sonra.
- İş ortakları: sayfada sabit 5 sütunlu ızgara (`#hkPt`), ana sayfada kayan şerit. Veri aynı (iş ortakları listesi).

## Revize 13 — Tasarım seçimleri
- Tema CSS değişkenleri: `--pri:#1E5AA8`, `--pri-h:#2468C2`, `--hdr-bg:#12365F` (header/footer). Panelde "Header rengi" seçeneği olabilir (#12365F / #1E5AA8).
- Header: logo beyaz sekmede (renkli logo), menü yazıları 15 px, Sağlık Profesyonelleri beyaz hap düğme.
- Ana sayfa Klinik Alanlar: solda başlık + haplar + oklar/sayaç, sağda kayan şerit. Hap kısa adları `k13_s0…` (TR); alan eklenince sayaç kendiliğinden güncellenir.
- Yeni bölüm: Kalite ve Belgeler bandı (`#kalite-belgeler`). Panelde 4 belge: ad, görsel/logo (`IF_CMS.orn.belge[i].img`), "var" işareti. Belge yoksa "yakında" görünür.
- PRIVATE LABEL bandı ana mavi (#1E5AA8).
- Kurul kartları yeni görünüm; fotoğraf alanı aynı veri (`IF_CMS.orn.kurul`).
- İş birlikleri şeridi: logo kutuları 170×84, 28 sn akış.
- Yeni metin anahtarları: `k13_*`, `ql_*` (TR).

## Revize 14 — Veteriner Hekimlik (9. alan)
- Klinik alan listesi 9: 08 Veteriner Hekimlik (`veteriner-hekimlik`), 09 Diğer. Panelde ürün–alan eşleştirmesi, kart/banner görselleri (`IF_CMS.orn.alan`, `alanKart`) ve odak noktaları **sıra numarasıyla değil alan anahtarıyla** tutulmalı; yoksa Diğer'in 8'e kayması eski kayıtları bozar.
- Görseller: `media/brans/veteriner-kart.webp`, `media/brans/veteriner-banner.webp` (odak 72% 45%).
- Veteriner metinleri yalnız TR (ad, alt başlık, `al_p7`, hap `k13_s7`); Diğer açıklaması `al_p8`'e taşındı. Diğer dillerde 8. sıraya TR adı yer tutucu.
- Veteriner'e ürün eşleştirmesi firma onayı bekliyor; sayfada not görünüyor.

## Revize 15 — Video, renk birliği, eksikler
- Renk: tek kaynak `--k-*` tokenleri (tema `:root`); eski değişkenler takma ad. Panelde renk seçimi gerekmez.
- Rakamlar: `IF_CMS.rakam = {yil, alan, urun, ortak, kongre}` (varsayılan 15 / 20+ / 38 / 34+ / 196+). Panelde tek "Rakamlar" alanı; sitedeki tüm `[data-rk]` öğeleri buradan.
- Hero slaytları: `hero-mikro` (telefonda `hero-mikro-dikey`), `lab-siringa` (açık perde). Panelde slayt başına video/poster/perde (koyu/açık).
- Klinik Alanlar menüsü: öne çıkan 3 alan `IF_CMS.orn.oneAlan` (alan anahtarları; varsayılan ortopedi, dermatoloji, oftalmoloji); alt satırlar `k15_alt_<anahtar>` (TR).
- Bilim ve Üretim bölümü: arka plan videosu (`lab-tezgah`), ürün şişesi, 3 cam kart, 3 fotoğraf (hero-uretim, lab-eldiven, regenyal-siringhe) panelden değiştirilebilir olmalı.
- Hücre başlığı arkasında `flakon-dna` videosu (%35). Hücre otomatik anlatım metinleri `k15_c*` (TR).
- Yeni metin anahtarları: `k15_*` (TR).

## Revize 16 — Düzen düzeltmeleri
- Ana sayfa Ürünler bölümü beyaz zemin (`k16-hp`).
- Özel Üretim: krem kutu (`.k16-pl`), başlık `k16_pl_h`, görsel `portfolio-regenflex-studio` panelden değiştirilebilir.
- Klinik Alanlar şeridi: kartlar 360×480, sonsuz döngü (JS klonları, `aria-hidden`), 4 sn'de bir otomatik kayma (fare üstünde / hareket azaltmada durur), fareyle sürükleme. WP'de kart listesi tek kaynaktan; klonları JS üretir.
- "Bilim ve Üretim" bloğu ana sayfadan çıktı; bilim.html girişi (h1) oldu, eski video hero kaldırıldı. Hücre bölümünde `lab-tezgah` videosu da kullanılıyor.
- Kurumsal: Vizyon / Misyon / Kalite Politikası sekmeleri (`k16_vmk_*`, `k16_t1–3`); metinler firma onayıyla eklenecek — panelde 3 düzenlenebilir alan.
- Üretim sayfası: iş birliği bandı ve form, sayfa kenar boşluğuyla (`--px`) hizalı.
- Alan bannerları: masaüstü 21:9 tam genişlik (460–680 px), yazı sol boş alanda; mobil 16:10 görsel üstte, yazı altta. Odak noktası alan başına (`--fp`).
- Yeni metin anahtarları: `k16_*` (TR).
- Klinik Alanlar sayfası (uzmanlik.html): sade 3 sütun kart — görsel üstte (4:3, mobil 16:10), altında beyaz zeminde numara, alan adı, alt başlık ve ok. Kart görseli + odak noktası panelden.

## Revize 17 — Tek iç sayfa hero dili
- Ana sayfa dışındaki bütün sayfa girişleri tek bileşen: `.pg.k17-hero` (masaüstü 560 px, tablet 480, mobil görsel üstte 16:10). Görselsiz sade sürüm `.k17-sade` (360 px; İletişim, Medya, KVKK). WP'de tek "Sayfa başlığı" şablon parçası: eyebrow, başlık, açıklama, isteğe bağlı buton, görsel/video + odak noktası.
- Sayfa görselleri: Kurumsal `hero-uretim.webp`, Ürünler `lab-siringa` videosu, Özel Üretim `ozel-uretim-hero.webp`, alan sayfaları kendi bannerı (masaüstünde sağa yaslı). Eski sayfa döngüleri (`PGV`, `PGI`, `PGVID`) devre dışı.
- Klinik Alanlar listesi: girişi sade sürüm (yelpaze denendi, Burcu beğenmedi, kaldırıldı). Liste küçük kare kartlar, 2 satır (5 + 4, alt satır ortalı); tablet 3, telefon 2 sütun.
- Bilim sayfası: üstte video yok (Burcu'nun isteği); giriş "Bilim ve Üretim" bloğu + Hücre · Kurul · SSS bağlantıları.
- Madde 3 · form kartı (`.k17-fc`): Özel Üretim ve İletişim formları aynı iki panelli bileşeni kullanır (sol: koyu panel + adımlar/iletişim bilgileri + görsel; sağ: form). WP'de tek bir blok/şablon parçası olarak kurulmalı; sol panel metinleri ve görseli müşteri tarafından düzenlenebilir, iskelet kilitli.
- Gri Regenyal bandı kaldırıldı. Kart başlığı `k17_fm_h`. Dönüş süresi notu `IF_CMS.formNot` doldurulana kadar gizli (müşteri teyidi bekliyor).
- Gönderim akışı: hata → alan altı uyarı; gönderilirken buton spinner; başarıda alanlar gizlenir, teşekkür mesajı + "Gönderildi ✓". Form yine e-postaya düşer (otomatik yanıt yok).
- İletişim adres/telefon/e-posta metinleri mevcut anahtarlardan gelir; gerçek iletişim bilgileri canlıya geçişte WP tarafında girilir.
- Pro alanındaki numune/belge formları bu revizede değiştirilmedi (Burcu: "pro alanına dokunma"); ileride aynı bileşene taşınabilir.
- Hero'da kullanılmayan görseller: `regenyal-laboratuvar`, `uretim-loop`, `hero-laboratuvar` (dosyalar duruyor). Hâlâ hero dışı yerlerde geçiyorlar: ana sayfa açılış slaytı (`hero-laboratuvar`), mega menü küçük görselleri, Kurumsal "Biz kimiz" ve Üretim süreç fotoğrafları (`regenyal-laboratuvar.jpg`).
- Yeni metin anahtarları: `k17_*` (TR).

## Revize 18 (müşteri dosyası 3)
- **Hero:** 3 slayt; her slaytın video, slogan, metin ve buton metni `tx` anahtarlarından (`k18_s1_*`, `k18_s2_*`, `k18_s3_*`, `vk_ey`, `kb_slogan`, `vk_cta`). Videolar `IF_CMS.orn.video` (mikro · siringa · premium) ile değiştirilebilir.
- **Ürünler bölümü:** `hp_h`, `k18_hp_alt`, `hp_p`. Listede numara yok (nokta); mega menü numaraları duruyor (müşteriye sorulacak).
- **3D kutu (Revize 21 ile güncellendi):** CSS kutu kaldırıldı; yalnız `kutu3d` görsel alanı kalır (ürün verisindeki `kutu` alanı ileride kullanılmak üzere duruyor). Geçiş kuralı: `kutu3d` doluysa ya da `media/urun/3d/<slug>.webp` varsa o görsel normal ürün görseli gibi gösterilir; yoksa düz ürün fotoğrafı.
- **İletişim menü kartı:** `media/genis/intrafarma-bina-1200.webp`; `IF_CMS.orn.menu.iletisim` ile değiştirilebilir.
- **Hücre:** yönlendirme `k18_tip`; adımlar `k18_c1..3_*`; eksozom metni `x_text`, etiketler `x_l1..x_l5`. Otomatik anlatım yalnız kurumsal tarafta; Pro'daki hücre etkilenmez. Alıcı hücre şimdilik DOM katmanında çizilen sade bir hücre (WebGL'de ayrı model yok).
- **Pro giriş penceresi:** `g_title`, `g_body`, `k18_g_body2`, `g_prof`, `g_go`, `g_back`, `g_decl`; meslekler `k18_p1..k18_p7` (değerler p1..p7 aynı). "Diğer" seçilince zorunlu `unvan` alanı; Pro'daki kimlik satırında yazılan unvan görünür.
- Diğer diller: yeni anahtarlar yalnız TR; TR'si değişen anahtarların diğer dilleri eski çeviride. Tema kurulurken toplu çeviri.

## Revize 19 — yerleşim ve görsel dili
- **Form kartı:** CSS (lacivert kart, binen beyaz form, özel onay kutusu). Temaya CSS olarak taşınacak.
- **İngilizce terimler:** büyük harfli yazılarda `lang="en"` sarmalayıcı JS'le eklenir (ürün adları + Private Label, Premium vb.). Temada aynı JS.
- **Videolar:** tüm arka plan videoları muted/playsinline/disablepictureinpicture; görünürken oynar. Temada aynı JS + CSS.
- **Hero kaydırma efekti:** CSS scroll-driven + rAF yedeği; temada aynı.
- **Görseller (panelden değiştirilebilir olmalı):** Kurumsal hero videosu (`intrafarma-bina.mp4` + poster), Biz kimiz 2 görsel (lobi, depo), Regenyal ortak kartı 2 küçük görsel, Nasıl çalışıyoruz görseli (flakon paketleme), Özel Üretim süreç 3 görsel, Bilim·Üretim 2 görsel, İletişim hero (bina akşam), Güncel/Medya hero (hekim eğitimi), mega menü kart görselleri.
- **Tanıtım Filmi alanı (yeni):** panelde YouTube linki alanı (`IF_CMS.orn.tanitim`); doluysa youtube-nocookie embed, boşsa `media/video/intrafarma-tanitim.mp4` (yoksa bina videosu).
- **Alan bannerları:** `brans/<key>-banner.webp` + `-1200.webp` (srcset). Panelde eski `media/alan/` yolları yok sayılır.
- **Kart dili:** Klinik Alanlar 3×3, ürün kartları, mega menü kartları — CSS.
- **Diller:** yeni metinler (k19_film_ey, k19_film_h) yalnız TR.

## Revize 20 — ürün uygulama videoları (YouTube)
- **Ürün alanı (tekrarlanabilir, en fazla 6):** `videolar` = [{baslik, youtube, sure, alan, dil}]. `youtube` tam link ya da kimlik; youtu.be, watch?v=, /shorts/, /embed/ biçimleri kabul edilir. Kaydederken kimliğe çevrilsin, geçersiz linkte uyarı verilsin. `alan` = Revize 14 klinik alan anahtarları.
- **Boş liste:** Bağlantı yoksa bölüm gizli; alan temada ve panelde durur (ürün başına en fazla 6 satır, varsayılan 0). Panel notu: YouTube bağlantısı girilince bölüm üründe açılır. (Revize 70)
- **Gösterim:** Pro ürün penceresinde oynatılabilir kartlar (mevcut `.yt` çerez akışı, youtube-nocookie); kurumsal ürün detayında ve klinik alan sayfasında yalnız kilitli kart (Pro girişine yönlendirir). Kapak (i.ytimg.com) yalnız medya çerezi onayından sonra yüklenir.
- **Büyük videolar siteye yüklenmez,** yalnız YouTube embed.
- **Diller:** yeni metinler (k20_h, k20_soon, k20_def, k20_lock, k20_alan_h) yalnız TR.

## Revize 22 — hücre, Kurumsal film ve iş birlikleri, Klinik Alanlar, soru-cevap
- **Hücre (kurumsal):** WebGL kanvası saydam (alfa); genel sitede zemin alfası 0, hücre diski içi her zaman opak, Pro'da ve geçişte zemin eskisi gibi opak. Klinik görünüm (doygunluk −%35, palet tonları, parlama −%40, yüzen baloncuklar yarıya / max 48 px / %60, hareket %30 yavaş) malzeme parametreleriyle ve yalnız genel sitede; Pro'ya geçişte özgün değerlere döner. Temaya `cell3` modülü olduğu gibi taşınacak.
- **Hücre bölümü:** başlık kartsız iki sütun; sahne max 500 px / 56vh (mobil 420, açılır pencere açıkken mobilde 680); hücre çapı ≈400 px (Burcu: hücre boyu iyi, videolu alan küçülsün). "Dokun" ve "Hücreye tıklayın" kaldırıldı. "Eksozom salgılat" hikâyeyi bir kez oynatır; pencere ✕ ya da hücreye tıklanınca kapanır.
- **Tanıtım filmi:** iki sütun; kartta sessiz döngü önizleme (aynı mp4), ▶ / "Filmi İzleyin" ile sesli baştan. Panel: YouTube linki (`IF_CMS.orn.tanitim`) aynı. Metinler `k22_film_ey/h/p/b` (yalnız TR).
- **Global İş Birliklerimiz:** logolar aynı listeden 3 satıra sırayla dağıtılır, dönüşümlü kayan şerit (JS klonlar aria-hidden). Panelde logo listesi tek alan olarak kalır.
- **Klinik Alanlar:** 5 + 4 düzen (≈200 px kart) — CSS.
- **Soru-cevap:** Bilim, klinik alan sayfaları ve Kurumsal SSS tek bileşen (`k22-qa`): solda yapışkan başlık, sağda akordeon. Temada tek şablon parçası; Pro SSS ayrı.
- **Pro Genel bakış:** "Eksozom nedir?" buzlu kart, sola hizalı; sığmazsa Pro hücresi masaüstünde biraz küçülür / yukarı kayar (`IF.k22P`).

## Revize 23 — Safari video, açılış hızı
- **Yükleme kuralları temada aynı kalmalı.**
  - Arka plan videoları `muted playsinline preload="none"` olur ve poster `data-po` içinde durur.
  - Açılışta yalnız ilk hero slaytı yüklenir; posteri CSS'ten gelir.
  - Diğer slaytlar ve gizli görünümler açılışta 0 bayt indirir.
  - Poster ve video ekrana 300 px kala iner (IntersectionObserver).
  - Hücre modülü bölüme 300 px kala yüklenir.
  - `window.K23` betiği temada ilk betik olarak, diğer betiklerden önce yüklenmeli. Görevi: red olunca poster gösterir, ilk dokunuşta yeniden dener, gizli görünümde videoyu oynatmaz.
- **Safari ▶ gizleme:** `video:not([controls])` için `::-webkit-media-controls*` kuralları CSS'te. Her seçici ayrı kural olarak kalmalı.
- **Kasıtlı oynat düğmeleri:** aynı tıklamada `play()` çağrılır. Önce sesli denenir, reddedilirse sessiz oynar. YouTube ve Vimeo embed'leri `autoplay=1&playsinline=1` alır. Panelden eklenen ürün videoları da bu akıştan geçer.
- **Font ön yükleme:** GitHub derlemesinde iki font önceden yükleniyor: `schibsted-grotesk-latin-800`, `ibm-plex-sans-latin-400`. Temada `wp_head` içinde, tema klasörü yoluyla eklenecek.
- **Yükleme uyarısı (panel):**
  - 4 MB üstü video yüklenirken uyarı verilsin: "sıkıştırın: H.264, 720p, sessiz, ≤ 2 MB".
  - 25 MB üstü video reddedilsin.
  - Posterler WebP, ≤ 1600 px, ≤ 120 KB olmalı.
  - Uzun ve büyük videolar YouTube'a gitsin.
- **Önbellek eklentisi önerisi:** sayfa önbelleği + gzip/brotli + uzun süreli statik dosya önbelleği. Örnek: WP Super Cache ya da LiteSpeed Cache (sunucuya göre). Bu eklenti JS'i birleştirmemeli ve ertelememeli: `K23` betiği diğer betiklerden önce çalışmalı.
- **Kalan:** gizli görünümlerdeki hemen yüklenen görseller (≈ 330 KB) temada şablon başına çıktı verildiği için zaten inmeyecek. Her sayfa yalnız kendi bölümünü basar.

## Revize 24 — İletişim · Medya Merkezi bloğu
- **Yer:** İletişim sayfasının sonu, `#yan-etki` formundan sonra, footer'dan önce (`#medya-merkezi`). Sabit şablonun parçası: editör bloğu silemez/taşıyamaz, yalnız yazı ekleyerek kart içeriğini değiştirir.
- **Kartlar:** Basında Biz / Haberler / Videolar. Her kart, Yazılar'daki aynı adlı kategorinin **en son yazısından** otomatik dolar: öne çıkan görsel (16:10), başlık, tarih, yazı bağlantısı (`docs/wp-test-temasi.md` madde 3.2). Videolar'da kapak YouTube küçük resmi olabilir; buton metni "İzle".
- **Boş kategori:** yer tutucu (buz zemin + ince çizgili ikon, kategori adı, "… yakında burada." metni); kart Güncel sayfasındaki ilgili bölüme (`guncel.html#basinda-biz` / `#haberler` / `#videolar`) gider.
- **Prototipte:** JS (`k24Fill`) Güncel sayfasındaki ilgili bölümün ilk `<article>`'ını (img, h3, time, a) okur; temada bu PHP sorgusuyla (WP_Query, kategori başına 1 yazı) yapılmalı.
- "Tümünü Görüntüle" → Güncel sayfası. İletişim mega menüsü değişmedi.

## Revize 25 — hücre bölümü iki sütun, tek ekrana sığar
- **Düzen (masaüstü, ≥ 1024 px):** 1180 px kapsayıcı, iki sütun (5fr / 6fr, 48 px aralık), dikeyde ortalı. Bölüm 100vh'yi geçmez; kısa dizüstü ekranlarında (≤ 820 px yükseklik) dış boşluk 72 → 40 px.
  - Sol sütun: eyebrow, başlık, metin, yönlendirme satırı, butonlar, 3 adım (kompakt dikey liste).
  - Sağ sütun: sahne, yükseklik `min(460px, 58vh)`.
- **Tablet ve telefon:** tek sütun. Sıra: başlık → sahne (380 / 300 px) → giriş butonu → 3 adım. Açılır pencere açıkken sahne eskisi gibi 680 px.
- **Temada şablon:** sol sütundaki butonlar şablonda doğrudan sol sütuna yazılmalı. Prototipte JS ile kopyalanıp sahnedeki özgün düğmelere tıklatılıyor: `.k25-btns`, `#pub .pub-hero` genel görünümde gizli. Tam ekran, kapı ve Pro'da özgün düğmeler eskisi gibi görünür; Pro akışına dokunulmadı.
- **Açılır pencere:** masaüstünde en fazla 300 px, büyüteç halkasının yanında. Sol sütuna taşabilir, sayfa dışına taşmaz (`--k25x` / `--k25y`, JS).
- **RTL:** sütunlar ızgara ile kendiliğinden yer değiştirir; adım çizgisi `border-inline-start`.

## Revize 26 — mobil yoğunluk, menü paneli, video ikonu, Regenyal bağlantısı, hücre ilk boyama, Pro mobil hücre
- **Kapsam:** < 768 px (menü paneli hamburgerin göründüğü ≤ 1100 px). Masaüstü ve 1024 px tablet ölçüleri değişmedi.
- **Genel mobil kural (temanın mobil CSS'ine taşınmalı):** bölüm boşluğu 56 px, başlıktan içeriğe 20 px; h2 `clamp(28px,7.4vw,34px)` / 1.1, hero h1 `clamp(32px,9vw,40px)`, gövde 16 px / 1.55; butonlar 48 px, içerik genişliğinde, halka 28 px. Prototipte kurallar `!important` ile eski katmanların üstüne yazıldı; temada tek kaynak olmalı.
- **Ana sayfa hero (telefon):** görsel üstte 16:10 (en fazla `min(240px,27vh)`), metin altında düz lacivert zemin, kontroller (40 px) metnin altında sağda.
- **Kalite belgeleri (ana sayfa):** 2×2 hap. Belge görseli yüklenince hapın içinde küçük (32 px) görünür.
- **Kurumsal:** 4 ikonlu kart 2×2 (ikon 40 px); 4 adım 2×2 (numara 32 px solda); Değerlerimiz 2×2 küçük kart; Biz kimiz fotoğrafları yan yana; Kalite belgeleri 2×2.
- **Alt sabit öğeler:** sayfa altına `calc(76px + env(safe-area-inset-bottom))` boşluk; sekme çubuğu 64 px; "yukarı çık" 44 px, bir ekran kaydırılınca görünür; TEST etiketi yalnız ilk ekranda (canlıda zaten yok).
- **Menü:** soldan açılan panel `min(86vw,360px)`, header'ın altından ekranın 16 px üstüne; sağda karartılmış perde (dokununca kapanır), Esc, ✕ ve sola sürükleme ile kapanır; odak panelde kalır; satırlar 52 px, alt menüler akordeon; diller tek satır 36 px; "Sağlık Profesyonelleri" en altta tam genişlik. Arapçada sağdan açılır.
- **Tanıtım filmi ▶:** sessiz önizleme oynarken düğme sağ altta 44 px "Filmi sesli izle" (aria-label) olur; poster dururken ortada büyük. Bu kural tüm genişliklerde geçerli.
- **Regenyal hapı:** bütünü bağlantı (`https://www.regenyal.eu`, yeni sekme, ↗). Adres panelden düzenlenebilir: `IF_CMS.orn.ortakUrl`; hapın metni (`k12_ort`) ve iki görseli de panelden.
- **Hücre ilk boyama:** eski opak `.bg-pub` zemini silindi; telefonda poster şeffaf zeminli yeni görsel (`media/cell-poster-seffaf.webp`), hemen yüklenir. Temada aynı dosya ve kural kullanılmalı.
- **Pro genel bakış (telefon):** sıra başlık → metin → arama → Ürün kataloğu → hücre (300 px yer tutucu `.k26-ph`, hücre %70) → "Eksozom nedir?" kartı (zemin `rgba(255,255,255,.45)`, blur 10, başlık 20 / metin 15 px). Hücre yer tutucunun konumunu izler (`IF.k26P`), nefes 1 → 1.03 / 4 s. Pro'nun işleyişi değişmedi.

## Revize 27 — hücre bölümünde derinlik (sakin arka plan, canlı hücre)
- **Arka plan videoları** (`#hucre .k16-hv-lab`, `.k15-hv`): `playbackRate 0.4` (her play, seek ve döngü başında yeniden atanır), `filter: blur(3px)` (mobil 2 px), `scale(1.04)`, katman opaklığı %35. Eski `::after` örtüsü ve `backdrop-filter` kaldırıldı. Mobilde kare hızı 40'ın altına düşerse blur kapanır (`.k27-nb`).
- **Vinyet** (`.k27-vin`, videoların üstünde): hücrenin bulunduğu noktada saydam, kenarlarda `rgba(18,54,95,.35)`; merkez JS ile (`--k27x/--k27y`).
- **Hale** (`#stage .k27-halo`, kanvasın arkasında): `radial-gradient(closest-side, rgba(76,189,180,.12), transparent)`, hücrenin 1.4 katı, 5,7 sn nefes ritmi. Pro'da gizli.
- **Hücre:** organel doygunluk düşüşü %15 → %10; palet pembe `#D98FA3`, sarı `#E8C97A`, mavi `#2E6CC0`, mor `#6F8FD6`; zar kenarı %15 koyu (`uEd`). Parlama Revize 22'deki azaltılmış hâlinde. Hepsi `k = 1 − ct` ile yalnız kurumsal sahnede; Pro değişmedi.
- **Yedek görünüm:** `#hucre.k27-still` — video yerine poster, 20 sn yavaş zoom (ileri-geri). Prototipte önizleme: adres sonuna `?k27=still`. Burcu seçince temada tek görünüm kalmalı (tercih panelden bir anahtar da olabilir).
- **Safari:** `playbackRate` döngüde yeniden atanıyor; gerçek iPhone/Safari'de ayrıca kontrol edilmeli (prototip ortamında WebKit yok).

## Revize 28 — mobil düzeltmeler (tema 0.6.1)
- **Kapsam:** yalnız < 768 px. Masaüstü (1440 ve 1024 px) ölçüleri değişmedi; Pro (`html.stage-full`) değişmedi.
- **İç sayfalarda ana sayfa hero'su:** Revize 26'nın mobil hero kuralı (`#vHome #vh.vh{display:flex!important}`) iç sayfa görünümünde `#vh`'yi açıyordu. Temada mobil hero kuralı yalnız ana sayfa görünümünde geçerli olmalı; prototipte `.site.on-view #vHome #vh.vh{display:none!important}` ile kapatıldı.
- **Hücre bölümü (telefon):** ipucu satırı (`.cell-tip`) ve "…tıklandığında" listesi (`ol.k18-steps`) gizli; giriş metni `c_lede_t` 15 px; sahne kare 300×300 (eksozom açıkken de); bölüm ≈ 595 px.
- **`c_lede_t` (yalnız TR) yeni metin:** "Kök hücreler, içi protein, mRNA ve büyüme faktörleriyle dolu eksozomlarla iletişim kurar. Hücreye dokunun; eksozomun içini görün." (390 px'te 3 satır). Masaüstü metni `c_lede` aynı; diğer diller çeviri turunda.
- **Organel kartları (telefon):** varsayılan kapalı; daireye (ya da hücredeki işarete) dokununca açılır, aynı daireye tekrar dokununca kapanır (`#hucre.r28-oc`, `aria-expanded`).
- **Eksozom kartı (telefon):** alt sayfa. Mobilde `aside.x-info` sahneden `body`'ye taşınır (`.r28-sheet`), `position:fixed`, en fazla `60dvh`, iç kaydırma, ✕ 44 px. Pro'da ve masaüstünde kart sahnede kalır. Temada aynı JS kullanılmalı (sahnenin `overflow:clip` ve katman sırası yüzünden CSS tek başına yetmiyor).
- **"Yukarı çık":** 44 px, sağdan 12 px, sekme çubuğunun 12 px üstünde (`calc(88px + env(safe-area-inset-bottom))`), yarı saydam beyaz zemin + blur, ok lacivert; bir ekran kaydırılınca görünür.
- **Danışma Kurulu (ana sayfa, telefon):** kartlar yatay kaydırmalı tek satır (kart %62, `scroll-snap`, görsel 4:3); iş ortakları şeridinin üst boşluğu azaltıldı.
- **Ürünler (ana sayfa, telefon):** kit görsel alanı 236 px, boşluklar sıkıştı; metin değişmedi.
- **Kalıcı adım:** `python3 v2src/mobil_tarama.py` — bütün görünümlerin 390×664 şeritleri ve rapor `dist/mobil-tarama/`. Temada da test sitesinde aynı görünümler bu sırayla kontrol edilmeli.

## Revize 29 — ürün görsel standardı ve döndürülebilir 3D (Regenflex Kit pilotu)
- **Standart:** `docs/gorsel-standardi.md`. Temada aynı kural: `--urun-doluluk: 78%` tek değişken; görselde filtre/maske/perde yok.
- **Ürün alanları (ACF vb.):** "3D görsel (3/4)" (WebP), "Karşıdan görsel" (WebP), "3D model (.glb)". Editör rolü üçünü de yükleyip değiştirebilmeli.
- **Yükleme izni:** `.glb` dosya türüne izin (`upload_mimes`: `glb` → `model/gltf-binary`; WordPress tür denetimi için `application/octet-stream` da kabul edilmeli). Yalnız bu alanlar için.
- **Veri:** ürün verisinde `model3d` alanı (dosya adresi). Boşsa 3D düğmesi çıkmaz. Prototipte derleme anında `media/urun/3d/glb/<slug>.glb` ve `media/urun/3d/on/<slug>.webp` listeleniyor; temada bunlar ürün alanlarından gelir.
- **Galeri:** ürün sayfası ve Pro ürün penceresi: 1. kare 3/4, 2. kare karşıdan; altta küçük resimler (48 px, telefonda 44 px) ve sağda "3D" düğmesi. 3D açılınca düğme ✕ olur, görsele döner.
- **model-viewer:** 4.4.0, temada `assets/vendor/model-viewer/model-viewer.min.js` olarak kendi sunucudan (dış CDN yok). Sayfa açılışında yüklenmez; ilk "3D" tıklamasında `type="module"` ile yüklenir, sonra model.
- **Ayarlar:** `camera-controls`, `touch-action="pan-y"`, `auto-rotate` (14°/sn, dokununca durur; `prefers-reduced-motion` ise kapalı), `shadow-intensity="0.6"`, `exposure="0.85"`, `tone-mapping="neutral"`, `environment-image="neutral"`, `interaction-prompt="none"`, `camera-orbit="35deg 72deg auto"`, `disable-pan`, yükseklik 30°–88° (alttan bakılmaz), yakınlaştırma: model yüklenince ideal mesafenin ×1,05–×1,4’ü, görüş açısı 27°–30° (tepeden en yakında da kutu kadrajda). Model yüklenemezse görsel kalır, düğme gizlenir.
- **Safari:** WebGL gerçek iPhone'da ayrıca kontrol edilmeli (prototip ortamında WebKit yok).
- **Küçük resimler:** Pro ürün listesi ve arama sonucu `--urun-doluluk-kucuk: 94%` (alt boşluk azaltılmış); büyük kartlar `--urun-doluluk: 78%`.
- **`--im` arka plan katmanı:** ürün görseli yerelse yazılmaz (prototipte CSS'e göre çözülüp 404 veriyordu, katman zaten görünmüyordu). Temada görsel adresleri mutlak olacağı için bu katman canlıda açılabilir; açılacaksa standartla (filtre yok) çelişir, temada kaldırılması önerilir.

## Revize 31 (14.12.2026)
- Yeni metin anahtarları 7 dilde `v2src/revize31.py` → `K31` (liste: `docs/revize-31-ceviriler.md`). WordPress "Metinler" ekranına aktarılmalı.
- Kurumsal 5'li kart (`k31_f1..f5`), belgeler bandı 3 kart (`k31_c1..c3`), SSS'de 2 soru; danışman hekim kartı (`k31_dr_*`, `media/hekim/benedetto-pinto.webp`) WordPress'te düzenlenebilir kart olmalı.
- Dikey laboratuvar videosu: hero 2. slayt ve Ürünler başı ≤600px'te `lab-siringa-dikey.mp4`; panelden video değiştirilirken mobil sürüm alanı da olmalı.

## Revize 32 (15.12.2026)
- **Yeni/değişen metin anahtarları** 7 dilde `v2src/revize32.py` → `K32` (liste: `docs/revize-31-ceviriler.md` "Revize 32"). WordPress "Metinler" ekranına aktarılmalı; K32, K31 ve önceki değerlerin üzerine yazar.
- **Üst menü:** P1 + B. Masaüstü 84 px, 1100 px altı 72 px düz beyaz şerit; renkli logo her zaman; menü slayta göre renk değiştirmez; videolar şeridin altından başlar. Pro alanı başlığı değişmedi.
- **Vizyon / Misyon:** panelde düzenlenebilir 2 sekme (her biri: başlık + metin). Kalite Politikası sekmesi ve ona giden bağlantılar yok; menüdeki ve ana sayfadaki kalite bağlantısı "Kaliteye Bağlılık" (`hakkimizda.html#kalite`).
- **Değerlerimiz:** panelde düzenlenebilir 5 madde (ikon + başlık; açıklama alanı yok).
- **Kaliteye Bağlılık bandı (Kurumsal + ana sayfa `#kalite-belgeler`):** tek veri, 3 kart (kısaltma + başlık + kısa açıklama). **Belge/dosya alanı yok**; indirme, "yakında", görüntüleme bağlantısı yok. Eski `IF_CMS.orn.belge` görsel alanı ana sayfada artık kullanılmıyor, temada kaldırılmalı.
- **Danışman hekim kartı:** ana sayfa özeti ve Bilimsel Platform aynı kayıttan (`k31_dr_*` + foto). Diğer kartlar "Yakında". Kayıtta yalnız ad, unvan, uzmanlık ve foto; CV'deki iletişim bilgileri hiçbir alana girmez.


## Revize 33 (15.12.2026) — ana sayfa açılış filmi
> **Revize 35 güncellemesi (16.12.2026):** Tanıtım filmi Kurumsal / Tanıtım Filmi bölümünde (Revize 35b); ana sayfa açılış videosu yeniden yapılacak. Aşağıdaki ana sayfa maddeleri artık geçerli değil (hero 3 slayta döndü); dosyalar ve dikey/yatay kural Kurumsal filmde aynen kullanılıyor.
- **Ana sayfa açılış filmi:** panelde 1. slayt videosu (yatay + dikey + posterler), "bir kez oynat" ayarı; büyük videolar kilitli alan.
- Dosyalar: `media/video/acilis.mp4` (1280×720), `acilis-dikey.mp4` (720×1280), `acilis-poster.webp`, `acilis-dikey-poster.webp`. ≤600 px dikey dosya + dikey poster; masaüstü dikey dosyayı istemez (yatay kaynak `media="(min-width:601px)"` ile ilk sırada).
- Film slaytında HTML başlık/metin/düğme gizli (filmde yazı ve logo var); yalnız oklar, noktalar, durdur. Ekran okuyucu başlığı `k33_film_h`. Loop yok; `ended` ile 2. slayta geçer. Hareket azaltmada film oynamaz, dizi 2. slayttan başlar.
- Masaüstü (≥768 px) hero yüksekliği: menü + genişliğin 9/16'sı, en fazla ekran yüksekliği (tüm slaytlar). Video alanı 16:9'dan çok saparsa (kısa laptop ekranı) film `contain` ile gösterilir, kenarlar koyu zemin.

## Revize 34 (15.12.2026) — tasarım düzeltmeleri
- **Tipografi (satır aralığı):** büyük başlıklar (h1, h2, `.big`) 1.18; ara başlıklar ve kart başlıkları (h3–h5) 1.25. ≤767 px büyük başlıklar 1.25; Arapça 1.35, Rusça 1.2. Hücre/eksozom modülü hariç. Yazı tipi Poppins.
- **Hero üst boşluğu (≥768 px, tüm slaytlar):** metin bloğu menünün 104 px altından başlar, alt boşluk 112 px, hero en az 740 px. Ok/nokta/durdur alanıyla çakışmaz.
- **Header (≥1101 px):** yükseklik **92 px**; menü yazısı 16 px / 600; logo ~168×40 (kaydırınca 34 px). Sığmazsa basamaklar (`nv-c1…c5`): c2 Pro düğmesi "Pro" olur, c3 oklar gizlenir, c4 15 px + logo 36, c5 14 px + logo 32. 1100 px altı 72 px şerit ve mobil menü değişmedi.
- **Mega menüler (≥1101 px):** panel ~340 px, en fazla ekranın %60'ı (taşarsa kendi içinde kayar). Klinik Alanlar: 2 sütun liste (5 + 4) + 3:2 kartlar (en çok 140 px), kartta tek satır kısa ad; "Tüm Klinik Alanlar" bağlantısı sağ üstte. Ürünler kartları daha basık (3:2).
- **Kalite bandı (ana sayfa `#kalite-belgeler` + Kurumsal "Kaliteye Bağlılık"):** dolu turkuaz rozet (#4CBDB4, lacivert yazı), kart zemini bir ton açık + açık turkuaz kenar. Görünür olunca bir kez: kartlar 120 ms arayla süzülür, rozet mühür gibi oturur, tek parlama. Sonsuz döngü yok; hareket azaltmada animasyon yok. Ana sayfa başlığı Kurumsal ile aynı anahtar (`k12_cert_h`: "Kaliteye Bağlılık, Size Bağlılık").
- **Klinik Alanlar sayfası kartları:** gölge `0 10px 30px rgba(18,54,95,.10)` + 1 px açık kenar; hover'da 5 px yükselme ve daha belirgin gölge. Kartlar eşit yükseklikte, başlık en çok 3 satır.
- **"Test sürümü" etiketi:** küçük (11 px), sağ altta yukarı ok düğmesinin solunda; RTL'de sol altta. Canlıya geçişte tamamen kaldırılır.
- **Premium kitler videosu:** yeni `media/video/premium-loop.mp4` (1920×1080, 10 sn, kutular sırayla gelip diziliyor) + `premium-poster.webp`. Kutular videonun içinde; slaytta ayrı kutu katmanı yok. Panelde slayt videosu olarak değiştirilebilir, büyük videolar kilitli alan.

## Revize 35 (16.12.2026) — film ana sayfadan Kurumsal'a
> **Revize 35b düzeltmesi:** Tanıtım filmi Kurumsal / Tanıtım Filmi bölümünde. Aşağıdaki "Biz Kimiz" ve "Film kutusu / Oynatma" maddeleri geçersiz; Biz Kimiz Revize 35 öncesi yerleşiminde (lobi/depo fotoğrafları + Regenyal kartı solda, metin sağda).
- **Ana sayfa hero:** 3 slayt (mikro video · laboratuvar · premium kitler). Açılış filmi slaytı ve Revize 33'ün hero yüksekliği kuralı kaldırıldı; yeni açılış videosu gelene kadar yer tutucu yok.
- **Kurumsal / Biz Kimiz:** başlık + metin + rakamlar + Regenyal "Üretim ortağımız" kartı solda, tanıtım filmi sağda (RTL'de ayna; ≤900 px metnin altında tam genişlik). Lobi/depo fotoğrafları bu bölümden çıktı. Bina videosu bölümü (`#tanitim`) değişmedi.
- **Film kutusu:** 16:9, köşe 22 px (diğer Kurumsal kartlarıyla aynı), hafif gölge. ≤600 px'te dikey dosya + dikey poster, kutu 9:16 (en çok ekranın %78'i).
- **Oynatma:** poster ve video yalnız kutu ekrana girince atanır (`preload="none"`, ilk yükleme ağırlığı artmaz). Yarısı görünür olunca sessiz ve bir kez oynar (loop yok). Altında "Tekrar oynat" ve "ses yok" simgesi; videoya tıklayınca durur/devam eder, durunca ortada oynat düğmesi. Hareket azaltmada otomatik oynamaz. `aria-label`: "Intrafarma tanıtım filmi" (`k35_film`).
- Panelde: Kurumsal film alanı (yatay + dikey video, iki poster); büyük videolar kilitli alan. Metin anahtarları `k35_*` (7 dil).
- Telefonda "TEST" etiketi sağ üstte, menünün altında (canlıda kaldırılır).

## Revize 35b (16.12.2026) — tanıtım filmi tek yerde
- **Kurumsal sayfa:** bina videosu yalnız hero'da; Intrafarma tanıtım filmi yalnız "Tanıtım Filmi — Intrafarma'yı Yakından Tanıyın" bölümünde. Ana sayfada film yok.
- **Tanıtım Filmi kartı:** `acilis.mp4` + `acilis-poster.webp`; ≤600 px `acilis-dikey.mp4` + `acilis-dikey-poster.webp`, kart 9:16 (en çok ekranın %78'i). Başlık, metin ve "Filmi İzleyin" aynı.
- **Oynatma:** kart ekrana girince sessiz önizleme yüklenir ve bir kez oynar (döngü yok; `preload="none"` + poster). Hareket azaltmada önizleme yok, poster + ▶. Görseldeki ▶ ya da "Filmi İzleyin" filmi aynı kartta baştan, sesli ve kontrollü oynatır. Panelde YouTube linki doluysa YouTube (mevcut kural). `aria-label`: "Intrafarma tanıtım filmi" (`k35_film`).
- Panelde: Kurumsal tanıtım filmi alanı (yatay + dikey video, iki poster); büyük videolar kilitli alan.

## Revize 36 (17.12.2026) — ürün şablonu, ikinci hekim, Bilimsel Platform görselleri
- **Hekim listesi (`IF_HEKIM`):** ana sayfa hekim özeti ve Bilimsel Platform kurulu aynı listeden beslenir (fotoğraf, ad, unvan, uzmanlık). Yeni hekim = listeye bir kayıt. Boş unvan/uzmanlık satırı gizlenir. Eklenen: Prof. Dr. Italo Capparucci (`assets/img/hekim-capparucci.webp`; unvan/uzmanlık müşteriden bekleniyor).
- **Ürün detay şablonu (tüm ürünler):** üst karşılama bandı yok. Sıra: breadcrumb → solda açık radyal kartta ürün görseli, sağda etiket (kategori · klinik alan), H1, slogan, kısa açıklama → faz şeridi → "Numune / bilgi talebi" (İletişim formuna, ürün adı not alanına önceden yazılır) + "Pro'da broşürü indir" (Pro girişi) → lacivert (#12365F) bant, 4 kart, turkuaz (#4CBDB4) ikon → kilit kutusu → Benzer Ürünler. Ürün bilgi tablosu (Ürün grubu / Klinik alanlar / Dil) kaldırıldı.
- **Panel alanları (ürün başına):** slogan, kısa açıklama, fazlar (faz adı, gün, başlık, alt başlık), 4 kart (ikon seçimi, başlık, açıklama). Boş alan/blok sayfada gizlenir. Şu an dolu: ArthroPlus Kit.
- **Kurumsal ürün sayfasında tıbbi iddia yok:** ArthroPlus "Klinik Değer" kartı nötr metinle ("Klinik kanıtlara dayalı, fonksiyon odaklı bütüncül yaklaşım."); ağrı/iyileşme iddiası içeren özgün cümle yalnız Pro alanında kullanılır. Ürün videosu bloğu yok.
- **Kilit kutusu metni:** "Sağlık Profesyonellerine Özel İçerik" / "Uygulama protokolleri, bilimsel yayınlar ve teknik dokümanlara PRO alanından erişebilirsiniz." / "Pro alanına giriş".
- **Bilimsel Platform mega menü görselleri:** Kurul `bp-kurul.webp`, Kütüphane `bp-kutuphane.webp`, SSS `bp-sss.webp` (`assets/img/`, cover).
- **Broşür (madde 6):** sıkıştırılmış broşür gelince Pro alanına bağlanacak; şimdilik buton Pro girişini açar.
- Metin anahtarları `k36_*` (7 dil; TR dolu, çeviriler en son). Arapçada faz oku ve yerleşim RTL.

## Revize 37 (17.12.2026) — mobil düzeltmeler (yalnız ≤767 px; masaüstü/tablet aynı)
- **Ana sayfa hero:** tam ekran (100svh); video arkada (cover), yazı ve buton altta videonun üstünde; alttan lacivert degrade (#12365F %85 → 0). Başlık 34–38 px, paragraf en çok 4 satır (fazlası "…" ile kırpılır). Kontroller yazının altında. Premium kit slaytında video üst bölümde (kutular yazının üstünde görünür).
- **Diğer sayfa başları:** görsel üstte, yazı altta; görselin alt kenarı zemine yumuşak geçer.
- **Ürün kartları:** ok "Pro alanında / Herkese açık" ile aynı satırda sağda (RTL'de solda), arada boşluk; ürün grubu adı kesilmez (alt satıra iner); ad 15 px; adda " · " varsa sonrası (doz/hacim) alt satırda küçük gri — panelde ürün adı "Ad · doz" biçiminde girilir; kartlar satırda eşit yükseklik.
- **Hakkımızda dört adım:** tek sütun, numara solda, aralarda ince çizgi.
- **Kalite rozetleri:** genişlik içeriğe göre; Hakkımızda rozet yazısı 12 px.
- **Çerez bandı:** tek satır düzen, 13 px metin, buton sağda, ≤120 px, alt güvenli alan payı.
- **En küçük yazı 12 px:** footer başlıkları, filtre etiketleri, "Görsel yakında / Yakında".
- **Kaydırmayla açılma:** mobilde gözlemci threshold 0 + alt %10 pay (uzun bloklar da açılır). Footer altındaki 17 px şerit (ekran okuyucu duyuru satırı) kaldırıldı.

## Revize 38 (17.12.2026) — hekim kartları mobilde yuvarlak
- ≤767 px: ana sayfa "Alanında Öncü Hekimlerle" kartları Bilim / Danışma Kurulu kartıyla aynı düzende: ortalı yuvarlak renkli foto (90 px, cover), ad (kalın), unvan (mavi), kısa açıklama (gri), açık zemin + ince kenar. Yatay kaydırma korunur; kartlar eşit yükseklikte. "Yakında" yer tutucuları da yuvarlak.
- Veri tek kaynak (`IF_HEKIM`): kısa açıklama ana sayfa kartına da yazılır, masaüstünde gizli. Masaüstü düzeni değişmedi (onay gelirse ayrıca).
- Pro alanında ve ürün sayfalarında hekim görseli yok.

## Revize 39 (17.12.2026) — 8 ürüne 3D kutu
- Dosyalar: `media/urun/3d/<slug>.webp` (3/4), `3d/on/<slug>.webp` (karşıdan), `3d/glb/<slug>.glb`: hyalint, hyaluaura, hyaluzen, moveura, nemplus, synchro-forte, osblass-sase, lipocell-mini.
- Ürün verisinde yalnız Synchro Forte var: listede, ürün sayfasında ve Pro penceresinde 3/4 görsel, galeride karşıdan görsel ve "3D" düğmesi. model-viewer ayarları Regenflex Kit ile aynı (ortak bileşen); uzun kutu kadraja sığıyor.
- Diğer 7 ürün veriye eklenmedi; ürün kaydı açılınca aynı slug ile kendiliğinden bağlanır (temada `kutu3d`, `model3d` ve karşıdan görsel alanları).

## Revize 40 (17.12.2026) — ürün numaraları kaldırıldı, filtreler renk gruplu
- **Numaralar kaynaktan silindi** (CSS ile gizleme değil): mega menüler (ürün + klinik alan), mobil menü, Ürünler sayfası, ana sayfa, uzmanlık sayfası ve Pro (kütüphane çipleri, kart rozetleri, detay). Slayt sayaçları, süreç adımları ve hücre organel numaraları korundu. Temada ürün grubu/klinik alan için sıra numarası alanı gösterilmeyecek.
- **Filtre renkleri:** Ürün grubu çipi boş: beyaz zemin, #12365F yazı, 1.5 px lacivert kenar; seçili: #12365F dolgu + beyaz yazı; hover lacivert %8. Klinik alan çipi boş: #E3F4F2 zemin, #1D5F5A yazı, kenarsız; seçili: **#1D7A73** dolgu + beyaz yazı (komuttaki #2E8F88 beyaz yazıyla 3.9:1 kalıyordu, 4.5:1 için koyulaştırıldı); hover bir ton koyu. Seçili çipte ✓ + kalın yazı. İki satır arası ince çizgi + 18 px boşluk.
- Her grubun kendi "Tümü" çipi var; iki grup kesişimle filtreler (ör. Hyaluronik + Ortopedi).
- **Kurumsal Ürünler sayfası** artık açılır liste (select) değil, çip satırları kullanıyor (masaüstü + mobil). Mobilde her grup ayrı yatay kaydırmalı satır; seçili çip görünür alana kaydırılır. Arapça RTL aynalı.
- Yeni metin anahtarı: `k40_grp` ("Ürün grubu") — çeviriler en sonda.

## Revize 41 (18.12.2026) — Klinik Alanlar menüsü sadeleşti
- Mega menüde "Öne çıkan alanlar" 2 kart: Ortopedi + Dermatoloji (panelden `oneAlan` listesiyle değişebilir, en fazla 2).
- Klinik alan adı veride "Birinci branş / İkinci branş" biçiminde kalır; tema " / " ile böler: ilk branş kalın üst satır, ikinci branş aynı renk, normal ağırlık, bir boy küçük alt satır (`.ca2`). Mega menü, mobil menü, Klinik Alanlar kartları (ana sayfa + Klinik Alanlar sayfası). Filtre çiplerinde tek satır, " · " ile.
- Masaüstü mega menüde liste iki bağımsız sütun (1–5, 6–9), sütun genişliği içeriğe göre; adlar satır kırmaz (1280 / 1440 ve 7 dilde kontrol edildi).

## Revize 42 (18.12.2026)
- **Madde 2:** Taşınabilir Ultrason Cihazı ürünü ve ürün grubu kaldırıldı (grup sayısı 8). WP ürün verisinde/kategori listesinde de silinmeli; eski adres (`tasinabilir-ultrason`) varsa 301 ile Ürünler sayfasına yönlendirilmeli. Biyo-dekontaminasyon grubu şimdilik duruyor.
- **Madde 3:** "Numune talebi" her yerde "Bilgi talebi". Form verisinde tür `bilgi` (eski `numune` yok); WP e-posta konu satırı "Bilgi talebi – <ürün>" olmalı. KVKK metnindeki talep türleri: bilgi, belge, fiyat teklifi. WP tema paketi (`dist/`) ve WP kaynakları sonra güncellenecek.
- **Madde 4:** Sayaçlar: 15 yıl · 20+ klinik alan · ürün sayısı ürün listesinden otomatik (panelde elle girilen değer ürün için kullanılmaz) · 35+ iş ortağı · 200+ kongre ve etkinlik. "Sağlık çalışanı/çalışanları" ifadeleri "Sağlık profesyoneli/profesyonelleri" oldu. Premium rozeti "★ Premium". İletişim sayfası başlık döngüsünde Regenyal fotoğrafı yerine `lab-eldiven`.

### Revize 42 – madde 1 (ana sayfa hücre animasyonu)
- Akış hücre modülünde (`K42`, assets/cell.js) ve uygulama betiğinde (`IF.k42`: keşif düğmesi, başlık pencereleri, azaltılmış hareket kareleri). WordPress'te kilitli bileşen olarak taşınmalı; müşteri yalnız metinleri (k42_* anahtarları, k18_tip, x_l1/x_l3/x_l4/x_l5) düzenleyebilmeli.
- Görseller: `media/hucre/eksozom-dilim.webp`, `eksozom-tam.webp` (storyboard zip'inden), `alici-hucre.webp` (hücre posterinin pembe-mor tonlu kopyası).
- Yeni anahtarlar 7 dilde şimdilik Türkçe: k42_play, k42_again, k42_e1–3, k42_h1–3, k42_rna, k42_exm, k42_src, k42_rcv (organel adları mevcut çevirilerden).
- Eski 3 satırlık açıklama listesi, "Eksozom salgılat" düğmesi ve Revize 18 otomatik anlatımı devre dışı; uzun "Eksozom" penceresinin metni (x_title/x_size/x_text) silinmedi, Bilim sayfasında kullanılabilir.

### Revize 42b
- Klinik Alanlar kartları: başlığın iki satırı aynı kalınlık/boyut/renkte (mega menüde R41 düzeni sürer).
- Capparucci kartı (k36_dr2_r / k36_dr2_d): TR ve EN girildi; ES, FR, IT, RU, AR şimdilik TR. Son düzenlemede **her dil kendi dilinde** açıklama almalı (Pinto kartındaki terminolojiyle).
- Hekim kartı tek bileşen, her ekran boyutunda yuvarlak renkli foto (masaüstü 150 px, mobil 90 px), ince turkuaz halka; ana sayfa ve Bilim > Kurul aynı. WP'de hekim (foto, ad, unvan, açıklama, odak noktası) müşteri tarafından eklenebilir olmalı.

### Revize 43 (hücre animasyonu kalite)
- Kaynak hücre transfer/sonda alıcıdan büyük (alıcı çapı = kaynağın %68'i, masaüstü ve telefon).
- Keskinlik: DPR üst sınırı 2; performans düşürmesi en az 1.0'a, yalnız ≥3 sn yavaşlıkta ve akış dışında. Akışta toz ve yüzen eksozom sayısı azalır. Genel sitedeki gri karışım ve pürüzlülük artışı kapalı. Zar daha saydam, organeller daha doygun (yalnız genel site; Pro hücresi aynı).
- Organel etiketleri boşta ve akış bitince görünür; "Keşfedin" ile 0.4 sn'de kaybolur. Telefonda 3B hücre dokunulana kadar yüklenmediği için poster görselinde 3 sabit etiket var (WP'de poster değişirse konumlar `k43-pl` içinde % olarak güncellenmeli).
- Yeni anahtarlar: k42_e4 / k42_h4 (Sonuç kartı) TR + EN; ES, FR, IT, RU, AR şimdilik TR. k42_golgi TR "Golgi Aygıtı", k42_exm TR "Eksozom" (diğer dillerde mevcut çeviri).

### Revize 43b
- Hücre düğmesi boşta ve akışta hep k18_tip cümlesi, bitişte "Baştan izle". k42_play anahtarı silindi.
- **Çeviri eksiği:** k18_tip ve k42_again yalnız TR tanımlı; son çeviri adımında 6 dile eklenmeli.

### Revize 43c
- Hücre bölümünün altında "Eksozom ürünlerini keşfet" (k43_exo_cta, 7 dil komuttan) → `urunler.html?eksen=hucresel-tedaviler&alt=eksozom-formlari`. Liste herkese açık, ürün detayı onay ister (mevcut kural). WP'de aynı ürün grubu/alt grup adresine bağlanmalı.

### Revize 43d (Klinik Alanlar menüsü)
- Mega menüde iki satırlı adların ikinci satırı birinci satırla aynı kalınlık/boyut/renkte (kartlarla aynı, IF_CA2 bileşeni).
- Menü ve kartlarda Türkçe kalan metinler 6 dile çevrildi: "Veteriner Hekimlik" alan adı, "Köpek, Kedi ve At Ortopedisi", k13_s0–s8, k13_all, k15_one, k15_alt_* (öne çıkan alan alt yazıları).

### WordPress teması için genel ilke (Burcu, 18.12.2026)
- Tema müşteriye **en üst düzeyde özgürlük** vermeli: içerik alanları (ürün, klinik alan, hekim, haber, video, SSS, kart ve listeler) panelden **eklenip çıkarılabilir** ve yeniden sıralanabilir olmalı; sabit sayıda kutu yerine tekrarlanabilir alanlar (repeater) kullanılmalı. Her alan 7 dilde ayrı girilebilmeli.
- Kilitli kalan yalnız ana iskelet, tasarım ve büyük videolar (CLAUDE.md).

## Revize 44 – çeviri turu (18.12.2026)
- Yalnız Türkçe kalan ~185 metin anahtarı EN, ES, FR, IT, RU, AR'ye çevrildi (kurumsal sayfa, kalite, ana sayfa banner/hücre, formlar, video/medya, ArthroPlus Kit, hekim kartı).
- Ürün adlarındaki Türkçe kısımlar (Mezenkimal Kök Hücre, Göz Damlası, Biyoaktif Kolajen Peptitleri, Kolajen Shot, "milyar") yalnız gösterimde dile göre değişiyor; adres/slug/form için Türkçe ad kalıyor. WP'de ürün adı alanı 7 dilli olmalı.
- Bilerek aynı bırakılanlar: marka/ürün/kişi adları, adres-telefon-e-posta, Türkiye/Irak, "Video", "Premium", "EV · 30–150 nm", PRP.
- Hâlâ Türkçe: KVKK/çerez metni (hukuki metin; çevirisi hukuk onayıyla yapılmalı) ve kurumsal film görselindeki gömülü Türkçe yazı (video/kapak dosyası).
- Çeviriler makine kalitesinde değil ama tıbbi/hukuki son okuma için her dilde anadil kontrolü önerilir (WP aşamasında alanlar düzenlenebilir).

## Revize 45 – hücre akışı (19.12.2026)
- Akış ~24 sn; tüm zamanlar tek tabloda (`TT`, assets/cell.js · K42). WP'de bu tablo tema ayarı olarak sabit kalır (müşteri değiştirmez).
- Kartlar: her biri sonraki açılana kadar ekranda; Sonuç kartı kendiliğinden kapanmaz. Kart başlığı 28/20 px.
- Organel isimleri yalnız boşta; akış sonunda yok. Telefonda poster üzerindeki 3 sabit isim (Revize 43) sürer.
- Alıcı hücre masaüstünde canlı 3B (kaynak hücrenin dokuları paylaşılır). Yedek görsel `media/hucre/alici-hucre.webp` temada KALMALI (telefon/tablet, ağır cihaz, azaltılmış hareket).

## Revize 45b – hücre düğmesi (19.12.2026)
- Düğme boşta / oynarken / bitişte hep aynı: `k18_tip` cümlesi + boştaki ikon. Bitişte basınca akış baştan başlar.
- `k42_again` ("Baştan izle") kaldırıldı; WP çeviri alanlarına eklenmeyecek.

## Revize 46 – klinik alan sayfası (uzmanlik.html?alan=…)
- Mobil (≤1023 px): başlık metni görselin üzerinde. Görsel ~82svh (en az 560 px), `object-fit:cover`, odak sağ-orta; alan bazında odak ayarı (Üroloji %100, Göğüs %58). Alttan lacivert degrade (kontrast ≥4,5). Breadcrumb ve geri linki mobilde gizli. Görsel yoksa lacivert→turkuaz degrade zemin. Başlık 3 satırı aşarsa yazı boyu küçülür (JS, en az 24 px).
- WP: alan banner görseli değiştirilirse mobil odak noktası (object-position) alan başına ayarlanabilir alan olarak sunulmalı.
- Ürün grup başlıkları: Poppins 600, cümle düzeni, 20 px / mobil 17 px, lacivert. Katalogdaki küçük alt grup etiketleri (eyebrow) değişmedi.
- Grup başlığı altındaki kartlarda grup adı tekrar gösterilmiyor; gruplanmamış listelerde (katalog) görünmeye devam ediyor.

## Revize 47 – ana sayfa hücresi: organel isimleri
- Boştayken hücre dönmüyor: organellerin önde göründüğü sabit poz sayfa açılışında bir kez hesaplanıyor (yalnız ±%1 nefes + yüzen eksozomlar). Akış başlayınca dönüş 0,8 sn ease-in ile geri geliyor.
- İsimler iki sütunlu sabit şemada (sol: Eksozom, Mitokondri · sağ: Çekirdek, ER, Golgi); dirsekli 1 px beyaz %60 çizgiler, turkuaz nokta organel ucunda. Sığmayan uzun isim (ör. "Endoplazmik Retikulum") sütun hizası korunarak iki satıra iner. Mobil: 3 isim. Arapça: sütunlar aynalı.
- Dalgalı giriş (120 ms aralık, bölüm ekrana girince bir kez) / ters dalga çıkış (≤0,8 sn). Azaltılmış harekette yalnız kısa opaklık geçişi.
- WP: hücre modülü (assets/cell.js) kilitli şablon parçası olarak taşınmalı; organel isimleri çeviri tablosundan (k42_nuc, k42_er, k42_golgi, k42_mito, k42_exm) gelir.

## Revize 48 – hücre sahneleri ve düğme (20.12.2026)
- Transfer ve Sonuç sahnelerinde hücreler büyüdü (masaüstü ~%28, mobil ~%29; alıcı = kaynağın 0,68'i). Transfer kartı alıcı hücrenin altında, 340 px.
- "…keşfedin" düğmesi dolu turkuaz `#1B7A76` + beyaz yazı (kontrast 5,13:1); hover/odak `#166B68` (6,29:1) + odak halkası.
- Düğme ikonu: beyaz daire içinde turkuaz ▶; oynarken ⏸ (duraklat), tekrar basınca kaldığı yerden devam; bitişte ▶ baştan başlatır. Metin hiç değişmez. aria-pressed + ekran okuyucu metni (k48_play / k48_pause, 7 dil). Arapçada ikon sağda, ▶ aynalanmaz.
- Azaltılmış harekette zaman çizelgesi yok; yalnız ▶ ikonu, statik kareleri açar.
- WP: k48_play / k48_pause çeviri alanlarına eklenmeli; düğme renkleri tema değişkeni olarak kilitli kalmalı.

## Revize 48b – "Eksozom ürünlerini keşfet" düğmesi
- Masaüstünde (≥1024 px) kart yuvası, 7 dildeki en uzun Sonuç kartına göre sabit yükseklikte (`--k48h`, JS ölçer). Bölüm yüksekliği sahneden sahneye değişmez; düğme hep tam görünür.
- Mobilde kartlar akış içinde; düğme aşağı kayar ama bölüm içinde tam görünür kalır.
- WP: Sonuç metni çok uzatılırsa yuva otomatik büyür; ek ayar gerekmez.

## Revize 49 – yeni hekim: Prof. Dr. Utku Ateş (21.12.2026)
- Fotoğraf `media/hekim/hekim-utku-ates.webp` (480×480); IF_HEKIM'de 3. kayıt; metinler k49_dr3_n / _r / _d (7 dil, ad her dilde aynı).
- Ana sayfa özeti ve Bilim › Danışma Kurulu artık hekim sayısı kadar eşit sütun çizer; "Yakında" yer tutucusu yalnız hiç hekim yoksa görünür. Ana sayfa mobil yatay kaydırma; Bilim mobil tek sütun.
- WP: hekimler tekrarlanan alan (foto, ad, unvan, uzmanlık; 7 dil) olmalı; "n_kurul" ayarı artık ana sayfada en fazla gösterilecek hekim sayısı.

## Revize 49b – yeni hekim: Prof. Dr. Şevket Özkaya (21.12.2026)
- Fotoğraf `media/hekim/sevket-ozkaya.webp`; IF_HEKIM'de 4. kayıt (`pos:'50% 22%'`); k49b_dr4_n / _r 7 dil, _d boş (boş alan kartta çizilmez).
- 4 hekim: masaüstü tek satır 4 eşit sütun, tablet 2×2, mobil mevcut düzen (ana sayfa kaydırma, Bilim tek sütun).

## Revize 50 – iş ortakları güncel liste (21.12.2026)
- 17 firma (sıra müşterinin listesindeki gibi). Varsayılan liste `window.IF_PT50`; WP'de `IF_CMS.partners` doluysa o kullanılır. `cms_defaults.json` → `partners` güncellendi.
- Kaldırılan 10 firmanın logoları `media/ortaklar/_arsiv/` klasöründe (temaya taşınmayabilir).
- Logo yoksa şeritte firma adı yazı olarak görünür (img `onerror` → ad). WP'de logo alanı boşsa da aynı davranış; logo yüklenince otomatik resme döner. Yeni 9 firmanın web adresi boş.
- İş birlikleri başlığındaki sayaç listeden hesaplanır (`ptn`, şu an 17). Ana sayfa istatistik bandındaki "ülkeden üretici" rakamı (`ortak`) ayrı ve değişmedi.

## Revize 51 – ürün açıklamaları (21.12.2026)
- 16 ürünün metinleri `v2src/revize51.py` içindeki `UD51` (ürün adına göre) + `T51` (7 dil) verisinde. Aynı içerik kurumsal ürün sayfasında ve Pro ürün kartında görünür; HCP kapısı değişmedi.
- Şablon sırası: başlık · alt satır (doz) · alt başlık · teknik satırlar · KLİNİK KULLANIM ALANI · özel kutu (FAN / faz / şema) · üretim notu (italik) · rozetler.
- WP: ürün tipine şu alanlar eklenmeli — eyebrow, alt satır, teknik satırlar (tekrarlanan: etiket + değer/liste), klinik kullanım, özel kutu tipi, üretim notu, rozet seçimi (Made in Italy / Made in Korea / CE / CE İtalyan menşei / BIORIVOLUMETRIA). Kitlerde faz alanları + "gün sonra" etiketi.
- Ad değişiklikleri: Regenflex BIOPLUS, SYNCRO FORTE, Collygen GCR. Eski adresler (regenflex-bio-plus, synchro-forte, collygen-membran) yeni sayfaya gider; WP'de 301 yönlendirme kurulmalı.
- Rozet görselleri `media/urun/rozet/`; Made in Korea ve CE rozetleri SVG (kodda). "CE İtalyan menşei" görseli yalnız TR'de; diğer dillerde CE + çeviri metin.
- Arapçada teknik değerler (sayı/birim) LTR yalıtımla gösterilir.

## Revize 53 – tanıtım filmi + Hakkımızda açılış videosu (22.12.2026)
- Tanıtım filmi `media/video/intrafarma-tanitim-filmi.mp4` (58 sn, sesli, 17 MB). Hakkımızda › Tanıtım Filmi ve Medya Merkezi › Basında Biz kartları aynı dosyayı oynatır; otomatik oynatma yok, tıklanınca sesli ve kontrollü.
- Kaynak tek sabitte: `window.IF_FILM_SRC`. Kalıcı sitede YouTube adresi yazılınca kartlar YouTube (nocookie) gömmeye geçer; panelde `orn.tanitim` doluysa o önceliklidir. WP: büyük dosyayı temaya koymak yerine YouTube'a geçilmeli (CLAUDE.md).
- Hakkımızda açılışı: sağ yarıda `hakkimizda-acilis-loop.mp4` (sessiz döngü, telefonda da oynar; hareket azaltma / veri tasarrufunda poster). Açık tonlu düzen korundu (komuttaki koyu degradeli tam genişlik seçeneği uygulanmadı). Arapçada görsel sola alındı, geçiş aynalandı.
- Eski bina videosu (`intrafarma-bina.mp4`) ve eski açılış önizlemesi (`acilis*.mp4`) artık Hakkımızda'da kullanılmıyor; temaya taşınmayabilir (başka yerde kullanımı kontrol edilmeli).
- Biz Kimiz "global ortak" sayacı iş ortakları listesinden (17).

## Revize 54 – Prof. Dr. Eray Copcu + Medya Merkezi sadeleştirme (22.12.2026)
- 5. hekim: `media/hekim/eray-copcu.webp`; IF_HEKIM'de 5. kayıt (`pos:'50% 30%'`), k54_dr5_n / _r 7 dil, _d boş. Ana sayfa özetindeki üst sınır (n_kurul ≤ 4) hekim sayısına çıkarıldı.
- 5 hekim yerleşimi: ≥1200 tek satır 5 kart; 761–1199 3+2 (ikinci satır ortalı); mobil mevcut düzen.
- Medya Merkezi: `window.IF_MEDYA_GIZLI=['basin','duyuru','video']` → Basında Biz, Duyurular, Videolar bölümleri, menü bağlantıları ve İletişim'deki Medya kartları gizli (kod ve metinler duruyor; listeden çıkarınca geri gelir). WP: bölüm başına "yayında" anahtarı olmalı.
- Menüye "Kongre ve Etkinlikler" (guncel.html#etkinlikler) eklendi. Eski adresler (`#basinda-biz`, `#videolar`, `#duyurular`, `?sayfa=…`) Medya Merkezi başına döner; WP'de 301 yönlendirme kurulmalı.
- İletişim › Medya bloğu: Basında Biz gizliyken başlık "Kongre ve Etkinlikler", kartlar Kongre ve Etkinlikler + Haberler (k54_kon_p 7 dil).
- hk_med_h metni 7 dilde "Tanıtım Filmi" (blok şu an sayfada görünmüyor; film başlığı k22_film_h).
- CLAUDE.md'deki "Şirket videoları … Hakkımızda ve Basında Biz" satırı Burcu'nun onayı beklenerek değiştirilmedi.

## Revize 55 – Private Label görseli IMAG (22.12.2026)
- Ana sayfa Private Label (#ozel-uretim) görseli: `media/genis/imag-private-label.webp` (2400×1600), alt "IMAG takviye edici gıda", width/height eklendi. object-fit:cover şişeleri kesmiyor (1440 ve 390 px kontrol edildi).
- `premium-kitler.webp` silinmedi, artık kullanılmıyor. Şeffaf PNG repoya eklenmedi.
- WP: görsel ve alt metin müşteri tarafından değiştirilebilir alan olmalı.

## Revize 56 – Medya Merkezi: Kongre ve Etkinlikler + Duyurular (22.12.2026)
- `IF_MEDYA_GIZLI=['basin','haber','video']`: Haberler gizlendi, Duyurular açıldı (Revize 54'ün yerine). Menü, Medya Merkezi sayfası ve İletişim › Medya bloğu: Kongre ve Etkinlikler + Duyurular (k56_dy_p 7 dil). Eski `#haberler` / `?sayfa=haberler` adresleri Medya Merkezi başına döner; WP'de 301.

## Revize 57 (22.12.2026) – ürün görselleri, film v5, Revize 52
- Madde 1: `media/urun/3d/` görselleri yenilendi (Easy PRP, PEXT yeni; beyazlar temiz). Ana görseli olmayan üründe 3D görsel kullanılır (build.py IF_IMG). 3D/ön/glb adreslerine `?v=57`. Görsel üstünde sis yapan CSS bulunmadı: `.uc-vis.has-img::after` degradesi görselin altında (z-index 0 < 1), `.uc-art.has-u3d::after` zaten kapalı. WP: ürün görseli panelden; önbellek için dosya sürümü.
- Madde 2: tanıtım filmi v5 (40 sn) + poster, adreslerde `?v=5`.
- Madde 3 = Revize 52: klinik alan adı ' / ' ile görünümde bölünür (IF_CA1 / IF_CAs / IF_CAh / IF_CAl + IF_CA2); ikinci satır ana adla aynı stil (Burcu düzeltmesi: hepsi aynı hiyerarşi; komuttaki küçük/gri satır uygulanmadı). Liste yerleri (ürün penceresi, Pro kutusu, Pro katalog) alt alta. Çipler yalnız ana ad + title. <title> ve breadcrumb " · ". Dozlar: "Ad · doz" kırılmaz boşlukla, kırılma yalnızca "·" öncesi; kart doz satırı nowrap. Revize 43d'deki "ikinci satır aynı stil" kuralı geçerli.

## Revize 58 (22.12.2026) – yeni ürün açıklamaları (yalnız TR)
- Şablon Revize 51 (UD51); ek alanlar revize58.py: nm (görünen ad), sl (slogan), sahne (başlığın sağında 16:9 sahne görseli, media/urun/sahne/), bd (Biyolojik Dekontaminasyon tanıtımı), cal (klinik alan etiketi).
- Madde 1: Ürünler › Biyo-dekontaminasyon grubu seçilince ürünlerin üstünde tanıtım, altında slogan; aynı içerik Wellisair sayfası ve Pro penceresinde (alt başlık WADU-02). Wellisair görseli: Burcu'nun wellisair-urun-gorseli.webp (zip'teki eski wellisair.webp kullanılmadı). Nuvohla değişmedi. WP: grup açıklaması + ürün alanları müşteri tarafından düzenlenebilir olmalı.
- Madde 2: Chronohyal Time — ad CHRONOHYAL® TIME (sayfa/Pro başlığı; adres ve kart adı aynı), slogan, alt başlık, metin, Öne Çıkan Özellikler, KLİNİK VE ESTETİK KULLANIM ALANI; sahne görseli media/urun/sahne/chronohyal-time.webp. Kutu görseli bekleniyor (kartta "Görsel yakında"). Pro penceresi: uzun içerikte başlık kesilmesin diye z-body `align-content:safe center`.
- Madde 3: Chronohyal Volume — aynı şablon; kutu görseli media/urun/3d/chronohyal-volume.webp, sahne media/urun/sahne/chronohyal-volume.webp. Ürünler › Hyaluronik Asitler grup başlığı: "Genital Estetik Hyaluronik Asit Uygulamaları" (k58_gen_h; filtre düğmesi kısa adıyla kalır).
- Madde 4: Milliexo alt başlığı TR "… Ayrıştırma Kiti" (k51_mx_slg).

## Revize 59 (22.12.2026)
- Madde 1: tanıtım filmi v6 (47,6 sn, 12.682.043 bayt), adres `?v=6`; poster aynı (`?v=5`). WP: film YouTube embed olacaksa yalnız IF_FILM_SRC değişir.
- Madde 2: Wellisair 3D — media/urun/3d/on/wellisair.webp ve glb/wellisair.glb (ON/GLB/K3D klasörden derlenir); başlangıç açısı -28deg 80deg, yatay 360°, dikey 30–88°. Açık ürün: 3D onaysız. WP: model dosyası ürün alanından (model3d) değiştirilebilir olmalı.

## Revize 60 (23.12.2026)
- Wellisair zemini: radial-gradient(circle at 50% 42%, #EDF9F8 0%, #8CD6D4 100%); renkler --wellis-bg-ic / --wellis-bg-dis (revize60.py). Kart, ürün sayfası görsel alanı, Pro penceresi, 3D görüntüleyici. WP: ürün bazında "zemin rengi" alanı olarak açılabilir.

## Revize 61 (23.12.2026)
- Biyolojik Dekontaminasyon grubu: üstte başlık+slogan, altta 2 sütun (ürünler %45 | açıklama blokları %55, 36 px boşluk), alt slogan tam genişlik; 1024 px altı tek sütun (revize61.py). Kart görseli 4:3, ürün ~%85 (CSS ölçek 1,09). WP: grup şablonu "ürünler + açıklama" iki sütunlu düzen olarak kurulmalı.

## Revize 62 (23.12.2026)
- Madde 1: Biyo-dekontaminasyon grubu üst bandı: biyodekon-loop (mobil: -dikey) videosu, 1x, bandın tamamı, zemin #0B1F29, açık renk yazılar; tablet/mobilde yazı arkası koyu degrade (revize62.py). WP: grup bazında bant videosu/poster alanı.
- Madde 2: başlıkta "Biyo-dekontaminasyon" bölünmez ayrı satır (span.k62-nw), clamp(26px,3.15vw,46px), mobil 28px.

## Revize 63 (23.12.2026)
- Madde 1: Biyo-dekontaminasyon açıklamaları (grup sağ sütunu + Wellisair sayfası) kutusuz düz metin; başlık 23px, metin 16.5/1.65, bölüm arası 38px + 1px çizgi, turkuaz noktalı liste, satır ≤34em (~65–70 karakter).
- Madde 2: tüm ürün sayfalarında görsel üste hizalı, ≥1024px sticky (menü altı +24px; menü yüksekliği canlı izlenir), 1024 altı tek sütun. WP: ürün şablonunda aynı düzen.

## Revize 64 v2 (23.12.2026)
- Ana sayfa açılışına firma slaydı (hero-firma, mobil -dikey) 1. sıraya; 4 slayt. firma ve premium videoları 1x, ~9 sn sınırı yok (revize64.py JS). Yalnız ana sayfada ilk poster preload (build.py). WP: açılış slaytları panelden sıralanabilir olmalı; slayt başına "hız" ve "süre sınırı yok" seçeneği.

## Revize 65 (23.12.2026)
- Madde 1: Premium Kitler slaydı yeni video (10 sn, 1x, ~9 sn sınırı yok), mobil dikey video/poster, ?v=65; masaüstü 100% 50%, 768–1100 contain, metin kutulara binmez.
- Madde 2: IMAG görseli imag-private-label-v2.webp (2400×1350), cover 50% 50%; eski v1 dosyası silindi.

## Revize 66 (23.12.2026)
- Madde 1: ürün sayfası bilgi kutusu (.uc-box.k36-lk) zemin #E3F4F3, yazılar lacivert.
- Madde 2: Biyo-dekontaminasyon grubunda görseli olmayan kart (Nuvohla) görsel alanı 160 px; görsel eklenince 4:3.
- Madde 1 (v2 paket, 23.12.2026): premium videoları v2 ile değişti, ?v=65b; koyulaştırma yalnız solda metnin arkasında (kutular karartılmaz); tablette boşluk zemini videoya uygun degrade.

## Revize 67 (23.12.2026)
- Madde 1: premium videoları revize-67.zip ile değişti (premium-loop.mp4 2.537.937 B, premium-loop-dikey.mp4 840.457 B), adres eki ?v=67.
- Madde 2: "Bir dezenfeksiyon & hava temizleme cihazı yerine;" bloğu herkese açık sayfalarda çizilmez, yalnız Pro'da. İddialı blok, müşteri onayı gelince `IF_BD_IDDIA_ACIK` ile açılır; WP'de ürün bazında 'yalnız Pro'da göster' alanı.
- Madde 3: SW-ABMC (BMAC) görseli media/urun/3d/sw-abmc-bmac.webp?v=67 (1200x900, şeffaf); eski uzak sw-900x600.jpg önizlemede kullanılmaz (wp_urun_gorselleri.json eşlemesi build.py içinde geçersiz kılındı; WP medya kütüphanesinde de yeni görsel seçilmeli).

## Revize 68 (23.12.2026)
- Madde 1: 25 üründe yan (3d/) + karşıdan (3d/on/) görsel ve 3D model (3d/glb/), adres eki ?v=68; Imag ürün görseli 3d/imag.webp. Regenflex T&M yan görseli Drivedan ayrıca geldi (zipteki 0 bayttı), ?v=68b. WPde her ürüne yan / karşıdan görsel ve GLB alanı.
- Madde 2: Ürün kütüphanesi (Pro + kurumsal Ürünler) "Tümü"de grup başlıkları; boş sonuç veren filtre seçenekleri soluk ve tıklanamaz; Pro boş sonuçta "Filtreleri temizle". WPde gruplama ve filtre durumu ürün verisinden (grup, alt grup, klinik alan) hesaplanmalı.
- Madde 3: klinik alan eşleşmesi — Milliexo [0,1,2,3,4], Chronohyal Time/Volume [2,3,4] (v2src/cms_defaults.json değişmedi; WP ürün verisinde de güncellenmeli). Diğer ürünler firma listesini bekliyor.
- Madde 4: Medya Merkezi giriş cümlesi (pgg_p) "Katıldığımız kongre ve fuarlar…" ile başlar.

## Revize 70 (23.12.2026)
- Madde 1: pext, imag (yenilendi), regenflex-t-m, mezenkimal-kok-hucre görselleri ve modelleri revize-70.zip ile; bu ürünlerde adres eki ?v=70.
- Madde 2: Mezenkimal Kök Hücre görseli temsili; firma güncel etiketi gönderince değişecek. (media/urun/3d/mezenkimal-kok-hucre.webp, on/ ve glb/; eski sitedeki MKH- fotoğrafı build.py eşlemesinde geçersiz kılındı.)
- Madde 3: Uygulama videoları — geçerli YouTube bağlantısı yoksa bölüm (başlık ve kartlar) hiç görünmez; bağlantısız kayıtlar gösterilmez (revize20.py VL). Kod, stil ve veri alanı duruyor.

## Revize 72 (24.12.2026) — ana sayfa hücre bölümü (yalnız masaüstü ≥1024)
- Madde 1: alıcı hücre eksozom kaynaşınca ~1,8 kat büyür (K42 lay(), S.gw); yarıçap en çok sahne genişliğinin %20si.
- Madde 2: sahne (.cw) bölümün sağ %57si, tuvalde sol %5 / üst-alt %9 yumuşak maske (RTL aynalı); tam ekranda (stage-full) eski düzen.
- Madde 3: alt kartlar yerine üç adımlı şerit (.k72; 0–6,5 / 6,5–14,5 / 14,5–24 sn) ve kelime kelime cümle; telefon/tablette eski kartlar. Yeni metin yok (k42_e1..3, k42_h1..4).
- Madde 4: düğmeler 506 px ızgara (1024–1279 arasında sütun kadar), üçü 52 px, aralık 12 px; .k43-cta masaüstünde .k25-btns içine taşınır.
- Temada hücre modülü (cell.js) ve bu CSS/JS birlikte taşınmalı; önbellek eki derlemede içerik özetiyle otomatik değişir.

## Revize 71 (24.12.2026)
- Madde 1: Danışman Hekimlerimiz 8 kişi (3 yeni: Gülis Kavadar, Buğra Çetin, Gökhan Meriç; fotoğraflar media/hekim/). 6+ kartta ≥1100 4+4, 761–1099 3+3+2 (son satır ortalı), satır yükseklikleri eşit; telefonda yatay kaydırma aynı. Pinto ve Capparucci'nin gri alt satırı kalktı. Başlık "Danışman Hekimlerimiz".
- Madde 2: "SYNCHRO FORTE" (adres synchro-forte; eski syncro-forte yönlenir). "Lipocell Mini" + küçük etiket "SVF seçeneği ile" (kart, ürün sayfası, Pro kartı ve penceresi; IF_ETK71 eşlemesi). Adres ve görseller lipocell-mini-svf olarak kalır, lipocell-mini de açılır. WP: ürün kaydında "ad yanı etiket" alanı. SSS fq_a3 "en kısa sürede". Biz Kimiz sayacı 35+ global ortak (ana sayfa sayacıyla aynı kaynak IF_RAKAM.ortak); "17 üretici ve iş ortağı" yazısı kalktı, logo listesi duruyor.
- Madde 3: Nuvohla → "Nuvohla Room" (eski nuvohla adresi çalışır, görsel nuvohla.webp) + yeni "Nuvohla Lift" (grup a=6, klinik alanları Room ile aynı). Tek görsel (küçük resim ve 3D yok), zemin Wellisair ile aynı açık turkuaz (--wellis-bg). Metin yok.
- Madde 4: 3B görseller (yan, on/, glb/) revize-71-1..3.zip ile; Chronohyal Time yeni. Bu ürünlerde adres eki ?v=73 (V73 listesi revize71.py ve build.py).
- Bilgi talepleri "Pazarlama" birimine düşer (e-posta adresi repoda yok; canlıya geçişte WP'de girilir).
- Genel ilke: her kayıt türünde "Sitede göster / gizle" anahtarı. Gizli kayıt saklanır ama sitenin hiçbir yerinde görünmez. Ürün metninin her bloğu ayrı ayrı gizlenebilir ve "herkese açık / yalnız Pro" seçilebilir. Boş ya da gizli alan boşluk bırakmaz.


## Revize 73 (24.12.2026)
- Madde 1: ana sayfa "Global İş Birliklerimiz" satırında sayı yok (k13_pt_n ve k12_pt_n artık kullanılmıyor); ortak sayısı yalnız sayaçlarda (35+, IF_RAKAM.ortak).
- Madde 2: hücre bölümü 1024–1279 px düğmeler tek satır, 14 px; 1024–1199 arasında düğme ızgarası sütundan en çok 48 px geniş (en çok 506 px). ≥1280 değişmedi.
- Madde 3: ürün adında " · " sonrası doz; kurumsal ve Pro kartlarda ad ilk satırda bütün, doz alt satırda (k37Nm, .k73-ad / .k37-dz). WP: üründe "ad" ve "doz/varyant" ayrı alan.

## Mobil analiz düzeltmeleri (24.12.2026, v2src/mobil1.py)
- Madde 1: telefonda (≤760) footer alt boşluğu sabit alt çubuk kadar (12 + 80 px + güvenli alan); © satırı ve sosyal düğmeler çubuğun üstünde kalır.
- Madde 2: Pro ürün penceresi e-posta kutusu (.mailbox) tek sütun minmax(0,1fr), overflow:clip; alan ve onay satırları kutuya sığar.
- Madde 3: telefonda Pro penceresi (#cat: kütüphane, belgeler, talepler) bütün olarak kayar; "Kapat" yapışkan, belge gönderim çubuğu alta yapışık; içerik değişince liste başına dönülür. Tablet ve masaüstü değişmedi.

## Revize 74 (24.12.2026, v2src/revize74.py) — ana sayfada 4 hekim
- Ana sayfa hekim bölümünde gösterilecek hekimler ve sırası panelden seçilebilir; en fazla 4 (n_kurul, varsayılan 4).
- Yeni hekim eklenince ana sayfa uzamaz; hekim yalnızca Bilimsel Platform › Kurul sayfasında görünür (orada tüm hekimler, 4 + 4).
- Düzen: ≥1100 px tek sıra 4 kart, 761–1099 px 2 + 2, telefonda yatay kaydırma. "Kurulun tamamı" bağlantısı her genişlikte görünür → bilim.html#kurul.

## Revize 76 (24.12.2026, v2src/revize76.py) — tüm diller güncellendi
- CEVIRI-BEKLEYENLER'deki ve sitede Türkçesi görünen bütün anahtarlar EN/ES/FR/IT/RU/AR'ye çevrildi; Arapçada dozlar yalıtıldı (LRI/PDI).
- KVKK aydınlatma ve çerez politikası metinleri hukuki onay beklediği için yalnız Türkçe kaldı; onaylı çevirileri gelince panele girilir.
- Türkçe dışındaki dillerde hücre bölümü düğmeleri uzun metinde iki satıra iner (Türkçe görünüm aynı).

## WordPress teması 0.7.0 (24.12.2026, KOMUT-77)
- Panelde yeni liste ekranları (`inc/listeler.php`): Hekimler, Kongre ve etkinlikler, Duyurular, Videolar, Soru-cevap (Bilimsel Platform / Kurumsal), Belgeler (Pro), Açılış slaytları, Klinik alanlar. Her kayıtta "Sitede göster"; gizli kayıt siteye hiç gönderilmez. Metinler 7 dilli, boş dil Türkçeye düşer.
- Ürünlerde: "Sitede göster", ad yanı etiket (7 dil), bölümlerin görünürlüğü (herkese açık / yalnız Pro / gizle), Pro açıklaması. Wellisair'in 4 iddiası varsayılan yalnız Pro; Ürünler ekranındaki kutuyla herkese açılır.
- İş ortağında logo isteğe bağlı (yoksa ad yazı olarak). Rakamlar ekranında ürün sayısı yok (otomatik).
- Bilgi talepleri "Pazarlama" birimi adresine (Talepler ekranı; boşsa genel adres).
- Ön yüz kancaları `v2src/wp77.py` (panel verisi yoksa GitHub sürümünde etkisiz).
- Basitleştirilenler: açılış slaytı ve klinik alan yeni eklenemez (sırası/görünürlüğü/metni değişir); ürünün ana metin blokları Metinler ekranından düzenlenir; KVKK ve çerez metinleri Türkçe (hukuk onayı bekliyor); Hipsafe görseli eski siteden geldiği için pakette yok (panelden yüklenmeli).
- Medya 60 MB üstü olduğu için ayrı pakette (`intrafarma-medya-0.7.0.zip` → `wp-content/uploads/intrafarma-medya/`). Kurulum: `docs/wp-kurulum.md`.

## Revize 78 (25.12.2026)
- Ürün kaydında iki ayrı açıklama alanı: **Açıklama** (kurumsal sayfa, listeler, arama, meta, yapılandırılmış veri) ve **Pro açıklaması** (yalnızca Pro penceresi; boşsa Açıklama kullanılır). Panelde ayrı ayrı düzenlenebilmeli.
- Ürün kaydına yeni alanlar: slogan, form etiketi, öne çıkan vurgu etiketi (ör. Collpeak "5.000 mg Hidrolize Kolajen"), görünen ad (ör. "IF PRP Kit Ailesi"; adres değişmez), "Made in Türkiye" rozeti.
- Klinik alanlar ürün bazında seçilir (grup varsayılanı yerine). Ürünü olmayan alan menü, filtre ve şeritte otomatik gizlenir.
- Arthrys Regain dozu: 1 mg/ml · 10 ml.

## Revize 79 (25.12.2026)
- Ürün kaydında görsel alanı için seçim: "3B model" veya "kısa video" (video + poster). Kısa video seçilirse 3B düğmesi yerine "Açılışını izle" düğmesi çıkar; video düğmeye basılınca yüklenir. Ek görünümler (ör. Hipsafe Açık/Kapalı/Karşıdan) etiketli galeri olarak eklenebilmeli.
- Hekimler ekranına isteğe bağlı "Web sitesi" alanı (https). Doluysa kart yeni sekmede o siteye gider; boşsa kart bağlantısız kalır. Telefon, e-posta, adres alanı yok.

## Revize 80 (25.12.2026, v2src/revize80.py)
- Üst menü: alt çizgi yerine 2 px turkuaz → lacivert geçişli çizgi ve hafif gölge (Arapçada yön ters). Tema başlığında aynı.
- Videolar: lab-siringa (+ dikey), hero-mikro, lab-tezgah ve posterleri yenilendi; adreslerinde `?v=80`. Medya paketi güncellenirken bu dosyalar da değişmeli.
- Bilimsel Platform açılışı diğer iç sayfalarla aynı şablonda (yol gösterici, başlık, kısa metin, 3 bağlantı, sağda video; Arapçada solda). "Temiz oda / Kalite kontrol / Kliniğe hazır" kartları açılışın altında ayrı bölüm.
- Boş bölümler: içerik yoksa iskelet kutu yerine tek satır "yakında" yazısı. Bilgilendirme yazıları boşsa bölüm ve menü bağlantısı hiç görünmez. Hekim listesi doluysa "yakında" satırı çıkmaz.
- Hız: görüntülenmeyen sayfa bölümlerindeki görseller/videolar ve mega menü görselleri ancak gerektiğinde yüklenir; ana sayfa slaytında sonraki video bitişe 2 sn kala yüklenir. WordPress'te her sayfa ayrı şablon olduğu için yalnızca o sayfanın görselleri basılmalı (`loading="lazy"`, mega menü görselleri ilk üzerine gelişte).
- Ortak firmalar: logo dosyası olmayan firma metin olarak gösterilir.
- Arama/paylaşım etiketleri: her sayfada `meta description` (en çok 155 karakter, sayfanın giriş metninden; panelde sayfa başına düzenlenebilir alan), `og:title/description/url/image`, `twitter:card=summary_large_image`. Paylaşım görseli `media/gorsel/paylasim.jpg` (1200×630; panelden değiştirilebilir). Ürün sayfasında başlık = ürün adı, açıklama = ürünün **Açıklama** alanından. Test adresinde `noindex` kalır; kaldırma adımı `docs/wp-kurulum.md` canlıya geçiş listesinde.
- Telefonda Bilimsel Platform danışman hekimleri 2 sütun, kartlar eşit yükseklikte. Hücre bölümünde "Endoplazmik Retikulum" etiketi iki satır.
- Arapça (RTL): iç sayfa ve klinik alan açılış görselleri solda; KVKK Türkçe metni kendi yönünde. Ana sayfada açık örtülü slayt telefonda açık alt geçişle (koyu yazı okunur).

## Revize 81 (25.12.2026, v2src/revize81.py)
- Pro ürün penceresi: ürün görseli/3D alanı çerçevenin tamamını doldurur (lacivert boşluk yok); 3D açılınca çerçeve boyu değişmez. Tema CSS'inde `#zoom .pph` `position:absolute; inset:0` kalmalı (Revize 78'deki `relative` kuralı yalnız kurumsal sayfaya, `#ucD .uc-vis`).
- 3D: tüm modeller önden (0° ön yüz, 12° açıyla) açılır; kendiliğinden dönme 3 sn sonra ve yavaş (8°/sn) başlar, ziyaretçi dokununca kalıcı olarak durur.
- Biyo-dekontaminasyon grubu (`urunler.html?eksen=biodekontaminant`): başlık · üç ürün eşit üç sütun (760 px altında tek sütun) · açıklamalar iki sütun (telefonda alt alta) · slogan ortalı. Pro kütüphanesi 761–1023 px'te de üç sütun.
- Ortak metin: Wellisair'in biyo-dekontaminasyon metni (k58_bd_*) Nuvohla Room ve Nuvohla Lift'te de aynı anahtarlardan okunur; WP'de grup düzeyinde tek metin alanı (üç ürün paylaşır), "WADU-02" yalnız Wellisair'in slogan alanında. Dört maddelik liste yalnız Pro'da.
- Ürün kaydına isteğe bağlı **"Modelin farkı"** alanı (tek cümle, ürün adının altında; boşsa görünmez).
- "Örnek içerik · Intrafarma onayı bekleniyor" etiketi: ürün kaydında **"Metin onay bekliyor"** kutusu; şu an yalnız Mezenkimal Kök Hücre, Vivexo (2), Exonish, Exonish Nazal, Göz Damlası, PEXT, Easy PRP'de işaretli.

## Revize 82 (25.12.2026, v2src/revize82.py)
- Danışman hekimler: 9. **Dr. Cem Ergenç** (Takım Doktoru, `media/hekim/cem-ergenc.webp`), 10. **Prof. Dr. Cihan Aksoy** (Fiziksel Tıp ve Rehabilitasyon Uzmanı, `media/hekim/cihan-aksoy.webp`); kurum, iletişim, site bağlantısı yok. Ana sayfa yine ilk 4 hekim; tümü Bilimsel Platform › Kurul'da. 9+ hekim düzeni: ≥1100 px 5'li, 761–1099 px 4'lü (son sıra ortalı), telefonda 2'li. Bağlantılı kartta ok, adın son kelimesiyle aynı satırda (nowrap).
- Ürün uygulama videoları (mevcut `videolar` alanı; YouTube kimliği, başlık, süre): Milliexo jFzhzk4QdVs 3:56 · Lipocell Mini Jru7kRykw64 4:59 · Regenflex T&M 7BefifmxnBk 17:27 · Arthrys 2 mg / 5 mg / Regain bB5fAuBKQ_4 2:51 · SW-ABMC oUOB09WUFIo 3:23 · Wellisair o6DROrm51mk 5:45 · Easy PRP M2y3dc56xpU 4:25. Başlıklar firmanın tablosundan (YouTube başlıkları kullanılmaz), 7 dilde. Hipsafe ve Nuvohla'ya video yok.
- "Modelin farkı" alanı dolu: Nuvohla Room ve Nuvohla Lift (7 dilde). Ürün adı "Nuvohla Room" tek yerde (ürün kaydı); "Nuvohla Air" teyidi bekleniyor.

## Revize 83 (25.12.2026)
- Eksozom ürünleri (Vivexo 5 ml / 2 ml, Exonish, Exonish Nazal, Göz Damlası): panelden düzenlenebilir alanlar — "Ayırt edici bilgiler" (en fazla 4 satır: etiket + değer; değer çevrilmez, satır sonunda bölünmez), "Kullanım alanları" listesi (tıklanmaz etiket), isteğe bağlı bilgi notu.
- Ortak "Eksozom" metni tek kaynaktan (bir seçenek/ortak blok): tanım, herkese açık liste, Pro listesi ("daha güvenli" ve "tedavi seçeneği" cümleleri yalnız Pro'da), üretim kartı + cGMP simgesi (media/urun/rozet/cgmp.svg, 88–96 px, simge zorunlu).
- Mezenkimal Kök Hücre, PEXT, Easy PRP: Revize 78 şablonu alanları; Easy PRP "Made in Türkiye" rozeti.
- Dört eksozom görseli media/urun/3d/ (tek görsel, 3B yok); Göz Damlası görseli bekleniyor.
- "Örnek içerik" etiketi ve "… ekseninde yer alır." yedek cümlesi temada da hiçbir üründe çıkmamalı.
- Prof. Dr. Cihan Aksoy: hekim kartı bağlantı alanı (resmî hastane sayfası).
- Paylaşım görseli şu an site geneli tek görsel; ürün bazlı paylaşım görseli WP'de ürün görselinden üretilebilir.

## Revize 84 (26.12.2026)
- Yeni ürün görselleri (media/urun/3d/*.webp 36, 3d/on/*.webp 27) ve tarih/parti no silinmiş 3B modeller (3d/glb/*.glb 14) tema paketine girecek; adres eki ?v=84.
- Panelden yüklenen ürün görsellerine de gölge, filtre, maske, karışım modu ya da saydamlık uygulanmayacak (gölge görselin içinde; docs/gorsel-standardi.md "Filtre yok").
- 3B görseli olan üründe eski kesim (media/urun/<ad>.webp) hiçbir ekranda kullanılmayacak; görseli olmayan üründe her yerde (kart, Pro kartı, Pro penceresi, arama) "Görsel yakında" yer tutucusu.
- Pro ürün kütüphanesi zemini tam opak (#f6fafb).

## Nuvohla 3B (26.12.2026)
- Nuvohla Room ve Nuvohla Lift: media/urun/3d/on/nuvohla(-lift).webp (karşıdan) ve 3d/glb/nuvohla(-lift).glb eklendi; ana görsel (3d/nuvohla(-lift).webp) değişmedi. Modeller sitedeki firma görsellerinden bizim tarafımızdan hazırlandı (Wellisair gibi): ön yüz logo/ışık çubuğu ve Room'un yan göstergeleri görselden alındı; arka ve alt yüz düz (kaynak yok). Firmanın onayı alınmalı; firma gerçek model ya da arka/yan fotoğraf verirse değiştirilir. WP: model dosyası ürün alanından (model3d) değiştirilebilir olmalı.

## Eksozom şişeleri 3B (26.12.2026)
- Vivexo 5 ml, Vivexo 2 ml, Exonish 20 milyar / 5 ml: media/urun/3d/on/<ad>.webp (karşıdan) ve 3d/glb/<ad>.glb eklendi; ana görsel (firmanın fotoğrafı) değişmedi. Modeller firmanın önden fotoğrafından bizim tarafımızdan hazırlandı: etiketin görünen kısmı (±79°) fotoğraftan silindir açılımıyla alındı, arka kısmı düz etiket (firmadan etiket dosyası ya da arka fotoğraf gelince tamamlanır). Exonish Nazal: değer teyidi bekleniyor, model yapılmadı. WP: model dosyası ürün alanından (model3d) değiştirilebilir olmalı.

## Revize 85 (26.12.2026)
- Yeni dosyalar tema paketine girecek: 3d/glb/vivexo-5-milyar-5-ml.glb, vivexo-5-milyar-2-ml.glb, exonish-20-milyar-5-ml.glb (cam alphaMode BLEND, transmission yok) ve 3d/on/nuvohla.webp, nuvohla-lift.webp; adres eki ?v=85.
- Vivexo 5 ml, Vivexo 2 ml, Exonish 20 milyar: ikinci küçük görsel (3d/on) gösterilmez ve istenmez; ürün sayfası ve Pro penceresinde yalnız ana görsel + 3D. Dosyalar sunucuda kalır. WP: ürün alanında "karşıdan görseli gösterme" seçeneği (ya da alan boş bırakılınca kare çıkmaz).
- GLB kuralı (docs/gorsel-standardi.md): KHR_materials_transmission kullanılmaz; cam alphaMode BLEND.

## Revize 86 (27.12.2026)
- Yeni dosyalar tema paketine girecek: media/urun/3d/icerik/*.webp (7: Arthrys 2 mg, 5 mg, Regain, Regenflex Starter, T&M, Atrofit, Intra Type II), yenilenen 3d/glb/*.glb (aynı 7 ürün, kutu + içindeki ürün) ve yeni 3d/glb/exonish-nazal-5-milyar-5-ml.glb; Intra Type II ana ve karşıdan görseli; adres eki ?v=86.
- Ürün alanına "Kutu içeriği görseli" eklenecek (boşsa galeride üçüncü kare çıkmaz).
- Ürün sayfası: görseli olmayan üründe "Görsel yakında"; Benzer Ürünler'de Hipsafe'te bölüm yok, Wellisair/Nuvohla yalnız kendi grubu, görseli olan ürün önce.
- Ürün kartları (grup altında tekrar eden kategori satırı yok, doz ayrı satır), iş ortağı adı iki satır, sayaç yedeği 39, İletişim/Özel Üretim koyu panel okunurluğu, Medya Merkezi kısa kart (içerik gelince k24-on ile büyük kart): şablon CSS'i ile gelir.
- Arapça, İtalyanca, Rusçada İngilizce kalan 21 metin çevrildi (revize86.py T86); "milyar" ürün başlığında ve bilgi kutusunda dile göre.

## Revize 87 (27.12.2026)
- İletişim adres bölümü: media/gorsel/harita/adres.webp ve adres-m.webp tema paketine girecek.
- Konum panelden değişebilir olmalı: IF_CMS.harita = {lat, lng, pid, ad} (varsayılanın üzerine yazar). Adres değişirse iki harita görseli de yenilenir.
- "Harita verisi © OpenStreetMap katkıcıları" yazısı lisans gereği kalır.

## Revize 88 (27.12.2026)
- media/gorsel/kanul/igne.svg ve kanul.svg tema paketine girecek (Regenflex T&M › Fan Tekniği; yazılar çizimin üstünde HTML, k88_* anahtarları).
- Temada mono font (IBM Plex Mono) yüklenmeyecek; küçük başlık, etiket ve dil düğmeleri Poppins.

## WordPress teması 0.7.1 (28.12.2026)
Revize 78–88 temaya işlendi. Yukarıdaki maddelerden bu sürümle kapananlar:
- Medya dosyaları doğrudan medya paketinden istenir (`IF_BASE` = medya paketi, `IF_TEMA` = tema); PHP yönlendirmesine gerek yok, nginx sunucularda da çalışır.
- Panel › Ürünler: boş grup adları çıkmaz; hazır görseller önizlemede görünür; karşıdan görsel, kutu içeriği görseli, 3D model (GLB) alanları ve göster/gizle; klinik alanlar ve uygulama videoları işaretli/dolu gelir; panelde seçilen görsel temadaki görselin önüne geçer.
- Ürün adı panelde değişirse adresi, hazır metinleri ve görselleri korunur (`n0`, `IF_SLA`).
- Panel › Hekimler: kişisel web sitesi alanı. Panel › İletişim: sitedeki adres, telefon, e-posta dolu gelir. Logosu olmayan iş ortağı 404 üretmez.
- Medya Merkezi: tek kayıtlı kart geniş; İletişim sayfasındaki Medya Merkezi kartı son kayıttan dolar.
- Sayfa başlığı, açıklama ve paylaşım etiketleri (`data/meta.json`, GitHub sayfalarından); SEO eklentisi varsa eklentiye bırakılır.
- Yazı tipi paketinden IBM Plex Mono ve Schibsted Grotesk çıktı; Poppins önden yüklenir.

Panelde alanı olmayan (tasarım değişikliği sayılan): Hipsafe açılış videosu, İletişim haritasının çizimi.
