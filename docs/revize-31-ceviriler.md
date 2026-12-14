# Revize 31 — çeviriler (müşteri kontrolü için)

Türkçe başlıklar ve yeni metinler müşterinin "Website Çalışması 4" dokümanından; kart açıklamaları (GMP, regülasyon, eğitim, tedarik) sitede önceden kullanılan metinlerdir. Diğer 6 dil Claude tarafından çevrildi ve **müşteri/çevirmen kontrolü bekliyor**.
Kaynak: `v2src/revize31.py` içindeki `K31` sözlüğü (bu dosya oradan üretildi). Başlıklardaki satır kırılımı " / " ile gösterildi.

Notlar:
- `[Açıklama Intrafarma onayıyla eklenecek.]` yazan alanlar müşteri metni gelene kadar yer tutucudur; tüm dillerde Türkçe görünür.
- Hekim adı ve unvan kısaltmaları ("Prof. Ph. MD. Dr.") müşterinin yazdığı biçimde, tüm dillerde aynı bırakıldı.
- GMP, CE, ÜTS kısaltmaları çevrilmedi.
- Kurumsal sayfanın bu revizede değişmeyen bazı metinleri (hero metni, "Kurumsal" etiketi, "Bizi Tanıyın", SSS başlığı vb.) daha önceden yalnız Türkçe/İngilizce; diğer dillerde Türkçe görünüyor. Bu revizenin kapsamı dışında, ayrıca çevrilmeli.
- Arapça sağdan sola (RTL) düzeni 390px ve 1440px'te kontrol edildi: başlıklar, kartlar, belge rozetleri, SSS ve hekim kartı doğru yönde.

## Türkçe (kaynak)

| Yer | Metin |
|---|---|
| Ana sayfa · klinik alan şeridi başlığı | Farklı Uzmanlıklar, / Özgün Yaklaşımlar. |
| Ana sayfa · klinik alan şeridi metni | Kas-iskelet sistemi sağlığından üreme sağlığına uzanan geniş bir klinik yelpazede yenilikçi çözümler. |
| Alt bilgi · marka cümlesi | Bilimsel Güç. Küresel Vizyon. |
| Kurumsal · sayfa başlığı | Bilimsel Güç. / Küresel Vizyon. |
| Kurumsal · Biz Kimiz başlığı | Bilimi, Teknolojiyi ve Üretimi Buluşturan / Güvenilir Bir Köprü |
| Kurumsal · kart 1 başlık | GMP Üretim Standartları |
| Kurumsal · kart 1 açıklama | GMP koşullarında üreten ortak laboratuvarlar. |
| Kurumsal · kart 2 başlık | Avrupa Mevzuatına Uygunluk |
| Kurumsal · kart 2 açıklama | [Açıklama Intrafarma onayıyla eklenecek.] |
| Kurumsal · kart 3 başlık | Regülasyon ve Mevzuat Uyumu |
| Kurumsal · kart 3 açıklama | Ruhsat, CE ve ÜTS süreçleri bizde. |
| Kurumsal · kart 4 başlık | Eğitim ve Klinik Destek |
| Kurumsal · kart 4 açıklama | Uygulama eğitimi ve sahada klinik destek. |
| Kurumsal · kart 5 başlık | Güvenilir Tedarik Zinciri |
| Kurumsal · kart 5 açıklama | Soğuk zincirle zamanında teslim. |
| Kurumsal · süreç adımı 01 | Doğru Ürün, Güvenilir İş Ortağı Seçimi |
| Kurumsal · süreç adımı 02 | Ruhsatlandırma ve Ürün Kayıtları |
| Kurumsal · süreç adımı 03 | Klinik Uzmanlık ve Eğitim |
| Kurumsal · süreç adımı 04 | Tedarik ve Lojistik Güvencesi |
| Kurumsal · belgeler üst etiketi | Sertifikalar ve belgeler |
| Kurumsal · belgeler başlığı | Kaliteye Bağlılık, / Size Bağlılık |
| Kurumsal · belgeler metni | Uluslararası kalite standartlarını, ürün güvenliğini, izlenebilirliği ve mevzuata uygunluğu tüm süreçlerimizin merkezine alıyoruz. |
| Belge GMP · ad | İyi Üretim Uygulamaları |
| Belge GMP · açıklama | GMP koşullarında hücresel üretim. |
| Belge CE · ad | Avrupa Uygunluk İşareti |
| Belge CE · açıklama | [Açıklama Intrafarma onayıyla eklenecek.] |
| Belge ÜTS · ad | Ürün Takip Sistemi |
| Belge ÜTS · açıklama | [Açıklama Intrafarma onayıyla eklenecek.] |
| Kurumsal SSS · soru | Ürünleri kimler kullanabilir? |
| Kurumsal SSS · cevap | Ürünlerimiz ilgili uzmanlık alanındaki yetkili sağlık profesyonellerine yöneliktir. Bilimsel ve teknik içeriklere Pro alanından erişilebilir. |
| Kurumsal SSS · soru | Eğitim ve klinik destek veriyor musunuz? |
| Bilimsel Platform · hekim adı | Prof. Ph. MD. Dr. Benedetto Pinto |
| Bilimsel Platform · hekim unvanı | Ortopedi ve Travmatoloji Cerrahı · Danışman Hekim |
| Bilimsel Platform · uzmanlık satırı | Diz, kalça, omuz ve omurga cerrahisi · Rejeneratif tıp |

## İngilizce

| Yer | Türkçe | İngilizce |
|---|---|---|
| Ana sayfa · klinik alan şeridi başlığı | Farklı Uzmanlıklar, / Özgün Yaklaşımlar. | Different Specialties, / Distinctive Approaches. |
| Ana sayfa · klinik alan şeridi metni | Kas-iskelet sistemi sağlığından üreme sağlığına uzanan geniş bir klinik yelpazede yenilikçi çözümler. | Innovative solutions across a broad clinical spectrum, from musculoskeletal health to reproductive health. |
| Alt bilgi · marka cümlesi | Bilimsel Güç. Küresel Vizyon. | Scientific Strength. Global Vision. |
| Kurumsal · sayfa başlığı | Bilimsel Güç. / Küresel Vizyon. | Scientific Strength. / Global Vision. |
| Kurumsal · Biz Kimiz başlığı | Bilimi, Teknolojiyi ve Üretimi Buluşturan / Güvenilir Bir Köprü | A Trusted Bridge / between Science, Technology and Manufacturing |
| Kurumsal · kart 1 başlık | GMP Üretim Standartları | GMP Manufacturing Standards |
| Kurumsal · kart 1 açıklama | GMP koşullarında üreten ortak laboratuvarlar. | Partner laboratories manufacturing under GMP conditions. |
| Kurumsal · kart 2 başlık | Avrupa Mevzuatına Uygunluk | Compliance with European Regulations |
| Kurumsal · kart 3 başlık | Regülasyon ve Mevzuat Uyumu | Regulatory and Legislative Compliance |
| Kurumsal · kart 3 açıklama | Ruhsat, CE ve ÜTS süreçleri bizde. | We handle licensing, CE marking and ÜTS registration. |
| Kurumsal · kart 4 başlık | Eğitim ve Klinik Destek | Training and Clinical Support |
| Kurumsal · kart 4 açıklama | Uygulama eğitimi ve sahada klinik destek. | Application training and on-site clinical support. |
| Kurumsal · kart 5 başlık | Güvenilir Tedarik Zinciri | Reliable Supply Chain |
| Kurumsal · kart 5 açıklama | Soğuk zincirle zamanında teslim. | On-time delivery with cold chain. |
| Kurumsal · süreç adımı 01 | Doğru Ürün, Güvenilir İş Ortağı Seçimi | Choosing the Right Product and a Reliable Partner |
| Kurumsal · süreç adımı 02 | Ruhsatlandırma ve Ürün Kayıtları | Licensing and Product Registration |
| Kurumsal · süreç adımı 03 | Klinik Uzmanlık ve Eğitim | Clinical Expertise and Training |
| Kurumsal · süreç adımı 04 | Tedarik ve Lojistik Güvencesi | Supply and Logistics Assurance |
| Kurumsal · belgeler üst etiketi | Sertifikalar ve belgeler | Certificates and documents |
| Kurumsal · belgeler başlığı | Kaliteye Bağlılık, / Size Bağlılık | Committed to Quality, / Committed to You |
| Kurumsal · belgeler metni | Uluslararası kalite standartlarını, ürün güvenliğini, izlenebilirliği ve mevzuata uygunluğu tüm süreçlerimizin merkezine alıyoruz. | We place international quality standards, product safety, traceability and regulatory compliance at the heart of all our processes. |
| Belge GMP · ad | İyi Üretim Uygulamaları | Good Manufacturing Practice |
| Belge GMP · açıklama | GMP koşullarında hücresel üretim. | Cellular manufacturing under GMP conditions. |
| Belge CE · ad | Avrupa Uygunluk İşareti | European Conformity Marking |
| Belge ÜTS · ad | Ürün Takip Sistemi | Product Tracking System |
| Kurumsal SSS · soru | Ürünleri kimler kullanabilir? | Who can use the products? |
| Kurumsal SSS · cevap | Ürünlerimiz ilgili uzmanlık alanındaki yetkili sağlık profesyonellerine yöneliktir. Bilimsel ve teknik içeriklere Pro alanından erişilebilir. | Our products are intended for authorised healthcare professionals in the relevant specialty. Scientific and technical content is available in the Pro area. |
| Kurumsal SSS · soru | Eğitim ve klinik destek veriyor musunuz? | Do you provide training and clinical support? |
| Bilimsel Platform · hekim adı | Prof. Ph. MD. Dr. Benedetto Pinto | Prof. Ph. MD. Dr. Benedetto Pinto |
| Bilimsel Platform · hekim unvanı | Ortopedi ve Travmatoloji Cerrahı · Danışman Hekim | Orthopaedic and Trauma Surgeon · Consultant Physician |
| Bilimsel Platform · uzmanlık satırı | Diz, kalça, omuz ve omurga cerrahisi · Rejeneratif tıp | Knee, hip, shoulder and spine surgery · Regenerative medicine |

## Arapça (sağdan sola)

| Yer | Türkçe | Arapça |
|---|---|---|
| Ana sayfa · klinik alan şeridi başlığı | Farklı Uzmanlıklar, / Özgün Yaklaşımlar. | تخصصات مختلفة، / مقاربات متميزة. |
| Ana sayfa · klinik alan şeridi metni | Kas-iskelet sistemi sağlığından üreme sağlığına uzanan geniş bir klinik yelpazede yenilikçi çözümler. | حلول مبتكرة في طيف سريري واسع يمتد من صحة الجهاز العضلي الهيكلي إلى الصحة الإنجابية. |
| Alt bilgi · marka cümlesi | Bilimsel Güç. Küresel Vizyon. | قوة علمية. رؤية عالمية. |
| Kurumsal · sayfa başlığı | Bilimsel Güç. / Küresel Vizyon. | قوة علمية. / رؤية عالمية. |
| Kurumsal · Biz Kimiz başlığı | Bilimi, Teknolojiyi ve Üretimi Buluşturan / Güvenilir Bir Köprü | جسر موثوق / يجمع بين العلم والتكنولوجيا والتصنيع |
| Kurumsal · kart 1 başlık | GMP Üretim Standartları | معايير التصنيع وفق GMP |
| Kurumsal · kart 1 açıklama | GMP koşullarında üreten ortak laboratuvarlar. | مختبرات شريكة تُصنّع وفق شروط GMP. |
| Kurumsal · kart 2 başlık | Avrupa Mevzuatına Uygunluk | الامتثال للتشريعات الأوروبية |
| Kurumsal · kart 3 başlık | Regülasyon ve Mevzuat Uyumu | الامتثال التنظيمي والتشريعي |
| Kurumsal · kart 3 açıklama | Ruhsat, CE ve ÜTS süreçleri bizde. | نتولى إجراءات الترخيص وعلامة CE والتسجيل في ÜTS. |
| Kurumsal · kart 4 başlık | Eğitim ve Klinik Destek | التدريب والدعم السريري |
| Kurumsal · kart 4 açıklama | Uygulama eğitimi ve sahada klinik destek. | تدريب على التطبيق ودعم سريري ميداني. |
| Kurumsal · kart 5 başlık | Güvenilir Tedarik Zinciri | سلسلة توريد موثوقة |
| Kurumsal · kart 5 açıklama | Soğuk zincirle zamanında teslim. | تسليم في الوقت المحدد عبر سلسلة التبريد. |
| Kurumsal · süreç adımı 01 | Doğru Ürün, Güvenilir İş Ortağı Seçimi | اختيار المنتج المناسب والشريك الموثوق |
| Kurumsal · süreç adımı 02 | Ruhsatlandırma ve Ürün Kayıtları | الترخيص وتسجيل المنتجات |
| Kurumsal · süreç adımı 03 | Klinik Uzmanlık ve Eğitim | الخبرة السريرية والتدريب |
| Kurumsal · süreç adımı 04 | Tedarik ve Lojistik Güvencesi | ضمان التوريد والخدمات اللوجستية |
| Kurumsal · belgeler üst etiketi | Sertifikalar ve belgeler | الشهادات والوثائق |
| Kurumsal · belgeler başlığı | Kaliteye Bağlılık, / Size Bağlılık | التزام بالجودة، / والتزام تجاهكم |
| Kurumsal · belgeler metni | Uluslararası kalite standartlarını, ürün güvenliğini, izlenebilirliği ve mevzuata uygunluğu tüm süreçlerimizin merkezine alıyoruz. | نضع معايير الجودة الدولية وسلامة المنتجات وإمكانية التتبع والامتثال للتشريعات في صميم جميع عملياتنا. |
| Belge GMP · ad | İyi Üretim Uygulamaları | ممارسات التصنيع الجيدة |
| Belge GMP · açıklama | GMP koşullarında hücresel üretim. | تصنيع خلوي وفق شروط GMP. |
| Belge CE · ad | Avrupa Uygunluk İşareti | علامة المطابقة الأوروبية |
| Belge ÜTS · ad | Ürün Takip Sistemi | نظام تتبع المنتجات |
| Kurumsal SSS · soru | Ürünleri kimler kullanabilir? | من يمكنه استخدام المنتجات؟ |
| Kurumsal SSS · cevap | Ürünlerimiz ilgili uzmanlık alanındaki yetkili sağlık profesyonellerine yöneliktir. Bilimsel ve teknik içeriklere Pro alanından erişilebilir. | منتجاتنا مخصصة لأخصائيي الرعاية الصحية المعتمدين في مجال التخصص المعني. يمكن الوصول إلى المحتوى العلمي والتقني من منطقة Pro. |
| Kurumsal SSS · soru | Eğitim ve klinik destek veriyor musunuz? | هل تقدمون التدريب والدعم السريري؟ |
| Bilimsel Platform · hekim adı | Prof. Ph. MD. Dr. Benedetto Pinto | Prof. Ph. MD. Dr. Benedetto Pinto |
| Bilimsel Platform · hekim unvanı | Ortopedi ve Travmatoloji Cerrahı · Danışman Hekim | جرّاح العظام والرضوض · طبيب استشاري |
| Bilimsel Platform · uzmanlık satırı | Diz, kalça, omuz ve omurga cerrahisi · Rejeneratif tıp | جراحة الركبة والورك والكتف والعمود الفقري · الطب التجديدي |

## İtalyanca

| Yer | Türkçe | İtalyanca |
|---|---|---|
| Ana sayfa · klinik alan şeridi başlığı | Farklı Uzmanlıklar, / Özgün Yaklaşımlar. | Specialità diverse, / approcci originali. |
| Ana sayfa · klinik alan şeridi metni | Kas-iskelet sistemi sağlığından üreme sağlığına uzanan geniş bir klinik yelpazede yenilikçi çözümler. | Soluzioni innovative in un ampio spettro clinico, dalla salute muscolo-scheletrica alla salute riproduttiva. |
| Alt bilgi · marka cümlesi | Bilimsel Güç. Küresel Vizyon. | Forza scientifica. Visione globale. |
| Kurumsal · sayfa başlığı | Bilimsel Güç. / Küresel Vizyon. | Forza scientifica. / Visione globale. |
| Kurumsal · Biz Kimiz başlığı | Bilimi, Teknolojiyi ve Üretimi Buluşturan / Güvenilir Bir Köprü | Un ponte affidabile / tra scienza, tecnologia e produzione |
| Kurumsal · kart 1 başlık | GMP Üretim Standartları | Standard produttivi GMP |
| Kurumsal · kart 1 açıklama | GMP koşullarında üreten ortak laboratuvarlar. | Laboratori partner che producono in condizioni GMP. |
| Kurumsal · kart 2 başlık | Avrupa Mevzuatına Uygunluk | Conformità alla normativa europea |
| Kurumsal · kart 3 başlık | Regülasyon ve Mevzuat Uyumu | Conformità regolatoria e normativa |
| Kurumsal · kart 3 açıklama | Ruhsat, CE ve ÜTS süreçleri bizde. | Gestiamo autorizzazioni, marcatura CE e registrazione ÜTS. |
| Kurumsal · kart 4 başlık | Eğitim ve Klinik Destek | Formazione e supporto clinico |
| Kurumsal · kart 4 açıklama | Uygulama eğitimi ve sahada klinik destek. | Formazione applicativa e supporto clinico sul campo. |
| Kurumsal · kart 5 başlık | Güvenilir Tedarik Zinciri | Catena di fornitura affidabile |
| Kurumsal · kart 5 açıklama | Soğuk zincirle zamanında teslim. | Consegna puntuale con catena del freddo. |
| Kurumsal · süreç adımı 01 | Doğru Ürün, Güvenilir İş Ortağı Seçimi | Scelta del prodotto giusto e di un partner affidabile |
| Kurumsal · süreç adımı 02 | Ruhsatlandırma ve Ürün Kayıtları | Autorizzazioni e registrazione dei prodotti |
| Kurumsal · süreç adımı 03 | Klinik Uzmanlık ve Eğitim | Competenza clinica e formazione |
| Kurumsal · süreç adımı 04 | Tedarik ve Lojistik Güvencesi | Garanzia di fornitura e logistica |
| Kurumsal · belgeler üst etiketi | Sertifikalar ve belgeler | Certificati e documenti |
| Kurumsal · belgeler başlığı | Kaliteye Bağlılık, / Size Bağlılık | Impegno per la qualità, / impegno per voi |
| Kurumsal · belgeler metni | Uluslararası kalite standartlarını, ürün güvenliğini, izlenebilirliği ve mevzuata uygunluğu tüm süreçlerimizin merkezine alıyoruz. | Mettiamo gli standard di qualità internazionali, la sicurezza dei prodotti, la tracciabilità e la conformità normativa al centro di tutti i nostri processi. |
| Belge GMP · ad | İyi Üretim Uygulamaları | Buone pratiche di fabbricazione |
| Belge GMP · açıklama | GMP koşullarında hücresel üretim. | Produzione cellulare in condizioni GMP. |
| Belge CE · ad | Avrupa Uygunluk İşareti | Marcatura di conformità europea |
| Belge ÜTS · ad | Ürün Takip Sistemi | Sistema di tracciabilità dei prodotti |
| Kurumsal SSS · soru | Ürünleri kimler kullanabilir? | Chi può utilizzare i prodotti? |
| Kurumsal SSS · cevap | Ürünlerimiz ilgili uzmanlık alanındaki yetkili sağlık profesyonellerine yöneliktir. Bilimsel ve teknik içeriklere Pro alanından erişilebilir. | I nostri prodotti sono destinati ai professionisti sanitari autorizzati della specialità di riferimento. I contenuti scientifici e tecnici sono disponibili nell’area Pro. |
| Kurumsal SSS · soru | Eğitim ve klinik destek veriyor musunuz? | Offrite formazione e supporto clinico? |
| Bilimsel Platform · hekim adı | Prof. Ph. MD. Dr. Benedetto Pinto | Prof. Ph. MD. Dr. Benedetto Pinto |
| Bilimsel Platform · hekim unvanı | Ortopedi ve Travmatoloji Cerrahı · Danışman Hekim | Chirurgo ortopedico e traumatologo · Medico consulente |
| Bilimsel Platform · uzmanlık satırı | Diz, kalça, omuz ve omurga cerrahisi · Rejeneratif tıp | Chirurgia di ginocchio, anca, spalla e colonna · Medicina rigenerativa |

## Rusça

| Yer | Türkçe | Rusça |
|---|---|---|
| Ana sayfa · klinik alan şeridi başlığı | Farklı Uzmanlıklar, / Özgün Yaklaşımlar. | Разные специальности, / особые подходы. |
| Ana sayfa · klinik alan şeridi metni | Kas-iskelet sistemi sağlığından üreme sağlığına uzanan geniş bir klinik yelpazede yenilikçi çözümler. | Инновационные решения в широком клиническом спектре — от здоровья опорно-двигательного аппарата до репродуктивного здоровья. |
| Alt bilgi · marka cümlesi | Bilimsel Güç. Küresel Vizyon. | Научная сила. Глобальное видение. |
| Kurumsal · sayfa başlığı | Bilimsel Güç. / Küresel Vizyon. | Научная сила. / Глобальное видение. |
| Kurumsal · Biz Kimiz başlığı | Bilimi, Teknolojiyi ve Üretimi Buluşturan / Güvenilir Bir Köprü | Надёжный мост / между наукой, технологиями и производством |
| Kurumsal · kart 1 başlık | GMP Üretim Standartları | Производственные стандарты GMP |
| Kurumsal · kart 1 açıklama | GMP koşullarında üreten ortak laboratuvarlar. | Партнёрские лаборатории, работающие по стандартам GMP. |
| Kurumsal · kart 2 başlık | Avrupa Mevzuatına Uygunluk | Соответствие европейскому законодательству |
| Kurumsal · kart 3 başlık | Regülasyon ve Mevzuat Uyumu | Регуляторное и нормативное соответствие |
| Kurumsal · kart 3 açıklama | Ruhsat, CE ve ÜTS süreçleri bizde. | Мы ведём регистрацию, маркировку CE и внесение в ÜTS. |
| Kurumsal · kart 4 başlık | Eğitim ve Klinik Destek | Обучение и клиническая поддержка |
| Kurumsal · kart 4 açıklama | Uygulama eğitimi ve sahada klinik destek. | Обучение применению и клиническая поддержка на месте. |
| Kurumsal · kart 5 başlık | Güvenilir Tedarik Zinciri | Надёжная цепочка поставок |
| Kurumsal · kart 5 açıklama | Soğuk zincirle zamanında teslim. | Своевременная доставка с соблюдением холодовой цепи. |
| Kurumsal · süreç adımı 01 | Doğru Ürün, Güvenilir İş Ortağı Seçimi | Выбор правильного продукта и надёжного партнёра |
| Kurumsal · süreç adımı 02 | Ruhsatlandırma ve Ürün Kayıtları | Лицензирование и регистрация продуктов |
| Kurumsal · süreç adımı 03 | Klinik Uzmanlık ve Eğitim | Клиническая экспертиза и обучение |
| Kurumsal · süreç adımı 04 | Tedarik ve Lojistik Güvencesi | Гарантия поставок и логистики |
| Kurumsal · belgeler üst etiketi | Sertifikalar ve belgeler | Сертификаты и документы |
| Kurumsal · belgeler başlığı | Kaliteye Bağlılık, / Size Bağlılık | Верность качеству, / верность вам |
| Kurumsal · belgeler metni | Uluslararası kalite standartlarını, ürün güvenliğini, izlenebilirliği ve mevzuata uygunluğu tüm süreçlerimizin merkezine alıyoruz. | Международные стандарты качества, безопасность продукции, прослеживаемость и соответствие законодательству — в центре всех наших процессов. |
| Belge GMP · ad | İyi Üretim Uygulamaları | Надлежащая производственная практика |
| Belge GMP · açıklama | GMP koşullarında hücresel üretim. | Клеточное производство по стандартам GMP. |
| Belge CE · ad | Avrupa Uygunluk İşareti | Европейский знак соответствия |
| Belge ÜTS · ad | Ürün Takip Sistemi | Система отслеживания продукции |
| Kurumsal SSS · soru | Ürünleri kimler kullanabilir? | Кто может использовать продукты? |
| Kurumsal SSS · cevap | Ürünlerimiz ilgili uzmanlık alanındaki yetkili sağlık profesyonellerine yöneliktir. Bilimsel ve teknik içeriklere Pro alanından erişilebilir. | Наша продукция предназначена для уполномоченных специалистов здравоохранения соответствующего профиля. Научные и технические материалы доступны в разделе Pro. |
| Kurumsal SSS · soru | Eğitim ve klinik destek veriyor musunuz? | Проводите ли вы обучение и клиническую поддержку? |
| Bilimsel Platform · hekim adı | Prof. Ph. MD. Dr. Benedetto Pinto | Prof. Ph. MD. Dr. Benedetto Pinto |
| Bilimsel Platform · hekim unvanı | Ortopedi ve Travmatoloji Cerrahı · Danışman Hekim | Хирург-ортопед и травматолог · Врач-консультант |
| Bilimsel Platform · uzmanlık satırı | Diz, kalça, omuz ve omurga cerrahisi · Rejeneratif tıp | Хирургия коленного, тазобедренного и плечевого суставов и позвоночника · Регенеративная медицина |

## İspanyolca

| Yer | Türkçe | İspanyolca |
|---|---|---|
| Ana sayfa · klinik alan şeridi başlığı | Farklı Uzmanlıklar, / Özgün Yaklaşımlar. | Especialidades diferentes, / enfoques propios. |
| Ana sayfa · klinik alan şeridi metni | Kas-iskelet sistemi sağlığından üreme sağlığına uzanan geniş bir klinik yelpazede yenilikçi çözümler. | Soluciones innovadoras en un amplio espectro clínico, desde la salud musculoesquelética hasta la salud reproductiva. |
| Alt bilgi · marka cümlesi | Bilimsel Güç. Küresel Vizyon. | Fuerza científica. Visión global. |
| Kurumsal · sayfa başlığı | Bilimsel Güç. / Küresel Vizyon. | Fuerza científica. / Visión global. |
| Kurumsal · Biz Kimiz başlığı | Bilimi, Teknolojiyi ve Üretimi Buluşturan / Güvenilir Bir Köprü | Un puente de confianza / entre ciencia, tecnología y fabricación |
| Kurumsal · kart 1 başlık | GMP Üretim Standartları | Estándares de fabricación GMP |
| Kurumsal · kart 1 açıklama | GMP koşullarında üreten ortak laboratuvarlar. | Laboratorios asociados que fabrican en condiciones GMP. |
| Kurumsal · kart 2 başlık | Avrupa Mevzuatına Uygunluk | Conformidad con la normativa europea |
| Kurumsal · kart 3 başlık | Regülasyon ve Mevzuat Uyumu | Cumplimiento regulatorio y normativo |
| Kurumsal · kart 3 açıklama | Ruhsat, CE ve ÜTS süreçleri bizde. | Gestionamos licencias, marcado CE y registro en ÜTS. |
| Kurumsal · kart 4 başlık | Eğitim ve Klinik Destek | Formación y apoyo clínico |
| Kurumsal · kart 4 açıklama | Uygulama eğitimi ve sahada klinik destek. | Formación en la aplicación y apoyo clínico in situ. |
| Kurumsal · kart 5 başlık | Güvenilir Tedarik Zinciri | Cadena de suministro fiable |
| Kurumsal · kart 5 açıklama | Soğuk zincirle zamanında teslim. | Entrega puntual con cadena de frío. |
| Kurumsal · süreç adımı 01 | Doğru Ürün, Güvenilir İş Ortağı Seçimi | Selección del producto adecuado y de un socio fiable |
| Kurumsal · süreç adımı 02 | Ruhsatlandırma ve Ürün Kayıtları | Licencias y registro de productos |
| Kurumsal · süreç adımı 03 | Klinik Uzmanlık ve Eğitim | Experiencia clínica y formación |
| Kurumsal · süreç adımı 04 | Tedarik ve Lojistik Güvencesi | Garantía de suministro y logística |
| Kurumsal · belgeler üst etiketi | Sertifikalar ve belgeler | Certificados y documentos |
| Kurumsal · belgeler başlığı | Kaliteye Bağlılık, / Size Bağlılık | Compromiso con la calidad, / compromiso con usted |
| Kurumsal · belgeler metni | Uluslararası kalite standartlarını, ürün güvenliğini, izlenebilirliği ve mevzuata uygunluğu tüm süreçlerimizin merkezine alıyoruz. | Situamos los estándares internacionales de calidad, la seguridad de los productos, la trazabilidad y el cumplimiento normativo en el centro de todos nuestros procesos. |
| Belge GMP · ad | İyi Üretim Uygulamaları | Buenas prácticas de fabricación |
| Belge GMP · açıklama | GMP koşullarında hücresel üretim. | Producción celular en condiciones GMP. |
| Belge CE · ad | Avrupa Uygunluk İşareti | Marcado de conformidad europea |
| Belge ÜTS · ad | Ürün Takip Sistemi | Sistema de seguimiento de productos |
| Kurumsal SSS · soru | Ürünleri kimler kullanabilir? | ¿Quién puede utilizar los productos? |
| Kurumsal SSS · cevap | Ürünlerimiz ilgili uzmanlık alanındaki yetkili sağlık profesyonellerine yöneliktir. Bilimsel ve teknik içeriklere Pro alanından erişilebilir. | Nuestros productos están dirigidos a profesionales sanitarios autorizados de la especialidad correspondiente. El contenido científico y técnico está disponible en el área Pro. |
| Kurumsal SSS · soru | Eğitim ve klinik destek veriyor musunuz? | ¿Ofrecen formación y apoyo clínico? |
| Bilimsel Platform · hekim adı | Prof. Ph. MD. Dr. Benedetto Pinto | Prof. Ph. MD. Dr. Benedetto Pinto |
| Bilimsel Platform · hekim unvanı | Ortopedi ve Travmatoloji Cerrahı · Danışman Hekim | Cirujano ortopédico y traumatólogo · Médico consultor |
| Bilimsel Platform · uzmanlık satırı | Diz, kalça, omuz ve omurga cerrahisi · Rejeneratif tıp | Cirugía de rodilla, cadera, hombro y columna · Medicina regenerativa |

## Fransızca

| Yer | Türkçe | Fransızca |
|---|---|---|
| Ana sayfa · klinik alan şeridi başlığı | Farklı Uzmanlıklar, / Özgün Yaklaşımlar. | Des spécialités différentes, / des approches singulières. |
| Ana sayfa · klinik alan şeridi metni | Kas-iskelet sistemi sağlığından üreme sağlığına uzanan geniş bir klinik yelpazede yenilikçi çözümler. | Des solutions innovantes sur un large spectre clinique, de la santé musculosquelettique à la santé reproductive. |
| Alt bilgi · marka cümlesi | Bilimsel Güç. Küresel Vizyon. | Force scientifique. Vision globale. |
| Kurumsal · sayfa başlığı | Bilimsel Güç. / Küresel Vizyon. | Force scientifique. / Vision globale. |
| Kurumsal · Biz Kimiz başlığı | Bilimi, Teknolojiyi ve Üretimi Buluşturan / Güvenilir Bir Köprü | Un pont de confiance / entre science, technologie et production |
| Kurumsal · kart 1 başlık | GMP Üretim Standartları | Normes de fabrication GMP |
| Kurumsal · kart 1 açıklama | GMP koşullarında üreten ortak laboratuvarlar. | Des laboratoires partenaires produisant dans des conditions GMP. |
| Kurumsal · kart 2 başlık | Avrupa Mevzuatına Uygunluk | Conformité à la réglementation européenne |
| Kurumsal · kart 3 başlık | Regülasyon ve Mevzuat Uyumu | Conformité réglementaire et légale |
| Kurumsal · kart 3 açıklama | Ruhsat, CE ve ÜTS süreçleri bizde. | Nous gérons les autorisations, le marquage CE et l’enregistrement ÜTS. |
| Kurumsal · kart 4 başlık | Eğitim ve Klinik Destek | Formation et accompagnement clinique |
| Kurumsal · kart 4 açıklama | Uygulama eğitimi ve sahada klinik destek. | Formation à l’application et accompagnement clinique sur le terrain. |
| Kurumsal · kart 5 başlık | Güvenilir Tedarik Zinciri | Chaîne d’approvisionnement fiable |
| Kurumsal · kart 5 açıklama | Soğuk zincirle zamanında teslim. | Livraison dans les délais, en chaîne du froid. |
| Kurumsal · süreç adımı 01 | Doğru Ürün, Güvenilir İş Ortağı Seçimi | Choix du bon produit et d’un partenaire fiable |
| Kurumsal · süreç adımı 02 | Ruhsatlandırma ve Ürün Kayıtları | Autorisations et enregistrement des produits |
| Kurumsal · süreç adımı 03 | Klinik Uzmanlık ve Eğitim | Expertise clinique et formation |
| Kurumsal · süreç adımı 04 | Tedarik ve Lojistik Güvencesi | Garantie d’approvisionnement et de logistique |
| Kurumsal · belgeler üst etiketi | Sertifikalar ve belgeler | Certificats et documents |
| Kurumsal · belgeler başlığı | Kaliteye Bağlılık, / Size Bağlılık | Engagés pour la qualité, / engagés pour vous |
| Kurumsal · belgeler metni | Uluslararası kalite standartlarını, ürün güvenliğini, izlenebilirliği ve mevzuata uygunluğu tüm süreçlerimizin merkezine alıyoruz. | Nous plaçons les normes de qualité internationales, la sécurité des produits, la traçabilité et la conformité réglementaire au cœur de tous nos processus. |
| Belge GMP · ad | İyi Üretim Uygulamaları | Bonnes pratiques de fabrication |
| Belge GMP · açıklama | GMP koşullarında hücresel üretim. | Production cellulaire dans des conditions GMP. |
| Belge CE · ad | Avrupa Uygunluk İşareti | Marquage de conformité européenne |
| Belge ÜTS · ad | Ürün Takip Sistemi | Système de suivi des produits |
| Kurumsal SSS · soru | Ürünleri kimler kullanabilir? | Qui peut utiliser les produits ? |
| Kurumsal SSS · cevap | Ürünlerimiz ilgili uzmanlık alanındaki yetkili sağlık profesyonellerine yöneliktir. Bilimsel ve teknik içeriklere Pro alanından erişilebilir. | Nos produits sont destinés aux professionnels de santé habilités de la spécialité concernée. Les contenus scientifiques et techniques sont accessibles depuis l’espace Pro. |
| Kurumsal SSS · soru | Eğitim ve klinik destek veriyor musunuz? | Proposez-vous des formations et un accompagnement clinique ? |
| Bilimsel Platform · hekim adı | Prof. Ph. MD. Dr. Benedetto Pinto | Prof. Ph. MD. Dr. Benedetto Pinto |
| Bilimsel Platform · hekim unvanı | Ortopedi ve Travmatoloji Cerrahı · Danışman Hekim | Chirurgien orthopédiste et traumatologue · Médecin consultant |
| Bilimsel Platform · uzmanlık satırı | Diz, kalça, omuz ve omurga cerrahisi · Rejeneratif tıp | Chirurgie du genou, de la hanche, de l’épaule et du rachis · Médecine régénérative |
