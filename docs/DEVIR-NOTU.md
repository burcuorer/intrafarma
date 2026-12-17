# Intrafarma Web Sitesi — Devir Notu (07.12.2026)

Yeni bir sohbette kaldığımız yerden devam etmek için. Yeni sohbete "Intrafarma devir notundan devam edelim" demen yeterli. Biyo-dekontaminasyon satış sitesi **ayrı iş**; onun notu: `claude/biyo-dekontaminasyon-devir-notu.md`.

## 1. Proje
- Intrafarma (rejeneratif tıp şirketi) web sitesi yenileme: kurumsal site + sağlık profesyonellerine özel **Pro alanı**. Nihai site WordPress.
- Repo: **burcuorer/intrafarma** (main). Kurallar repodaki `CLAUDE.md`'de.
- Prototip (müşteriyle paylaşıldı, **adres asla değişmez**): https://burcuorer.github.io/intrafarma
- WordPress test alan adı: **test.intrafarma.com.tr** (canlı alan adına kurulmaz).

## 2. Çalışma düzeni
- Ben (bu sohbetler) görev dokümanı yazarım: `docs/revize-NN-*.md`, sonra `docs/SIRADAKI-GOREVLER.md`'yi güncelleyip push'larım.
- Burcu görevleri **Claude Code**'da (masaüstü uygulaması, Code sekmesi, bulut oturumu) çalıştırır; o uygular, GitHub Pages'te yayınlar.
- Claude Code aynı anda push'ladığı için önce `git pull --rebase`.
- Durumun tek kaynağı repo: `docs/SIRADAKI-GOREVLER.md`, `docs/MUSTERIDEN-BEKLENENLER.md`, `docs/WP-BEKLEYENLER.md`.
- Revize gelince: maddelere ayır → plan → belirsizleri sor → onay → görev dokümanı. Büyük yapı değişikliğinde önce plan.

## 3. Şu anki durum (07.12.2026)
- **Revize 10–27 uygulandı.** Sonuncular:
  - 21: CSS 3D kutu kaldırıldı, eski görseller geri geldi.
  - 22: hücre, Kurumsal, Klinik Alanlar, SSS, Pro "Eksozom nedir?".
  - 23: Safari video ve açılış hızı (video envanteri: `docs/video-envanteri.md`).
  - 24: İletişim'e Medya Merkezi bloğu.
  - 25: hücre bölümü iki sütun, kompakt.
  - 26: mobil (soldan açılan menü paneli, video ikonu kuralı, Regenyal bağlantısı https://www.regenyal.eu).
  - 27: hücre arka planı yavaş/bulanık/soluk, organeller canlı.
- **WordPress test teması 0.6.0 hazır** (commit 993f294):
  - "Intrafarma Editör" rolü: içerik (ürün, yazı, video, görsel) serbest, tasarım ve yerleşim kilitli.
  - Paket: `python3 v2src/build_wp.py 0.6.0 dist` → `dist/intrafarma-2026-0.6.0.zip` (~33 MB). Repoya eklenmez.
  - Kurulum: `docs/wp-kurulum.md`. Test raporu: `docs/wp-test-raporu.md` (yerelde 9 sayfa birebir aynı, menü 24/24, formlar kaydoluyor).
  - Ürün görselleri pakette yok; nötr yer tutucu. Eski siteye bağlantı yok.

## 4. Sıradaki adımlar
1. Zip'i test.intrafarma.com.tr'ye yükle (Burcu yükler; şifreyi kendisi girer). 33 MB kabul edilmezse FTP.
2. Test sitesinde bakılacaklar (yerelde denenemedi):
   - yönetim paneli görünümü ve medya kütüphanesi;
   - Editör rolüyle giriş: neyi değiştirebiliyor, neyi değiştiremiyor;
   - form e-postası (SMTP eklentisi, ör. WP Mail SMTP);
   - Safari/iPhone;
   - ürün sayfası sağlık profesyoneli onayı; Pro'da katalog indirme (PDF gelince).
3. Müşteri onayından sonra: 7 dile çeviri (TR, EN, ES, FR, AR (RTL), IT, RU).
4. Canlıya geçiş en son; gizli bilgiler, Google Analytics, iletişim bilgileri o adımda doğrudan WordPress'e eklenir.

## 5. Müşteriden beklenenler (özet; tamamı `docs/MUSTERIDEN-BEKLENENLER.md`)
- **Stüdyo ürün fotoğrafları:** hepsi aynı düz önden açı, aynı ışık, açık zemin, ≥3000 px. 20 üründe hiç fotoğraf yok. 3D kutu için yan/üst yüz. Regenflex Bio-Plus'ın 6 yüz fotoğrafı WhatsApp'tan sıkıştırılmış geldi (900×1600); orijinalleri istenmeli.
- Kesin 38 ürün listesi; Veteriner ürün eşleştirmesi.
- Sertifikalar (GMP, ISO, CE, ÜTS).
- Vizyon, Misyon, Kalite metinleri.
- YouTube bağlantıları (tanıtım filmi, basın, ürün videoları).
- Katalog PDF'i (yalnız Pro'da).
- Onay soruları: form dönüş süresi notu.
- **Cevaplandı (17.12.2026, Revize 40):** eksozom metni (son hâli geçerli, bir daha sorulmayacak); Pro meslek listesine Veteriner Hekim eklenmeyecek; "Unvan" yazımı kalır; bina görseli onaylandı (sitedeki kalır); mega menü ve tüm ürün numaraları kaldırıldı (Revize 40 madde 1).
- Eksikler Google Doc'u: "Intrafarma Web Sitesi — Eksik Materyaller ve Onay Bekleyen Konular (05.12.2026)", Drive > Intrafarma klasörü.

## 6. Kalıcı kurallar ve kararlar
- Türkçe konuş, kısa ve net.
- **Ürün görselleri yalnızca müşteriden.** Eski siteden veya internetten görsel kullanılmaz (07.12 kararı; eski site güvenilir değil).
- Repoya ve paylaşılan dosyalara şifre, erişim bilgisi, müşteri iletişim bilgisi, API anahtarı konmaz. Mac'teki `08_Yedekler-GIZLI` klasörü hiçbir yere yüklenmez; test sitesi yönetici şifresinin değiştirilmesi önerildi.
- Çeviriler yalnız onaydan sonra, tek seferde.
- Pro alanının işleyişi bozulmaz; çalışan versiyon habersiz bozulmaz.
- Tasarım: kurumsal, açık tonlu, minimal, klinik. Renkler yalnız `--k-*` tokenleri (ana #1E5AA8, derin #12365F, aqua #4CBDB4). Rakamlar tek kaynak `IF_CMS.rakam` (15 yıl / 20+ alan / 38 ürün / 34+ ortak / 196+ kongre).
- Video kuralları (Revize 23): poster, `preload="none"`, ekrana yaklaşınca yükle, yeni video ≤ 2 MB. Şirket videoları Hakkımızda ve Basında Biz'de, YouTube gömme.
- Commit: `git -c user.name="Claude" -c user.email="noreply@anthropic.com"`, mesajda revize numarası.

## 7. Dosyalar
- Mac: `~/Downloads/Intrafarma Projesi/` (00_OKU-BENI.md, müşteri dosyaları, görseller, videolar, eski tema sürümleri 0.3–0.5.1). Mac yalnız masaüstü uygulaması açıkken erişilebilir.
- Drive: Intrafarma klasörü (eksikler dokümanı, Biyo-dekontaminasyon alt klasörü).

## 8. İsteğe bağlı açık işler
- Regenflex 3D test render'ı (orijinal fotoğraflar gelince).
- Tanıtım filmi montajı (lobi, paketleme, depo, eğitim klipleri).
- Biyo-dekontaminasyon sitesi için müşteriye cevap taslağı.
