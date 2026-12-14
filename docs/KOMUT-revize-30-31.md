# Claude Code komutu — Revize 30 (kalan) + Revize 31

Durum: 14.12.2026. Bu dosya Claude Code'a verilecek iş sırasıdır. **Üst menü (Revize 30 madde 8) bu komutun DIŞINDADIR**: müşteri seçimi gelene kadar `docs/ust-menu-secenekleri.md` uygulanmaz.

## Claude Code'a yapıştırılacak metin

```
burcuorer/intrafarma reposunda çalış. Önce CLAUDE.md'yi, sonra docs/revize-30-musteri-geri-bildirimi.md ve docs/revize-31-musteri-metinleri.md dosyalarını oku. Mevcut düzen: v2src/app.html kaynak, v2src/revize*.py yamaları transform.py içinde sırayla çalışır, sonra build.py. Yeni yamaları v2src/revize31.py dosyasında birebir eşleşmeyle yaz (eşleşmezse SystemExit), transform.py'de revize30'dan sonra çağır.

Sırayla yap, her adımdan sonra transform.py + build.py çalıştır, 1440x900 ve 390x844'te ekran görüntüsüyle kontrol et, ayrı commit at (commit mesajında "Revize 31 madde N"):

1. Revize 31 madde 1: ana sayfa klinik alan şeridi başlığı "Farklı Uzmanlıklar, / Özgün Yaklaşımlar." ve metni "Kas-iskelet sistemi sağlığından üreme sağlığına uzanan geniş bir klinik yelpazede yenilikçi çözümler." Şerit ölçüleri (Revize 30 madde 11) aynı kalsın; yeni başlık sol sütuna sığmazsa başlık puntosunu 28 px'e indir, kart hizası bozulmasın.
2. Madde 2: alt bilgi (footer) marka cümlesi "Bilimsel Güç. Küresel Vizyon." olsun.
3. Madde 3: Kurumsal sayfa başlığı "Bilimsel Güç. Küresel Vizyon." + verilen metin; "Biz Kimiz" başlığı "Bilimi, Teknolojiyi ve Üretimi Buluşturan / Güvenilir Bir Köprü" + verilen metin.
4. Madde 4: Kurumsal'daki koyu 3'lü şerit (Küresel İş Birlikleri / Yenilikçi Teknolojiler / Özel Üretim Çözümleri) Vizyonumuz / Misyonumuz / Değerlerimiz'e dönüşür. Her kartta küçük üst etiket (Vizyonumuz…), kısa başlık (dokümandaki ### satırı) ve metin; Değerler kartında 5 madde liste olarak. Koyu zemin ve ikonlar korunur; kartlar eşit yükseklikte.
5. Madde 5: Kurumsal hero'daki "Kalite Politikamız" düğmesi kalkar.
6. Madde 6: Kurumsal 4'lü kart → 5 madde (GMP Üretim Standartları, Avrupa Mevzuatına Uygunluk, Regülasyon ve Mevzuat Uyumu, Eğitim ve Klinik Destek, Güvenilir Tedarik Zinciri), mevcut ikon setinden uygun ikonlarla. Masaüstünde 5 sütun, 1100 px altında 2+3, mobilde tek sütun.
7. Madde 7: süreç adımları 01–04 başlık ve metinleri dokümandaki gibi.
8. Madde 8: belgeler bandı "Kaliteye Bağlılık, / Size Bağlılık" + yeni metin; kartlar yalnız GMP, CE, ÜTS (ISO kalkar). "Belge yakında" ve alt not kalkar; kartta kısa ad + açıklama (İyi Üretim Uygulamaları / GMP koşullarında hücresel üretim. vb.). Rozetler negatif (açık çizgi) görünümde kalır, logo kullanılmaz.
9. Madde 9–12: SSS'de "Intrafarma üretici mi?" ve "Ürünlerin ÜTS kaydı var mı?" soruları 7 dilde kalkar; "Ürünleri kimler kullanabilir?" ve "Eğitim ve klinik destek veriyor musunuz?" cevapları dokümandaki metinle değişir. SSS yapılandırılmış verisi (FAQPage JSON-LD varsa) de güncellenir.
10. Madde 13: Bilimsel Platform "Konuşmacı ve Danışman Hekimlerimiz" ilk kartı: fotoğraf media/hekim/benedetto-pinto.webp (repoda hazır, 400x400 kare; kaynak küçük olduğu için yuvarlak çerçevede en fazla 200 px göster), ad "Prof. Ph. MD. Dr. Benedetto Pinto", unvan "Ortopedi ve Travmatoloji Cerrahı · Danışman Hekim", alt satır "Diz, kalça, omuz ve omurga cerrahisi · Rejeneratif tıp". Diğer 3 kart "Yakında" kalır. CV'deki iletişim, telefon, e-posta, sicil bilgisi hiçbir dosyaya girmez.
11. Çeviriler: yeni Türkçe metinler için diğer 6 dile mevcut düzende çeviri ekle; eklediğin çevirileri docs/revize-31-ceviriler.md içinde dil dil listele (müşteri kontrolü için). Arapçada RTL düzenini kontrol et.
12. Revize 30 madde 2 ek: mobil (en fazla 600 px genişlik) için dikey laboratuvar videosu hazır: media/video/lab-siringa-dikey.mp4 (720x1280, 394 KB) ve lab-siringa-dikey-poster.webp. Hero 2. slaytta ve Ürünler sayfası başında yatay video (lab-siringa.mp4) kalır; 600 px altında dikey sürüm yüklensin (<source media> veya mevcut video yükleyicide genişlik kontrolü). Masaüstünde dikey dosya hiç indirilmesin.
13. Revize 30 madde 10 (eksozom animasyonu): KOD YAZMA. Önce docs/revize-30-madde-10-hucre.md çalışma planını yaz: sahne sırası, her sahnede animasyonun üzerinde duran adım metni, aşağı kaydırma ile sahne geçişi (bölüm ekrana sabitlenir, son sahneden sonra sayfa akışına döner; masaüstü ve mobil ayrı), dokununca yalnız hücrenin titremesi ve açılır pencere, Pro geçişinin aynen korunması, "hareket azaltılsın" ayarında sabit görünüm, 7 dil ve RTL kontrol listesi. Planı yazınca DUR ve onay bekle.

Kurallar: prototip adresi değişmez; Pro alanının işleyişi bozulmaz; repoya şifre, iletişim bilgisi, API anahtarı eklenmez; üst menüye (header) dokunma. Bitince kısa özet: ne değişti, https://burcuorer.github.io/intrafarma üzerinde nereden kontrol edilir, hangi çeviriler kontrol bekliyor.
```

## Bu komutta olmayanlar
- **Üst menü (madde 8):** müşteri seçimi bekleniyor → `docs/ust-menu-secenekleri.md`.
- **Hero kit animasyonu (madde 3):** zemin rengi kararı bekleniyor.
- **Tanıtım videosu (madde 4):** içerik müşteriden.
