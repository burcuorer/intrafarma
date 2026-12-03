# Revize 14: Veteriner Hekimlik ayrı (9.) klinik alan

Görseller hazır ve repoda:
- `media/brans/veteriner-kart.webp` (4:5): bahçede golden retriever ve kedi, arkalarında sahipleri. Köpeğin dirseğinde ve kedinin kalçasında ince hologram var.
- `media/brans/veteriner-banner.webp` (21:9): yakın çekim; veteriner hekim köpeğin dirseğine PRP enjeksiyonu yapıyor. Kişiler sağda, sol boş.

Banner'da ilgi noktası sağda, odak önerisi: `object-position:72% 45%`.

## Ne değişiyor
1. **Alan listesi** (D.CA ve ona bağlı her şey) 8'den 9'a çıkar. Sıra:
   01 Ortopedi … 07 Oftalmoloji, **08 Veteriner Hekimlik**, 09 Diğer Alanlar.
   - "Diğer" her zaman en sonda kalır.
   - Adres anahtarı: `veteriner-hekimlik` (uzmanlik.html?alan=veteriner-hekimlik).
   - Mevcut alan adresleri değişmesin. İndeks yerine anahtarla eşleşen yerler varsa onları kullan. İndekse bağlı eşleşmeler (UA_IMG, ürün–alan eşleştirmesi, IF_CMS.orn.alan, IF_CMS.orn.alanKart, WordPress alan listesi) "Diğer"in kayması yüzünden bozulmamalı. Diğer'e bağlı ürünler Diğer'de kalmalı. Bunu özellikle kontrol et.
2. **UA_IMG / BRANS listesi** (revize10.py'deki gibi) 9 anahtar olur:
   `ortopedi, noroloji, uroloji, kadin-sagligi, estetik, gogus, oftalmoloji, veteriner, diger`.
   Kart `media/brans/veteriner-kart.webp`, banner `media/brans/veteriner-banner.webp`. uzmanlik.html hero döngüsüne veteriner banner'ı da girer.
3. **Metinler (yalnız TR):**
   - Ad: "Veteriner Hekimlik"
   - Alt başlık: "Köpek, kedi ve at ortopedisi"
   - Alan sayfası açıklaması: "Evcil ve spor hayvanlarında eklem, tendon ve yara iyileşmesi için rejeneratif ürünler."
   - Diğer Alanlar alt başlığından ve al_p5 metninden "Veteriner Hekimlik / veteriner hekimlik" ifadesi çıkar.
   - SSS ve hc1 gibi genel metinlerde veterinerlik geçiyorsa olduğu gibi kalır.
4. **Mega menü Klinik Alanlar:** 9 fotoğraflı kart + son kart Intrafarma (Tüm Klinik Alanlar). Revize 10'daki yatay kaydırma zaten var.
5. **Ana sayfa Klinik Alanlar kayan şeridi** (revize 13, madde 3): 9 kart, sayaç "01 / 09", haplarda "Veteriner".
6. **uzmanlik.html ızgarası:** 9 kart. 4 sütunda son satırda tek kart kalmasın. 9 kart için masaüstünde 3 sütun kullan; kart boyutu revize 11'deki gibi küçük kalsın, gerekirse max-width ile sınırla.
7. **Ürün eşleştirmesi:** müşteri hangi ürünlerin veterinerlikte listeleneceğini henüz söylemedi.
   - Alan sayfasında mevcut "Bu alandaki ürün eşleştirmesi firma onayıyla…" notu (al_ph_note) gösterilsin. Ürün listesi boş kalabilir, ürün uydurma.
   - WordPress'te panelden ürün–alan eşleştirmesi yapılabilsin (mevcut sistem 9. alanı da kapsamalı).

## DİL KURALI (Burcu'nun isteği)
**Diğer dillere (EN, ES, FR, AR, IT, RU) çeviri ekleme.**
- Yeni anahtarlar yalnız TR'de olsun; diğer dillerde TR'ye düşsün ya da boş kalsın, mevcut davranış hangisiyse.
- Ama başka dillerde liste uzunluğu 8'de kalıp kaymaya yol açmasın. Diğer dillerin CA listelerine 8. sıraya TR metni yer tutucu olarak gir, "Diğer" 9. sıraya kaysın.
- Tüm dillerin çevirisi tema onaylandıktan sonra tek seferde yapılacak.

## Yapma
Pro alanı, prototip adresi; mevcut alan adreslerini değiştirmek.

## Kontrol
- 1440 ve 390 genişlikte:
  - Mega menü Klinik Alanlar (9 + Intrafarma kartı)
  - Ana sayfa şerit (01/09)
  - uzmanlik.html ızgarası
  - uzmanlik.html?alan=veteriner-hekimlik (banner + not)
  - uzmanlik.html?alan=diger (ürünleri hâlâ doğru mu)
- EN dilinde de hiçbir alanın yeri kaymamış olmalı.

Commit: "Revize 14: Veteriner Hekimlik ayrı klinik alan (kart, banner, menü, şerit)"
