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

# Revize 32 (15.12.2026)

Türkçe metinler müşterinin 15.12.2026 cevaplarından birebir. Diğer 6 dil Claude tarafından çevrildi ve **müşteri/çevirmen kontrolü bekliyor**. Kaynak: `v2src/revize32.py` → `K32` (Revize 31 ve önceki anahtarların üzerine yazar).

Notlar:
- Kalite bandındaki GMP başlık/açıklaması ve ÜTS başlığı Revize 31'deki hâliyle kaldı (müşteri metniyle aynı).
- Danışman hekim kartı (ana sayfa) Revize 31 anahtarlarını (`k31_dr_*`) kullanır; yeni çeviri yok.
- Arapça RTL 390 ve 1440 px'te kontrol edildi.

## R32 · Türkçe (kaynak)

| Yer | Metin |
|---|---|
| Kurumsal · sayfa başı metni | Kas-iskelet sisteminden üreme sağlığına, göğüs hastalıklarından oftalmolojiye kadar geniş bir uzmanlık yelpazesinde bilimsel yenilikleri klinik uygulamalarla buluşturuyoruz. |
| Kurumsal · Biz Kimiz metni | 2011 yılından bu yana rejeneratif tıp ve sağlık teknolojileri alanında faaliyet gösteren İntrafarma; uluslararası iş birlikleri, yenilikçi ürün portföyü ve markalara özel üretim çözümleriyle bilimsel gelişmeleri sağlık sektörüne kazandırmaktadır. |
| Kurumsal · Vizyon/Misyon üst etiketi | / Bizi yönlendiren ilkeler |
| Kurumsal · Vizyon/Misyon başlığı | Vizyon ve Misyon |
| Kurumsal · sekme 1 | Vizyon |
| Kurumsal · sekme 2 | Misyon |
| Kurumsal · Vizyon başlığı | Sağlığın geleceğinde öncü bir imza. |
| Kurumsal · Vizyon metni | Rejeneratif tıp ve yenilikçi sağlık teknolojileri alanında öncü kimliğimizi güçlendirerek, ulusal ve uluslararası ölçekte referans gösterilen, bilimsel gelişmelere yön veren ve sürdürülebilir değer yaratan bir sağlık markası olmak. |
| Kurumsal · Misyon başlığı | Bilimsel potansiyeli, insan sağlığı için değere dönüştürmek. |
| Kurumsal · Misyon metni | Bilimsel gelişmeleri yenilikçi ürün ve tedavi yaklaşımlarıyla buluşturmak; farklı klinik ihtiyaçlara yönelik nitelikli çözümler geliştirmek ve sağlık profesyonellerinin güvenilir çözüm ortağı olarak yaşam kalitesinin iyileştirilmesine katkı sağlamak. |
| Menü ve ana sayfa · kalite bağlantısı | Kaliteye Bağlılık |
| Kurumsal · Değerlerimiz etiketi | Değerlerimiz |
| Kurumsal · Değerlerimiz başlığı | Bilimle şekillenen, değerlerle güçlenen bir kimlik. |
| Değer 1 | İnsan Odaklılık |
| Değer 2 | Bilimsel Derinlik |
| Değer 3 | Yenilikçilik ve Öncülük |
| Değer 4 | Küresel İş Birliği |
| Değer 5 | Çok Disiplinli Yaklaşım |
| Kurumsal · kart 1 açıklaması | GMP standartlarına uygun hücresel ürünler |
| Kurumsal · kart 2 açıklaması | AB mevzuatına uygun, CE işaretli tıbbi cihazlar |
| Kurumsal · kart 3 açıklaması | Ruhsatlandırma ve ÜTS kayıt süreçlerinde profesyonel yönetim |
| Kurumsal · kart 4 açıklaması | Bilimsel eğitim, uygulama ve klinik saha desteği |
| Kurumsal · kart 5 açıklaması | Kontrollü lojistik ve ürüne özgü soğuk zincir güvencesi |
| Süreç 01 açıklaması | Bilimsel kanıt, klinik ihtiyaç ve uluslararası kalite kriterleri doğrultusunda ürün ve iş ortaklarımızı belirliyoruz. |
| Süreç 02 açıklaması | Ürünlerin ruhsat, CE uygunluğu ve ÜTS kayıt süreçlerini yönetiyoruz. |
| Süreç 03 açıklaması | Medikal ürün eğitimleri ve klinik uygulama desteği sunuyoruz. |
| Süreç 04 açıklaması | Ürüne özgü taşıma koşulları ile güvenli ve zamanında teslimat sağlıyoruz. |
| Kalite bandı · CE başlığı | Avrupa Mevzuatına Uygunluk |
| Kalite bandı · CE açıklaması | CE işaretli tıbbi cihazlar. |
| Kalite bandı · ÜTS açıklaması | Ürün kaydı ve izlenebilirlik. |
| SSS · Eğitim ve klinik destek cevabı | Evet. İntrafarma olarak sağlık profesyonellerine, bayi ağımıza ve çalışanlarımıza yönelik kapsamlı medikal eğitimler, bilimsel bilgilendirmeler ve uzmanlık odaklı eğitim programları düzenliyoruz. Hekimlerimize sunduğumuz klinik uygulama desteğiyle bilimsel bilgi ve saha deneyimini bir araya getiriyor, sürekli gelişimi kurumsal yaklaşımımızın temelinde konumlandırıyoruz. |

## R32 · İngilizce

| Yer | Türkçe | İngilizce |
|---|---|---|
| Kurumsal · sayfa başı metni | Kas-iskelet sisteminden üreme sağlığına, göğüs hastalıklarından oftalmolojiye kadar geniş bir uzmanlık yelpazesinde bilimsel yenilikleri klinik uygulamalarla buluşturuyoruz. | From the musculoskeletal system to reproductive health, from pulmonology to ophthalmology, we bring scientific innovation together with clinical practice across a broad range of specialties. |
| Kurumsal · Biz Kimiz metni | 2011 yılından bu yana rejeneratif tıp ve sağlık teknolojileri alanında faaliyet gösteren İntrafarma; uluslararası iş birlikleri, yenilikçi ürün portföyü ve markalara özel üretim çözümleriyle bilimsel gelişmeleri sağlık sektörüne kazandırmaktadır. | Active in regenerative medicine and health technologies since 2011, Intrafarma brings scientific advances to the healthcare sector through international partnerships, an innovative product portfolio and private-label manufacturing solutions. |
| Kurumsal · Vizyon/Misyon üst etiketi | / Bizi yönlendiren ilkeler | / Principles that guide us |
| Kurumsal · Vizyon/Misyon başlığı | Vizyon ve Misyon | Vision and Mission |
| Kurumsal · sekme 1 | Vizyon | Vision |
| Kurumsal · sekme 2 | Misyon | Mission |
| Kurumsal · Vizyon başlığı | Sağlığın geleceğinde öncü bir imza. | A pioneering signature in the future of health. |
| Kurumsal · Vizyon metni | Rejeneratif tıp ve yenilikçi sağlık teknolojileri alanında öncü kimliğimizi güçlendirerek, ulusal ve uluslararası ölçekte referans gösterilen, bilimsel gelişmelere yön veren ve sürdürülebilir değer yaratan bir sağlık markası olmak. | To strengthen our pioneering identity in regenerative medicine and innovative health technologies and become a health brand that is cited as a reference nationally and internationally, shapes scientific progress and creates sustainable value. |
| Kurumsal · Misyon başlığı | Bilimsel potansiyeli, insan sağlığı için değere dönüştürmek. | Turning scientific potential into value for human health. |
| Kurumsal · Misyon metni | Bilimsel gelişmeleri yenilikçi ürün ve tedavi yaklaşımlarıyla buluşturmak; farklı klinik ihtiyaçlara yönelik nitelikli çözümler geliştirmek ve sağlık profesyonellerinin güvenilir çözüm ortağı olarak yaşam kalitesinin iyileştirilmesine katkı sağlamak. | To bring scientific advances together with innovative products and treatment approaches, to develop high-quality solutions for diverse clinical needs and, as a trusted partner to healthcare professionals, to help improve quality of life. |
| Menü ve ana sayfa · kalite bağlantısı | Kaliteye Bağlılık | Commitment to Quality |
| Kurumsal · Değerlerimiz etiketi | Değerlerimiz | Our values |
| Kurumsal · Değerlerimiz başlığı | Bilimle şekillenen, değerlerle güçlenen bir kimlik. | An identity shaped by science, strengthened by values. |
| Değer 1 | İnsan Odaklılık | Human-Centred Approach |
| Değer 2 | Bilimsel Derinlik | Scientific Depth |
| Değer 3 | Yenilikçilik ve Öncülük | Innovation and Leadership |
| Değer 4 | Küresel İş Birliği | Global Collaboration |
| Değer 5 | Çok Disiplinli Yaklaşım | Multidisciplinary Approach |
| Kurumsal · kart 1 açıklaması | GMP standartlarına uygun hücresel ürünler | Cellular products compliant with GMP standards |
| Kurumsal · kart 2 açıklaması | AB mevzuatına uygun, CE işaretli tıbbi cihazlar | CE-marked medical devices compliant with EU regulations |
| Kurumsal · kart 3 açıklaması | Ruhsatlandırma ve ÜTS kayıt süreçlerinde profesyonel yönetim | Professional management of licensing and ÜTS registration |
| Kurumsal · kart 4 açıklaması | Bilimsel eğitim, uygulama ve klinik saha desteği | Scientific training, application and on-site clinical support |
| Kurumsal · kart 5 açıklaması | Kontrollü lojistik ve ürüne özgü soğuk zincir güvencesi | Controlled logistics and product-specific cold-chain assurance |
| Süreç 01 açıklaması | Bilimsel kanıt, klinik ihtiyaç ve uluslararası kalite kriterleri doğrultusunda ürün ve iş ortaklarımızı belirliyoruz. | We select our products and partners on the basis of scientific evidence, clinical need and international quality criteria. |
| Süreç 02 açıklaması | Ürünlerin ruhsat, CE uygunluğu ve ÜTS kayıt süreçlerini yönetiyoruz. | We manage licensing, CE conformity and ÜTS registration for our products. |
| Süreç 03 açıklaması | Medikal ürün eğitimleri ve klinik uygulama desteği sunuyoruz. | We provide medical product training and clinical application support. |
| Süreç 04 açıklaması | Ürüne özgü taşıma koşulları ile güvenli ve zamanında teslimat sağlıyoruz. | We ensure safe, on-time delivery under product-specific transport conditions. |
| Kalite bandı · CE başlığı | Avrupa Mevzuatına Uygunluk | Compliance with European Regulations |
| Kalite bandı · CE açıklaması | CE işaretli tıbbi cihazlar. | CE-marked medical devices. |
| Kalite bandı · ÜTS açıklaması | Ürün kaydı ve izlenebilirlik. | Product registration and traceability. |
| SSS · Eğitim ve klinik destek cevabı | Evet. İntrafarma olarak sağlık profesyonellerine, bayi ağımıza ve çalışanlarımıza yönelik kapsamlı medikal eğitimler, bilimsel bilgilendirmeler ve uzmanlık odaklı eğitim programları düzenliyoruz. Hekimlerimize sunduğumuz klinik uygulama desteğiyle bilimsel bilgi ve saha deneyimini bir araya getiriyor, sürekli gelişimi kurumsal yaklaşımımızın temelinde konumlandırıyoruz. | Yes. At Intrafarma, we organise comprehensive medical training, scientific briefings and specialised education programmes for healthcare professionals, our distributor network and our employees. Through the clinical application support we offer physicians, we bring scientific knowledge and field experience together, placing continuous development at the heart of our corporate approach. |

## R32 · Arapça (sağdan sola)

| Yer | Türkçe | Arapça |
|---|---|---|
| Kurumsal · sayfa başı metni | Kas-iskelet sisteminden üreme sağlığına, göğüs hastalıklarından oftalmolojiye kadar geniş bir uzmanlık yelpazesinde bilimsel yenilikleri klinik uygulamalarla buluşturuyoruz. | من الجهاز العضلي الهيكلي إلى الصحة الإنجابية، ومن أمراض الصدر إلى طب العيون، نجمع بين الابتكارات العلمية والتطبيقات السريرية في طيف واسع من التخصصات. |
| Kurumsal · Biz Kimiz metni | 2011 yılından bu yana rejeneratif tıp ve sağlık teknolojileri alanında faaliyet gösteren İntrafarma; uluslararası iş birlikleri, yenilikçi ürün portföyü ve markalara özel üretim çözümleriyle bilimsel gelişmeleri sağlık sektörüne kazandırmaktadır. | تعمل إنترافارما منذ عام 2011 في مجال الطب التجديدي وتقنيات الرعاية الصحية، وتنقل التطورات العلمية إلى قطاع الرعاية الصحية من خلال شراكات دولية ومحفظة منتجات مبتكرة وحلول تصنيع خاصة بالعلامات التجارية. |
| Kurumsal · Vizyon/Misyon üst etiketi | / Bizi yönlendiren ilkeler | / المبادئ التي توجهنا |
| Kurumsal · Vizyon/Misyon başlığı | Vizyon ve Misyon | الرؤية والرسالة |
| Kurumsal · sekme 1 | Vizyon | الرؤية |
| Kurumsal · sekme 2 | Misyon | الرسالة |
| Kurumsal · Vizyon başlığı | Sağlığın geleceğinde öncü bir imza. | بصمة رائدة في مستقبل الصحة. |
| Kurumsal · Vizyon metni | Rejeneratif tıp ve yenilikçi sağlık teknolojileri alanında öncü kimliğimizi güçlendirerek, ulusal ve uluslararası ölçekte referans gösterilen, bilimsel gelişmelere yön veren ve sürdürülebilir değer yaratan bir sağlık markası olmak. | تعزيز هويتنا الرائدة في مجال الطب التجديدي وتقنيات الرعاية الصحية المبتكرة، لنصبح علامة صحية يُستشهد بها مرجعًا على المستويين الوطني والدولي، توجّه التطورات العلمية وتخلق قيمة مستدامة. |
| Kurumsal · Misyon başlığı | Bilimsel potansiyeli, insan sağlığı için değere dönüştürmek. | تحويل الإمكانات العلمية إلى قيمة لصحة الإنسان. |
| Kurumsal · Misyon metni | Bilimsel gelişmeleri yenilikçi ürün ve tedavi yaklaşımlarıyla buluşturmak; farklı klinik ihtiyaçlara yönelik nitelikli çözümler geliştirmek ve sağlık profesyonellerinin güvenilir çözüm ortağı olarak yaşam kalitesinin iyileştirilmesine katkı sağlamak. | الجمع بين التطورات العلمية والمنتجات والمقاربات العلاجية المبتكرة، وتطوير حلول عالية الجودة تلبي الاحتياجات السريرية المختلفة، والمساهمة في تحسين جودة الحياة بصفتنا شريكًا موثوقًا لأخصائيي الرعاية الصحية. |
| Menü ve ana sayfa · kalite bağlantısı | Kaliteye Bağlılık | الالتزام بالجودة |
| Kurumsal · Değerlerimiz etiketi | Değerlerimiz | قيمنا |
| Kurumsal · Değerlerimiz başlığı | Bilimle şekillenen, değerlerle güçlenen bir kimlik. | هوية يصوغها العلم وتعززها القيم. |
| Değer 1 | İnsan Odaklılık | التركيز على الإنسان |
| Değer 2 | Bilimsel Derinlik | العمق العلمي |
| Değer 3 | Yenilikçilik ve Öncülük | الابتكار والريادة |
| Değer 4 | Küresel İş Birliği | التعاون العالمي |
| Değer 5 | Çok Disiplinli Yaklaşım | نهج متعدد التخصصات |
| Kurumsal · kart 1 açıklaması | GMP standartlarına uygun hücresel ürünler | منتجات خلوية مطابقة لمعايير GMP |
| Kurumsal · kart 2 açıklaması | AB mevzuatına uygun, CE işaretli tıbbi cihazlar | أجهزة طبية تحمل علامة CE ومطابقة لتشريعات الاتحاد الأوروبي |
| Kurumsal · kart 3 açıklaması | Ruhsatlandırma ve ÜTS kayıt süreçlerinde profesyonel yönetim | إدارة احترافية لإجراءات الترخيص والتسجيل في ÜTS |
| Kurumsal · kart 4 açıklaması | Bilimsel eğitim, uygulama ve klinik saha desteği | تدريب علمي وتطبيقي ودعم سريري ميداني |
| Kurumsal · kart 5 açıklaması | Kontrollü lojistik ve ürüne özgü soğuk zincir güvencesi | خدمات لوجستية مضبوطة وضمان سلسلة تبريد خاصة بكل منتج |
| Süreç 01 açıklaması | Bilimsel kanıt, klinik ihtiyaç ve uluslararası kalite kriterleri doğrultusunda ürün ve iş ortaklarımızı belirliyoruz. | نختار منتجاتنا وشركاءنا وفقًا للأدلة العلمية والاحتياجات السريرية ومعايير الجودة الدولية. |
| Süreç 02 açıklaması | Ürünlerin ruhsat, CE uygunluğu ve ÜTS kayıt süreçlerini yönetiyoruz. | ندير إجراءات الترخيص ومطابقة CE والتسجيل في ÜTS لمنتجاتنا. |
| Süreç 03 açıklaması | Medikal ürün eğitimleri ve klinik uygulama desteği sunuyoruz. | نقدم تدريبًا على المنتجات الطبية ودعمًا للتطبيق السريري. |
| Süreç 04 açıklaması | Ürüne özgü taşıma koşulları ile güvenli ve zamanında teslimat sağlıyoruz. | نضمن تسليمًا آمنًا وفي الوقت المحدد وفق ظروف نقل خاصة بكل منتج. |
| Kalite bandı · CE başlığı | Avrupa Mevzuatına Uygunluk | المطابقة للتشريعات الأوروبية |
| Kalite bandı · CE açıklaması | CE işaretli tıbbi cihazlar. | أجهزة طبية تحمل علامة CE. |
| Kalite bandı · ÜTS açıklaması | Ürün kaydı ve izlenebilirlik. | تسجيل المنتجات وإمكانية تتبعها. |
| SSS · Eğitim ve klinik destek cevabı | Evet. İntrafarma olarak sağlık profesyonellerine, bayi ağımıza ve çalışanlarımıza yönelik kapsamlı medikal eğitimler, bilimsel bilgilendirmeler ve uzmanlık odaklı eğitim programları düzenliyoruz. Hekimlerimize sunduğumuz klinik uygulama desteğiyle bilimsel bilgi ve saha deneyimini bir araya getiriyor, sürekli gelişimi kurumsal yaklaşımımızın temelinde konumlandırıyoruz. | نعم. في إنترافارما ننظّم برامج تدريب طبي شاملة وجلسات توعية علمية وبرامج تعليمية متخصصة لأخصائيي الرعاية الصحية وشبكة موزّعينا وموظفينا. ومن خلال دعم التطبيق السريري الذي نقدّمه للأطباء نجمع بين المعرفة العلمية والخبرة الميدانية، ونضع التطوير المستمر في صميم نهجنا المؤسسي. |

## R32 · İtalyanca

| Yer | Türkçe | İtalyanca |
|---|---|---|
| Kurumsal · sayfa başı metni | Kas-iskelet sisteminden üreme sağlığına, göğüs hastalıklarından oftalmolojiye kadar geniş bir uzmanlık yelpazesinde bilimsel yenilikleri klinik uygulamalarla buluşturuyoruz. | Dal sistema muscolo-scheletrico alla salute riproduttiva, dalla pneumologia all’oftalmologia, uniamo l’innovazione scientifica alla pratica clinica in un’ampia gamma di specialità. |
| Kurumsal · Biz Kimiz metni | 2011 yılından bu yana rejeneratif tıp ve sağlık teknolojileri alanında faaliyet gösteren İntrafarma; uluslararası iş birlikleri, yenilikçi ürün portföyü ve markalara özel üretim çözümleriyle bilimsel gelişmeleri sağlık sektörüne kazandırmaktadır. | Attiva dal 2011 nella medicina rigenerativa e nelle tecnologie sanitarie, Intrafarma porta i progressi scientifici nel settore sanitario attraverso collaborazioni internazionali, un portafoglio di prodotti innovativi e soluzioni di produzione per conto terzi. |
| Kurumsal · Vizyon/Misyon üst etiketi | / Bizi yönlendiren ilkeler | / I principi che ci guidano |
| Kurumsal · Vizyon/Misyon başlığı | Vizyon ve Misyon | Visione e missione |
| Kurumsal · sekme 1 | Vizyon | Visione |
| Kurumsal · sekme 2 | Misyon | Missione |
| Kurumsal · Vizyon başlığı | Sağlığın geleceğinde öncü bir imza. | Una firma pionieristica nel futuro della salute. |
| Kurumsal · Vizyon metni | Rejeneratif tıp ve yenilikçi sağlık teknolojileri alanında öncü kimliğimizi güçlendirerek, ulusal ve uluslararası ölçekte referans gösterilen, bilimsel gelişmelere yön veren ve sürdürülebilir değer yaratan bir sağlık markası olmak. | Rafforzare la nostra identità pionieristica nella medicina rigenerativa e nelle tecnologie sanitarie innovative, per diventare un marchio sanitario di riferimento a livello nazionale e internazionale, che orienta i progressi scientifici e crea valore sostenibile. |
| Kurumsal · Misyon başlığı | Bilimsel potansiyeli, insan sağlığı için değere dönüştürmek. | Trasformare il potenziale scientifico in valore per la salute umana. |
| Kurumsal · Misyon metni | Bilimsel gelişmeleri yenilikçi ürün ve tedavi yaklaşımlarıyla buluşturmak; farklı klinik ihtiyaçlara yönelik nitelikli çözümler geliştirmek ve sağlık profesyonellerinin güvenilir çözüm ortağı olarak yaşam kalitesinin iyileştirilmesine katkı sağlamak. | Unire i progressi scientifici a prodotti e approcci terapeutici innovativi, sviluppare soluzioni di qualità per diverse esigenze cliniche e, come partner affidabile dei professionisti sanitari, contribuire a migliorare la qualità della vita. |
| Menü ve ana sayfa · kalite bağlantısı | Kaliteye Bağlılık | Impegno per la qualità |
| Kurumsal · Değerlerimiz etiketi | Değerlerimiz | I nostri valori |
| Kurumsal · Değerlerimiz başlığı | Bilimle şekillenen, değerlerle güçlenen bir kimlik. | Un’identità plasmata dalla scienza, rafforzata dai valori. |
| Değer 1 | İnsan Odaklılık | Centralità della persona |
| Değer 2 | Bilimsel Derinlik | Profondità scientifica |
| Değer 3 | Yenilikçilik ve Öncülük | Innovazione e leadership |
| Değer 4 | Küresel İş Birliği | Collaborazione globale |
| Değer 5 | Çok Disiplinli Yaklaşım | Approccio multidisciplinare |
| Kurumsal · kart 1 açıklaması | GMP standartlarına uygun hücresel ürünler | Prodotti cellulari conformi agli standard GMP |
| Kurumsal · kart 2 açıklaması | AB mevzuatına uygun, CE işaretli tıbbi cihazlar | Dispositivi medici con marcatura CE conformi alla normativa UE |
| Kurumsal · kart 3 açıklaması | Ruhsatlandırma ve ÜTS kayıt süreçlerinde profesyonel yönetim | Gestione professionale di autorizzazioni e registrazione ÜTS |
| Kurumsal · kart 4 açıklaması | Bilimsel eğitim, uygulama ve klinik saha desteği | Formazione scientifica e applicativa, supporto clinico sul campo |
| Kurumsal · kart 5 açıklaması | Kontrollü lojistik ve ürüne özgü soğuk zincir güvencesi | Logistica controllata e catena del freddo specifica per ogni prodotto |
| Süreç 01 açıklaması | Bilimsel kanıt, klinik ihtiyaç ve uluslararası kalite kriterleri doğrultusunda ürün ve iş ortaklarımızı belirliyoruz. | Selezioniamo prodotti e partner in base a evidenze scientifiche, esigenze cliniche e criteri di qualità internazionali. |
| Süreç 02 açıklaması | Ürünlerin ruhsat, CE uygunluğu ve ÜTS kayıt süreçlerini yönetiyoruz. | Gestiamo autorizzazioni, conformità CE e registrazione ÜTS dei prodotti. |
| Süreç 03 açıklaması | Medikal ürün eğitimleri ve klinik uygulama desteği sunuyoruz. | Offriamo formazione sui prodotti medicali e supporto all’applicazione clinica. |
| Süreç 04 açıklaması | Ürüne özgü taşıma koşulları ile güvenli ve zamanında teslimat sağlıyoruz. | Garantiamo consegne sicure e puntuali con condizioni di trasporto specifiche per ogni prodotto. |
| Kalite bandı · CE başlığı | Avrupa Mevzuatına Uygunluk | Conformità alla normativa europea |
| Kalite bandı · CE açıklaması | CE işaretli tıbbi cihazlar. | Dispositivi medici con marcatura CE. |
| Kalite bandı · ÜTS açıklaması | Ürün kaydı ve izlenebilirlik. | Registrazione e tracciabilità dei prodotti. |
| SSS · Eğitim ve klinik destek cevabı | Evet. İntrafarma olarak sağlık profesyonellerine, bayi ağımıza ve çalışanlarımıza yönelik kapsamlı medikal eğitimler, bilimsel bilgilendirmeler ve uzmanlık odaklı eğitim programları düzenliyoruz. Hekimlerimize sunduğumuz klinik uygulama desteğiyle bilimsel bilgi ve saha deneyimini bir araya getiriyor, sürekli gelişimi kurumsal yaklaşımımızın temelinde konumlandırıyoruz. | Sì. In Intrafarma organizziamo formazione medica completa, aggiornamenti scientifici e programmi formativi specialistici per professionisti sanitari, la nostra rete di distributori e i nostri dipendenti. Con il supporto all’applicazione clinica che offriamo ai medici uniamo conoscenza scientifica ed esperienza sul campo, ponendo lo sviluppo continuo alla base del nostro approccio aziendale. |

## R32 · Rusça

| Yer | Türkçe | Rusça |
|---|---|---|
| Kurumsal · sayfa başı metni | Kas-iskelet sisteminden üreme sağlığına, göğüs hastalıklarından oftalmolojiye kadar geniş bir uzmanlık yelpazesinde bilimsel yenilikleri klinik uygulamalarla buluşturuyoruz. | От опорно-двигательного аппарата до репродуктивного здоровья, от пульмонологии до офтальмологии — мы соединяем научные инновации с клинической практикой в широком спектре специальностей. |
| Kurumsal · Biz Kimiz metni | 2011 yılından bu yana rejeneratif tıp ve sağlık teknolojileri alanında faaliyet gösteren İntrafarma; uluslararası iş birlikleri, yenilikçi ürün portföyü ve markalara özel üretim çözümleriyle bilimsel gelişmeleri sağlık sektörüne kazandırmaktadır. | Работая с 2011 года в области регенеративной медицины и медицинских технологий, Intrafarma внедряет научные достижения в здравоохранение благодаря международному сотрудничеству, инновационному портфелю продуктов и контрактному производству под марками партнёров. |
| Kurumsal · Vizyon/Misyon üst etiketi | / Bizi yönlendiren ilkeler | / Принципы, которые нами движут |
| Kurumsal · Vizyon/Misyon başlığı | Vizyon ve Misyon | Видение и миссия |
| Kurumsal · sekme 1 | Vizyon | Видение |
| Kurumsal · sekme 2 | Misyon | Миссия |
| Kurumsal · Vizyon başlığı | Sağlığın geleceğinde öncü bir imza. | Новаторский почерк в будущем здравоохранения. |
| Kurumsal · Vizyon metni | Rejeneratif tıp ve yenilikçi sağlık teknolojileri alanında öncü kimliğimizi güçlendirerek, ulusal ve uluslararası ölçekte referans gösterilen, bilimsel gelişmelere yön veren ve sürdürülebilir değer yaratan bir sağlık markası olmak. | Укрепляя роль первопроходца в регенеративной медицине и инновационных медицинских технологиях, стать брендом здравоохранения, который служит ориентиром в стране и за рубежом, задаёт направление научному развитию и создаёт устойчивую ценность. |
| Kurumsal · Misyon başlığı | Bilimsel potansiyeli, insan sağlığı için değere dönüştürmek. | Превращать научный потенциал в ценность для здоровья человека. |
| Kurumsal · Misyon metni | Bilimsel gelişmeleri yenilikçi ürün ve tedavi yaklaşımlarıyla buluşturmak; farklı klinik ihtiyaçlara yönelik nitelikli çözümler geliştirmek ve sağlık profesyonellerinin güvenilir çözüm ortağı olarak yaşam kalitesinin iyileştirilmesine katkı sağlamak. | Соединять научные достижения с инновационными продуктами и подходами к лечению, разрабатывать качественные решения для различных клинических задач и, будучи надёжным партнёром специалистов здравоохранения, способствовать повышению качества жизни. |
| Menü ve ana sayfa · kalite bağlantısı | Kaliteye Bağlılık | Приверженность качеству |
| Kurumsal · Değerlerimiz etiketi | Değerlerimiz | Наши ценности |
| Kurumsal · Değerlerimiz başlığı | Bilimle şekillenen, değerlerle güçlenen bir kimlik. | Идентичность, сформированная наукой и укреплённая ценностями. |
| Değer 1 | İnsan Odaklılık | Ориентация на человека |
| Değer 2 | Bilimsel Derinlik | Научная глубина |
| Değer 3 | Yenilikçilik ve Öncülük | Инновации и лидерство |
| Değer 4 | Küresel İş Birliği | Глобальное сотрудничество |
| Değer 5 | Çok Disiplinli Yaklaşım | Междисциплинарный подход |
| Kurumsal · kart 1 açıklaması | GMP standartlarına uygun hücresel ürünler | Клеточные продукты, соответствующие стандартам GMP |
| Kurumsal · kart 2 açıklaması | AB mevzuatına uygun, CE işaretli tıbbi cihazlar | Медицинские изделия с маркировкой CE, соответствующие законодательству ЕС |
| Kurumsal · kart 3 açıklaması | Ruhsatlandırma ve ÜTS kayıt süreçlerinde profesyonel yönetim | Профессиональное ведение лицензирования и регистрации в ÜTS |
| Kurumsal · kart 4 açıklaması | Bilimsel eğitim, uygulama ve klinik saha desteği | Научное обучение, обучение применению и клиническая поддержка на местах |
| Kurumsal · kart 5 açıklaması | Kontrollü lojistik ve ürüne özgü soğuk zincir güvencesi | Контролируемая логистика и холодовая цепь с учётом требований продукта |
| Süreç 01 açıklaması | Bilimsel kanıt, klinik ihtiyaç ve uluslararası kalite kriterleri doğrultusunda ürün ve iş ortaklarımızı belirliyoruz. | Мы выбираем продукты и партнёров с учётом научных данных, клинических потребностей и международных критериев качества. |
| Süreç 02 açıklaması | Ürünlerin ruhsat, CE uygunluğu ve ÜTS kayıt süreçlerini yönetiyoruz. | Мы ведём процессы регистрации, подтверждения соответствия CE и внесения продуктов в ÜTS. |
| Süreç 03 açıklaması | Medikal ürün eğitimleri ve klinik uygulama desteği sunuyoruz. | Мы проводим обучение по медицинским продуктам и оказываем поддержку в клиническом применении. |
| Süreç 04 açıklaması | Ürüne özgü taşıma koşulları ile güvenli ve zamanında teslimat sağlıyoruz. | Мы обеспечиваем безопасную и своевременную доставку в условиях транспортировки, подходящих для каждого продукта. |
| Kalite bandı · CE başlığı | Avrupa Mevzuatına Uygunluk | Соответствие европейскому законодательству |
| Kalite bandı · CE açıklaması | CE işaretli tıbbi cihazlar. | Медицинские изделия с маркировкой CE. |
| Kalite bandı · ÜTS açıklaması | Ürün kaydı ve izlenebilirlik. | Регистрация продукции и прослеживаемость. |
| SSS · Eğitim ve klinik destek cevabı | Evet. İntrafarma olarak sağlık profesyonellerine, bayi ağımıza ve çalışanlarımıza yönelik kapsamlı medikal eğitimler, bilimsel bilgilendirmeler ve uzmanlık odaklı eğitim programları düzenliyoruz. Hekimlerimize sunduğumuz klinik uygulama desteğiyle bilimsel bilgi ve saha deneyimini bir araya getiriyor, sürekli gelişimi kurumsal yaklaşımımızın temelinde konumlandırıyoruz. | Да. Intrafarma проводит комплексное медицинское обучение, научные информационные мероприятия и специализированные образовательные программы для медицинских специалистов, нашей дистрибьюторской сети и сотрудников. Благодаря поддержке клинического применения, которую мы оказываем врачам, мы объединяем научные знания и практический опыт, ставя непрерывное развитие в основу нашего корпоративного подхода. |

## R32 · İspanyolca

| Yer | Türkçe | İspanyolca |
|---|---|---|
| Kurumsal · sayfa başı metni | Kas-iskelet sisteminden üreme sağlığına, göğüs hastalıklarından oftalmolojiye kadar geniş bir uzmanlık yelpazesinde bilimsel yenilikleri klinik uygulamalarla buluşturuyoruz. | Del sistema musculoesquelético a la salud reproductiva, de la neumología a la oftalmología, unimos la innovación científica con la práctica clínica en un amplio abanico de especialidades. |
| Kurumsal · Biz Kimiz metni | 2011 yılından bu yana rejeneratif tıp ve sağlık teknolojileri alanında faaliyet gösteren İntrafarma; uluslararası iş birlikleri, yenilikçi ürün portföyü ve markalara özel üretim çözümleriyle bilimsel gelişmeleri sağlık sektörüne kazandırmaktadır. | Activa desde 2011 en medicina regenerativa y tecnologías sanitarias, Intrafarma acerca los avances científicos al sector sanitario mediante colaboraciones internacionales, una cartera de productos innovadora y soluciones de fabricación para marcas propias. |
| Kurumsal · Vizyon/Misyon üst etiketi | / Bizi yönlendiren ilkeler | / Los principios que nos guían |
| Kurumsal · Vizyon/Misyon başlığı | Vizyon ve Misyon | Visión y misión |
| Kurumsal · sekme 1 | Vizyon | Visión |
| Kurumsal · sekme 2 | Misyon | Misión |
| Kurumsal · Vizyon başlığı | Sağlığın geleceğinde öncü bir imza. | Una firma pionera en el futuro de la salud. |
| Kurumsal · Vizyon metni | Rejeneratif tıp ve yenilikçi sağlık teknolojileri alanında öncü kimliğimizi güçlendirerek, ulusal ve uluslararası ölçekte referans gösterilen, bilimsel gelişmelere yön veren ve sürdürülebilir değer yaratan bir sağlık markası olmak. | Fortalecer nuestra identidad pionera en medicina regenerativa y tecnologías sanitarias innovadoras para ser una marca de salud de referencia a escala nacional e internacional, que oriente los avances científicos y cree valor sostenible. |
| Kurumsal · Misyon başlığı | Bilimsel potansiyeli, insan sağlığı için değere dönüştürmek. | Convertir el potencial científico en valor para la salud humana. |
| Kurumsal · Misyon metni | Bilimsel gelişmeleri yenilikçi ürün ve tedavi yaklaşımlarıyla buluşturmak; farklı klinik ihtiyaçlara yönelik nitelikli çözümler geliştirmek ve sağlık profesyonellerinin güvenilir çözüm ortağı olarak yaşam kalitesinin iyileştirilmesine katkı sağlamak. | Unir los avances científicos con productos y enfoques terapéuticos innovadores, desarrollar soluciones de calidad para distintas necesidades clínicas y, como socio de confianza de los profesionales sanitarios, contribuir a mejorar la calidad de vida. |
| Menü ve ana sayfa · kalite bağlantısı | Kaliteye Bağlılık | Compromiso con la calidad |
| Kurumsal · Değerlerimiz etiketi | Değerlerimiz | Nuestros valores |
| Kurumsal · Değerlerimiz başlığı | Bilimle şekillenen, değerlerle güçlenen bir kimlik. | Una identidad forjada por la ciencia, fortalecida por los valores. |
| Değer 1 | İnsan Odaklılık | Enfoque en las personas |
| Değer 2 | Bilimsel Derinlik | Profundidad científica |
| Değer 3 | Yenilikçilik ve Öncülük | Innovación y liderazgo |
| Değer 4 | Küresel İş Birliği | Colaboración global |
| Değer 5 | Çok Disiplinli Yaklaşım | Enfoque multidisciplinar |
| Kurumsal · kart 1 açıklaması | GMP standartlarına uygun hücresel ürünler | Productos celulares conformes a los estándares GMP |
| Kurumsal · kart 2 açıklaması | AB mevzuatına uygun, CE işaretli tıbbi cihazlar | Productos sanitarios con marcado CE conformes a la normativa de la UE |
| Kurumsal · kart 3 açıklaması | Ruhsatlandırma ve ÜTS kayıt süreçlerinde profesyonel yönetim | Gestión profesional de licencias y registro en ÜTS |
| Kurumsal · kart 4 açıklaması | Bilimsel eğitim, uygulama ve klinik saha desteği | Formación científica y práctica, apoyo clínico sobre el terreno |
| Kurumsal · kart 5 açıklaması | Kontrollü lojistik ve ürüne özgü soğuk zincir güvencesi | Logística controlada y cadena de frío específica para cada producto |
| Süreç 01 açıklaması | Bilimsel kanıt, klinik ihtiyaç ve uluslararası kalite kriterleri doğrultusunda ürün ve iş ortaklarımızı belirliyoruz. | Seleccionamos nuestros productos y socios según la evidencia científica, la necesidad clínica y los criterios internacionales de calidad. |
| Süreç 02 açıklaması | Ürünlerin ruhsat, CE uygunluğu ve ÜTS kayıt süreçlerini yönetiyoruz. | Gestionamos las licencias, la conformidad CE y el registro en ÜTS de los productos. |
| Süreç 03 açıklaması | Medikal ürün eğitimleri ve klinik uygulama desteği sunuyoruz. | Ofrecemos formación en productos médicos y apoyo en la aplicación clínica. |
| Süreç 04 açıklaması | Ürüne özgü taşıma koşulları ile güvenli ve zamanında teslimat sağlıyoruz. | Garantizamos entregas seguras y puntuales con condiciones de transporte específicas para cada producto. |
| Kalite bandı · CE başlığı | Avrupa Mevzuatına Uygunluk | Conformidad con la normativa europea |
| Kalite bandı · CE açıklaması | CE işaretli tıbbi cihazlar. | Productos sanitarios con marcado CE. |
| Kalite bandı · ÜTS açıklaması | Ürün kaydı ve izlenebilirlik. | Registro y trazabilidad de los productos. |
| SSS · Eğitim ve klinik destek cevabı | Evet. İntrafarma olarak sağlık profesyonellerine, bayi ağımıza ve çalışanlarımıza yönelik kapsamlı medikal eğitimler, bilimsel bilgilendirmeler ve uzmanlık odaklı eğitim programları düzenliyoruz. Hekimlerimize sunduğumuz klinik uygulama desteğiyle bilimsel bilgi ve saha deneyimini bir araya getiriyor, sürekli gelişimi kurumsal yaklaşımımızın temelinde konumlandırıyoruz. | Sí. En Intrafarma organizamos formación médica integral, sesiones de información científica y programas formativos especializados para profesionales sanitarios, nuestra red de distribuidores y nuestros empleados. Con el apoyo a la aplicación clínica que ofrecemos a los médicos, unimos el conocimiento científico y la experiencia práctica, situando el desarrollo continuo en la base de nuestro enfoque corporativo. |

## R32 · Fransızca

| Yer | Türkçe | Fransızca |
|---|---|---|
| Kurumsal · sayfa başı metni | Kas-iskelet sisteminden üreme sağlığına, göğüs hastalıklarından oftalmolojiye kadar geniş bir uzmanlık yelpazesinde bilimsel yenilikleri klinik uygulamalarla buluşturuyoruz. | Du système musculosquelettique à la santé reproductive, de la pneumologie à l’ophtalmologie, nous associons l’innovation scientifique à la pratique clinique dans un large éventail de spécialités. |
| Kurumsal · Biz Kimiz metni | 2011 yılından bu yana rejeneratif tıp ve sağlık teknolojileri alanında faaliyet gösteren İntrafarma; uluslararası iş birlikleri, yenilikçi ürün portföyü ve markalara özel üretim çözümleriyle bilimsel gelişmeleri sağlık sektörüne kazandırmaktadır. | Active depuis 2011 dans la médecine régénérative et les technologies de santé, Intrafarma met les avancées scientifiques au service du secteur de la santé grâce à des partenariats internationaux, un portefeuille de produits innovants et des solutions de fabrication sous marque propre. |
| Kurumsal · Vizyon/Misyon üst etiketi | / Bizi yönlendiren ilkeler | / Les principes qui nous guident |
| Kurumsal · Vizyon/Misyon başlığı | Vizyon ve Misyon | Vision et mission |
| Kurumsal · sekme 1 | Vizyon | Vision |
| Kurumsal · sekme 2 | Misyon | Mission |
| Kurumsal · Vizyon başlığı | Sağlığın geleceğinde öncü bir imza. | Une signature pionnière dans l’avenir de la santé. |
| Kurumsal · Vizyon metni | Rejeneratif tıp ve yenilikçi sağlık teknolojileri alanında öncü kimliğimizi güçlendirerek, ulusal ve uluslararası ölçekte referans gösterilen, bilimsel gelişmelere yön veren ve sürdürülebilir değer yaratan bir sağlık markası olmak. | Renforcer notre identité de pionnier en médecine régénérative et en technologies de santé innovantes pour devenir une marque de santé de référence à l’échelle nationale et internationale, qui oriente les avancées scientifiques et crée une valeur durable. |
| Kurumsal · Misyon başlığı | Bilimsel potansiyeli, insan sağlığı için değere dönüştürmek. | Transformer le potentiel scientifique en valeur pour la santé humaine. |
| Kurumsal · Misyon metni | Bilimsel gelişmeleri yenilikçi ürün ve tedavi yaklaşımlarıyla buluşturmak; farklı klinik ihtiyaçlara yönelik nitelikli çözümler geliştirmek ve sağlık profesyonellerinin güvenilir çözüm ortağı olarak yaşam kalitesinin iyileştirilmesine katkı sağlamak. | Associer les avancées scientifiques à des produits et approches thérapeutiques innovants, développer des solutions de qualité pour des besoins cliniques variés et, en partenaire de confiance des professionnels de santé, contribuer à améliorer la qualité de vie. |
| Menü ve ana sayfa · kalite bağlantısı | Kaliteye Bağlılık | Engagement qualité |
| Kurumsal · Değerlerimiz etiketi | Değerlerimiz | Nos valeurs |
| Kurumsal · Değerlerimiz başlığı | Bilimle şekillenen, değerlerle güçlenen bir kimlik. | Une identité façonnée par la science, renforcée par des valeurs. |
| Değer 1 | İnsan Odaklılık | L’humain au centre |
| Değer 2 | Bilimsel Derinlik | Profondeur scientifique |
| Değer 3 | Yenilikçilik ve Öncülük | Innovation et leadership |
| Değer 4 | Küresel İş Birliği | Collaboration mondiale |
| Değer 5 | Çok Disiplinli Yaklaşım | Approche pluridisciplinaire |
| Kurumsal · kart 1 açıklaması | GMP standartlarına uygun hücresel ürünler | Produits cellulaires conformes aux normes GMP |
| Kurumsal · kart 2 açıklaması | AB mevzuatına uygun, CE işaretli tıbbi cihazlar | Dispositifs médicaux marqués CE, conformes à la réglementation de l’UE |
| Kurumsal · kart 3 açıklaması | Ruhsatlandırma ve ÜTS kayıt süreçlerinde profesyonel yönetim | Gestion professionnelle des autorisations et de l’enregistrement ÜTS |
| Kurumsal · kart 4 açıklaması | Bilimsel eğitim, uygulama ve klinik saha desteği | Formation scientifique et pratique, accompagnement clinique sur le terrain |
| Kurumsal · kart 5 açıklaması | Kontrollü lojistik ve ürüne özgü soğuk zincir güvencesi | Logistique maîtrisée et chaîne du froid adaptée à chaque produit |
| Süreç 01 açıklaması | Bilimsel kanıt, klinik ihtiyaç ve uluslararası kalite kriterleri doğrultusunda ürün ve iş ortaklarımızı belirliyoruz. | Nous choisissons nos produits et nos partenaires selon les preuves scientifiques, les besoins cliniques et les critères de qualité internationaux. |
| Süreç 02 açıklaması | Ürünlerin ruhsat, CE uygunluğu ve ÜTS kayıt süreçlerini yönetiyoruz. | Nous gérons les autorisations, la conformité CE et l’enregistrement ÜTS des produits. |
| Süreç 03 açıklaması | Medikal ürün eğitimleri ve klinik uygulama desteği sunuyoruz. | Nous proposons des formations sur les produits médicaux et un accompagnement à l’application clinique. |
| Süreç 04 açıklaması | Ürüne özgü taşıma koşulları ile güvenli ve zamanında teslimat sağlıyoruz. | Nous assurons une livraison sûre et ponctuelle dans des conditions de transport adaptées à chaque produit. |
| Kalite bandı · CE başlığı | Avrupa Mevzuatına Uygunluk | Conformité à la réglementation européenne |
| Kalite bandı · CE açıklaması | CE işaretli tıbbi cihazlar. | Dispositifs médicaux marqués CE. |
| Kalite bandı · ÜTS açıklaması | Ürün kaydı ve izlenebilirlik. | Enregistrement et traçabilité des produits. |
| SSS · Eğitim ve klinik destek cevabı | Evet. İntrafarma olarak sağlık profesyonellerine, bayi ağımıza ve çalışanlarımıza yönelik kapsamlı medikal eğitimler, bilimsel bilgilendirmeler ve uzmanlık odaklı eğitim programları düzenliyoruz. Hekimlerimize sunduğumuz klinik uygulama desteğiyle bilimsel bilgi ve saha deneyimini bir araya getiriyor, sürekli gelişimi kurumsal yaklaşımımızın temelinde konumlandırıyoruz. | Oui. Chez Intrafarma, nous organisons des formations médicales complètes, des sessions d’information scientifique et des programmes de formation spécialisés pour les professionnels de santé, notre réseau de distributeurs et nos collaborateurs. Grâce au soutien à l’application clinique que nous offrons aux médecins, nous réunissons connaissances scientifiques et expérience de terrain, en plaçant le développement continu au cœur de notre approche d’entreprise. |
