# -*- coding: utf-8 -*-
"""Revize 32 (15.12.2026): müşteri cevapları — üst menü P1 + B, Kurumsal metinleri, Vizyon/Misyon, Değerler,
Kalite bandı, SSS cevabı, ana sayfa danışman hekim kartı. Birebir eşleşme; eşleşmezse durur.
Metinler 7 dilde K32 sözlüğünde (TR müşteriden; diğer diller taslak çeviri, docs/revize-31-ceviriler.md "Revize 32")."""
import json as _j32


def _r32(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 32: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css32(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


L32 = ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')
K32 = {}


def _k(key, *vals):
    if len(vals) != len(L32):
        raise SystemExit('REVİZE 32: %s için 7 dil gerekli' % key)
    K32[key] = dict(zip(L32, vals))


# ---- madde 2: Kurumsal sayfa başı metni (başlık ve düğme Revize 31'de)
_k('hk_lede',
   'Kas-iskelet sisteminden üreme sağlığına, göğüs hastalıklarından oftalmolojiye kadar geniş bir uzmanlık yelpazesinde bilimsel yenilikleri klinik uygulamalarla buluşturuyoruz.',
   'From the musculoskeletal system to reproductive health, from pulmonology to ophthalmology, we bring scientific innovation together with clinical practice across a broad range of specialties.',
   'من الجهاز العضلي الهيكلي إلى الصحة الإنجابية، ومن أمراض الصدر إلى طب العيون، نجمع بين الابتكارات العلمية والتطبيقات السريرية في طيف واسع من التخصصات.',
   'Dal sistema muscolo-scheletrico alla salute riproduttiva, dalla pneumologia all’oftalmologia, uniamo l’innovazione scientifica alla pratica clinica in un’ampia gamma di specialità.',
   'От опорно-двигательного аппарата до репродуктивного здоровья, от пульмонологии до офтальмологии — мы соединяем научные инновации с клинической практикой в широком спектре специальностей.',
   'Del sistema musculoesquelético a la salud reproductiva, de la neumología a la oftalmología, unimos la innovación científica con la práctica clínica en un amplio abanico de especialidades.',
   'Du système musculosquelettique à la santé reproductive, de la pneumologie à l’ophtalmologie, nous associons l’innovation scientifique à la pratique clinique dans un large éventail de spécialités.')


# ---- madde 3: Biz Kimiz metni ("üretici değil" cümlesi ve "[Kuruluş hikâyesi …]" notu kalkar)
_k('hk_pos_p',
   '2011 yılından bu yana rejeneratif tıp ve sağlık teknolojileri alanında faaliyet gösteren İntrafarma; uluslararası iş birlikleri, yenilikçi ürün portföyü ve markalara özel üretim çözümleriyle bilimsel gelişmeleri sağlık sektörüne kazandırmaktadır.',
   'Active in regenerative medicine and health technologies since 2011, Intrafarma brings scientific advances to the healthcare sector through international partnerships, an innovative product portfolio and private-label manufacturing solutions.',
   'تعمل إنترافارما منذ عام 2011 في مجال الطب التجديدي وتقنيات الرعاية الصحية، وتنقل التطورات العلمية إلى قطاع الرعاية الصحية من خلال شراكات دولية ومحفظة منتجات مبتكرة وحلول تصنيع خاصة بالعلامات التجارية.',
   'Attiva dal 2011 nella medicina rigenerativa e nelle tecnologie sanitarie, Intrafarma porta i progressi scientifici nel settore sanitario attraverso collaborazioni internazionali, un portafoglio di prodotti innovativi e soluzioni di produzione per conto terzi.',
   'Работая с 2011 года в области регенеративной медицины и медицинских технологий, Intrafarma внедряет научные достижения в здравоохранение благодаря международному сотрудничеству, инновационному портфелю продуктов и контрактному производству под марками партнёров.',
   'Activa desde 2011 en medicina regenerativa y tecnologías sanitarias, Intrafarma acerca los avances científicos al sector sanitario mediante colaboraciones internacionales, una cartera de productos innovadora y soluciones de fabricación para marcas propias.',
   'Active depuis 2011 dans la médecine régénérative et les technologies de santé, Intrafarma met les avancées scientifiques au service du secteur de la santé grâce à des partenariats internationaux, un portefeuille de produits innovants et des solutions de fabrication sous marque propre.')


# ---- madde 4: Vizyon / Misyon (Kalite Politikası sekmesi kalkar)
_k('k16_vmk_ey', '/ Bizi yönlendiren ilkeler', '/ Principles that guide us', '/ المبادئ التي توجهنا', '/ I principi che ci guidano', '/ Принципы, которые нами движут', '/ Los principios que nos guían', '/ Les principes qui nous guident')
_k('k16_vmk_h', 'Vizyon <em>ve Misyon</em>', 'Vision <em>and Mission</em>', 'الرؤية <em>والرسالة</em>', 'Visione <em>e missione</em>', 'Видение <em>и миссия</em>', 'Visión <em>y misión</em>', 'Vision <em>et mission</em>')
_k('k16_t1', 'Vizyon', 'Vision', 'الرؤية', 'Visione', 'Видение', 'Visión', 'Vision')
_k('k16_t2', 'Misyon', 'Mission', 'الرسالة', 'Missione', 'Миссия', 'Misión', 'Mission')
_k('k32_vz_t', 'Sağlığın geleceğinde öncü bir imza.', 'A pioneering signature in the future of health.', 'بصمة رائدة في مستقبل الصحة.', 'Una firma pionieristica nel futuro della salute.', 'Новаторский почерк в будущем здравоохранения.', 'Una firma pionera en el futuro de la salud.', 'Une signature pionnière dans l’avenir de la santé.')
_k('hk_vzp',
   'Rejeneratif tıp ve yenilikçi sağlık teknolojileri alanında öncü kimliğimizi güçlendirerek, ulusal ve uluslararası ölçekte referans gösterilen, bilimsel gelişmelere yön veren ve sürdürülebilir değer yaratan bir sağlık markası olmak.',
   'To strengthen our pioneering identity in regenerative medicine and innovative health technologies and become a health brand that is cited as a reference nationally and internationally, shapes scientific progress and creates sustainable value.',
   'تعزيز هويتنا الرائدة في مجال الطب التجديدي وتقنيات الرعاية الصحية المبتكرة، لنصبح علامة صحية يُستشهد بها مرجعًا على المستويين الوطني والدولي، توجّه التطورات العلمية وتخلق قيمة مستدامة.',
   'Rafforzare la nostra identità pionieristica nella medicina rigenerativa e nelle tecnologie sanitarie innovative, per diventare un marchio sanitario di riferimento a livello nazionale e internazionale, che orienta i progressi scientifici e crea valore sostenibile.',
   'Укрепляя роль первопроходца в регенеративной медицине и инновационных медицинских технологиях, стать брендом здравоохранения, который служит ориентиром в стране и за рубежом, задаёт направление научному развитию и создаёт устойчивую ценность.',
   'Fortalecer nuestra identidad pionera en medicina regenerativa y tecnologías sanitarias innovadoras para ser una marca de salud de referencia a escala nacional e internacional, que oriente los avances científicos y cree valor sostenible.',
   'Renforcer notre identité de pionnier en médecine régénérative et en technologies de santé innovantes pour devenir une marque de santé de référence à l’échelle nationale et internationale, qui oriente les avancées scientifiques et crée une valeur durable.')
_k('k32_ms_t', 'Bilimsel potansiyeli, insan sağlığı için değere dönüştürmek.', 'Turning scientific potential into value for human health.', 'تحويل الإمكانات العلمية إلى قيمة لصحة الإنسان.', 'Trasformare il potenziale scientifico in valore per la salute umana.', 'Превращать научный потенциал в ценность для здоровья человека.', 'Convertir el potencial científico en valor para la salud humana.', 'Transformer le potentiel scientifique en valeur pour la santé humaine.')
_k('hk_msp',
   'Bilimsel gelişmeleri yenilikçi ürün ve tedavi yaklaşımlarıyla buluşturmak; farklı klinik ihtiyaçlara yönelik nitelikli çözümler geliştirmek ve sağlık profesyonellerinin güvenilir çözüm ortağı olarak yaşam kalitesinin iyileştirilmesine katkı sağlamak.',
   'To bring scientific advances together with innovative products and treatment approaches, to develop high-quality solutions for diverse clinical needs and, as a trusted partner to healthcare professionals, to help improve quality of life.',
   'الجمع بين التطورات العلمية والمنتجات والمقاربات العلاجية المبتكرة، وتطوير حلول عالية الجودة تلبي الاحتياجات السريرية المختلفة، والمساهمة في تحسين جودة الحياة بصفتنا شريكًا موثوقًا لأخصائيي الرعاية الصحية.',
   'Unire i progressi scientifici a prodotti e approcci terapeutici innovativi, sviluppare soluzioni di qualità per diverse esigenze cliniche e, come partner affidabile dei professionisti sanitari, contribuire a migliorare la qualità della vita.',
   'Соединять научные достижения с инновационными продуктами и подходами к лечению, разрабатывать качественные решения для различных клинических задач и, будучи надёжным партнёром специалистов здравоохранения, способствовать повышению качества жизни.',
   'Unir los avances científicos con productos y enfoques terapéuticos innovadores, desarrollar soluciones de calidad para distintas necesidades clínicas y, como socio de confianza de los profesionales sanitarios, contribuir a mejorar la calidad de vida.',
   'Associer les avancées scientifiques à des produits et approches thérapeutiques innovants, développer des solutions de qualité pour des besoins cliniques variés et, en partenaire de confiance des professionnels de santé, contribuer à améliorer la qualité de vie.')
# "Kalite Politikamız" bağlantılarının yeni adı (Kurumsal sayfadaki Kalite bandına gider)
_k('k32_kal_l', 'Kaliteye Bağlılık', 'Commitment to Quality', 'الالتزام بالجودة', 'Impegno per la qualità', 'Приверженность качеству', 'Compromiso con la calidad', 'Engagement qualité')


# ---- madde 5: Değerlerimiz — 5 başlık, açıklama yok ("Dört İlkeyle Çalışıyoruz" yerine)
_k('k12_e_deg', 'Değerlerimiz', 'Our values', 'قيمنا', 'I nostri valori', 'Наши ценности', 'Nuestros valores', 'Nos valeurs')
_k('k12_deg_h', 'Bilimle şekillenen, <em>değerlerle güçlenen bir kimlik.</em>', 'An identity shaped by science, <em>strengthened by values.</em>', 'هوية يصوغها العلم <em>وتعززها القيم.</em>', 'Un’identità plasmata dalla scienza, <em>rafforzata dai valori.</em>', 'Идентичность, сформированная наукой <em>и укреплённая ценностями.</em>', 'Una identidad forjada por la ciencia, <em>fortalecida por los valores.</em>', 'Une identité façonnée par la science, <em>renforcée par des valeurs.</em>')
_k('k32_v1', 'İnsan Odaklılık', 'Human-Centred Approach', 'التركيز على الإنسان', 'Centralità della persona', 'Ориентация на человека', 'Enfoque en las personas', 'L’humain au centre')
_k('k32_v2', 'Bilimsel Derinlik', 'Scientific Depth', 'العمق العلمي', 'Profondità scientifica', 'Научная глубина', 'Profundidad científica', 'Profondeur scientifique')
_k('k32_v3', 'Yenilikçilik ve Öncülük', 'Innovation and Leadership', 'الابتكار والريادة', 'Innovazione e leadership', 'Инновации и лидерство', 'Innovación y liderazgo', 'Innovation et leadership')
_k('k32_v4', 'Küresel İş Birliği', 'Global Collaboration', 'التعاون العالمي', 'Collaborazione globale', 'Глобальное сотрудничество', 'Colaboración global', 'Collaboration mondiale')
_k('k32_v5', 'Çok Disiplinli Yaklaşım', 'Multidisciplinary Approach', 'نهج متعدد التخصصات', 'Approccio multidisciplinare', 'Междисциплинарный подход', 'Enfoque multidisciplinar', 'Approche pluridisciplinaire')
_V32 = ('<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
        '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/>',
        '<path d="M12 3l2.2 6.8L21 12l-6.8 2.2L12 21l-2.2-6.8L3 12l6.8-2.2z"/>',
        '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
        '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>')


# ---- madde 6: Kurumsal 5 kartın açıklamaları (müşteri metni)
_k('k31_f1p', 'GMP standartlarına uygun hücresel ürünler', 'Cellular products compliant with GMP standards', 'منتجات خلوية مطابقة لمعايير GMP', 'Prodotti cellulari conformi agli standard GMP', 'Клеточные продукты, соответствующие стандартам GMP', 'Productos celulares conformes a los estándares GMP', 'Produits cellulaires conformes aux normes GMP')
_k('k31_f2p', 'AB mevzuatına uygun, CE işaretli tıbbi cihazlar', 'CE-marked medical devices compliant with EU regulations', 'أجهزة طبية تحمل علامة CE ومطابقة لتشريعات الاتحاد الأوروبي', 'Dispositivi medici con marcatura CE conformi alla normativa UE', 'Медицинские изделия с маркировкой CE, соответствующие законодательству ЕС', 'Productos sanitarios con marcado CE conformes a la normativa de la UE', 'Dispositifs médicaux marqués CE, conformes à la réglementation de l’UE')
_k('k31_f3p', 'Ruhsatlandırma ve ÜTS kayıt süreçlerinde profesyonel yönetim', 'Professional management of licensing and ÜTS registration', 'إدارة احترافية لإجراءات الترخيص والتسجيل في ÜTS', 'Gestione professionale di autorizzazioni e registrazione ÜTS', 'Профессиональное ведение лицензирования и регистрации в ÜTS', 'Gestión profesional de licencias y registro en ÜTS', 'Gestion professionnelle des autorisations et de l’enregistrement ÜTS')
_k('k31_f4p', 'Bilimsel eğitim, uygulama ve klinik saha desteği', 'Scientific training, application and on-site clinical support', 'تدريب علمي وتطبيقي ودعم سريري ميداني', 'Formazione scientifica e applicativa, supporto clinico sul campo', 'Научное обучение, обучение применению и клиническая поддержка на местах', 'Formación científica y práctica, apoyo clínico sobre el terreno', 'Formation scientifique et pratique, accompagnement clinique sur le terrain')
_k('k31_f5p', 'Kontrollü lojistik ve ürüne özgü soğuk zincir güvencesi', 'Controlled logistics and product-specific cold-chain assurance', 'خدمات لوجستية مضبوطة وضمان سلسلة تبريد خاصة بكل منتج', 'Logistica controllata e catena del freddo specifica per ogni prodotto', 'Контролируемая логистика и холодовая цепь с учётом требований продукта', 'Logística controlada y cadena de frío específica para cada producto', 'Logistique maîtrisée et chaîne du froid adaptée à chaque produit')


# ---- madde 7: süreç adımları açıklamaları (başlıklar Revize 31'de)
_k('hk_s1p', 'Bilimsel kanıt, klinik ihtiyaç ve uluslararası kalite kriterleri doğrultusunda ürün ve iş ortaklarımızı belirliyoruz.', 'We select our products and partners on the basis of scientific evidence, clinical need and international quality criteria.', 'نختار منتجاتنا وشركاءنا وفقًا للأدلة العلمية والاحتياجات السريرية ومعايير الجودة الدولية.', 'Selezioniamo prodotti e partner in base a evidenze scientifiche, esigenze cliniche e criteri di qualità internazionali.', 'Мы выбираем продукты и партнёров с учётом научных данных, клинических потребностей и международных критериев качества.', 'Seleccionamos nuestros productos y socios según la evidencia científica, la necesidad clínica y los criterios internacionales de calidad.', 'Nous choisissons nos produits et nos partenaires selon les preuves scientifiques, les besoins cliniques et les critères de qualité internationaux.')
_k('hk_s2p', 'Ürünlerin ruhsat, CE uygunluğu ve ÜTS kayıt süreçlerini yönetiyoruz.', 'We manage licensing, CE conformity and ÜTS registration for our products.', 'ندير إجراءات الترخيص ومطابقة CE والتسجيل في ÜTS لمنتجاتنا.', 'Gestiamo autorizzazioni, conformità CE e registrazione ÜTS dei prodotti.', 'Мы ведём процессы регистрации, подтверждения соответствия CE и внесения продуктов в ÜTS.', 'Gestionamos las licencias, la conformidad CE y el registro en ÜTS de los productos.', 'Nous gérons les autorisations, la conformité CE et l’enregistrement ÜTS des produits.')
_k('hk_s3p', 'Medikal ürün eğitimleri ve klinik uygulama desteği sunuyoruz.', 'We provide medical product training and clinical application support.', 'نقدم تدريبًا على المنتجات الطبية ودعمًا للتطبيق السريري.', 'Offriamo formazione sui prodotti medicali e supporto all’applicazione clinica.', 'Мы проводим обучение по медицинским продуктам и оказываем поддержку в клиническом применении.', 'Ofrecemos formación en productos médicos y apoyo en la aplicación clínica.', 'Nous proposons des formations sur les produits médicaux et un accompagnement à l’application clinique.')
_k('hk_s4p', 'Ürüne özgü taşıma koşulları ile güvenli ve zamanında teslimat sağlıyoruz.', 'We ensure safe, on-time delivery under product-specific transport conditions.', 'نضمن تسليمًا آمنًا وفي الوقت المحدد وفق ظروف نقل خاصة بكل منتج.', 'Garantiamo consegne sicure e puntuali con condizioni di trasporto specifiche per ogni prodotto.', 'Мы обеспечиваем безопасную и своевременную доставку в условиях транспортировки, подходящих для каждого продукта.', 'Garantizamos entregas seguras y puntuales con condiciones de transporte específicas para cada producto.', 'Nous assurons une livraison sûre et ponctuelle dans des conditions de transport adaptées à chaque produit.')


# madde 8: Kaliteye Bağlılık — 3 kart (GMP · CE · ÜTS), belge yok; ana sayfa bandı da aynı anahtarlar
_k('k31_c2', 'Avrupa Mevzuatına Uygunluk', 'Compliance with European Regulations', 'المطابقة للتشريعات الأوروبية', 'Conformità alla normativa europea', 'Соответствие европейскому законодательству', 'Conformidad con la normativa europea', 'Conformité à la réglementation européenne')
_k('k31_c2p', 'CE işaretli tıbbi cihazlar.', 'CE-marked medical devices.', 'أجهزة طبية تحمل علامة CE.', 'Dispositivi medici con marcatura CE.', 'Медицинские изделия с маркировкой CE.', 'Productos sanitarios con marcado CE.', 'Dispositifs médicaux marqués CE.')
_k('k31_c3p', 'Ürün kaydı ve izlenebilirlik.', 'Product registration and traceability.', 'تسجيل المنتجات وإمكانية تتبعها.', 'Registrazione e tracciabilità dei prodotti.', 'Регистрация продукции и прослеживаемость.', 'Registro y trazabilidad de los productos.', 'Enregistrement et traçabilité des produits.')


# madde 9: SSS — Eğitim ve klinik destek cevabı
_k('k12_a4',
   'Evet. İntrafarma olarak sağlık profesyonellerine, bayi ağımıza ve çalışanlarımıza yönelik kapsamlı medikal eğitimler, bilimsel bilgilendirmeler ve uzmanlık odaklı eğitim programları düzenliyoruz. Hekimlerimize sunduğumuz klinik uygulama desteğiyle bilimsel bilgi ve saha deneyimini bir araya getiriyor, sürekli gelişimi kurumsal yaklaşımımızın temelinde konumlandırıyoruz.',
   'Yes. At Intrafarma, we organise comprehensive medical training, scientific briefings and specialised education programmes for healthcare professionals, our distributor network and our employees. Through the clinical application support we offer physicians, we bring scientific knowledge and field experience together, placing continuous development at the heart of our corporate approach.',
   'نعم. في إنترافارما ننظّم برامج تدريب طبي شاملة وجلسات توعية علمية وبرامج تعليمية متخصصة لأخصائيي الرعاية الصحية وشبكة موزّعينا وموظفينا. ومن خلال دعم التطبيق السريري الذي نقدّمه للأطباء نجمع بين المعرفة العلمية والخبرة الميدانية، ونضع التطوير المستمر في صميم نهجنا المؤسسي.',
   'Sì. In Intrafarma organizziamo formazione medica completa, aggiornamenti scientifici e programmi formativi specialistici per professionisti sanitari, la nostra rete di distributori e i nostri dipendenti. Con il supporto all’applicazione clinica che offriamo ai medici uniamo conoscenza scientifica ed esperienza sul campo, ponendo lo sviluppo continuo alla base del nostro approccio aziendale.',
   'Да. Intrafarma проводит комплексное медицинское обучение, научные информационные мероприятия и специализированные образовательные программы для медицинских специалистов, нашей дистрибьюторской сети и сотрудников. Благодаря поддержке клинического применения, которую мы оказываем врачам, мы объединяем научные знания и практический опыт, ставя непрерывное развитие в основу нашего корпоративного подхода.',
   'Sí. En Intrafarma organizamos formación médica integral, sesiones de información científica y programas formativos especializados para profesionales sanitarios, nuestra red de distribuidores y nuestros empleados. Con el apoyo a la aplicación clínica que ofrecemos a los médicos, unimos el conocimiento científico y la experiencia práctica, situando el desarrollo continuo en la base de nuestro enfoque corporativo.',
   'Oui. Chez Intrafarma, nous organisons des formations médicales complètes, des sessions d’information scientifique et des programmes de formation spécialisés pour les professionnels de santé, notre réseau de distributeurs et nos collaborateurs. Grâce au soutien à l’application clinique que nous offrons aux médecins, nous réunissons connaissances scientifiques et expérience de terrain, en plaçant le développement continu au cœur de notre approche d’entreprise.')


def revize32(h):
    # madde 1: üst menü — müşteri seçimi P1 (Ferah) + ana sayfada B (düz beyaz şerit, silinme yok, 1 px alt çizgi).
    # Logo her zaman renkli; menü slayta göre renk değiştirmez; videolar --hdr'nin hemen altından başlar (mevcut kural).
    h = _css32(h, '''
/* ===== Revize 32 madde 1: üst menü beyaz (P1 Ferah + B) ===== */
@media (min-width:1101px){html:root{--hdr:84px}}
html body .site-top,html body .site-top.scrolled{background:#fff!important;box-shadow:0 1px 0 rgba(18,54,95,.10)!important}
html body .site-top.scrolled{box-shadow:0 1px 0 rgba(18,54,95,.08),0 8px 24px rgba(18,54,95,.06)!important}
html body .site.nav-open .site-top::before{background:#fff!important;border-bottom-color:rgba(18,54,95,.10)!important}
/* logo: sekme yok, şeridin dikey ortasında, 1 px yukarı */
html body .site-top>.logo-a,html body .site-top.scrolled>.logo-a{align-self:center!important;height:auto!important;padding:0!important;background:transparent!important;border-radius:0!important;box-shadow:none!important}
html body .site-top>.logo-a .logo{height:32px!important;transform:translateY(-1px)}
html body .site-top.scrolled>.logo-a .logo{height:28px!important}
@media (max-width:1100px){html body .site-top>.logo-a .logo{height:28px!important}}
/* yazılar ve düğmeler lacivert */
html body .site-top .pub-nav .nv-t,html body .site-top .pub-nav>a.nv-a,html body .site-top .nv-tg{color:#12365F!important}
html body .site-top .pub-nav .nv-t:hover,html body .site-top .nv:hover>.nv-t,html body .site-top .nv.open>.nv-t,html body .site-top .nv:focus-within>.nv-t,html body .site-top .nv-tg:hover,html body .site-top .nv.open>.nv-tg{color:var(--k-a)!important}
html body .site-top .nv.cur .nv-t{box-shadow:inset 0 -2px 0 var(--k-aq)!important}
html body .site-top .lsw-cur,html body .site-top .nv-srch,html body .site-top .nv-burger{background:transparent!important;border-color:rgba(18,54,95,.25)!important;color:#12365F!important}
html body .site-top .lsw.open .lsw-cur,html body .site-top .lsw-cur:hover,html body .site-top .nv-srch:hover,html body .site-top .nv-srch:focus-visible,html body .site-top .nv-burger:hover{background:var(--k-ice)!important;border-color:rgba(18,54,95,.35)!important;color:#12365F!important}
html body .site.nav-open .site-top .nv-burger{background:#12365F!important;border-color:#12365F!important;color:#fff!important}
html body .site-top>.hcp,html body .site-top .hcp.lg{background:#12365F!important;color:#fff!important;border:1px solid #12365F!important;box-shadow:none!important}
html body .site-top>.hcp::before{display:none!important}
html body .site-top>.hcp:hover,html body .site-top>.hcp:focus-visible{background:var(--k-a)!important;border-color:var(--k-a)!important;color:#fff!important}
html body .site-top .pub-nav>a.nv-ct{color:#12365F!important;border-color:rgba(18,54,95,.3)!important}
html body .site-top .pub-nav>a.nv-ct:hover,html body .site-top .pub-nav>a.nv-ct.cur{background:#12365F!important;border-color:#12365F!important;color:#fff!important}
''')
    # madde 3: Biz Kimiz — tek paragraf; yer tutucu not kalkar
    h = _r32('<p class="k12-p" data-t="hk_pos_p"></p><p class="k12-p2" data-t="k12_biz_p2"></p>', '<p class="k12-p" data-t="hk_pos_p"></p>', h)
    # madde 4: Vizyon / Misyon — 2 sekme; her bölmede küçük etiket, kısa başlık, metin; Kalite Politikası sekmesi kalkar
    h = _r32('<button type="button" role="tab" id="k16t3" aria-controls="k16p3" aria-selected="false" tabindex="-1" data-t="k16_t3"></button>', '', h)
    h = _r32('<h3 data-t="hk_vz"></h3><p data-t="hk_vzp"></p>', '<p class="k32-pe" data-t="hk_vz"></p><h3 data-t="k32_vz_t"></h3><p data-t="hk_vzp"></p>', h)
    h = _r32('<h3 data-t="hk_ms"></h3><p data-t="hk_msp"></p>', '<p class="k32-pe" data-t="hk_ms"></p><h3 data-t="k32_ms_t"></h3><p data-t="hk_msp"></p>', h)
    h = _r32('<div class="k16-pane" role="tabpanel" id="k16p3" aria-labelledby="k16t3" hidden><h3 data-t="nv_kal"></h3><p data-t="k12_kalp"></p><a class="k12-lnk" href="#kalite"><span data-t="k16_cert"></span> →</a></div>', '', h)
    # sitedeki diğer "Kalite Politikamız" bağlantıları: Kurumsal sayfadaki Kalite bandına, yeni adla
    h = _r32('<a class="mg-l" href="hakkimizda.html#kalite" data-t="nv_kal"></a>', '<a class="mg-l" href="hakkimizda.html#kalite" data-t="k32_kal_l"></a>', h)
    h = _r32('<a class="k13-ql-b" href="hakkimizda.html#kalite"><span data-t="ql_cta"></span> →</a>', '<a class="k13-ql-b" href="hakkimizda.html#kalite"><span data-t="k32_kal_l"></span> →</a>', h)
    h = _css32(h, '''
/* Revize 32 madde 4: Vizyon / Misyon bölmesi */
#vHakkimizda .k16-pane .k32-pe{margin:0 0 6px;font:600 12px/1.3 var(--f-b);letter-spacing:.12em;text-transform:uppercase;color:var(--k-t2)}
#vHakkimizda .k16-pane h3{margin-top:0}
''')
    # madde 5: Değerlerimiz — eski 4 ilke kalkar; 5 kart: ikon + başlık, eşit yükseklik; masaüstü 5 sütun, mobilde 2 sütun
    i = h.index('<div class="k12-val-g">')
    j = h.index('</div></div></section>', i)
    if h.count('<div class="k12-val-g">') != 1 or 'data-t="hk_v4p"' not in h[i:j]:
        raise SystemExit('REVİZE 32: Değerler bloğu beklenen yerde değil')
    h = h[:i] + '<div class="k12-val-g k32-val5">' + ''.join(
        '<article class="k12-v"><span class="k12-vi"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></span><h3 data-t="k32_v%d"></h3></article>' % (_V32[n - 1], n)
        for n in range(1, 6)) + h[j:]  # h[j:] Değerler ızgarasının kendi kapanışıyla başlar
    h = _css32(h, '''
/* Revize 32 madde 5: Değerlerimiz, 5 kart (ikon + başlık) */
html body #vHakkimizda .k12-val-g.k32-val5{display:grid!important;grid-template-columns:repeat(5,minmax(0,1fr))!important;gap:18px!important;align-items:stretch}
html body #vHakkimizda .k32-val5 .k12-v{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center!important;padding:26px 16px!important;min-height:150px}
html body #vHakkimizda .k32-val5 .k12-v h3{margin:0!important;font-size:17px!important;line-height:1.3}
@media (max-width:1100px){html body #vHakkimizda .k12-val-g.k32-val5{grid-template-columns:repeat(3,minmax(0,1fr))!important}}
@media (max-width:760px){
 html body #vHakkimizda .k12-val-g.k32-val5{grid-template-columns:1fr 1fr!important;gap:10px!important}
 html body #vHakkimizda .k32-val5 .k12-v{padding:18px 12px!important;min-height:128px;align-items:center!important;text-align:center!important}
 html body #vHakkimizda .k32-val5 .k12-vi{margin:0 auto 10px!important}
 html body #vHakkimizda .k32-val5 .k12-v:last-child{grid-column:1/-1}
 html body #vHakkimizda .k32-val5 .k12-v h3{font-size:15px!important}}
''')
    # madde 8: ana sayfa #kalite-belgeler — 4 daire (ISO + "yakında" + CMS belge görseli) yerine Kurumsal ile aynı 3 kart; metin de Kurumsal ile aynı
    i = h.index('<div class="k13-ql-g" id="qlG">'); j = h.index('</div></div></section>', i)
    h = h[:i] + '<div class="k13-ql-g k32-ql" id="qlG">' + ''.join(
        '<div class="k32-qc"><span class="k32-qr">%s</span><span class="k32-qx"><b data-t="k31_c%d"></b><small data-t="k31_c%dp"></small></span></div>' % (b, n, n)
        for n, b in ((1, 'GMP'), (2, 'CE'), (3, 'ÜTS'))) + h[j:]
    h = _r32('<p class="k13-ql-p" data-t="ql_p"></p>', '<p class="k13-ql-p" data-t="k12_cert_p"></p>', h)
    h = _css32(h, '''
/* Revize 32 madde 8: ana sayfa kalite bandı — 3 kart, belge yok */
html body #vHome #qlG.k32-ql{display:flex!important;flex-direction:column!important;gap:12px!important;grid-template-columns:none!important;flex:1 1 440px;max-width:560px!important}
html body #vHome .k32-qc{display:flex;align-items:center;gap:16px;padding:14px 18px;border:1px solid rgba(143,220,224,.35);border-radius:14px;background:rgba(255,255,255,.04)}
html body #vHome .k32-qr{flex:0 0 64px;height:44px;display:flex;align-items:center;justify-content:center;border:1.5px solid rgba(143,220,224,.55);border-radius:999px;font:700 15px/1 var(--f-b);color:#fff}
html body #vHome .k32-qx{display:flex;flex-direction:column;gap:3px;min-width:0}
html body #vHome .k32-qx b{font:600 16px/1.3 var(--f-b);color:#fff}
html body #vHome .k32-qx small{font-size:14px;line-height:1.45;color:#CFE0F2}
@media (max-width:900px){html body #vHome #qlG.k32-ql{max-width:none!important;width:100%!important}}
''')
    # madde 10: ana sayfa danışman hekim özeti — ilk kart Bilimsel Platform'daki hekim kartıyla aynı veri (k31_dr_*, aynı foto); "ÖRNEKTİR" ve "Prof. Dr. Ad Soyad" kalkar, diğerleri "Yakında"
    h = _r32("""g.innerHTML=Array.from({length:N},(_,j)=>{const i=j+1,ph=(Array.isArray(O.kurul)&&O.kurul[j]||{}).img;return '<figure data-rv="up" style="--i:'+j+'"><div class="mk-av a'+i+(ph?' has-img':'')+'">'+(ph?'<img src="'+esc2(ph)+'" alt="" loading="lazy" decoding="async">':AV)+(ON?'<em class="ornek" data-t="ornek">'+esc2(tr('ornek'))+'</em>':'')+'</div><figcaption><b data-t="bk'+i+'_n">'+esc2(tr('bk'+i+'_n'))+'</b><span data-t="bk'+i+'_r">'+esc2(tr('bk'+i+'_r'))+'</span></figcaption></figure>';}).join('');""",
             """g.innerHTML=Array.from({length:Math.max(N,1)},(_,j)=>{const i=j+1;return j===0?'<figure class="dr32" data-rv="up" style="--i:0"><div class="mk-av a1 has-img"><img src="'+(window.IF_BASE||'')+'media/hekim/benedetto-pinto.webp" alt="" width="200" height="200" loading="lazy" decoding="async"></div><figcaption><b data-t="k31_dr_n">'+esc2(tr('k31_dr_n'))+'</b><span data-t="k31_dr_r">'+esc2(tr('k31_dr_r'))+'</span></figcaption></figure>':'<figure class="kr32-s" data-rv="up" aria-hidden="true" style="--i:'+j+'"><div class="mk-av a'+i+'">'+AV+'</div><figcaption><b data-t="soon_t">'+esc2(tr('soon_t'))+'</b></figcaption></figure>';}).join('');""", h)
    h = _css32(h, '''
/* Revize 32 madde 10: ana sayfa danışman hekim kartı */
html body #krG .dr32 .mk-av img{display:block;width:100%;height:100%;object-fit:cover}
html body #krG .kr32-s figcaption b{color:#8AA6C4!important;font-weight:600!important}
''')
    # metinler: Revize 31'den sonra, 7 dil
    by_lang = {l: {k: v[l] for k, v in K32.items()} for l in L32}
    h = _r32('const IF=window.IF=', 'for(const [l,o] of Object.entries(%s))Object.assign(T[l]=T[l]||{},o);\nconst IF=window.IF=' % _j32.dumps(by_lang, ensure_ascii=False), h)
    return h
