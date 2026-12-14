# -*- coding: utf-8 -*-
"""Revize 31 (14.12.2026): müşteri metinleri ve danışman hekim — docs/revize-31-musteri-metinleri.md,
iş sırası docs/KOMUT-revize-30-31.md. Birebir eşleşme; eşleşmezse durur.
Metinler 7 dilde K31 sözlüğünde; çeviriler docs/revize-31-ceviriler.md'de müşteri kontrolü için listelenir."""
import json as _j31


def _r31(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 31: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css31(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


L31 = ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')
K31 = {}


def _k(key, *vals):
    if len(vals) != len(L31):
        raise SystemExit('REVİZE 31: %s için 7 dil gerekli' % key)
    K31[key] = dict(zip(L31, vals))


# ---- madde 1: ana sayfa klinik alan şeridi (yalnız ana sayfa; Klinik Alanlar sayfasının ua_p metni aynı kalır)
_k('k13_ua_h',
   'Farklı Uzmanlıklar,<br><em>Özgün Yaklaşımlar.</em>',
   'Different Specialties,<br><em>Distinctive Approaches.</em>',
   'تخصصات مختلفة،<br><em>مقاربات متميزة.</em>',
   'Specialità diverse,<br><em>approcci originali.</em>',
   'Разные специальности,<br><em>особые подходы.</em>',
   'Especialidades diferentes,<br><em>enfoques propios.</em>',
   'Des spécialités différentes,<br><em>des approches singulières.</em>')
_k('k31_ua_p',
   'Kas-iskelet sistemi sağlığından üreme sağlığına uzanan geniş bir klinik yelpazede yenilikçi çözümler.',
   'Innovative solutions across a broad clinical spectrum, from musculoskeletal health to reproductive health.',
   'حلول مبتكرة في طيف سريري واسع يمتد من صحة الجهاز العضلي الهيكلي إلى الصحة الإنجابية.',
   'Soluzioni innovative in un ampio spettro clinico, dalla salute muscolo-scheletrica alla salute riproduttiva.',
   'Инновационные решения в широком клиническом спектре — от здоровья опорно-двигательного аппарата до репродуктивного здоровья.',
   'Soluciones innovadoras en un amplio espectro clínico, desde la salud musculoesquelética hasta la salud reproductiva.',
   'Des solutions innovantes sur un large spectre clinique, de la santé musculosquelettique à la santé reproductive.')


# ---- madde 2: alt bilgi marka cümlesi (madde 3'te Kurumsal başlığı da aynı cümle)
_k('ft_tag',
   'Bilimsel Güç. Küresel Vizyon.',
   'Scientific Strength. Global Vision.',
   'قوة علمية. رؤية عالمية.',
   'Forza scientifica. Visione globale.',
   'Научная сила. Глобальное видение.',
   'Fuerza científica. Visión global.',
   'Force scientifique. Vision globale.')

# ---- madde 3: Kurumsal sayfa başlığı ve "Biz Kimiz" başlığı (gövde metinleri müşteriden gelince)
_k('k12_h',
   'Bilimsel Güç.<br><em>Küresel Vizyon.</em>',
   'Scientific Strength.<br><em>Global Vision.</em>',
   'قوة علمية.<br><em>رؤية عالمية.</em>',
   'Forza scientifica.<br><em>Visione globale.</em>',
   'Научная сила.<br><em>Глобальное видение.</em>',
   'Fuerza científica.<br><em>Visión global.</em>',
   'Force scientifique.<br><em>Vision globale.</em>')
_k('k12_biz_h',
   'Bilimi, Teknolojiyi ve Üretimi Buluşturan<br><em>Güvenilir Bir Köprü</em>',
   'A Trusted Bridge<br><em>between Science, Technology and Manufacturing</em>',
   'جسر موثوق<br><em>يجمع بين العلم والتكنولوجيا والتصنيع</em>',
   'Un ponte affidabile<br><em>tra scienza, tecnologia e produzione</em>',
   'Надёжный мост<br><em>между наукой, технологиями и производством</em>',
   'Un puente de confianza<br><em>entre ciencia, tecnología y fabricación</em>',
   'Un pont de confiance<br><em>entre science, technologie et production</em>')


# ---- madde 6: Kurumsal 5'li kart. Açıklamalar: mevcut onaylı kısa metinler; "Avrupa Mevzuatına Uygunluk" açıklaması müşteriden bekleniyor
_P31 = '[Açıklama Intrafarma onayıyla eklenecek.]'
_k('k31_f1', 'GMP Üretim Standartları', 'GMP Manufacturing Standards', 'معايير التصنيع وفق GMP', 'Standard produttivi GMP', 'Производственные стандарты GMP', 'Estándares de fabricación GMP', 'Normes de fabrication GMP')
_k('k31_f1p', 'GMP koşullarında üreten ortak laboratuvarlar.', 'Partner laboratories manufacturing under GMP conditions.', 'مختبرات شريكة تُصنّع وفق شروط GMP.', 'Laboratori partner che producono in condizioni GMP.', 'Партнёрские лаборатории, работающие по стандартам GMP.', 'Laboratorios asociados que fabrican en condiciones GMP.', 'Des laboratoires partenaires produisant dans des conditions GMP.')
_k('k31_f2', 'Avrupa Mevzuatına Uygunluk', 'Compliance with European Regulations', 'الامتثال للتشريعات الأوروبية', 'Conformità alla normativa europea', 'Соответствие европейскому законодательству', 'Conformidad con la normativa europea', 'Conformité à la réglementation européenne')
_k('k31_f2p', *([_P31] * 7))
_k('k31_f3', 'Regülasyon ve Mevzuat Uyumu', 'Regulatory and Legislative Compliance', 'الامتثال التنظيمي والتشريعي', 'Conformità regolatoria e normativa', 'Регуляторное и нормативное соответствие', 'Cumplimiento regulatorio y normativo', 'Conformité réglementaire et légale')
_k('k31_f3p', 'Ruhsat, CE ve ÜTS süreçleri bizde.', 'We handle licensing, CE marking and ÜTS registration.', 'نتولى إجراءات الترخيص وعلامة CE والتسجيل في ÜTS.', 'Gestiamo autorizzazioni, marcatura CE e registrazione ÜTS.', 'Мы ведём регистрацию, маркировку CE и внесение в ÜTS.', 'Gestionamos licencias, marcado CE y registro en ÜTS.', 'Nous gérons les autorisations, le marquage CE et l’enregistrement ÜTS.')
_k('k31_f4', 'Eğitim ve Klinik Destek', 'Training and Clinical Support', 'التدريب والدعم السريري', 'Formazione e supporto clinico', 'Обучение и клиническая поддержка', 'Formación y apoyo clínico', 'Formation et accompagnement clinique')
_k('k31_f4p', 'Uygulama eğitimi ve sahada klinik destek.', 'Application training and on-site clinical support.', 'تدريب على التطبيق ودعم سريري ميداني.', 'Formazione applicativa e supporto clinico sul campo.', 'Обучение применению и клиническая поддержка на месте.', 'Formación en la aplicación y apoyo clínico in situ.', 'Formation à l’application et accompagnement clinique sur le terrain.')
_k('k31_f5', 'Güvenilir Tedarik Zinciri', 'Reliable Supply Chain', 'سلسلة توريد موثوقة', 'Catena di fornitura affidabile', 'Надёжная цепочка поставок', 'Cadena de suministro fiable', 'Chaîne d’approvisionnement fiable')
_k('k31_f5p', 'Soğuk zincirle zamanında teslim.', 'On-time delivery with cold chain.', 'تسليم في الوقت المحدد عبر سلسلة التبريد.', 'Consegna puntuale con catena del freddo.', 'Своевременная доставка с соблюдением холодовой цепи.', 'Entrega puntual con cadena de frío.', 'Livraison dans les délais, en chaîne du froid.')
_I31 = {  # sitedeki mevcut ikonlar
    'f': '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/>',
    's': '<path d="M12 3l7 3v6c0 4-3 7-7 9-4-2-7-5-7-9V6zM9 12l2 2 4-4"/>',
    'e': '<path d="M12 3v18M5 7h14M5 7l-3 6a3 3 0 0 0 6 0zM19 7l-3 6a3 3 0 0 0 6 0z"/>',
    'c': '<path d="M3 8l9-4 9 4-9 4zM7 10v5c3 2 7 2 10 0v-5"/>',
    't': '<path d="M3 7h11v9H3zM14 10h4l3 3v3h-7M7 19a2 2 0 1 0 0-.1M17 19a2 2 0 1 0 0-.1"/>'}


# ---- madde 7: süreç adımları 01–04 başlıkları (açıklamalar mevcut metin; müşterinin metinleri gelince değişir)
_k('hk_s1', 'Doğru Ürün, Güvenilir İş Ortağı Seçimi', 'Choosing the Right Product and a Reliable Partner', 'اختيار المنتج المناسب والشريك الموثوق', 'Scelta del prodotto giusto e di un partner affidabile', 'Выбор правильного продукта и надёжного партнёра', 'Selección del producto adecuado y de un socio fiable', 'Choix du bon produit et d’un partenaire fiable')
_k('hk_s2', 'Ruhsatlandırma ve Ürün Kayıtları', 'Licensing and Product Registration', 'الترخيص وتسجيل المنتجات', 'Autorizzazioni e registrazione dei prodotti', 'Лицензирование и регистрация продуктов', 'Licencias y registro de productos', 'Autorisations et enregistrement des produits')
_k('hk_s3', 'Klinik Uzmanlık ve Eğitim', 'Clinical Expertise and Training', 'الخبرة السريرية والتدريب', 'Competenza clinica e formazione', 'Клиническая экспертиза и обучение', 'Experiencia clínica y formación', 'Expertise clinique et formation')
_k('hk_s4', 'Tedarik ve Lojistik Güvencesi', 'Supply and Logistics Assurance', 'ضمان التوريد والخدمات اللوجستية', 'Garanzia di fornitura e logistica', 'Гарантия поставок и логистики', 'Garantía de suministro y logística', 'Garantie d’approvisionnement et de logistique')


# ---- madde 8: belgeler bandı (GMP · CE · ÜTS); CE ve ÜTS açıklamaları müşteriden bekleniyor
_k('k12_e_cert', 'Sertifikalar ve belgeler', 'Certificates and documents', 'الشهادات والوثائق', 'Certificati e documenti', 'Сертификаты и документы', 'Certificados y documentos', 'Certificats et documents')
_k('k12_cert_h', 'Kaliteye Bağlılık,<br><em>Size Bağlılık</em>', 'Committed to Quality,<br><em>Committed to You</em>', 'التزام بالجودة،<br><em>والتزام تجاهكم</em>', 'Impegno per la qualità,<br><em>impegno per voi</em>', 'Верность качеству,<br><em>верность вам</em>', 'Compromiso con la calidad,<br><em>compromiso con usted</em>', 'Engagés pour la qualité,<br><em>engagés pour vous</em>')
_k('k12_cert_p',
   'Uluslararası kalite standartlarını, ürün güvenliğini, izlenebilirliği ve mevzuata uygunluğu tüm süreçlerimizin merkezine alıyoruz.',
   'We place international quality standards, product safety, traceability and regulatory compliance at the heart of all our processes.',
   'نضع معايير الجودة الدولية وسلامة المنتجات وإمكانية التتبع والامتثال للتشريعات في صميم جميع عملياتنا.',
   'Mettiamo gli standard di qualità internazionali, la sicurezza dei prodotti, la tracciabilità e la conformità normativa al centro di tutti i nostri processi.',
   'Международные стандарты качества, безопасность продукции, прослеживаемость и соответствие законодательству — в центре всех наших процессов.',
   'Situamos los estándares internacionales de calidad, la seguridad de los productos, la trazabilidad y el cumplimiento normativo en el centro de todos nuestros procesos.',
   'Nous plaçons les normes de qualité internationales, la sécurité des produits, la traçabilité et la conformité réglementaire au cœur de tous nos processus.')
_k('k31_c1', 'İyi Üretim Uygulamaları', 'Good Manufacturing Practice', 'ممارسات التصنيع الجيدة', 'Buone pratiche di fabbricazione', 'Надлежащая производственная практика', 'Buenas prácticas de fabricación', 'Bonnes pratiques de fabrication')
_k('k31_c1p', 'GMP koşullarında hücresel üretim.', 'Cellular manufacturing under GMP conditions.', 'تصنيع خلوي وفق شروط GMP.', 'Produzione cellulare in condizioni GMP.', 'Клеточное производство по стандартам GMP.', 'Producción celular en condiciones GMP.', 'Production cellulaire dans des conditions GMP.')
_k('k31_c2', 'Avrupa Uygunluk İşareti', 'European Conformity Marking', 'علامة المطابقة الأوروبية', 'Marcatura di conformità europea', 'Европейский знак соответствия', 'Marcado de conformidad europea', 'Marquage de conformité européenne')
_k('k31_c2p', *([_P31] * 7))
_k('k31_c3', 'Ürün Takip Sistemi', 'Product Tracking System', 'نظام تتبع المنتجات', 'Sistema di tracciabilità dei prodotti', 'Система отслеживания продукции', 'Sistema de seguimiento de productos', 'Système de suivi des produits')
_k('k31_c3p', *([_P31] * 7))


# ---- madde 9: Kurumsal SSS — "Intrafarma üretici mi?" ve "ÜTS kaydı var mı?" kalkar; "Eğitim…" cevabı müşteriden bekleniyor
_k('k12_q2', 'Ürünleri kimler kullanabilir?', 'Who can use the products?', 'من يمكنه استخدام المنتجات؟', 'Chi può utilizzare i prodotti?', 'Кто может использовать продукты?', '¿Quién puede utilizar los productos?', 'Qui peut utiliser les produits ?')
_k('k12_a2',
   'Ürünlerimiz ilgili uzmanlık alanındaki yetkili sağlık profesyonellerine yöneliktir. Bilimsel ve teknik içeriklere Pro alanından erişilebilir.',
   'Our products are intended for authorised healthcare professionals in the relevant specialty. Scientific and technical content is available in the Pro area.',
   'منتجاتنا مخصصة لأخصائيي الرعاية الصحية المعتمدين في مجال التخصص المعني. يمكن الوصول إلى المحتوى العلمي والتقني من منطقة Pro.',
   'I nostri prodotti sono destinati ai professionisti sanitari autorizzati della specialità di riferimento. I contenuti scientifici e tecnici sono disponibili nell’area Pro.',
   'Наша продукция предназначена для уполномоченных специалистов здравоохранения соответствующего профиля. Научные и технические материалы доступны в разделе Pro.',
   'Nuestros productos están dirigidos a profesionales sanitarios autorizados de la especialidad correspondiente. El contenido científico y técnico está disponible en el área Pro.',
   'Nos produits sont destinés aux professionnels de santé habilités de la spécialité concernée. Les contenus scientifiques et techniques sont accessibles depuis l’espace Pro.')
_k('k12_q4', 'Eğitim ve klinik destek veriyor musunuz?', 'Do you provide training and clinical support?', 'هل تقدمون التدريب والدعم السريري؟', 'Offrite formazione e supporto clinico?', 'Проводите ли вы обучение и клиническую поддержку?', '¿Ofrecen formación y apoyo clínico?', 'Proposez-vous des formations et un accompagnement clinique ?')


# ---- madde 10: Bilimsel Platform, ilk danışman hekim kartı. Yalnız ad, unvan ve uzmanlık satırı; CV'deki kişisel/iletişim bilgisi yok
_DR = 'Prof. Ph. MD. Dr. Benedetto Pinto'
_k('k31_dr_n', *([_DR] * 7))
_k('k31_dr_r', 'Ortopedi ve Travmatoloji Cerrahı · Danışman Hekim', 'Orthopaedic and Trauma Surgeon · Consultant Physician', 'جرّاح العظام والرضوض · طبيب استشاري', 'Chirurgo ortopedico e traumatologo · Medico consulente', 'Хирург-ортопед и травматолог · Врач-консультант', 'Cirujano ortopédico y traumatólogo · Médico consultor', 'Chirurgien orthopédiste et traumatologue · Médecin consultant')
_k('k31_dr_d', 'Diz, kalça, omuz ve omurga cerrahisi · Rejeneratif tıp', 'Knee, hip, shoulder and spine surgery · Regenerative medicine', 'جراحة الركبة والورك والكتف والعمود الفقري · الطب التجديدي', 'Chirurgia di ginocchio, anca, spalla e colonna · Medicina rigenerativa', 'Хирургия коленного, тазобедренного и плечевого суставов и позвоночника · Регенеративная медицина', 'Cirugía de rodilla, cadera, hombro y columna · Medicina regenerativa', 'Chirurgie du genou, de la hanche, de l’épaule et du rachis · Médecine régénérative')


def revize31(h):
    # madde 1: ana sayfa şeridinde ayrı metin anahtarı; şerit ölçüleri (Revize 30 madde 11) aynı
    h = _r31('<h2 id="uaH" class="k13-h2" data-t="k13_ua_h"></h2><p class="k13-ua-p" data-t="ua_p"></p>',
             '<h2 id="uaH" class="k13-h2" data-t="k13_ua_h"></h2><p class="k13-ua-p" data-t="k31_ua_p"></p>', h)
    # madde 5: Kurumsal hero'dan "Kalite Politikamız" düğmesi kalkar; "Bizi Tanıyın" kalır
    h = _r31('<a class="k12-b k12-b1" href="#biz"><span data-t="k12_b1"></span> →</a><a class="k12-b k12-b2" href="#kalite" data-t="nv_kal"></a>',
             '<a class="k12-b k12-b1" href="#biz"><span data-t="k12_b1"></span> →</a>', h)
    # madde 6: 4 kart → 5 kart (masaüstü 5 sütun; 1100px altı 2+3; telefonda tek sütun)
    i = h.index('<div class="k12-feat-w"><div class="k12-w k12-feat">')
    j = h.index('</div></div></div>', h.index('data-t="k12_f4p"', i)) + len('</div></div></div>')
    if h.count('<div class="k12-feat-w">') != 1:
        raise SystemExit('REVİZE 31: k12-feat-w birden fazla')
    kart = lambda n, cl, ic: ('<div class="k12-f"><span class="k12-fi %s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></span>'
                              '<b data-t="k31_f%d"></b><span data-t="k31_f%dp"></span></div>') % (cl, _I31[ic], n, n)
    h = h[:i] + ('<div class="k12-feat-w"><div class="k12-w k12-feat k31-f5">' + kart(1, 'k12-fi1', 'f') + kart(2, 'k12-fi2', 's')
                 + kart(3, 'k12-fi4', 'e') + kart(4, 'k12-fi3', 'c') + kart(5, 'k12-fi1', 't') + '</div></div>') + h[j:]
    h = _css31(h, '''
/* Revize 31 madde 6: 5'li kart */
html body #vHakkimizda .k12-feat.k31-f5{grid-template-columns:repeat(5,minmax(0,1fr))!important}
html body #vHakkimizda .k31-f5 .k12-f{padding:28px 22px}
html body #vHakkimizda .k31-f5 .k12-f b{font-size:16px;line-height:1.3}
@media (max-width:1100px){
 html body #vHakkimizda .k12-feat.k31-f5{grid-template-columns:repeat(6,minmax(0,1fr))!important;gap:0!important}
 html body #vHakkimizda .k31-f5 .k12-f{grid-column:span 2;border-bottom:1px solid #EEF3F8;border-inline-end:1px solid #EEF3F8}
 html body #vHakkimizda .k31-f5 .k12-f:nth-child(-n+2){grid-column:span 3}
 html body #vHakkimizda .k31-f5 .k12-f:nth-child(2),html body #vHakkimizda .k31-f5 .k12-f:nth-child(5){border-inline-end:0}
 html body #vHakkimizda .k31-f5 .k12-f:nth-child(n+3){border-bottom:0}}
@media (max-width:600px){
 html body #vHakkimizda .k12-feat.k31-f5{grid-template-columns:1fr!important;gap:0!important}
 html body #vHakkimizda .k31-f5 .k12-f,html body #vHakkimizda .k31-f5 .k12-f:nth-child(-n+2){grid-column:auto;display:grid!important;grid-template-columns:40px 1fr;column-gap:14px!important;row-gap:2px!important;align-items:center!important;border-inline-end:0!important;border-bottom:1px solid #EEF3F8!important}
 html body #vHakkimizda .k31-f5 .k12-f:last-child{border-bottom:0!important}
 html body #vHakkimizda .k31-f5 .k12-fi{grid-row:span 2;margin:0!important}
 html body #vHakkimizda .k31-f5 .k12-f>span:last-child{font-size:14px!important}}
''')
    # madde 8: belgeler bandı — GMP · CE · ÜTS (ISO kalkar); "Belge yakında" ve alt not kalkar; rozetler açık çizgi, logo yok
    h = _r31('<div class="k12-cert-g"><div class="k12-ce"><span class="k12-cr">[GMP]</span><span><b data-t="k12_c1"></b><small data-t="cert_c"></small></span></div>'
             '<div class="k12-ce"><span class="k12-cr">[ISO]</span><span><b data-t="k12_c2"></b><small data-t="cert_c"></small></span></div>'
             '<div class="k12-ce"><span class="k12-cr">[CE]</span><span><b data-t="k12_c3"></b><small data-t="cert_c"></small></span></div>'
             '<div class="k12-ce"><span class="k12-cr">[ÜTS]</span><span><b data-t="k12_c4"></b><small data-t="cert_c"></small></span></div></div>'
             '<p class="k12-cert-n" data-t="cert_n"></p>',
             '<div class="k12-cert-g k31-cert3">'
             + ''.join('<div class="k12-ce"><span class="k12-cr">%s</span><span><b data-t="k31_c%d"></b><small data-t="k31_c%dp"></small></span></div>' % (b, n, n)
                       for n, b in ((1, 'GMP'), (2, 'CE'), (3, 'ÜTS'))) + '</div>', h)
    h = _css31(h, '''
/* Revize 31 madde 8: 3 belge */
html body #vHakkimizda .k12-cert-g.k31-cert3{grid-template-columns:repeat(3,minmax(0,1fr))!important}
html body #vHakkimizda .k31-cert3 .k12-ce small{display:block;margin-top:4px;line-height:1.45}
@media (max-width:760px){html body #vHakkimizda .k12-cert-g.k31-cert3{grid-template-columns:1fr!important}
 html body #vHakkimizda .k31-cert3 .k12-ce{flex-direction:row!important;align-items:center!important}}
''')
    # madde 9: SSS'den iki soru kalkar (tüm dillerde; sayfada yapılandırılmış SSS verisi yok); ilk soru açık başlar
    h = _r31('<details class="k12-q" name="k12sss" open><summary><b data-t="k12_q1"></b><span class="k12-qi" aria-hidden="true"></span></summary><p data-t="k12_a1"></p></details>'
             '<details class="k12-q" name="k12sss"><summary><b data-t="k12_q2"></b>',
             '<details class="k12-q" name="k12sss" open><summary><b data-t="k12_q2"></b>', h)
    h = _r31('<details class="k12-q" name="k12sss"><summary><b data-t="k12_q3"></b><span class="k12-qi" aria-hidden="true"></span></summary><p data-t="k12_a3"></p></details>', '', h)
    # madde 10: danışma kurulu iskeletinde ilk kart gerçek hekim kartı; diğer 3 kart "Yakında" (yalnız iskeletler aria-hidden)
    h = _r31("const kk=id==='#kurul';d.className='soon-w'+(kk?' soon-kur':'');d.innerHTML='<div class=\"soon-g\" aria-hidden=\"true\">'+(kk?[0,1,2,3]:[0,1,2]).map(j=>'<div class=\"soon-c\" style=\"--i:'+j+'\">",
             "const kk=id==='#kurul';d.className='soon-w'+(kk?' soon-kur':'');d.innerHTML='<div class=\"soon-g\"'+(kk?'':' aria-hidden=\"true\"')+'>'+(kk?[0,1,2,3]:[0,1,2]).map(j=>kk&&j===0?"
             "'<figure class=\"soon-c dr31\" style=\"--i:0\"><span class=\"dr31-ph\"><img src=\"'+(window.IF_BASE||'')+'media/hekim/benedetto-pinto.webp\" alt=\"\" width=\"200\" height=\"200\" loading=\"lazy\" decoding=\"async\"></span>"
             "<figcaption><b data-t=\"k31_dr_n\">'+esc2(tr('k31_dr_n'))+'</b><span data-t=\"k31_dr_r\">'+esc2(tr('k31_dr_r'))+'</span><small data-t=\"k31_dr_d\">'+esc2(tr('k31_dr_d'))+'</small></figcaption></figure>'"
             ":'<div class=\"soon-c\"'+(kk?' aria-hidden=\"true\"':'')+' style=\"--i:'+j+'\">", h)
    h = _css31(h, '''
/* Revize 31 madde 10: danışman hekim kartı (fotoğraf en fazla 200px, yuvarlak) */
.soon-kur .dr31{margin:0;text-align:center;justify-content:flex-start}
.soon-kur .dr31-ph{display:block;width:62%;max-width:200px;aspect-ratio:1/1;margin:10px auto 8px;border-radius:50%;overflow:hidden;background:#E6EEF2}
.soon-kur .dr31-ph img{display:block;width:100%;height:100%;object-fit:cover}
.soon-kur .dr31 figcaption{display:flex;flex-direction:column;gap:4px;padding:0 6px}
.soon-kur .dr31 b{font:700 16px/1.3 var(--f-d);color:var(--k-d,#12365F)}
.soon-kur .dr31 span{font:500 13.5px/1.45 var(--f-b);color:var(--k-a,#1F5AA6)}
.soon-kur .dr31 small{font:400 13px/1.5 var(--f-b);color:var(--k-tx2,#5B6B7B)}
@media (max-width:760px){.soon-kur .dr31 b{font-size:14.5px}.soon-kur .dr31 span,.soon-kur .dr31 small{font-size:12.5px}}
''')
    # madde 12 (Revize 30 madde 2 ek): ≤600px'te dikey laboratuvar videosu. Masaüstü dikey dosyayı hiç istemez:
    # hero'da yatay kaynak ilk sırada ve media ile sınırlı; Ürünler sayfasında kaynak JS'te genişliğe göre seçilir
    h = _r31('<video class="vh-v" muted playsinline preload="none" data-po="{{BASE}}media/video/lab-siringa-poster.webp" data-cap="v_cap2" data-lv="siringa" data-veil="acik"><source src="{{BASE}}media/video/lab-siringa.mp4" type="video/mp4"></video>',
             '<video class="vh-v" muted playsinline preload="none" data-po="{{BASE}}media/video/lab-siringa-poster.webp" data-po-m="{{BASE}}media/video/lab-siringa-dikey-poster.webp" data-cap="v_cap2" data-lv="siringa" data-veil="acik">'
             '<source src="{{BASE}}media/video/lab-siringa.mp4" type="video/mp4" media="(min-width:601px)"><source src="{{BASE}}media/video/lab-siringa-dikey.mp4" type="video/mp4"></video>', h)
    # telefon posteri: K23.po data-po'yu okur; poster atanmadan önce dikey olanla değiştirilir
    h = _r31('const IF=window.IF=', "if(matchMedia('(max-width:600px)').matches)document.addEventListener('DOMContentLoaded',()=>document.querySelectorAll('video[data-po-m]').forEach(v=>{v.dataset.po=v.dataset.poM;if(v.getAttribute('poster'))v.poster=v.dataset.poM;}));\nconst IF=window.IF=", h)
    h = _r31("const M={urunler:{v:'lab-siringa',fp:'70% 50%'}", "const M={urunler:{v:'lab-siringa',vm:'lab-siringa-dikey',fp:'70% 50%'}", h)
    h = _r31("if(o.v){const po=B+'media/video/'+o.v+'-poster.webp';", "if(o.v){if(o.vm&&matchMedia('(max-width:600px)').matches){o.v=o.vm;o.fp='50% 50%';}const po=B+'media/video/'+o.v+'-poster.webp';", h)
    # metinler: v2keys.json'dan sonra, 7 dil
    by_lang = {l: {k: v[l] for k, v in K31.items()} for l in L31}
    h = _r31('const IF=window.IF=', 'for(const [l,o] of Object.entries(%s))Object.assign(T[l]=T[l]||{},o);\nconst IF=window.IF=' % _j31.dumps(by_lang, ensure_ascii=False), h)
    return h
