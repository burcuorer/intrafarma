# Revize 11: daha küçük branş kartları, daha hızlı hareket, iş birlikleri kurulun altında

Kod hazır: `v2src/revize11.py`. Senin işin onu derlemeye bağlamak, kontrol etmek ve yayınlamak.

## Ne değişiyor
1. **Klinik Alanlar kartları küçülüyor** (ana sayfa + uzmanlik.html): masaüstünde kart oranı 1:1,15 → 1:0,96 (yaklaşık %17 daha alçak), ızgara aralığı 14 px, görsel odağı 50% 32%. Telefon görünümü değişmiyor.
2. **Kart hareketleri hızlanıyor:** giriş 1,6 sn → 0,45 sn (kartlar arası 45 ms gecikme), hover 0,45 sn, görsel yakınlaşma 2,4 sn → 0,6 sn. Hareket azaltma tercihi olanlarda animasyon yok.
3. **Global İş Birliklerimiz şeridi** ana sayfada rakamlar bölümünden çıkıp **Danışma Kurulu bölümünün (#kurul-ozet) altına** taşınıyor. Id'ler (#ptH, #ptRow, #ptTrack) ve JS aynı kalıyor; üstüne ince bir ayırıcı çizgi geliyor.

## Uygulama
- `v2src/transform.py` içinde revize10 satırının hemen altına ekle:
  `exec(io.open(os.path.join(HERE, 'revize11.py'), encoding='utf-8').read()); _h = revize11(_h)  # Revize 11 (03.12.2026): küçük branş kartları, hızlı hareket, iş birlikleri kurulun altında`
- `python3 v2src/transform.py && python3 v2src/build.py`
- Eşleşme hatası verirse durdur ve bildir; elle zorlamadan.

## Kontrol
- 1440 ve 390 genişlikte: ana sayfa Klinik Alanlar, uzmanlik.html ızgarası, ana sayfada kurul + iş birlikleri şeridi (logolar kayıyor mu).
- Rakamlar bölümü (15 / 20+ / 39 / 35+ / 200+) iş birlikleri olmadan düzgün kapanıyor mu.

## Yapma
- Dil dosyalarına, Pro alanına, prototip adresine dokunma.

Commit mesajı: "Revize 11: daha küçük branş kartları, hızlı hareket, iş birlikleri kurulun altında"
