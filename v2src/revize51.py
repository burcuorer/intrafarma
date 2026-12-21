# -*- coding: utf-8 -*-
"""Revize 51 (21.12.2026) — ürün açıklamaları (müşteri sunumu "Website_Ürün_Açıklamaları_1"). Komut: KOMUT-revize-51-urun-aciklamalari.md.
Ortak şablon (Revize 36 ürün detayına ek): başlık · alt başlık · teknik satırlar (etiket kalın) · KLİNİK KULLANIM ALANI · özel kutu ·
üretim notu (italik) · rozet satırı. Veri tek tabloda (UD51, ürün adına göre), metinler çeviri tablosunda (k51_*, 7 dil); şablon tek
→ 35 ürüne ölçeklenir. Kurumsal ürün sayfası (urunler.html?urun=…) ve Pro ürün görünümü aynı bloğu gösterir; HCP kapısı/Pro işleyişi aynı.
Görünen ad: Regenflex BIOPLUS, SYNCRO FORTE, Collygen GCR. Adres (slug) eskisi gibi kalır (görseller/listeler slug'a bağlı);
yeni yazımla gelen adres de aynı ürüne gider (regenflex-bioplus, syncro-forte, collygen-gcr).
Madde 1 enjeksiyon grubu · 2 premium kitler · 3 kolajen ürünleri · 4 kök hücre & eksozom. R51 ortam değişkeni hangi maddelerin
derleneceğini seçer (madde bazlı commit için; varsayılan hepsi)."""
import json as _json51
import os as _os51

R51 = _os51.environ.get('R51', '1234')
L51 = ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')


def _r51(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize51: %r bulundu %d, beklenen %d' % (a[:70], c, n))
    return h.replace(a, b)


def _same(v):
    return (v,) * 7


# ---------------------------------------------------------------- metinler (tr, en, es, fr, it, ru, ar)
_INTF = 'Bilimsel uzmanlığın ileri teknolojiyle buluştuğu özel formülasyon, ^^INTERKALASYON^^ üretim yöntemi ve {{BIO}} teknolojisi ile yüksek performans ve uzun süreli etki sunar.'
_FAZ_TR = ' Faz I ile başlayan bütüncül tedavi yolculuğu, 7–10 gün sonra Faz II uygulamasıyla tamamlanır.'
_FAZ = (_FAZ_TR,
        ' The holistic treatment journey starts with Phase I and is completed with the Phase II application 7–10 days later.',
        ' El tratamiento integral comienza con la Fase I y se completa con la aplicación de la Fase II 7–10 días después.',
        ' Le parcours thérapeutique global commence par la Phase I et se termine par l\'application de la Phase II 7 à 10 jours plus tard.',
        ' Il percorso terapeutico integrato inizia con la Fase I e si completa con l\'applicazione della Fase II dopo 7–10 giorni.',
        ' Комплексный курс начинается с Фазы I и завершается введением Фазы II через 7–10 дней.',
        ' تبدأ رحلة العلاج الشاملة بالمرحلة الأولى وتكتمل بتطبيق المرحلة الثانية بعد 7–10 أيام.')

T51 = {
    # ortak etiketler
    'k51_l_ha': ('HA Konsantrasyonu ve İçerik', 'HA concentration and content', 'Concentración y contenido de HA', 'Concentration et teneur en HA',
                 'Concentrazione e contenuto di HA', 'Концентрация и содержание ГК', 'تركيز ومحتوى حمض الهيالورونيك'),
    'k51_l_ms': ('Molekül Yapısı', 'Molecular structure', 'Estructura molecular', 'Structure moléculaire', 'Struttura molecolare',
                 'Молекулярная структура', 'البنية الجزيئية'),
    'k51_l_mw': ('Molekül Ağırlığı', 'Molecular weight', 'Peso molecular', 'Poids moléculaire', 'Peso molecolare', 'Молекулярная масса',
                 'الوزن الجزيئي'),
    'k51_l_ca': ('KLİNİK KULLANIM ALANI', 'CLINICAL USE', 'USO CLÍNICO', 'UTILISATION CLINIQUE', 'USO CLINICO', 'КЛИНИЧЕСКОЕ ПРИМЕНЕНИЕ',
                 'مجال الاستخدام السريري'),
    'k51_l_sys': ('Sistem', 'System', 'Sistema', 'Système', 'Sistema', 'Система', 'النظام'),
    'k51_rz_ceit': ('İtalyan Menşeli Tıbbi Cihaz', 'Medical device of Italian origin', 'Dispositivo médico de origen italiano',
                    'Dispositif médical d\'origine italienne', 'Dispositivo medico di origine italiana',
                    'Медицинское изделие итальянского происхождения', 'جهاز طبي إيطالي المنشأ'),
    'k51_rz_h': ('Sertifika ve menşe', 'Certification and origin', 'Certificación y origen', 'Certification et origine',
                 'Certificazione e origine', 'Сертификация и происхождение', 'الشهادة والمنشأ'),
    'k51_lin': ('Lineer (Düz) Bağlı', 'Linear (non-cross-linked)', 'Lineal (no reticulado)', 'Linéaire (non réticulé)',
                'Lineare (non reticolato)', 'Линейная (несшитая)', 'خطي (غير متشابك)'),
    'k51_lincr': ('Lineer ve ^^Çapraz^^ Bağlı', 'Linear and ^^cross-linked^^', 'Lineal y ^^reticulado^^', 'Linéaire et ^^réticulé^^',
                  'Lineare e ^^reticolato^^', 'Линейная и ^^сшитая^^', 'خطي و^^متشابك^^'),
    'k51_c32': ('%1.6 | 32 mg / 2 mL', '1.6% | 32 mg / 2 mL', '1,6 % | 32 mg / 2 mL', '1,6 % | 32 mg / 2 mL', '1,6% | 32 mg / 2 mL',
                '1,6% | 32 мг / 2 мл', '1.6% | 32 mg / 2 mL'),
    'k51_c48': ('%1.6 | 48 mg / 3 mL', '1.6% | 48 mg / 3 mL', '1,6 % | 48 mg / 3 mL', '1,6 % | 48 mg / 3 mL', '1,6% | 48 mg / 3 mL',
                '1,6% | 48 мг / 3 мл', '1.6% | 48 mg / 3 mL'),
    'k51_c75': ('%2.5 | 75 mg / 3 mL', '2.5% | 75 mg / 3 mL', '2,5 % | 75 mg / 3 mL', '2,5 % | 75 mg / 3 mL', '2,5% | 75 mg / 3 mL',
                '2,5% | 75 мг / 3 мл', '2.5% | 75 mg / 3 mL'),
    'k51_mw812': _same('800–1200 K Dalton'),
    'k51_kd2': _same('2 kDa'), 'k51_kd100': _same('100 kDa'), 'k51_kd200': _same('200 kDa'), 'k51_kd500': _same('500 kDa'),
    'k51_kd1000': _same('1000 kDa'),
    'k51_ca_ha': ('Dejeneratif ve travmatik eklem patolojilerinde ağrı kontrolü ve eklem fonksiyonlarının desteklenmesine yönelik geliştirilmiştir.',
                  'Developed to support pain control and joint function in degenerative and traumatic joint pathologies.',
                  'Desarrollado para el control del dolor y el apoyo de la función articular en patologías articulares degenerativas y traumáticas.',
                  'Développé pour le contrôle de la douleur et le soutien de la fonction articulaire dans les pathologies articulaires dégénératives et traumatiques.',
                  'Sviluppato per il controllo del dolore e il supporto della funzionalità articolare nelle patologie articolari degenerative e traumatiche.',
                  'Разработан для контроля боли и поддержки функции суставов при дегенеративных и травматических патологиях суставов.',
                  'طُوِّر للمساعدة في السيطرة على الألم ودعم وظائف المفاصل في أمراض المفاصل التنكسية والرضحية.'),
    'k51_not_rg': ('Bakteriyel fermantasyon yöntemi ile **REGENYAL LABORATUVARLARI** tarafından üretilmektedir.',
                   'Produced by bacterial fermentation by **REGENYAL LABORATORIES**.',
                   'Producido mediante fermentación bacteriana por **REGENYAL LABORATORIES**.',
                   'Produit par fermentation bactérienne par **REGENYAL LABORATORIES**.',
                   'Prodotto mediante fermentazione batterica da **REGENYAL LABORATORIES**.',
                   'Производится методом бактериальной ферментации компанией **REGENYAL LABORATORIES**.',
                   'يُنتَج بطريقة التخمير البكتيري لدى **REGENYAL LABORATORIES**.'),
    'k51_not_bf': ('Bakteriyel fermantasyon yöntemi ile üretilmektedir.', 'Produced by bacterial fermentation.',
                   'Producido mediante fermentación bacteriana.', 'Produit par fermentation bactérienne.',
                   'Prodotto mediante fermentazione batterica.', 'Производится методом бактериальной ферментации.',
                   'يُنتَج بطريقة التخمير البكتيري.'),
    # madde 1 — T&M
    'k51_tm_slg': ('Tendon ve Kaslara Özel Hyaluronik Asit', 'Hyaluronic acid specifically for tendons and muscles',
                   'Ácido hialurónico específico para tendones y músculos', 'Acide hyaluronique spécifique pour tendons et muscles',
                   'Acido ialuronico specifico per tendini e muscoli', 'Гиалуроновая кислота специально для сухожилий и мышц',
                   'حمض الهيالورونيك المخصص للأوتار والعضلات'),
    'k51_tm_ca': ('__Kas ve tendon hasarlarında__ ağrı yönetimi ve fonksiyonel iyileşmeyi desteklemek amacıyla geliştirilmiştir. (Lateral epikondilit, aşil tendiniti…)',
                  'Developed to support pain management and functional recovery __in muscle and tendon injuries__ (lateral epicondylitis, Achilles tendinitis…).',
                  'Desarrollado para apoyar el manejo del dolor y la recuperación funcional __en lesiones musculares y tendinosas__ (epicondilitis lateral, tendinitis aquílea…).',
                  'Développé pour soutenir la gestion de la douleur et la récupération fonctionnelle __dans les lésions musculaires et tendineuses__ (épicondylite latérale, tendinite achilléenne…).',
                  'Sviluppato per supportare la gestione del dolore e il recupero funzionale __nelle lesioni muscolari e tendinee__ (epicondilite laterale, tendinite achillea…).',
                  'Разработан для поддержки обезболивания и функционального восстановления __при повреждениях мышц и сухожилий__ (латеральный эпикондилит, ахиллотендинит…).',
                  'طُوِّر لدعم إدارة الألم والتعافي الوظيفي __في إصابات العضلات والأوتار__ (التهاب اللقيمة الوحشية، التهاب وتر أخيل…).'),
    'k51_fan_t': ('Özel Kanül Uygulaması | FAN TEKNİĞİ', 'Special cannula application | FAN TECHNIQUE',
                  'Aplicación con cánula especial | TÉCNICA EN ABANICO', 'Application par canule spéciale | TECHNIQUE EN ÉVENTAIL',
                  'Applicazione con cannula speciale | TECNICA A VENTAGLIO', 'Применение специальной канюли | ВЕЕРНАЯ ТЕХНИКА',
                  'تطبيق بقنية خاصة | تقنية المروحة'),
    'k51_fan_1': ('Peritendinöz alanda homojen ürün dağılımı', 'Homogeneous product distribution in the peritendinous area',
                  'Distribución homogénea del producto en la zona peritendinosa', 'Répartition homogène du produit dans la zone péritendineuse',
                  'Distribuzione omogenea del prodotto nell\'area peritendinea', 'Равномерное распределение препарата в перитендинозной области',
                  'توزيع متجانس للمنتج في المنطقة المحيطة بالوتر'),
    'k51_fan_2': ('Minimal doku travması', 'Minimal tissue trauma', 'Mínimo traumatismo tisular', 'Traumatisme tissulaire minimal',
                  'Trauma tissutale minimo', 'Минимальная травматизация тканей', 'حد أدنى من رضّ الأنسجة'),
    'k51_fan_3': ('Kontrollü ve ağrısız uygulama', 'Controlled and painless application', 'Aplicación controlada e indolora',
                  'Application contrôlée et indolore', 'Applicazione controllata e indolore', 'Контролируемое и безболезненное введение',
                  'تطبيق مُتحكَّم به وغير مؤلم'),
    'k51_fan_ig': ('İĞNE ENJEKSİYONU', 'NEEDLE INJECTION', 'INYECCIÓN CON AGUJA', 'INJECTION À L\'AIGUILLE', 'INIEZIONE CON AGO',
                   'ИНЪЕКЦИЯ ИГЛОЙ', 'الحقن بالإبرة'),
    'k51_fan_kn': ('KANÜL ENJEKSİYONU', 'CANNULA INJECTION', 'INYECCIÓN CON CÁNULA', 'INJECTION À LA CANULE', 'INIEZIONE CON CANNULA',
                   'ИНЪЕКЦИЯ КАНЮЛЕЙ', 'الحقن بالقنية'),
    # madde 1 — BIOPLUS / SYNCRO FORTE
    'k51_bp_mw1': ('**500 K Dalton** (Düşük Moleküler Ağırlık Fraksiyonu)', '**500 K Dalton** (low molecular weight fraction)',
                   '**500 K Dalton** (fracción de bajo peso molecular)', '**500 K Dalton** (fraction de bas poids moléculaire)',
                   '**500 K Dalton** (frazione a basso peso molecolare)', '**500 K Dalton** (низкомолекулярная фракция)',
                   '**500 K Dalton** (جزء منخفض الوزن الجزيئي)'),
    'k51_bp_mw2': ('**1 M + 2 M K Dalton** (Yüksek Moleküler Ağırlık Fraksiyonu)', '**1 M + 2 M K Dalton** (high molecular weight fraction)',
                   '**1 M + 2 M K Dalton** (fracción de alto peso molecular)', '**1 M + 2 M K Dalton** (fraction de haut poids moléculaire)',
                   '**1 M + 2 M K Dalton** (frazione ad alto peso molecolare)', '**1 M + 2 M K Dalton** (высокомолекулярная фракция)',
                   '**1 M + 2 M K Dalton** (جزء مرتفع الوزن الجزيئي)'),
    'k51_bp_ca': ('Dejeneratif ve travmatik eklem patolojilerinde ortaya çıkan ağrı ve hareket kısıtlılığının semptomatik yönetiminde kullanılmak üzere geliştirilmiştir.',
                  'Developed for the symptomatic management of pain and restricted mobility in degenerative and traumatic joint pathologies.',
                  'Desarrollado para el manejo sintomático del dolor y la limitación de movimiento en patologías articulares degenerativas y traumáticas.',
                  'Développé pour la prise en charge symptomatique de la douleur et de la limitation des mouvements dans les pathologies articulaires dégénératives et traumatiques.',
                  'Sviluppato per la gestione sintomatica del dolore e della limitazione funzionale nelle patologie articolari degenerative e traumatiche.',
                  'Разработан для симптоматического лечения боли и ограничения подвижности при дегенеративных и травматических патологиях суставов.',
                  'طُوِّر للتدبير العرضي للألم وتقييد الحركة الناتجين عن أمراض المفاصل التنكسية والرضحية.'),
    'k51_bp_p': (_INTF,
                 'A special formulation where scientific expertise meets advanced technology, offering high performance and long-lasting effect through the ^^INTERCALATION^^ production method and {{BIO}} technology.',
                 'Formulación especial en la que la experiencia científica se une a la tecnología avanzada: alto rendimiento y efecto duradero gracias al método de producción por ^^INTERCALATION^^ y a la tecnología {{BIO}}.',
                 'Formulation spéciale alliant expertise scientifique et technologie avancée : haute performance et effet durable grâce au procédé de fabrication par ^^INTERCALATION^^ et à la technologie {{BIO}}.',
                 'Formulazione speciale in cui l\'esperienza scientifica incontra la tecnologia avanzata: alte prestazioni ed effetto duraturo grazie al metodo di produzione per ^^INTERCALATION^^ e alla tecnologia {{BIO}}.',
                 'Особая формула, в которой научный опыт сочетается с передовыми технологиями: высокая эффективность и длительное действие благодаря методу производства ^^INTERCALATION^^ и технологии {{BIO}}.',
                 'تركيبة خاصة تلتقي فيها الخبرة العلمية بالتقنية المتقدمة، وتوفّر أداءً عالياً وتأثيراً طويل الأمد بفضل طريقة الإنتاج ^^INTERCALATION^^ وتقنية {{BIO}}.'),
    # madde 2 — kitler
    'k51_ap_slg': ('Eklem ve Kıkırdak Onarımına Destek için Gelişmiş İkili Formül', 'Advanced dual formula to support joint and cartilage repair',
                   'Fórmula dual avanzada para apoyar la reparación articular y del cartílago',
                   'Formule double avancée pour soutenir la réparation articulaire et cartilagineuse',
                   'Formula duale avanzata a supporto della riparazione articolare e cartilaginea',
                   'Усовершенствованная двойная формула для поддержки восстановления суставов и хряща',
                   'تركيبة مزدوجة متقدمة لدعم ترميم المفاصل والغضاريف'),
    'k51_ap_d': tuple(a + b for a, b in zip((
        'ArthroPlus Kit, eklem ve kıkırdak desteğinde **birbirini tamamlayan iki farklı yaklaşımı tek bir stratejide buluşturarak** matriks yapılanmasından viskoelastik desteğe uzanan yeni nesil bir eklem & kıkırdak destek konsepti sunar.',
        'ArthroPlus Kit **brings two complementary approaches together in a single strategy** for joint and cartilage support, offering a new-generation joint & cartilage support concept that extends from matrix structuring to viscoelastic support.',
        'ArthroPlus Kit **reúne en una sola estrategia dos enfoques complementarios** para el apoyo articular y del cartílago, y ofrece un concepto de nueva generación que abarca desde la estructuración de la matriz hasta el soporte viscoelástico.',
        'ArthroPlus Kit **réunit en une seule stratégie deux approches complémentaires** pour le soutien articulaire et cartilagineux, offrant un concept de nouvelle génération allant de la structuration de la matrice au soutien viscoélastique.',
        'ArthroPlus Kit **riunisce in un\'unica strategia due approcci complementari** per il supporto articolare e cartilagineo, offrendo un concetto di nuova generazione che va dalla strutturazione della matrice al supporto viscoelastico.',
        'ArthroPlus Kit **объединяет в одной стратегии два взаимодополняющих подхода** к поддержке суставов и хряща и предлагает концепцию нового поколения — от структурирования матрикса до вязкоупругой поддержки.',
        'يجمع ArthroPlus Kit **نهجين متكاملين في استراتيجية واحدة** لدعم المفاصل والغضاريف، ويقدّم مفهوماً من الجيل الجديد يمتد من بناء المصفوفة إلى الدعم اللزج المرن.'), _FAZ)),
    'k51_pf_slg': ('Kas ve Tendon Onarımına Destek için Gelişmiş İkili Formül', 'Advanced dual formula to support muscle and tendon repair',
                   'Fórmula dual avanzada para apoyar la reparación muscular y tendinosa',
                   'Formule double avancée pour soutenir la réparation musculaire et tendineuse',
                   'Formula duale avanzata a supporto della riparazione di muscoli e tendini',
                   'Усовершенствованная двойная формула для поддержки восстановления мышц и сухожилий',
                   'تركيبة مزدوجة متقدمة لدعم ترميم العضلات والأوتار'),
    'k51_pf_d': tuple(a + b for a, b in zip((
        '**PlusFlex Kit**, kas ve tendon dokularının farklı biyolojik ihtiyaçlarına yönelik geliştirilen **iki tamamlayıcı bileşeni ardışık uygulama yaklaşımıyla bir araya getirerek** doku bütünlüğünü destekleyen yeni nesil bir rejeneratif yaklaşım sunar.',
        '**PlusFlex Kit** offers a new-generation regenerative approach that supports tissue integrity **by combining two complementary components in a sequential application approach**, developed for the different biological needs of muscle and tendon tissues.',
        '**PlusFlex Kit** ofrece un enfoque regenerativo de nueva generación que apoya la integridad tisular **al combinar dos componentes complementarios en un enfoque de aplicación secuencial**, desarrollados para las distintas necesidades biológicas de los tejidos musculares y tendinosos.',
        '**PlusFlex Kit** propose une approche régénérative de nouvelle génération qui soutient l\'intégrité tissulaire **en associant deux composants complémentaires selon une approche d\'application séquentielle**, développés pour les différents besoins biologiques des tissus musculaires et tendineux.',
        '**PlusFlex Kit** offre un approccio rigenerativo di nuova generazione che supporta l\'integrità tissutale **combinando due componenti complementari in un approccio di applicazione sequenziale**, sviluppati per le diverse esigenze biologiche dei tessuti muscolari e tendinei.',
        '**PlusFlex Kit** — регенеративный подход нового поколения, поддерживающий целостность тканей **за счёт сочетания двух взаимодополняющих компонентов в последовательном применении**, разработанных с учётом различных биологических потребностей мышечной и сухожильной ткани.',
        'يقدّم **PlusFlex Kit** نهجاً تجديدياً من الجيل الجديد يدعم سلامة الأنسجة **من خلال الجمع بين مكوّنين متكاملين ضمن نهج تطبيق متتابع**، طُوِّرا لتلبية الاحتياجات البيولوجية المختلفة لأنسجة العضلات والأوتار.'), _FAZ)),
    'k51_rk_slg': ('Eklem ve Kıkırdak Onarımına Destek için Gelişmiş Çift Faz Teknolojisi',
                   'Advanced dual-phase technology to support joint and cartilage repair',
                   'Tecnología avanzada de doble fase para apoyar la reparación articular y del cartílago',
                   'Technologie biphasique avancée pour soutenir la réparation articulaire et cartilagineuse',
                   'Tecnologia bifasica avanzata a supporto della riparazione articolare e cartilaginea',
                   'Усовершенствованная двухфазная технология для поддержки восстановления суставов и хряща',
                   'تقنية متقدمة ثنائية المرحلة لدعم ترميم المفاصل والغضاريف'),
    'k51_rk_d': tuple(a + b for a, b in zip((
        'Regenflex Kit, düz ve çapraz bağlı hyaluronik asidin tamamlayıcı özelliklerini **ardışık uygulama yaklaşımında birleştirerek**, eklem mikroçevresinin desteklenmesinden uzun süreli viskoelastik korumaya uzanan **bütüncül bir eklem & kıkırdak destek konsepti** sunar.',
        'Regenflex Kit **combines** the complementary properties of linear and cross-linked hyaluronic acid **in a sequential application approach**, offering **a holistic joint & cartilage support concept** that extends from supporting the joint microenvironment to long-lasting viscoelastic protection.',
        'Regenflex Kit **combina en un enfoque de aplicación secuencial** las propiedades complementarias del ácido hialurónico lineal y reticulado, y ofrece **un concepto integral de apoyo articular y del cartílago** que abarca desde el soporte del microambiente articular hasta la protección viscoelástica duradera.',
        'Regenflex Kit **associe selon une approche d\'application séquentielle** les propriétés complémentaires de l\'acide hyaluronique linéaire et réticulé, offrant **un concept global de soutien articulaire et cartilagineux**, du soutien du microenvironnement articulaire à une protection viscoélastique durable.',
        'Regenflex Kit **unisce in un approccio di applicazione sequenziale** le proprietà complementari dell\'acido ialuronico lineare e reticolato, offrendo **un concetto integrato di supporto articolare e cartilagineo** che va dal sostegno del microambiente articolare alla protezione viscoelastica a lungo termine.',
        'Regenflex Kit **объединяет в последовательном применении** взаимодополняющие свойства линейной и сшитой гиалуроновой кислоты и предлагает **комплексную концепцию поддержки суставов и хряща** — от поддержки микросреды сустава до длительной вязкоупругой защиты.',
        'يجمع Regenflex Kit **ضمن نهج تطبيق متتابع** الخصائص المتكاملة لحمض الهيالورونيك الخطي والمتشابك، ويقدّم **مفهوماً شاملاً لدعم المفاصل والغضاريف** يمتد من دعم البيئة الدقيقة للمفصل إلى الحماية اللزجة المرنة طويلة الأمد.'), _FAZ)),
    'k51_f_kp': ('BİYOAKTİF KOLAJEN PEPTİTLERİ', 'BIOACTIVE COLLAGEN PEPTIDES', 'PÉPTIDOS DE COLÁGENO BIOACTIVOS', 'PEPTIDES DE COLLAGÈNE BIOACTIFS',
                 'PEPTIDI DI COLLAGENE BIOATTIVI', 'БИОАКТИВНЫЕ КОЛЛАГЕНОВЫЕ ПЕПТИДЫ', 'ببتيدات الكولاجين النشطة حيوياً'),
    'k51_f_cr': ('ÇAPRAZ BAĞLI HYALURONİK ASİT', 'CROSS-LINKED HYALURONIC ACID', 'ÁCIDO HIALURÓNICO RETICULADO', 'ACIDE HYALURONIQUE RÉTICULÉ',
                 'ACIDO IALURONICO RETICOLATO', 'СШИТАЯ ГИАЛУРОНОВАЯ КИСЛОТА', 'حمض الهيالورونيك المتشابك'),
    'k51_f_dz': ('DÜZ BAĞLI HYALURONİK ASİT', 'LINEAR HYALURONIC ACID', 'ÁCIDO HIALURÓNICO LINEAL', 'ACIDE HYALURONIQUE LINÉAIRE',
                 'ACIDO IALURONICO LINEARE', 'ЛИНЕЙНАЯ ГИАЛУРОНОВАЯ КИСЛОТА', 'حمض الهيالورونيك الخطي'),
    'k51_f_ma': ('Matriks Aktivasyonu', 'Matrix activation', 'Activación de la matriz', 'Activation de la matrice', 'Attivazione della matrice',
                 'Активация матрикса', 'تنشيط المصفوفة'),
    'k51_f_vd': ('Viskoelastik Destek', 'Viscoelastic support', 'Soporte viscoelástico', 'Soutien viscoélastique', 'Supporto viscoelastico',
                 'Вязкоупругая поддержка', 'الدعم اللزج المرن'),
    'k51_f_bh': ('Biyolojik Hazırlık Fazı', 'Biological preparation phase', 'Fase de preparación biológica', 'Phase de préparation biologique',
                 'Fase di preparazione biologica', 'Фаза биологической подготовки', 'مرحلة التحضير البيولوجي'),
    'k51_gap': ('7–10 GÜN SONRA', '7–10 DAYS LATER', '7–10 DÍAS DESPUÉS', '7 À 10 JOURS PLUS TARD', 'DOPO 7–10 GIORNI', 'ЧЕРЕЗ 7–10 ДНЕЙ',
                'بعد 7–10 أيام'),
    'k51_p_a5': _same('Arthrys 5 mg/2 ml'), 'k51_p_bp': _same('Regenflex BIOPLUS 75 mg/3 ml'), 'k51_p_st': _same('Regenflex Starter 32 mg/2 ml'),
    'k51_o2_ap': ('Matriks desteği ve viskoelastik desteği bir araya getiren tamamlayıcı yaklaşım',
                  'A complementary approach combining matrix support and viscoelastic support',
                  'Enfoque complementario que combina el soporte de la matriz y el soporte viscoelástico',
                  'Approche complémentaire associant soutien de la matrice et soutien viscoélastique',
                  'Approccio complementare che unisce supporto della matrice e supporto viscoelastico',
                  'Взаимодополняющий подход, объединяющий поддержку матрикса и вязкоупругую поддержку',
                  'نهج تكميلي يجمع بين دعم المصفوفة والدعم اللزج المرن'),
    'k51_o3_ek': ('Dejeneratif ve travmatik eklem hasarlarında fonksiyonel destek odaklı yaklaşım',
                  'An approach focused on functional support in degenerative and traumatic joint damage',
                  'Enfoque centrado en el apoyo funcional en lesiones articulares degenerativas y traumáticas',
                  'Approche axée sur le soutien fonctionnel dans les lésions articulaires dégénératives et traumatiques',
                  'Approccio focalizzato sul supporto funzionale nei danni articolari degenerativi e traumatici',
                  'Подход, ориентированный на функциональную поддержку при дегенеративных и травматических повреждениях суставов',
                  'نهج يركّز على الدعم الوظيفي في أضرار المفاصل التنكسية والرضحية'),
    'k51_o4': ('Ağrı, fonksiyon ve yaşam kalitesinde iyileşmeye destek sağlayan kanıta dayalı yaklaşım',
               'An evidence-based approach supporting improvement in pain, function and quality of life',
               'Enfoque basado en la evidencia que apoya la mejora del dolor, la función y la calidad de vida',
               'Approche fondée sur les preuves soutenant l\'amélioration de la douleur, de la fonction et de la qualité de vie',
               'Approccio basato sull\'evidenza che supporta il miglioramento di dolore, funzionalità e qualità della vita',
               'Доказательный подход, способствующий уменьшению боли, улучшению функции и качества жизни',
               'نهج قائم على الأدلة يدعم التحسّن في الألم والوظيفة وجودة الحياة'),
    'k51_o2_pf': ('Matriks yapılanması, doku elastikiyeti ve rejeneratif desteği bir araya getiren bütüncül yaklaşım',
                  'A holistic approach combining matrix structuring, tissue elasticity and regenerative support',
                  'Enfoque integral que combina la estructuración de la matriz, la elasticidad tisular y el soporte regenerativo',
                  'Approche globale associant structuration de la matrice, élasticité tissulaire et soutien régénératif',
                  'Approccio integrato che unisce strutturazione della matrice, elasticità tissutale e supporto rigenerativo',
                  'Комплексный подход, объединяющий структурирование матрикса, эластичность тканей и регенеративную поддержку',
                  'نهج شامل يجمع بين بناء المصفوفة ومرونة الأنسجة والدعم التجديدي'),
    'k51_o3_kt': ('Dejeneratif ve travmatik kas & tendon hasarlarında fonksiyonel destek odaklı yaklaşım',
                  'An approach focused on functional support in degenerative and traumatic muscle & tendon damage',
                  'Enfoque centrado en el apoyo funcional en lesiones musculares y tendinosas degenerativas y traumáticas',
                  'Approche axée sur le soutien fonctionnel dans les lésions musculaires et tendineuses dégénératives et traumatiques',
                  'Approccio focalizzato sul supporto funzionale nei danni muscolari e tendinei degenerativi e traumatici',
                  'Подход, ориентированный на функциональную поддержку при дегенеративных и травматических повреждениях мышц и сухожилий',
                  'نهج يركّز على الدعم الوظيفي في أضرار العضلات والأوتار التنكسية والرضحية'),
    # madde 3 — Arthrys
    'k51_ar_d': ('Hidrolize sığır kolajeninden elde edilen **düşük molekül ağırlıklı biyoaktif kolajen peptitleri**, __C vitamini ve magnezyum ile desteklenen__ özel formülasyon.',
                 'A special formulation of **low-molecular-weight bioactive collagen peptides** derived from hydrolysed bovine collagen, __supported with vitamin C and magnesium__.',
                 'Formulación especial de **péptidos de colágeno bioactivos de bajo peso molecular** obtenidos de colágeno bovino hidrolizado, __reforzada con vitamina C y magnesio__.',
                 'Formulation spéciale de **peptides de collagène bioactifs de bas poids moléculaire** issus de collagène bovin hydrolysé, __enrichie en vitamine C et magnésium__.',
                 'Formulazione speciale di **peptidi di collagene bioattivi a basso peso molecolare** ottenuti da collagene bovino idrolizzato, __arricchita con vitamina C e magnesio__.',
                 'Особая формула **низкомолекулярных биоактивных коллагеновых пептидов**, полученных из гидролизованного бычьего коллагена, __дополненная витамином C и магнием__.',
                 'تركيبة خاصة من **ببتيدات الكولاجين النشطة حيوياً منخفضة الوزن الجزيئي** المستخلصة من الكولاجين البقري المُحلمَه، __مدعّمة بفيتامين C والمغنيسيوم__.'),
    'k51_ar_fl': ('Formülasyon Bileşenleri', 'Formulation components', 'Componentes de la formulación', 'Composants de la formulation',
                  'Componenti della formulazione', 'Компоненты формулы', 'مكوّنات التركيبة'),
    'k51_c_gly': ('Glisin', 'Glycine', 'Glicina', 'Glycine', 'Glicina', 'Глицин', 'الغلايسين'),
    'k51_c_pro': ('Prolin', 'Proline', 'Prolina', 'Proline', 'Prolina', 'Пролин', 'البرولين'),
    'k51_c_hyp': ('Hidroksiprolin', 'Hydroxyproline', 'Hidroxiprolina', 'Hydroxyproline', 'Idrossiprolina', 'Гидроксипролин', 'الهيدروكسي برولين'),
    'k51_c_vc': ('C vitamini', 'Vitamin C', 'Vitamina C', 'Vitamine C', 'Vitamina C', 'Витамин C', 'فيتامين C'),
    'k51_c_mg': ('Magnezyum', 'Magnesium', 'Magnesio', 'Magnésium', 'Magnesio', 'Магний', 'المغنيسيوم'),
    'k51_ar_n1': ('Kolajen sentezinin temel bileşenleri', 'Key building blocks of collagen synthesis', 'Componentes básicos de la síntesis de colágeno',
                  'Composants essentiels de la synthèse du collagène', 'Componenti fondamentali della sintesi del collagene',
                  'Основные компоненты синтеза коллагена', 'المكوّنات الأساسية لتخليق الكولاجين'),
    'k51_ar_n2': ('Kolajen üretimini ve membran geçişini destekleyici bileşenler', 'Components supporting collagen production and membrane transport',
                  'Componentes que favorecen la producción de colágeno y el paso a través de la membrana',
                  'Composants favorisant la production de collagène et le passage membranaire',
                  'Componenti che supportano la produzione di collagene e il passaggio di membrana',
                  'Компоненты, поддерживающие выработку коллагена и мембранный транспорт', 'مكوّنات تدعم إنتاج الكولاجين والعبور عبر الغشاء'),
    'k51_a2_dz': _same('2 mg/ml · 2 ml'), 'k51_a5_dz': _same('5 mg/ml · 2 ml'), 'k51_ar_dz': _same('10 mg/ml · 10 ml'),
    'k51_a2_slg': ('İntervertebral Disk Dejenerasyonlarında Destekleyici Yaklaşım', 'A supportive approach in intervertebral disc degeneration',
                   'Enfoque de apoyo en la degeneración del disco intervertebral', 'Approche de soutien dans la dégénérescence discale intervertébrale',
                   'Approccio di supporto nella degenerazione del disco intervertebrale', 'Поддерживающий подход при дегенерации межпозвонковых дисков',
                   'نهج داعم في تنكّس الأقراص الفقرية'),
    'k51_a2_ca': ('İntervertebral disklerde matriks bütünlüğünü, doku onarım süreçlerini ve biyomekanik stabiliteyi desteklemek amacıyla geliştirilmiştir.',
                  'Developed to support matrix integrity, tissue repair processes and biomechanical stability in intervertebral discs.',
                  'Desarrollado para apoyar la integridad de la matriz, los procesos de reparación tisular y la estabilidad biomecánica en los discos intervertebrales.',
                  'Développé pour soutenir l\'intégrité de la matrice, les processus de réparation tissulaire et la stabilité biomécanique des disques intervertébraux.',
                  'Sviluppato per supportare l\'integrità della matrice, i processi di riparazione tissutale e la stabilità biomeccanica dei dischi intervertebrali.',
                  'Разработан для поддержки целостности матрикса, процессов восстановления тканей и биомеханической стабильности межпозвонковых дисков.',
                  'طُوِّر لدعم سلامة المصفوفة وعمليات إصلاح الأنسجة والاستقرار الميكانيكي الحيوي في الأقراص الفقرية.'),
    'k51_a5_slg': ('Eklem ve Bağ Dokusunda Doğal Güç', 'Natural strength for joints and connective tissue',
                   'Fuerza natural para articulaciones y tejido conectivo', 'Force naturelle pour les articulations et le tissu conjonctif',
                   'Forza naturale per articolazioni e tessuto connettivo', 'Природная сила для суставов и соединительной ткани',
                   'قوة طبيعية للمفاصل والنسيج الضام'),
    'k51_a5_ca': ('Eklem patolojileri ile kas, tendon ve ligament yaralanmalarında doku onarımını, matriks bütünlüğünü ve fonksiyonel iyileşmeyi desteklemek amacıyla geliştirilmiştir.',
                  'Developed to support tissue repair, matrix integrity and functional recovery in joint pathologies and in muscle, tendon and ligament injuries.',
                  'Desarrollado para apoyar la reparación tisular, la integridad de la matriz y la recuperación funcional en patologías articulares y lesiones musculares, tendinosas y ligamentosas.',
                  'Développé pour soutenir la réparation tissulaire, l\'intégrité de la matrice et la récupération fonctionnelle dans les pathologies articulaires et les lésions musculaires, tendineuses et ligamentaires.',
                  'Sviluppato per supportare la riparazione tissutale, l\'integrità della matrice e il recupero funzionale nelle patologie articolari e nelle lesioni di muscoli, tendini e legamenti.',
                  'Разработан для поддержки восстановления тканей, целостности матрикса и функционального восстановления при патологиях суставов, а также повреждениях мышц, сухожилий и связок.',
                  'طُوِّر لدعم إصلاح الأنسجة وسلامة المصفوفة والتعافي الوظيفي في أمراض المفاصل وإصابات العضلات والأوتار والأربطة.'),
    'k51_ar_slg': ('Artroskopi Sonrası Rejeneratif Dokunuş', 'A regenerative touch after arthroscopy', 'Un toque regenerativo tras la artroscopia',
                   'Une touche régénérative après l\'arthroscopie', 'Un tocco rigenerativo dopo l\'artroscopia',
                   'Регенеративная поддержка после артроскопии', 'لمسة تجديدية بعد تنظير المفصل'),
    'k51_ar_ca': ('Artroskopi sonrası hasarlı eklem dokularının rejeneratif onarımına ve biyolojik iyileşme süreçlerine destek sağlamak amacıyla geliştirilmiştir.',
                  'Developed to support the regenerative repair of damaged joint tissues and biological healing processes after arthroscopy.',
                  'Desarrollado para apoyar la reparación regenerativa de los tejidos articulares dañados y los procesos de curación biológica tras la artroscopia.',
                  'Développé pour soutenir la réparation régénérative des tissus articulaires lésés et les processus de cicatrisation biologique après une arthroscopie.',
                  'Sviluppato per supportare la riparazione rigenerativa dei tessuti articolari danneggiati e i processi di guarigione biologica dopo l\'artroscopia.',
                  'Разработан для поддержки регенеративного восстановления повреждённых тканей сустава и процессов биологического заживления после артроскопии.',
                  'طُوِّر لدعم الإصلاح التجديدي لأنسجة المفصل المتضررة وعمليات الشفاء البيولوجي بعد تنظير المفصل.'),
    # madde 3 — Collygen GCR
    'k51_cg_slg': ('Yönlendirilmiş Kıkırdak Rejenerasyonu için **Tip I Kolajen Membran**', '**Type I collagen membrane** for guided cartilage regeneration',
                   '**Membrana de colágeno tipo I** para la regeneración guiada del cartílago',
                   '**Membrane de collagène de type I** pour la régénération cartilagineuse guidée',
                   '**Membrana di collagene di tipo I** per la rigenerazione guidata della cartilagine',
                   '**Коллагеновая мембрана I типа** для направленной регенерации хряща', '**غشاء كولاجين من النوع الأول** لتجديد الغضروف الموجَّه'),
    'k51_cg_d': ('Fokal kıkırdak defektlerinde biyolojik onarımı ve doku rejenerasyonunu desteklemek üzere geliştirilmiş, yüksek saflıkta Tip I atelokolajen içeren, tamamen rezorbe olabilen biyolojik membran.',
                 'A fully resorbable biological membrane containing high-purity type I atelocollagen, developed to support biological repair and tissue regeneration in focal cartilage defects.',
                 'Membrana biológica totalmente reabsorbible con atelocolágeno tipo I de alta pureza, desarrollada para apoyar la reparación biológica y la regeneración tisular en defectos focales del cartílago.',
                 'Membrane biologique entièrement résorbable contenant de l\'atélocollagène de type I de haute pureté, développée pour soutenir la réparation biologique et la régénération tissulaire des défauts cartilagineux focaux.',
                 'Membrana biologica completamente riassorbibile contenente atelocollagene di tipo I ad alta purezza, sviluppata per supportare la riparazione biologica e la rigenerazione tissutale nei difetti cartilaginei focali.',
                 'Полностью рассасывающаяся биологическая мембрана с высокоочищенным ателоколлагеном I типа, разработанная для поддержки биологического восстановления и регенерации тканей при очаговых дефектах хряща.',
                 'غشاء بيولوجي قابل للامتصاص بالكامل يحتوي على أتيلوكولاجين عالي النقاء من النوع الأول، طُوِّر لدعم الإصلاح البيولوجي وتجديد الأنسجة في عيوب الغضروف البؤرية.'),
    'k51_cg_c1': ('Travmatik ve dejeneratif fokal kıkırdak defektleri', 'Traumatic and degenerative focal cartilage defects',
                  'Defectos focales del cartílago traumáticos y degenerativos', 'Défauts cartilagineux focaux traumatiques et dégénératifs',
                  'Difetti cartilaginei focali traumatici e degenerativi', 'Травматические и дегенеративные очаговые дефекты хряща',
                  'عيوب الغضروف البؤرية الرضحية والتنكسية'),
    'k51_cg_c2': ('Grade III–IV kondral ve osteokondral lezyonlar (Outerbridge)', 'Grade III–IV chondral and osteochondral lesions (Outerbridge)',
                  'Lesiones condrales y osteocondrales de grado III–IV (Outerbridge)', 'Lésions chondrales et ostéochondrales de grade III–IV (Outerbridge)',
                  'Lesioni condrali e osteocondrali di grado III–IV (Outerbridge)', 'Хондральные и остеохондральные поражения III–IV степени (Outerbridge)',
                  'الآفات الغضروفية والعظمية الغضروفية من الدرجة III–IV (Outerbridge)'),
    'k51_cg_c3': ('1–8 cm² defekt alanı', 'Defect area of 1–8 cm²', 'Área de defecto de 1–8 cm²', 'Surface de défaut de 1 à 8 cm²',
                  'Area del difetto di 1–8 cm²', 'Площадь дефекта 1–8 см²', 'مساحة العيب 1–8 سم²'),
    'k51_cg_mo': ('MEMBRAN SEÇENEKLERİ', 'MEMBRANE OPTIONS', 'OPCIONES DE MEMBRANA', 'OPTIONS DE MEMBRANE', 'OPZIONI DI MEMBRANA',
                  'ВАРИАНТЫ МЕМБРАНЫ', 'خيارات الغشاء'),
    'k51_cg_o1': ('30 × 40 × 0,2 mm', '30 × 40 × 0.2 mm', '30 × 40 × 0,2 mm', '30 × 40 × 0,2 mm', '30 × 40 × 0,2 mm', '30 × 40 × 0,2 мм', '30 × 40 × 0.2 mm'),
    'k51_cg_o2': ('50 × 50 × 0,2 mm', '50 × 50 × 0.2 mm', '50 × 50 × 0,2 mm', '50 × 50 × 0,2 mm', '50 × 50 × 0,2 mm', '50 × 50 × 0,2 мм', '50 × 50 × 0.2 mm'),
    # madde 3 — Collpeak
    'k51_cp_ey': ('HİDROLİZE KOLAJEN · LİKİT ŞASE', 'HYDROLYSED COLLAGEN · LIQUID SACHET', 'COLÁGENO HIDROLIZADO · SOBRE LÍQUIDO',
                  'COLLAGÈNE HYDROLYSÉ · SACHET LIQUIDE', 'COLLAGENE IDROLIZZATO · BUSTINA LIQUIDA', 'ГИДРОЛИЗОВАННЫЙ КОЛЛАГЕН · ЖИДКИЙ САШЕ',
                  'كولاجين مُحلمَه · كيس سائل'),
    'k51_cp_tn': ('Likit Hidrolize Kolajen, Hyaluronik Asit, Devil\'s Claw Ekstresi, Kondroitin Sülfat İçeren Takviye Edici Gıda',
                  'Food supplement containing liquid hydrolysed collagen, hyaluronic acid, devil\'s claw extract and chondroitin sulphate',
                  'Complemento alimenticio con colágeno hidrolizado líquido, ácido hialurónico, extracto de harpagofito y sulfato de condroitina',
                  'Complément alimentaire contenant du collagène hydrolysé liquide, de l\'acide hyaluronique, de l\'extrait de griffe du diable et du sulfate de chondroïtine',
                  'Integratore alimentare contenente collagene idrolizzato liquido, acido ialuronico, estratto di artiglio del diavolo e condroitin solfato',
                  'Биологически активная добавка с жидким гидролизованным коллагеном, гиалуроновой кислотой, экстрактом когтя дьявола и хондроитинсульфатом',
                  'مكمّل غذائي يحتوي على كولاجين مُحلمَه سائل وحمض الهيالورونيك ومستخلص مخلب الشيطان وكبريتات الكوندرويتين'),
    'k51_cp_slg': ('Tek Şasede Çok Bileşenli Formülasyon', 'Multi-component formulation in a single sachet', 'Formulación multicomponente en un solo sobre',
                   'Formulation multicomposant en un seul sachet', 'Formulazione multicomponente in un\'unica bustina',
                   'Многокомпонентная формула в одном саше', 'تركيبة متعددة المكوّنات في كيس واحد'),
    'k51_cp_il': ('İçerik', 'Contents', 'Contenido', 'Composition', 'Contenuto', 'Состав', 'المحتوى'),
    'k51_cp_i1': ('Hidrolize Kolajen (Tip I ve II)', 'Hydrolysed collagen (type I and II)', 'Colágeno hidrolizado (tipo I y II)',
                  'Collagène hydrolysé (types I et II)', 'Collagene idrolizzato (tipo I e II)', 'Гидролизованный коллаген (I и II типа)',
                  'كولاجين مُحلمَه (النوعان الأول والثاني)'),
    'k51_cp_i2': ('Metilsülfonilmetan (MSM)', 'Methylsulfonylmethane (MSM)', 'Metilsulfonilmetano (MSM)', 'Méthylsulfonylméthane (MSM)',
                  'Metilsulfonilmetano (MSM)', 'Метилсульфонилметан (MSM)', 'ميثيل سلفونيل ميثان (MSM)'),
    'k51_cp_i3': ('Kondroitin Sülfat', 'Chondroitin sulphate', 'Sulfato de condroitina', 'Sulfate de chondroïtine', 'Condroitin solfato',
                  'Хондроитинсульфат', 'كبريتات الكوندرويتين'),
    'k51_cp_i4': ('Glutatyon', 'Glutathione', 'Glutatión', 'Glutathion', 'Glutatione', 'Глутатион', 'الغلوتاثيون'),
    'k51_cp_i5': ('Akgünlük Ekstresi', 'Frankincense (Boswellia) extract', 'Extracto de incienso (Boswellia)', 'Extrait d\'encens (Boswellia)',
                  'Estratto di incenso (Boswellia)', 'Экстракт ладана (босвеллии)', 'مستخلص اللبان (البوسويليا)'),
    'k51_cp_i6': ('Devil\'s Claw Ekst., Söğüt Kabuğu Ekst., Tip II Kolajen, Vitamin B2, Vitamin D3, Manganez',
                  'Devil\'s claw extract, willow bark extract, type II collagen, vitamin B2, vitamin D3, manganese',
                  'Extracto de harpagofito, extracto de corteza de sauce, colágeno tipo II, vitamina B2, vitamina D3, manganeso',
                  'Extrait de griffe du diable, extrait d\'écorce de saule, collagène de type II, vitamine B2, vitamine D3, manganèse',
                  'Estratto di artiglio del diavolo, estratto di corteccia di salice, collagene di tipo II, vitamina B2, vitamina D3, manganese',
                  'Экстракт когтя дьявола, экстракт коры ивы, коллаген II типа, витамин B2, витамин D3, марганец',
                  'مستخلص مخلب الشيطان، مستخلص لحاء الصفصاف، كولاجين من النوع الثاني، فيتامين B2، فيتامين D3، المنغنيز'),
    'k51_cp_t1': ('5.000 mg Hidrolize Kolajen', '5,000 mg hydrolysed collagen', '5.000 mg de colágeno hidrolizado', '5 000 mg de collagène hydrolysé',
                  '5.000 mg di collagene idrolizzato', '5000 мг гидролизованного коллагена', '5000 ملغ كولاجين مُحلمَه'),
    'k51_cp_t2': ('30 likit şase × 30 ml', '30 liquid sachets × 30 ml', '30 sobres líquidos × 30 ml', '30 sachets liquides × 30 ml',
                  '30 bustine liquide × 30 ml', '30 жидких саше × 30 мл', '30 كيساً سائلاً × 30 مل'),
    'k51_cp_t3': ('Günde 1 şase', '1 sachet per day', '1 sobre al día', '1 sachet par jour', '1 bustina al giorno', '1 саше в день', 'كيس واحد يومياً'),
    'k51_cp_d': ('Özel formülasyonu ile eklem ve kıkırdak yapısının desteklenmesine ve hareket özgürlüğünün korunmasına katkı sunarken; kemik ve bağ dokuların yapısal bütünlüğünü destekleyen kapsamlı bir günlük destek yaklaşımı sunar.',
                 'With its special formulation, it contributes to supporting joint and cartilage structure and maintaining freedom of movement, while offering a comprehensive daily support approach for the structural integrity of bones and connective tissues.',
                 'Con su formulación especial, contribuye a apoyar la estructura articular y del cartílago y a mantener la libertad de movimiento, a la vez que ofrece un enfoque integral de apoyo diario para la integridad estructural de huesos y tejidos conectivos.',
                 'Grâce à sa formulation spéciale, il contribue au soutien de la structure articulaire et cartilagineuse et au maintien de la liberté de mouvement, tout en offrant une approche de soutien quotidien complète pour l\'intégrité structurelle des os et des tissus conjonctifs.',
                 'Grazie alla sua formulazione speciale contribuisce a sostenere la struttura di articolazioni e cartilagine e a mantenere la libertà di movimento, offrendo al contempo un approccio di supporto quotidiano completo per l\'integrità strutturale di ossa e tessuti connettivi.',
                 'Благодаря особой формуле способствует поддержке структуры суставов и хряща и сохранению свободы движений, обеспечивая комплексную ежедневную поддержку структурной целостности костей и соединительной ткани.',
                 'بفضل تركيبته الخاصة، يساهم في دعم بنية المفاصل والغضاريف والحفاظ على حرية الحركة، ويقدّم نهج دعم يومي شامل لسلامة البنية الهيكلية للعظام والأنسجة الضامة.'),
    # madde 4
    'k51_sw_slg': ('Otolog Kemik İliği Kaynaklı Mezenkimal Kök Hücre Ayrıştırma Kiti', 'Kit for isolating autologous bone marrow-derived mesenchymal stem cells',
                   'Kit de separación de células madre mesenquimales autólogas derivadas de médula ósea',
                   'Kit d\'isolement de cellules souches mésenchymateuses autologues issues de la moelle osseuse',
                   'Kit per la separazione di cellule staminali mesenchimali autologhe derivate dal midollo osseo',
                   'Набор для выделения аутологичных мезенхимальных стволовых клеток костного мозга',
                   'مجموعة لفصل الخلايا الجذعية الوسيطة الذاتية المشتقة من نخاع العظم'),
    'k51_sw_d': ('SW-ABMC Kit, hastanın kendi kemik iliğinden rejeneratif potansiyele sahip hücresel konsantre elde edilmesi için geliştirilmiş, tek kullanımlık kapalı sistem teknolojisidir. Elde edilen hücresel konsantrenin hedef dokuya uygulanmasıyla doğal doku onarım ve rejenerasyon süreçlerinin desteklenmesi amaçlanır.',
                 'SW-ABMC Kit is a single-use closed-system technology developed to obtain a cellular concentrate with regenerative potential from the patient\'s own bone marrow. Applying the resulting cellular concentrate to the target tissue aims to support natural tissue repair and regeneration processes.',
                 'SW-ABMC Kit es una tecnología de sistema cerrado de un solo uso desarrollada para obtener un concentrado celular con potencial regenerativo a partir de la médula ósea del propio paciente. La aplicación del concentrado celular obtenido en el tejido diana tiene como objetivo apoyar los procesos naturales de reparación y regeneración tisular.',
                 'SW-ABMC Kit est une technologie à système fermé à usage unique, développée pour obtenir un concentré cellulaire à potentiel régénératif à partir de la moelle osseuse du patient. L\'application du concentré cellulaire obtenu sur le tissu cible vise à soutenir les processus naturels de réparation et de régénération tissulaires.',
                 'SW-ABMC Kit è una tecnologia a sistema chiuso monouso sviluppata per ottenere un concentrato cellulare con potenziale rigenerativo dal midollo osseo del paziente stesso. L\'applicazione del concentrato cellulare ottenuto sul tessuto bersaglio mira a supportare i processi naturali di riparazione e rigenerazione tissutale.',
                 'SW-ABMC Kit — одноразовая технология закрытой системы для получения клеточного концентрата с регенеративным потенциалом из собственного костного мозга пациента. Введение полученного концентрата в целевую ткань направлено на поддержку естественных процессов восстановления и регенерации тканей.',
                 'SW-ABMC Kit تقنية نظام مغلق للاستخدام مرة واحدة، طُوِّرت للحصول على مركّز خلوي ذي إمكانات تجديدية من نخاع العظم الخاص بالمريض. ويهدف تطبيق المركّز الخلوي الناتج على النسيج المستهدف إلى دعم عمليات الإصلاح والتجديد الطبيعية للأنسجة.'),
    'k51_lp_slg': ('Otolog Adipoz Doku Kaynaklı Mezenkimal Kök Hücre Ayrıştırma Kiti', 'Kit for isolating autologous adipose tissue-derived mesenchymal stem cells',
                   'Kit de separación de células madre mesenquimales autólogas derivadas de tejido adiposo',
                   'Kit d\'isolement de cellules souches mésenchymateuses autologues issues du tissu adipeux',
                   'Kit per la separazione di cellule staminali mesenchimali autologhe derivate dal tessuto adiposo',
                   'Набор для выделения аутологичных мезенхимальных стволовых клеток жировой ткани',
                   'مجموعة لفصل الخلايا الجذعية الوسيطة الذاتية المشتقة من النسيج الدهني'),
    'k51_lp_d': ('LIPOCELL MINI, hastanın kendi adipoz dokusunun enzim kullanılmadan, minimal manipülasyon prensibiyle işlenmesini ve hücre açısından zengin fraksiyon içeren doku grefti elde edilmesini sağlayan, tek kullanımlık, steril ve kapalı sistem teknolojisidir.',
                 'LIPOCELL MINI is a single-use, sterile, closed-system technology that processes the patient\'s own adipose tissue without enzymes, following the principle of minimal manipulation, to obtain a tissue graft containing a cell-rich fraction.',
                 'LIPOCELL MINI es una tecnología de sistema cerrado, estéril y de un solo uso que permite procesar el tejido adiposo del propio paciente sin enzimas, según el principio de manipulación mínima, y obtener un injerto tisular con una fracción rica en células.',
                 'LIPOCELL MINI est une technologie à système fermé, stérile et à usage unique, qui permet de traiter le tissu adipeux du patient sans enzyme, selon le principe de manipulation minimale, et d\'obtenir un greffon tissulaire contenant une fraction riche en cellules.',
                 'LIPOCELL MINI è una tecnologia a sistema chiuso, sterile e monouso che consente di trattare il tessuto adiposo del paziente senza enzimi, secondo il principio della manipolazione minima, e di ottenere un innesto tissutale contenente una frazione ricca di cellule.',
                 'LIPOCELL MINI — одноразовая стерильная технология закрытой системы, позволяющая обрабатывать собственную жировую ткань пациента без ферментов по принципу минимальной манипуляции и получать тканевый трансплантат, содержащий богатую клетками фракцию.',
                 'LIPOCELL MINI تقنية نظام مغلق معقّمة للاستخدام مرة واحدة، تتيح معالجة النسيج الدهني الخاص بالمريض دون استخدام الإنزيمات وفق مبدأ الحد الأدنى من المعالجة، والحصول على طُعم نسيجي يحتوي على جزء غني بالخلايا.'),
    'k51_svf': ('**SVF (Stromal Vasküler Fraksiyon) seçeneği mevcuttur.**', '**SVF (stromal vascular fraction) option available.**',
                '**Opción de SVF (fracción vascular estromal) disponible.**', '**Option SVF (fraction vasculaire stromale) disponible.**',
                '**Disponibile l\'opzione SVF (frazione vascolare stromale).**', '**Доступен вариант с SVF (стромально-васкулярная фракция).**',
                '**يتوفر خيار SVF (الجزء الوعائي اللحمي).**'),
    'k51_mx_slg': ('Otolog Adipoz Doku Kaynaklı **Eksozom ve Kök Hücre Ayrıştırma** Sistemi',
                   'Autologous adipose tissue-derived **exosome and stem cell isolation** system',
                   'Sistema de **separación de exosomas y células madre** autólogos derivados de tejido adiposo',
                   'Système d\'**isolement d\'exosomes et de cellules souches** autologues issus du tissu adipeux',
                   'Sistema di **separazione di esosomi e cellule staminali** autologhe derivate dal tessuto adiposo',
                   'Система **выделения экзосом и стволовых клеток** из аутологичной жировой ткани',
                   'نظام **فصل الإكسوسومات والخلايا الجذعية** الذاتية المشتقة من النسيج الدهني'),
    'k51_mx_d': ('**MILLIEXO**, hücresel aktivasyonu ve eksozom salınımını etkin biçimde tetikleyen yenilikçi bir teknolojidir. 3 etkili bileşeni senfonik bir uyumla birleştirerek; ortopediden medikal estetiğe, ürolojiden jinekolojiye kadar çok sayıda alanda bütüncül ve otolog bir rejeneratif yaklaşım sunar.',
                 '**MILLIEXO** is an innovative technology that effectively triggers cellular activation and exosome release. By combining 3 effective components in symphonic harmony, it offers a holistic, autologous regenerative approach across many fields, from orthopaedics to medical aesthetics and from urology to gynaecology.',
                 '**MILLIEXO** es una tecnología innovadora que estimula eficazmente la activación celular y la liberación de exosomas. Al combinar 3 componentes eficaces en una armonía sinfónica, ofrece un enfoque regenerativo integral y autólogo en numerosos campos, desde la ortopedia hasta la medicina estética y desde la urología hasta la ginecología.',
                 '**MILLIEXO** est une technologie innovante qui déclenche efficacement l\'activation cellulaire et la libération d\'exosomes. En associant 3 composants efficaces dans une harmonie symphonique, elle offre une approche régénérative globale et autologue dans de nombreux domaines, de l\'orthopédie à la médecine esthétique, de l\'urologie à la gynécologie.',
                 '**MILLIEXO** è una tecnologia innovativa che stimola efficacemente l\'attivazione cellulare e il rilascio di esosomi. Combinando 3 componenti efficaci in un\'armonia sinfonica, offre un approccio rigenerativo integrato e autologo in numerosi ambiti, dall\'ortopedia alla medicina estetica, dall\'urologia alla ginecologia.',
                 '**MILLIEXO** — инновационная технология, эффективно запускающая клеточную активацию и высвобождение экзосом. Объединяя 3 действующих компонента в симфонической гармонии, она предлагает комплексный аутологичный регенеративный подход во многих областях — от ортопедии до эстетической медицины, от урологии до гинекологии.',
                 '**MILLIEXO** تقنية مبتكرة تحفّز بفعالية التنشيط الخلوي وإطلاق الإكسوسومات. ومن خلال الجمع بين 3 مكوّنات فعّالة في تناغم سيمفوني، تقدّم نهجاً تجديدياً ذاتياً وشاملاً في مجالات عديدة، من جراحة العظام إلى الطب التجميلي، ومن المسالك البولية إلى أمراض النساء.'),
    'k51_mx_sys': ('**Milliexo Lab** + **Milliexo Kit** — Otolog eksozom için yeni nesil inovatif kit',
                   '**Milliexo Lab** + **Milliexo Kit** — a new-generation innovative kit for autologous exosomes',
                   '**Milliexo Lab** + **Milliexo Kit** — kit innovador de nueva generación para exosomas autólogos',
                   '**Milliexo Lab** + **Milliexo Kit** — kit innovant de nouvelle génération pour exosomes autologues',
                   '**Milliexo Lab** + **Milliexo Kit** — kit innovativo di nuova generazione per esosomi autologhi',
                   '**Milliexo Lab** + **Milliexo Kit** — инновационный набор нового поколения для аутологичных экзосом',
                   '**Milliexo Lab** + **Milliexo Kit** — مجموعة مبتكرة من الجيل الجديد للإكسوسومات الذاتية'),
    'k51_mx_sl': ('HÜCRESEL İLETİŞİM VE DÖNÜŞÜMÜN BİYOLOJİK SENFONİSİ', 'THE BIOLOGICAL SYMPHONY OF CELLULAR COMMUNICATION AND TRANSFORMATION',
                  'LA SINFONÍA BIOLÓGICA DE LA COMUNICACIÓN Y LA TRANSFORMACIÓN CELULAR',
                  'LA SYMPHONIE BIOLOGIQUE DE LA COMMUNICATION ET DE LA TRANSFORMATION CELLULAIRES',
                  'LA SINFONIA BIOLOGICA DELLA COMUNICAZIONE E DELLA TRASFORMAZIONE CELLULARE',
                  'БИОЛОГИЧЕСКАЯ СИМФОНИЯ КЛЕТОЧНОЙ КОММУНИКАЦИИ И ТРАНСФОРМАЦИИ', 'السيمفونية البيولوجية للتواصل والتحوّل الخلوي'),
    'k51_mx_c1': ('Milliexo ile', 'With Milliexo', 'Con Milliexo', 'Avec Milliexo', 'Con Milliexo', 'С Milliexo', 'مع Milliexo'),
    'k51_mx_c2': ('TEK SİSTEMDE BULUŞUYOR', 'UNITED IN ONE SYSTEM', 'UNIDOS EN UN SOLO SISTEMA', 'RÉUNIS DANS UN SEUL SYSTÈME',
                  'UNITI IN UN UNICO SISTEMA', 'ОБЪЕДИНЕНЫ В ОДНОЙ СИСТЕМЕ', 'مجتمعة في نظام واحد'),
    'k51_mx_b1a': ('Adipoz Dokunun', 'Adipose tissue', 'Tejido adiposo', 'Tissu adipeux', 'Tessuto adiposo', 'Жировая ткань', 'النسيج الدهني'),
    'k51_mx_b1b': ('VİSKO SUPLEMANTASYON ETKİSİ', 'VISCOSUPPLEMENTATION EFFECT', 'EFECTO DE VISCOSUPLEMENTACIÓN', 'EFFET DE VISCOSUPPLÉMENTATION',
                   'EFFETTO DI VISCOSUPPLEMENTAZIONE', 'ЭФФЕКТ ВИСКОСУППЛЕМЕНТАЦИИ', 'تأثير المكمّلات اللزجة'),
    'k51_mx_b2a': ('Mezenkimal Kök Hücrelerin', 'Mesenchymal stem cells', 'Células madre mesenquimales', 'Cellules souches mésenchymateuses',
                   'Cellule staminali mesenchimali', 'Мезенхимальные стволовые клетки', 'الخلايا الجذعية الوسيطة'),
    'k51_mx_b2b': ('REJENERATİF GÜCÜ', 'REGENERATIVE POWER', 'PODER REGENERATIVO', 'POUVOIR RÉGÉNÉRATIF', 'POTERE RIGENERATIVO',
                   'РЕГЕНЕРАТИВНАЯ СИЛА', 'القوة التجديدية'),
    'k51_mx_b3a': ('Eksozomların', 'Exosomes', 'Exosomas', 'Exosomes', 'Esosomi', 'Экзосомы', 'الإكسوسومات'),
    'k51_mx_b3b': ('HÜCRESEL İLETİŞİM KAPASİTESİ', 'CELLULAR COMMUNICATION CAPACITY', 'CAPACIDAD DE COMUNICACIÓN CELULAR',
                   'CAPACITÉ DE COMMUNICATION CELLULAIRE', 'CAPACITÀ DI COMUNICAZIONE CELLULARE', 'СПОСОБНОСТЬ К КЛЕТОЧНОЙ КОММУНИКАЦИИ',
                   'قدرة التواصل الخلوي'),
}

# ---------------------------------------------------------------- ürün verisi (ürün adına göre; m = madde)
_HA_ROWS = lambda c, ms, mw: [['k51_l_ha', c], ['k51_l_ms', ms], ['k51_l_mw', mw]]
_KIT_OZ = lambda o2, o3: [['seq', 'k36_ap_o1t', 'k36_ap_o1d'], ['syn', 'k36_ap_o2t', o2], ['tgt', 'k36_ap_o3t', o3], ['doc', 'k36_ap_o4t', 'k51_o4']]
_BP = {'rows': _HA_ROWS('k51_c75', 'k51_lincr', ['k51_bp_mw1', 'k51_bp_mw2']), 'ca': 'k51_bp_ca', 'par': 'k51_bp_p', 'rz': ['it']}
UD51 = {
    'Regenflex Starter': {'m': 1, 'rows': _HA_ROWS('k51_c32', 'k51_lin', 'k51_mw812'), 'ca': 'k51_ca_ha', 'not': 'k51_not_rg', 'rz': ['it']},
    'Inartro': {'m': 1, 'rows': _HA_ROWS('k51_c48', 'k51_lin', 'k51_mw812'), 'ca': 'k51_ca_ha', 'not': 'k51_not_rg', 'rz': ['it']},
    'Regenflex T&M': {'m': 1, 'slg': 'k51_tm_slg', 'rows': _HA_ROWS('k51_c32', 'k51_lin', ['k51_kd2', 'k51_kd100', 'k51_kd200', 'k51_kd500', 'k51_kd1000']),
                      'ca': 'k51_tm_ca', 'box': 'fan', 'not': 'k51_not_rg', 'rz': ['it']},
    'Regenflex BIOPLUS': dict(_BP, m=1, **{'not': 'k51_not_rg'}),
    'SYNCRO FORTE': dict(_BP, m=1, **{'not': 'k51_not_bf'}),
    'ArthroPlus Kit': {'m': 2, 'slg': 'k51_ap_slg', 'd': 'k51_ap_d', 'gap': 'k51_gap',
                       'faz': [['k51_f_kp', 'k51_p_a5', 'k51_f_ma'], ['k51_f_cr', 'k51_p_bp', 'k51_f_vd']], 'oz': _KIT_OZ('k51_o2_ap', 'k51_o3_ek')},
    'PlusFlex Kit': {'m': 2, 'slg': 'k51_pf_slg', 'd': 'k51_pf_d', 'gap': 'k51_gap',
                     'faz': [['k51_f_kp', 'k51_p_a5', 'k51_f_ma'], ['k51_f_cr', 'k51_p_bp', 'k51_f_vd']], 'oz': _KIT_OZ('k51_o2_pf', 'k51_o3_kt')},
    'Regenflex Kit': {'m': 2, 'slg': 'k51_rk_slg', 'd': 'k51_rk_d', 'gap': 'k51_gap', 'amb': 0,
                      'faz': [['k51_f_dz', 'k51_p_st', 'k51_f_bh'], ['k51_f_cr', 'k51_p_bp', 'k51_f_vd']], 'oz': _KIT_OZ('k51_o2_ap', 'k51_o3_ek')},
    'Arthrys 2 mg': {'m': 3, 'dz': 'k51_a2_dz', 'slg': 'k51_a2_slg', 'd': 'k51_ar_d', 'ex': 'arf', 'ca': 'k51_a2_ca', 'rz': ['it']},
    'Arthrys 5 mg': {'m': 3, 'dz': 'k51_a5_dz', 'slg': 'k51_a5_slg', 'd': 'k51_ar_d', 'ex': 'arf', 'ca': 'k51_a5_ca', 'rz': ['it']},
    'Arthrys Regain': {'m': 3, 'dz': 'k51_ar_dz', 'slg': 'k51_ar_slg', 'd': 'k51_ar_d', 'ex': 'arf', 'ca': 'k51_ar_ca', 'rz': ['it']},
    'Collygen GCR': {'m': 3, 'slg': 'k51_cg_slg', 'd': 'k51_cg_d', 'ex': 'cg'},
    'Collpeak': {'m': 3, 'ey': 'k51_cp_ey', 'dz': 'k51_cp_tn', 'slg': 'k51_cp_slg', 'd': 'k51_cp_d',
                 'rows': [['k51_cp_il', ['k51_cp_i1', 'k51_cp_i2', 'k51_cp_i3', 'k51_cp_i4', 'k51_cp_i5', 'k51_cp_i6']]],
                 'tags': ['k51_cp_t1', 'k51_cp_t2', 'k51_cp_t3']},
    'SW-ABMC (BMAC)': {'m': 4, 'slg': 'k51_sw_slg', 'd': 'k51_sw_d', 'rz': ['ce', 'kr']},
    'Lipocell Mini + SVF': {'m': 4, 'slg': 'k51_lp_slg', 'd': 'k51_lp_d', 'svf': 1, 'rz': ['ceit', 'it']},
    'Milliexo': {'m': 4, 'slg': 'k51_mx_slg', 'd': 'k51_mx_d', 'svf': 1, 'sys': 'k51_mx_sys', 'ex': 'mx', 'rz': ['ce', 'it']},
}
# görünen ad (iç ad → yeni yazım) ve adres eşlemesi
REN51 = {1: [('"n": "Regenflex Bio-Plus"', '"n": "Regenflex BIOPLUS"', 1), ("'Regenflex Bio-Plus'", "'Regenflex BIOPLUS'", 3),
             ('"n": "Synchro Forte"', '"n": "SYNCRO FORTE"', 1)],
         3: [('"n": "Collygen Membran"', '"n": "Collygen GCR"', 1)]}
SLA51 = {1: {'Regenflex BIOPLUS': 'regenflex-bio-plus', 'SYNCRO FORTE': 'synchro-forte'}, 3: {'Collygen GCR': 'collygen-membran'}}
SLU51 = {1: {'regenflex-bioplus': 'regenflex-bio-plus', 'syncro-forte': 'synchro-forte'}, 3: {'collygen-gcr': 'collygen-membran'}}

JS51 = r"""
/* ===== Revize 51: ürün açıklamaları — ortak şablon bloğu (kurumsal ürün sayfası + Pro ürün görünümü) ===== */
window.UD51=__UD__;window.SLA51=__SLA__;window.SLU51=__SLU__;
(function(){
 const tr=k=>{if(!k)return'';const v=window.IF&&IF.tr?IF.tr(k):k;return v&&v!==k?v:'';};
 const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const B=()=>window.IF_BASE||'',RZD=()=>B()+'media/urun/rozet/';
 const rich=s=>esc(s).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/__(.+?)__/g,'<u>$1</u>').replace(/\^\^(.+?)\^\^/g,'<b class="k51-ac">$1</b>')
  .replace(/\{\{BIO\}\}/g,'<img class="k51-bio" src="'+RZD()+'biorivolumetria.png" alt="BIORIVOLUMETRIA" width="262" height="40">');
 const rt=k=>rich(tr(k)),bd=t=>/[\u0600-\u06FF]/.test(t)?t:'<bdi dir="ltr">'+t+'</bdi>',val=v=>Array.isArray(v)?'<ul>'+v.map(x=>'<li>'+bd(rt(x))+'</li>').join('')+'</ul>':bd(rt(v));
 const CE='<svg class="k51-ce" viewBox="0 0 46 32" aria-hidden="true"><path d="M19 4.2a11.8 11.8 0 1 0 0 23.6M41 4.2a11.8 11.8 0 1 0 0 23.6M29.6 16H39"/></svg>';
 const KR='<svg class="k51-rzs" viewBox="0 0 330 96" role="img" aria-label="Made in Korea"><rect x="8" y="8" width="314" height="44" fill="#fff" stroke="#B8C0C6" stroke-width="2"/>'
  +'<g transform="translate(165 30)"><path d="M-15 0a15 15 0 0 1 30 0a7.5 7.5 0 0 1-15 0a7.5 7.5 0 0 0-15 0z" fill="#CD2E3A"/><path d="M-15 0a15 15 0 0 0 30 0a7.5 7.5 0 0 1-15 0a7.5 7.5 0 0 0-15 0z" fill="#0047A0"/></g>'
  +'<g fill="#2B2B2B"><rect x="112" y="16" width="20" height="3"/><rect x="112" y="22" width="20" height="3"/><rect x="112" y="28" width="20" height="3"/>'
  +'<rect x="198" y="31" width="20" height="3"/><rect x="198" y="37" width="8" height="3"/><rect x="210" y="37" width="8" height="3"/><rect x="198" y="43" width="20" height="3"/></g>'
  +'<text x="165" y="86" text-anchor="middle" font-family="Poppins,Arial,sans-serif" font-weight="700" font-size="27" letter-spacing="5" fill="#5F6B73">MADE IN KOREA</text></svg>';
 const RZ={it:()=>'<img class="k51-rzi" src="'+RZD()+'made-in-italy.webp" alt="Made in Italy" width="330" height="96">',
  ce:()=>'<span class="k51-rzce" role="img" aria-label="CE">'+CE+'</span>',
  kr:()=>KR,
  ceit:()=>((window.IF&&IF.lang)||'tr')==='tr'?'<img class="k51-rzi" src="'+RZD()+'ce-italyan-mensei.webp" alt="CE · '+esc(tr('k51_rz_ceit'))+'" width="111" height="58">'
   :'<span class="k51-rzce k51-rzt" role="img" aria-label="CE · '+esc(tr('k51_rz_ceit'))+'">'+CE+'<i aria-hidden="true"></i><span aria-hidden="true">'+esc(tr('k51_rz_ceit'))+'</span></span>'};
 const FAN='<div class="k51-fanf"><figure><svg viewBox="0 0 160 90" aria-hidden="true"><rect x="8" y="46" width="144" height="22" rx="11" class="t"/>'
  +'<path d="M44 8l30 44" class="n"/><circle cx="76" cy="55" r="11" class="d"/></svg><figcaption class="r">__IG__</figcaption></figure>'
  +'<figure><svg viewBox="0 0 160 90" aria-hidden="true"><rect x="8" y="46" width="144" height="22" rx="11" class="t"/><path d="M20 10l58 46" class="n"/>'
  +'<path d="M78 56L30 52M78 56L54 50M78 56l26-4M78 56l52 0M78 56L44 60M78 56l40 6" class="f"/>'
  +'<g class="d"><circle cx="30" cy="53" r="3.4"/><circle cx="50" cy="51" r="3.4"/><circle cx="104" cy="52" r="3.4"/><circle cx="130" cy="56" r="3.4"/><circle cx="44" cy="60" r="3.4"/><circle cx="118" cy="62" r="3.4"/><circle cx="78" cy="57" r="3.4"/></g></svg>'
  +'<figcaption class="g">__KN__</figcaption></figure></div>';
 const ICG=['<path d="M4 15c3-5 13-5 16 0"/><path d="M6 15v4h12v-4"/><path d="M10 11.5l1.2 1.6 1.4-2.6"/>',
  '<path d="M4 8h16M4 12h16M4 16h10"/><path d="M17 15l3 3-3 3"/>','<rect x="4.5" y="4.5" width="15" height="15" rx="2"/><path d="M4.5 9.5h3M4.5 14.5h3M9.5 4.5v3M14.5 4.5v3"/>'];
 function ex(x){
  if(x.ex==='arf')return '<div class="k51-arf"><h3>'+esc(tr('k51_ar_fl'))+'</h3><div class="k51-fg">'
   +[[['k51_c_gly','k51_c_pro','k51_c_hyp'],'k51_ar_n1'],[['k51_c_vc','k51_c_mg'],'k51_ar_n2']].map(g=>'<div class="k51-fgg"><ul>'+g[0].map(c=>'<li>'+esc(tr(c))+'</li>').join('')+'</ul><p>'+esc(tr(g[1]))+'</p></div>').join('')+'</div></div>';
  if(x.ex==='cg')return '<div class="k51-ca"><h3>'+esc(tr('k51_l_ca'))+'</h3><ul class="k51-ic">'+['k51_cg_c1','k51_cg_c2','k51_cg_c3'].map((k,i)=>'<li><span><svg viewBox="0 0 24 24" aria-hidden="true">'+ICG[i]+'</svg></span>'+esc(tr(k))+'</li>').join('')+'</ul></div>'
   +'<div class="k51-mo"><h3>'+esc(tr('k51_cg_mo'))+'</h3><ul>'+['k51_cg_o1','k51_cg_o2'].map(k=>'<li>'+esc(tr(k))+'</li>').join('')+'</ul></div>';
  if(x.ex==='mx')return '<p class="k51-sl">'+esc(tr('k51_mx_sl'))+'</p><div class="k51-mx"><div class="k51-mxc"><small>'+esc(tr('k51_mx_c1'))+'</small><b>'+esc(tr('k51_mx_c2'))+'</b></div><ol>'
   +[1,2,3].map(i=>'<li><small>'+esc(tr('k51_mx_b'+i+'a'))+'</small><b>'+esc(tr('k51_mx_b'+i+'b'))+'</b></li>').join('')+'</ol></div>';
  return '';}
 /* ortak blok: teknik satırlar · klinik alan · özel kutu · ek blok · SVF · sistem · üretim notu · rozetler */
 window.k51Html=function(x){let h='';
  if(x.tags)h+='<ul class="k51-tags">'+x.tags.map(k=>'<li>'+esc(tr(k))+'</li>').join('')+'</ul>';
  if(x.rows&&x.rows.length)h+='<dl class="k51-tk">'+x.rows.map(r=>'<div><dt>'+esc(tr(r[0]))+'</dt><dd>'+val(r[1])+'</dd></div>').join('')+'</dl>';
  if(x.ca)h+='<div class="k51-ca"><h3>'+esc(tr('k51_l_ca'))+'</h3><p>'+rt(x.ca)+'</p></div>';
  if(x.box==='fan')h+='<div class="k51-box"><h3>'+rt('k51_fan_t').replace(' | ',' <span>|</span> ')+'</h3><ul class="k51-ok">'+['k51_fan_1','k51_fan_2','k51_fan_3'].map(k=>'<li>'+esc(tr(k))+'</li>').join('')+'</ul>'
   +FAN.replace('__IG__',esc(tr('k51_fan_ig'))).replace('__KN__',esc(tr('k51_fan_kn')))+'</div>';
  if(x.par)h+='<p class="k51-par">'+rt(x.par)+'</p>';
  h+=ex(x);
  if(x.svf)h+='<p class="k51-svf"><span aria-hidden="true">❖</span> '+rt('k51_svf')+'</p>';
  if(x.sys)h+='<p class="k51-sys"><span>'+esc(tr('k51_l_sys'))+'</span> '+rt(x.sys)+'</p>';
  if(x.not)h+='<p class="k51-not"><em>'+rt(x.not)+'</em></p>';
  if(x.rz&&x.rz.length)h+='<div class="k51-rz" role="group" aria-label="'+esc(tr('k51_rz_h'))+'">'+x.rz.map(r=>RZ[r]?RZ[r]():'').join('')+'</div>';
  return h;};
 /* kurumsal ürün sayfası: Revize 36 şablonunun üstüne (k36Det'ten hemen sonra) */
 window.k51Det=function(p){const x=UD51[p.n],D=document.getElementById('ucD');if(!x||!D)return;const hd=D.querySelector('.k36-hd');if(!hd)return;
  hd.querySelectorAll('.k51,.k51-dz').forEach(e=>e.remove());
  const h1=hd.querySelector('.k36-h'),slg=hd.querySelector('.k36-slg'),ps=hd.querySelector('.k36-p'),ey=hd.querySelector('.k36-ey');
  if(x.ey&&ey)ey.textContent=tr(x.ey);
  if(x.dz&&h1)h1.insertAdjacentHTML('afterend','<p class="k51-dz">'+esc(tr(x.dz))+'</p>');
  if(slg&&x.slg)slg.innerHTML=rt(x.slg);
  if(ps){if(x.d)ps.innerHTML=rt(x.d);else ps.remove();}
  const at=hd.querySelector('.k36-p')||slg||hd.querySelector('.k51-dz')||h1,b=k51Html(x);
  if(b&&at)at.insertAdjacentHTML('afterend','<div class="k51">'+b+'</div>');
  const ol=D.querySelector('.k36-faz');
  if(ol&&x.gap){ol.classList.add('k51-gp');const li=ol.children;if(li[1])li[1].dataset.gap=tr(x.gap);if(x.amb!=null&&li[x.amb])li[x.amb].classList.add('k51-amb');}
 };
 /* Pro ürün görünümü: aynı metinler (yakınlaştırma kartı, kısa açıklamanın yerine) */
 window.k51Pro=function(p){const z=document.getElementById('zoom');if(!z)return;z.querySelectorAll('.k51').forEach(e=>e.remove());
  const l=z.querySelector('.z-lede');if(l)l.hidden=false;const x=p&&UD51[p.n];if(!x)return;
  const R=['I','II','III','IV'];let h='';
  if(x.dz)h+='<p class="k51-dz">'+esc(tr(x.dz))+'</p>';
  if(x.slg)h+='<p class="k51-pslg">'+rt(x.slg)+'</p>';
  if(x.d)h+='<p class="k51-pd">'+rt(x.d)+'</p>';
  if(x.faz)h+='<ol class="k51-pfz">'+x.faz.map((f,i)=>'<li'+(x.amb===i?' class="k51-amb"':'')+'><span>'+esc(tr('k36_faz')+' '+R[i])+'</span><b>'+esc(tr(f[0]))+'</b><strong>'+esc(tr(f[1]))+'</strong><small>'+esc(tr(f[2]))+'</small></li>'
   +(i===0&&x.gap?'<li class="k51-pgap" aria-hidden="true">↓ '+esc(tr(x.gap))+'</li>':'')).join('')+'</ol>';
  h+=k51Html(x);
  if(x.oz)h+='<dl class="k51-poz">'+x.oz.map(o=>'<div><dt>'+esc(tr(o[1]))+'</dt><dd>'+esc(tr(o[2]))+'</dd></div>').join('')+'</dl>';
  if(!h)return;if(l)l.hidden=true;
  const d=document.createElement('div');d.className='k51 k51-pro';d.innerHTML=h;if(l)l.after(d);else{const b=z.querySelector('.z-body');if(b)b.prepend(d);}
 };
 setTimeout(()=>{if(window.IF&&IF.onLang)IF.onLang.push(()=>setTimeout(()=>{if(IF.mode==='pro'&&window.IF_CUR){const P=((window.IFD||{}).PRODS||[]).find(q=>q.n===IF_CUR);if(P)k51Pro(P);}},0));},0);
})();
"""

CSS51 = r"""
/* ===== Revize 51: ürün açıklamaları — ortak blok ===== */
.k51{margin:18px 0 0;display:flex;flex-direction:column;gap:16px;max-width:64ch}
.k51 h3{margin:0 0 8px;font:700 12.5px/1.3 var(--f-m);letter-spacing:.12em;text-transform:uppercase;color:#1F8F98}
#zoom .k51 h3,#zoom .k51 h4{margin:0 0 8px;font:700 12.5px/1.3 var(--f-m);letter-spacing:.12em;text-transform:uppercase;color:#1F8F98}#zoom .k51-box h3{color:#9A5B1E;letter-spacing:.06em}
.k51 b{font-weight:700;color:#12365F}.k51 u{text-decoration-color:#4CBDB4;text-decoration-thickness:2px;text-underline-offset:3px}
.k51 .k51-ac,.k51-p .k51-ac,#ucD .k36-hd .k51-ac{color:#1B7A76;font-weight:800}
#ucD .k36-hd .k36-p b,#ucD .k36-hd .k36-slg b{font-weight:700;color:#12365F}
#ucD .k36-hd .k36-p u{text-decoration-color:#4CBDB4;text-decoration-thickness:2px;text-underline-offset:3px}
.k51-dz{margin:8px 0 0;font:600 15px/1.45 var(--f-b);color:#5B6B7B}
.k51-tk{margin:0;display:flex;flex-direction:column;border-top:1px solid rgba(18,54,95,.1)}
.k51-tk>div{display:grid;grid-template-columns:minmax(150px,34%) 1fr;gap:6px 18px;padding:11px 0;border-bottom:1px solid rgba(18,54,95,.1)}
.k51-tk dt{font:700 14.5px/1.45 var(--f-b);color:#12365F}
.k51-tk dd{margin:0;font:400 15px/1.55 var(--f-b);color:#33475B}
.k51-tk ul,.k51-mo ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:3px}
.k51-tk li{position:relative;padding-inline-start:16px}.k51-tk li::before{content:"";position:absolute;inset-inline-start:2px;top:.62em;width:6px;height:6px;border-radius:50%;background:#4CBDB4}
.k51-ca{padding:14px 18px;border-inline-start:3px solid #4CBDB4;background:#F4F8FC;border-radius:0 12px 12px 0}
[dir=rtl] .k51-ca{border-radius:12px 0 0 12px}
.k51-ca p{margin:0;font:400 15px/1.65 var(--f-b);color:#33475B}
.k51-box{padding:18px 20px;border:1px solid #F0DDC6;border-radius:16px;background:#FCF5EC}
.k51-box h3{color:#9A5B1E;letter-spacing:.06em}.k51-box h3 span{color:#D4A574;margin:0 4px}
.k51-ok{margin:0 0 14px;padding:0;list-style:none;display:flex;flex-direction:column;gap:6px}
.k51-ok li{position:relative;padding-inline-start:26px;font:500 14.5px/1.5 var(--f-b);color:#3E3A35}
.k51-ok li::before{content:"✓";position:absolute;inset-inline-start:0;top:0;width:18px;height:18px;border-radius:50%;background:#1B7A76;color:#fff;font:700 11px/18px var(--f-b);text-align:center}
.k51-fanf{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.k51-fanf figure{margin:0;padding:10px 10px 12px;background:#fff;border:1px solid #F0DDC6;border-radius:12px;display:flex;flex-direction:column;align-items:center;gap:8px}
.k51-fanf svg{width:100%;max-width:200px;height:auto}
.k51-fanf .t{fill:#F6E3E1;stroke:#E2B8B2;stroke-width:1.2}.k51-fanf .n{stroke:#7A8A97;stroke-width:3;stroke-linecap:round;fill:none}
.k51-fanf .f{stroke:#1B7A76;stroke-width:1.2;stroke-dasharray:3 3;fill:none;opacity:.7}
.k51-fanf figure:first-child .d{fill:#C0392B;opacity:.55}.k51-fanf figure:last-child .d{fill:#1B7A76}
.k51-fanf figcaption{font:700 11.5px/1.2 var(--f-m);letter-spacing:.08em;padding:4px 10px;border-radius:999px;color:#fff}
.k51-fanf figcaption.r{background:#C0392B}.k51-fanf figcaption.g{background:#1E8449}
.k51-par{margin:0;font:400 15px/1.7 var(--f-b);color:#33475B}
.k51-bio{display:inline-block;height:1.1em;width:auto;vertical-align:-.18em;margin:0 2px}
.k51-not{margin:0;font:400 13px/1.55 var(--f-b);color:#6B7B89}.k51-not em{font-style:italic}.k51-not b{color:#4A6074}
.k51-rz{display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px;justify-content:flex-start}
.k51-rz>*{height:28px;width:auto;display:inline-flex;align-items:center}
.k51-rzi{height:28px;width:auto;object-fit:contain}
.k51-rzs{height:28px;width:auto}
.k51-ce{height:22px;width:auto;fill:none;stroke:#6E7880;stroke-width:2.2}
.k51-rzt{gap:7px}.k51-rzt i{width:1px;height:22px;background:#B8C0C6}.k51-rzt span{font:500 9.5px/1.15 var(--f-b);color:#5F6B73;max-width:96px}
.k51-tags{margin:0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:8px}
.k51-tags li{padding:6px 12px;border-radius:999px;background:#EAF5F4;border:1px solid #CBE8E5;font:600 13.5px/1.2 var(--f-b);color:#16615E}
.k51-arf{padding:14px 0 0}
.k51-fg{display:flex;flex-wrap:wrap;gap:14px 22px}
.k51-fgg ul{margin:0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:6px}
.k51-fgg li{padding:6px 12px;border-radius:10px;background:#fff;border:1px solid rgba(18,54,95,.14);font:600 14px/1.2 var(--f-b);color:#12365F}
.k51-fgg p{position:relative;margin:10px 0 0;padding:8px 4px 0;font:500 12.5px/1.4 var(--f-b);color:#1B7A76;text-align:center}
.k51-fgg p::before{content:"";position:absolute;left:6px;right:6px;top:0;height:7px;border:1.5px solid #4CBDB4;border-top:0;border-radius:0 0 6px 6px}
.k51-ic{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:8px}
.k51-ic li{display:flex;align-items:center;gap:12px;font:500 14.5px/1.45 var(--f-b);color:#33475B}
.k51-ic span{flex:0 0 34px;height:34px;display:grid;place-items:center;border-radius:50%;background:#fff;border:1px solid #CBE8E5;color:#1B7A76}
.k51-ic svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.k51-mo ul{flex-direction:row;flex-wrap:wrap;gap:8px}.k51-mo li{padding:7px 14px;border-radius:10px;background:#12365F;color:#fff;font:600 14px/1.2 var(--f-b)}
.k51-svf{margin:0;font:400 14.5px/1.5 var(--f-b);color:#33475B}.k51-svf span{color:#1B7A76;margin-inline-end:4px}
.k51-sys{margin:0;font:400 14.5px/1.55 var(--f-b);color:#33475B}.k51-sys>span{font:700 12px/1 var(--f-m);letter-spacing:.1em;text-transform:uppercase;color:#1F8F98;margin-inline-end:6px}
.k51-sl{margin:4px 0 0;font:800 15px/1.4 var(--f-d);letter-spacing:.04em;color:#C8661F}
.k51-mx{display:flex;flex-direction:column;align-items:center;gap:14px;padding:18px;border:1px solid rgba(18,54,95,.1);border-radius:16px;background:linear-gradient(180deg,#F7FAFC,#EEF5F8)}
.k51-mxc{display:flex;flex-direction:column;align-items:center;gap:2px;padding:12px 22px;border-radius:999px;background:#12365F;color:#fff;text-align:center}
.k51-mxc small{font:500 12.5px/1.2 var(--f-b);color:#CFE0F2}.k51-mxc b{font:800 14px/1.25 var(--f-d);color:#fff;letter-spacing:.04em}
.k51-mx ol{position:relative;margin:0;padding:16px 0 0;list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;width:100%}
.k51-mx ol::before{content:"";position:absolute;top:0;left:16.6%;right:16.6%;height:12px;border:1.5px solid #4CBDB4;border-bottom:0;border-radius:8px 8px 0 0}
.k51-mx ol::after{content:"";position:absolute;top:-14px;left:50%;width:1.5px;height:14px;background:#4CBDB4}
.k51-mx li{display:flex;flex-direction:column;gap:4px;padding:12px;border-radius:12px;background:#fff;border:1px solid #CBE8E5;text-align:center}
.k51-mx li small{font:500 12.5px/1.3 var(--f-b);color:#5B6B7B}.k51-mx li b{font:800 12.5px/1.3 var(--f-d);letter-spacing:.03em;color:#1B7A76}
/* kit fazları: ok + "7–10 GÜN SONRA"; Regenflex Kit Faz I amber */
.k36-faz.k51-gp{gap:96px}
.k36-faz.k51-gp li+li::before{inset-inline-start:-58px;font-size:20px}
.k36-faz.k51-gp li[data-gap]::after{content:attr(data-gap);position:absolute;inset-inline-start:-92px;width:84px;top:calc(50% + 14px);text-align:center;font:700 10.5px/1.25 var(--f-m);letter-spacing:.06em;color:#1F8F98}
.k36-faz li.k51-amb{background:#FFF6EA;border-color:#F3D7AE}.k36-faz li.k51-amb .k36-fn{color:#B5651D}
/* Pro görünümü */
.k51-pro{margin:12px 0 18px;max-width:none}
.k51-pslg{margin:0;font:600 17px/1.4 var(--f-d);color:#1F5AA6}.k51-pd{margin:0;font:400 15px/1.65 var(--f-b);color:#33475B}
.k51-pfz{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;align-items:stretch;gap:6px}
.k51-pfz li{flex:none;display:flex;flex-direction:column;gap:2px;padding:12px 14px;border:1px solid rgba(18,54,95,.1);border-radius:14px;background:#F4F8FC}
.k51-pfz li.k51-amb{background:#FFF6EA;border-color:#F3D7AE}
.k51-pfz li span{font:600 11px/1.3 var(--f-m);letter-spacing:.12em;text-transform:uppercase;color:#1F8F98}.k51-pfz li b{font:700 14px/1.3 var(--f-d);color:#12365F}
.k51-pfz li strong{font:600 14px/1.35 var(--f-b);color:#12365F}.k51-pfz li small{font:400 13px/1.4 var(--f-b);color:#5B6B7B}
.k51-pfz li.k51-pgap{flex:0 0 auto;align-self:center;padding:0;border:0;background:none;font:700 11px/1.3 var(--f-m);color:#1F8F98;letter-spacing:.06em}
.k51-poz{margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.k51-poz>div{padding:12px 14px;border-radius:12px;background:#12365F}.k51-poz dt{font:700 14px/1.3 var(--f-d);color:#fff}.k51-poz dd{margin:4px 0 0;font:400 13.5px/1.5 var(--f-b);color:#CFE0F2}
@media (max-width:760px){
 .k51-tk>div{grid-template-columns:1fr;gap:2px}
 .k51-fanf{grid-template-columns:1fr 1fr;gap:8px}.k51-fanf figcaption{font-size:9.5px;padding:4px 7px;letter-spacing:.03em;white-space:nowrap}
 .k51-fg{flex-direction:column}
 .k51-mx ol{grid-template-columns:1fr;padding:0}.k51-mx ol::before,.k51-mx ol::after{display:none}
 .k36-faz.k51-gp{gap:52px}.k36-faz.k51-gp li+li::before{inset-inline-start:50%;top:-36px}
 .k36-faz.k51-gp li[data-gap]::after{inset-inline-start:calc(50% + 16px);top:-31px;width:auto;white-space:nowrap;text-align:start}
 .k51-poz{grid-template-columns:1fr}
}
"""


def revize51(h):
    act = {int(c) for c in R51 if c in '1234'}
    if not act:
        return h
    ud = {k: v for k, v in UD51.items() if v['m'] in act}
    sla, slu = {}, {}
    for m in sorted(act):
        for a, b, n in REN51.get(m, []):
            h = _r51(a, b, h, n)
        sla.update(SLA51.get(m, {}))
        slu.update(SLU51.get(m, {}))
    # adres: iç adres (slug) eskisi gibi; yeni yazımla gelen adres aynı ürüne
    h = _r51("function slug(s){return String(s)", "function slug(s){if(window.SLA51&&SLA51[s])return SLA51[s];return String(s)", h)
    h = _r51("UC.urun=u?PR.findIndex(p=>IFU.slug(p.n)===u):-1;",
             "UC.urun=u?PR.findIndex(p=>IFU.slug(p.n)===((window.SLU51&&SLU51[u])||u)):-1;", h)
    # Revize 36 şablonuna veri (alt başlık, açıklama, fazlar, 4 kart) + ortak blok
    h = _r51("const x=Object.assign({},UD36[p.n]||{},p.k36||{})",
             "const x=Object.assign({},UD36[p.n]||{},(window.UD51&&UD51[p.n])||{},p.k36||{})", h)
    h = _r51("ucExtra(p,L);if(window.k20Lock)k20Lock(p);k36Det(p,L,axn);",
             "ucExtra(p,L);if(window.k20Lock)k20Lock(p);k36Det(p,L,axn);if(window.k51Det)k51Det(p,L);", h)
    h = _r51("if(window.proExtra)proExtra(p);", "if(window.proExtra)proExtra(p);if(window.k51Pro)k51Pro(p);", h)
    # çeviriler (yalnız etkin maddelerde kullanılanlar dahil hepsi; kullanılmayan anahtar zararsız)
    d = {l: {k: v[i] for k, v in T51.items()} for i, l in enumerate(L51)}
    k = h.index('const IF=window.IF=')
    h = h[:k] + 'for(const [l,o] of Object.entries(' + _json51.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + h[k:]
    js = (JS51.replace('__UD__', _json51.dumps(ud, ensure_ascii=False)).replace('__SLA__', _json51.dumps(sla, ensure_ascii=False))
          .replace('__SLU__', _json51.dumps(slu, ensure_ascii=False)))
    k = h.index('const IF=window.IF=')  # erken: ürün sayfası ilk çizimde veriyi görsün
    h = h[:k] + js + h[k:]
    i = h.rindex('</style>')
    return h[:i] + CSS51 + h[i:]
