# -*- coding: utf-8 -*-
"""Revize 76 (24.12.2026) — tüm dilleri güncelle (KOMUT-revize-76-ceviriler.md).
Kapsam: CEVIRI-BEKLEYENLER.md'deki anahtarlar + derlenmiş sitede EN/ES/FR/IT/RU/AR'de eksik ya da Türkçesi görünen anahtarlar
(betikle listelendi: T.tr ile aynı / eksik). Marka, ürün, hekim adı, doz/birim, GMP/CE çevrilmez; adres ve © satırı aynı kalır.
Arapçada doz ve sayılar U+2066…U+2069 (LRI/PDI, <bdi> karşılığı; metin kaçışlı basıldığı için) ile yalıtılır.
KVKK / çerez metinleri hukuki onay beklediği için bu turda Türkçe kaldı (WP-BEKLEYENLER notu).
Sıra: (en, es, fr, it, ru, ar)."""

import json as _json76

L76 = ('en', 'es', 'fr', 'it', 'ru', 'ar')


def _b(s):
    return '\u2066' + s + '\u2069'


T76 = {
 # --- Ana sayfa açılış slaytı (Revize 64) ---
 'k64_s0_h': ("Adding value to human health since 2011.",
              "Aportando valor a la salud humana desde 2011.",
              "Nous apportons de la valeur à la santé humaine depuis 2011.",
              "Diamo valore alla salute umana dal 2011.",
              "С 2011 года мы вносим вклад в здоровье людей.",
              "نضيف قيمة إلى صحة الإنسان منذ عام " + _b("2011") + "."),
 'k64_s0_p': ("We bring our international collaborations together with our scientific expertise and support the development of regenerative medicine by sharing knowledge with healthcare professionals.",
              "Unimos nuestras colaboraciones internacionales con nuestra experiencia científica y apoyamos el desarrollo de la medicina regenerativa compartiendo conocimiento con los profesionales sanitarios.",
              "Nous associons nos collaborations internationales à notre expertise scientifique et soutenons le développement de la médecine régénérative en partageant nos connaissances avec les professionnels de santé.",
              "Uniamo le nostre collaborazioni internazionali alla nostra competenza scientifica e sosteniamo lo sviluppo della medicina rigenerativa condividendo le conoscenze con i professionisti sanitari.",
              "Мы объединяем международное сотрудничество с научной экспертизой и поддерживаем развитие регенеративной медицины, делясь знаниями со специалистами здравоохранения.",
              "نجمع بين تعاوناتنا الدولية وخبرتنا العلمية، وندعم تطور الطب التجديدي من خلال مشاركة المعرفة مع المتخصصين في الرعاية الصحية."),
 'k64_s0_cta': ("Get to Know Us", "Conózcanos", "Découvrez-nous", "Chi siamo", "Познакомьтесь с нами", "تعرّف علينا"),
 'v_cap6': ("Corporate · Intrafarma", "Corporativo · Intrafarma", "Entreprise · Intrafarma", "Azienda · Intrafarma", "О компании · Intrafarma", "الشركة · Intrafarma"),
 # --- Ürünler / filtre ---
 'k68_clr': ("Clear filters", "Borrar filtros", "Effacer les filtres", "Cancella filtri", "Сбросить фильтры", "مسح عوامل التصفية"),
 'k71_svf': ("with SVF option", "con opción SVF", "avec option SVF", "con opzione SVF", "с опцией SVF", "مع خيار SVF"),
 'k51_mx_slg': ("Autologous Adipose Tissue-Derived **Exosome and Stem Cell Isolation** Kit",
                "Kit de **aislamiento de exosomas y células madre** derivados de tejido adiposo autólogo",
                "Kit d'**isolement d'exosomes et de cellules souches** issus du tissu adipeux autologue",
                "Kit di **isolamento di esosomi e cellule staminali** da tessuto adiposo autologo",
                "Набор для **выделения экзосом и стволовых клеток** из аутологичной жировой ткани",
                "مجموعة **فصل الإكسوسومات والخلايا الجذعية** المشتقة من النسيج الدهني الذاتي"),
 # --- Biyolojik dekontaminasyon (Revize 58 madde 1) ---
 'k58_bd_h': ("Biological Decontamination Systems", "Sistemas de descontaminación biológica", "Systèmes de décontamination biologique",
              "Sistemi di decontaminazione biologica", "Системы биологической деконтаминации", "أنظمة إزالة التلوث البيولوجي"),
 'k58_bd_slo': ("Biological Contamination Control in Air and on Surfaces", "Control de la contaminación biológica en el aire y las superficies",
                "Contrôle de la contamination biologique de l'air et des surfaces", "Controllo della contaminazione biologica nell'aria e sulle superfici",
                "Контроль биологического загрязнения воздуха и поверхностей", "التحكم في التلوث البيولوجي في الهواء وعلى الأسطح"),
 'k58_bd_q': ("What Is “Bio-Decontamination”?", "¿Qué es la “biodescontaminación”?", "Qu'est-ce que la « bio-décontamination » ?",
              "Che cos'è la “biodecontaminazione”?", "Что такое «биодеконтаминация»?", "ما هي «إزالة التلوث البيولوجي»؟"),
 'k58_bd_qp': ("An application intended to remove biological contamination in ambient air, on surfaces and on equipment, or to reduce it to acceptable levels.",
               "Aplicación destinada a eliminar la contaminación biológica presente en el aire ambiente, las superficies y los equipos, o a reducirla a niveles aceptables.",
               "Application visant à éliminer la contamination biologique présente dans l'air ambiant, sur les surfaces et les équipements, ou à la ramener à des niveaux acceptables.",
               "Applicazione volta a eliminare la contaminazione biologica presente nell'aria ambiente, sulle superfici e sulle attrezzature, o a ridurla a livelli accettabili.",
               "Применение, направленное на устранение биологического загрязнения воздуха помещения, поверхностей и оборудования или его снижение до допустимого уровня.",
               "تطبيق يهدف إلى إزالة التلوث البيولوجي الموجود في هواء المكان وعلى الأسطح والمعدات، أو خفضه إلى مستويات مقبولة."),
 'k58_bd_oh': ("Hydroxyl Radical Technology", "Tecnología de radicales hidroxilo", "Technologie des radicaux hydroxyles",
               "Tecnologia dei radicali ossidrilici", "Технология гидроксильных радикалов", "تقنية جذور الهيدروكسيل"),
 'k58_bd_ohp': ("Drawing on the oxidative properties of hydroxyl radicals (•OH), this technology is a biological decontamination approach developed to reduce the environmental microbial load. Unlike conventional filtration methods, its working principle is based on an oxidative reaction mechanism.",
                "Basada en las propiedades oxidativas de los radicales hidroxilo (•OH), esta tecnología es un enfoque de descontaminación biológica desarrollado para reducir la carga microbiana ambiental. A diferencia de los métodos de filtración convencionales, su principio de funcionamiento se basa en un mecanismo de reacción oxidativa.",
                "Fondée sur les propriétés oxydantes des radicaux hydroxyles (•OH), cette technologie est une approche de décontamination biologique développée pour réduire la charge microbienne environnementale. Contrairement aux méthodes de filtration classiques, son principe de fonctionnement repose sur un mécanisme de réaction oxydative.",
                "Basata sulle proprietà ossidative dei radicali ossidrilici (•OH), questa tecnologia è un approccio di decontaminazione biologica sviluppato per ridurre la carica microbica ambientale. A differenza dei metodi di filtrazione convenzionali, il suo principio di funzionamento si basa su un meccanismo di reazione ossidativa.",
                "Эта технология, основанная на окислительных свойствах гидроксильных радикалов (•OH), представляет собой подход к биологической деконтаминации, разработанный для снижения микробной нагрузки окружающей среды. В отличие от традиционных методов фильтрации, принцип её работы основан на механизме окислительной реакции.",
                "تعتمد هذه التقنية على الخصائص المؤكسدة لجذور الهيدروكسيل (•OH)، وهي نهج لإزالة التلوث البيولوجي طُوِّر بهدف خفض الحمل الميكروبي في البيئة. وعلى خلاف طرق الترشيح التقليدية، يقوم مبدأ عملها على آلية تفاعل مؤكسد."),
 'k58_bd_lh': ("Rather than a disinfection & air purification device;", "En lugar de un dispositivo de desinfección y purificación del aire;",
               "Plutôt qu'un appareil de désinfection et de purification de l'air ;", "Invece di un dispositivo di disinfezione e purificazione dell'aria;",
               "Это не просто устройство для дезинфекции и очистки воздуха;", "بدلًا من جهاز للتطهير وتنقية الهواء؛"),
 'k58_bd_l1': ("it **eliminates ambient bacteria & viruses with its own dedicated system,**",
               "**elimina las bacterias y virus del ambiente con su propio sistema,**",
               "il **élimine les bactéries et virus ambiants grâce à son propre système,**",
               "**elimina batteri e virus ambientali con un proprio sistema dedicato,**",
               "она **устраняет бактерии и вирусы в помещении с помощью собственной системы,**",
               "**يقضي على البكتيريا والفيروسات في المكان بنظامه الخاص،**"),
 'k58_bd_l2': ("**uses the most capable agents (Ozone and Hydrogen Peroxide)** for this purpose,",
               "**utiliza para ello los agentes más eficaces (ozono y peróxido de hidrógeno),**",
               "**utilise à cette fin les agents les plus performants (ozone et peroxyde d'hydrogène),**",
               "**utilizza a tale scopo gli agenti più efficaci (ozono e perossido di idrogeno),**",
               "**использует для этого наиболее эффективные агенты (озон и перекись водорода),**",
               "**ويستخدم لهذا الغرض أكفأ العوامل (الأوزون وبيروكسيد الهيدروجين)،**"),
 'k58_bd_l3': ("**provides a reduction in environmental microbial load,**",
               "**proporciona una reducción de la carga microbiana ambiental,**",
               "**permet une réduction de la charge microbienne environnementale,**",
               "**consente una riduzione della carica microbica ambientale,**",
               "**обеспечивает снижение микробной нагрузки окружающей среды,**",
               "**ويوفّر خفضًا للحمل الميكروبي في البيئة،**"),
 'k58_bd_l4': ("and is a system & device with clinical data showing that it improves environmental quality.",
               "y es un sistema y dispositivo con datos clínicos que muestran que mejora la calidad del ambiente.",
               "et c'est un système et un appareil disposant de données cliniques montrant qu'il améliore la qualité de l'environnement.",
               "ed è un sistema e dispositivo con dati clinici che mostrano il miglioramento della qualità dell'ambiente.",
               "и является системой и устройством с клиническими данными, показывающими улучшение качества среды.",
               "وهو نظام وجهاز يمتلك بيانات سريرية تُظهر أنه يحسّن جودة البيئة."),
 'k58_bd_ft': ("Technologies Inspired by Nature's Mechanisms for Cleaning the Atmosphere",
               "Tecnologías inspiradas en los mecanismos de la naturaleza para limpiar la atmósfera",
               "Des technologies inspirées des mécanismes naturels d'épuration de l'atmosphère",
               "Tecnologie ispirate ai meccanismi con cui la natura purifica l'atmosfera",
               "Технологии, вдохновлённые природными механизмами очистки атмосферы",
               "تقنيات مستوحاة من آليات الطبيعة في تنقية الغلاف الجوي"),
 # --- Chronohyal (Revize 58 madde 2–3) ---
 'k58_l_oz': ("Key Features", "Características destacadas", "Caractéristiques principales", "Caratteristiche principali", "Ключевые особенности", "أبرز الخصائص"),
 'k58_l_cae': ("CLINICAL AND AESTHETIC FIELD OF USE", "ÁMBITO DE USO CLÍNICO Y ESTÉTICO", "DOMAINE D'UTILISATION CLINIQUE ET ESTHÉTIQUE",
               "AMBITO DI UTILIZZO CLINICO ED ESTETICO", "КЛИНИЧЕСКАЯ И ЭСТЕТИЧЕСКАЯ ОБЛАСТЬ ПРИМЕНЕНИЯ", "مجال الاستخدام السريري والتجميلي"),
 'k58_gen_h': ("Genital Aesthetic Hyaluronic Acid Applications", "Aplicaciones de ácido hialurónico en estética genital",
               "Applications d'acide hyaluronique en esthétique génitale", "Applicazioni di acido ialuronico in estetica genitale",
               "Применение гиалуроновой кислоты в генитальной эстетике", "تطبيقات حمض الهيالورونيك في التجميل التناسلي"),
 'k58_ct_sl': ("Slow down time", "Ralentice el tiempo", "Ralentissez le temps", "Rallenta il tempo", "Замедлите время", "أبطئ الزمن"),
 'k58_ct_slg': ("Duration- and Control-Focused Formulation", "Formulación centrada en la duración y el control", "Formulation axée sur la durée et le contrôle",
                "Formulazione orientata a durata e controllo", "Формула с акцентом на длительность и контроль", "تركيبة تركّز على المدة والتحكم"),
 'k58_ct_d': ("**CHRONOHYAL® TIME** offers an original formulation developed with the aim of long-lasting tissue persistence, combining linear and cross-linked hyaluronic acid structures through a dedicated manufacturing technology **(M.F.H.A. Technology)** based on preserving the natural molecular structure of hyaluronic acid.",
              "**CHRONOHYAL® TIME** ofrece una formulación original, desarrollada con el objetivo de una persistencia tisular prolongada, que combina estructuras de ácido hialurónico lineal y reticulado mediante una tecnología de fabricación específica **(M.F.H.A. Technology)** basada en preservar la estructura molecular natural del ácido hialurónico.",
              "**CHRONOHYAL® TIME** propose une formulation originale, développée dans un objectif de persistance tissulaire prolongée, qui associe des structures d'acide hyaluronique linéaire et réticulé grâce à une technologie de fabrication dédiée **(M.F.H.A. Technology)** fondée sur la préservation de la structure moléculaire naturelle de l'acide hyaluronique.",
              "**CHRONOHYAL® TIME** offre una formulazione originale, sviluppata con l'obiettivo di una persistenza tissutale prolungata, che unisce strutture di acido ialuronico lineare e reticolato grazie a una tecnologia produttiva dedicata **(M.F.H.A. Technology)** basata sulla conservazione della struttura molecolare naturale dell'acido ialuronico.",
              "**CHRONOHYAL® TIME** — оригинальная формула, разработанная с целью длительного сохранения в тканях; она объединяет структуры линейной и сшитой гиалуроновой кислоты благодаря специальной технологии производства **(M.F.H.A. Technology)**, основанной на сохранении естественной молекулярной структуры гиалуроновой кислоты.",
              "يقدّم **CHRONOHYAL® TIME** تركيبة أصيلة طُوِّرت بهدف بقاء طويل الأمد في الأنسجة، تجمع بين بنى حمض الهيالورونيك الخطي والمتشابك عبر تقنية تصنيع خاصة **(M.F.H.A. Technology)** تقوم على الحفاظ على البنية الجزيئية الطبيعية لحمض الهيالورونيك."),
 'k58_ct_o1': ("3 mL product volume", "Volumen de producto de 3 mL", "Volume de produit de 3 mL", "Volume del prodotto 3 mL", "Объём продукта 3 mL", "حجم المنتج " + _b("3 mL")),
 'k58_ct_o2': ("HA matrix with a low cross-linking profile", "Matriz de AH con perfil de reticulación bajo", "Matrice d'AH à faible profil de réticulation",
               "Matrice di AI con basso profilo di reticolazione", "Матрица ГК с низким профилем сшивки", "مصفوفة HA ذات درجة تشابك منخفضة"),
 'k58_ct_o3': ("Formulation focused on long-lasting tissue persistence", "Formulación centrada en una persistencia tisular prolongada",
               "Formulation axée sur une persistance tissulaire prolongée", "Formulazione orientata a una persistenza tissutale prolungata",
               "Формула, ориентированная на длительное сохранение в тканях", "تركيبة تركّز على البقاء الطويل في الأنسجة"),
 'k58_ct_o4': ("M.F.H.A. dedicated manufacturing and application technique", "Técnica de fabricación y aplicación específica M.F.H.A.",
               "Technique de fabrication et d'application dédiée M.F.H.A.", "Tecnica di produzione e applicazione dedicata M.F.H.A.",
               "Специальная технология производства и применения M.F.H.A.", "تقنية M.F.H.A. الخاصة للتصنيع والتطبيق"),
 'k58_ct_ca': ("In urology, andrology and gynaecology: applications intended for the functional and aesthetic needs of the female and male genital area, local tissue support and sensitivity modulation.",
               "En urología, andrología y ginecología: aplicaciones destinadas a las necesidades funcionales y estéticas de la zona genital femenina y masculina, al soporte tisular local y a la modulación de la sensibilidad.",
               "En urologie, andrologie et gynécologie : applications destinées aux besoins fonctionnels et esthétiques de la zone génitale féminine et masculine, au soutien tissulaire local et à la modulation de la sensibilité.",
               "In urologia, andrologia e ginecologia: applicazioni destinate alle esigenze funzionali ed estetiche della zona genitale femminile e maschile, al supporto tissutale locale e alla modulazione della sensibilità.",
               "В урологии, андрологии и гинекологии: применение, направленное на функциональные и эстетические потребности женской и мужской генитальной области, локальную поддержку тканей и модуляцию чувствительности.",
               "في مجالات المسالك البولية وطب الذكورة وأمراض النساء: تطبيقات موجّهة للاحتياجات الوظيفية والتجميلية للمنطقة التناسلية لدى النساء والرجال، ودعم الأنسجة الموضعي، وتعديل الحساسية."),
 'k58_cv_sl': ("Shape with volume. Difference with fullness.", "Forma con volumen. Diferencia con plenitud.", "La forme par le volume. La différence par la plénitude.",
               "Forma con il volume. Differenza con la pienezza.", "Форма через объём. Разница через наполненность.", "شكلٌ بالحجم، وفرقٌ بالامتلاء."),
 'k58_cv_slg': ("Volume- and Contour-Focused Formulation", "Formulación centrada en el volumen y el contorno", "Formulation axée sur le volume et le contour",
                "Formulazione orientata a volume e contorno", "Формула с акцентом на объём и контур", "تركيبة تركّز على الحجم والمحيط"),
 'k58_cv_d': ("**CHRONOHYAL® VOLUME** offers an original formulation developed with the aim of long-lasting tissue persistence, combining linear and highly cross-linked hyaluronic acid structures through a dedicated manufacturing technology **(M.F.H.A. Technology)** based on preserving the natural molecular structure of hyaluronic acid.",
              "**CHRONOHYAL® VOLUME** ofrece una formulación original, desarrollada con el objetivo de una persistencia tisular prolongada, que combina estructuras de ácido hialurónico lineal y altamente reticulado mediante una tecnología de fabricación específica **(M.F.H.A. Technology)** basada en preservar la estructura molecular natural del ácido hialurónico.",
              "**CHRONOHYAL® VOLUME** propose une formulation originale, développée dans un objectif de persistance tissulaire prolongée, qui associe des structures d'acide hyaluronique linéaire et fortement réticulé grâce à une technologie de fabrication dédiée **(M.F.H.A. Technology)** fondée sur la préservation de la structure moléculaire naturelle de l'acide hyaluronique.",
              "**CHRONOHYAL® VOLUME** offre una formulazione originale, sviluppata con l'obiettivo di una persistenza tissutale prolungata, che unisce strutture di acido ialuronico lineare e altamente reticolato grazie a una tecnologia produttiva dedicata **(M.F.H.A. Technology)** basata sulla conservazione della struttura molecolare naturale dell'acido ialuronico.",
              "**CHRONOHYAL® VOLUME** — оригинальная формула, разработанная с целью длительного сохранения в тканях; она объединяет структуры линейной и высокосшитой гиалуроновой кислоты благодаря специальной технологии производства **(M.F.H.A. Technology)**, основанной на сохранении естественной молекулярной структуры гиалуроновой кислоты.",
              "يقدّم **CHRONOHYAL® VOLUME** تركيبة أصيلة طُوِّرت بهدف بقاء طويل الأمد في الأنسجة، تجمع بين بنى حمض الهيالورونيك الخطي وعالي التشابك عبر تقنية تصنيع خاصة **(M.F.H.A. Technology)** تقوم على الحفاظ على البنية الجزيئية الطبيعية لحمض الهيالورونيك."),
 'k58_cv_o1': ("10 mL product volume", "Volumen de producto de 10 mL", "Volume de produit de 10 mL", "Volume del prodotto 10 mL", "Объём продукта 10 mL", "حجم المنتج " + _b("10 mL")),
 'k58_cv_o2': ("HA matrix with a high cross-linking profile", "Matriz de AH con perfil de reticulación alto", "Matrice d'AH à profil de réticulation élevé",
               "Matrice di AI con alto profilo di reticolazione", "Матрица ГК с высоким профилем сшивки", "مصفوفة HA ذات درجة تشابك عالية"),
 'k58_cv_o3': ("Gel formulation focused on volume and contour", "Formulación en gel centrada en el volumen y el contorno", "Formulation en gel axée sur le volume et le contour",
               "Formulazione in gel orientata a volume e contorno", "Гелевая формула с акцентом на объём и контур", "تركيبة هلامية تركّز على الحجم والمحيط"),
 'k58_cv_o4': ("Formulation focused on long-lasting tissue persistence", "Formulación centrada en una persistencia tisular prolongada",
               "Formulation axée sur une persistance tissulaire prolongée", "Formulazione orientata a una persistenza tissutale prolungata",
               "Формула, ориентированная на длительное сохранение в тканях", "تركيبة تركّز على البقاء الطويل في الأنسجة"),
 'k58_cv_o5': ("M.F.H.A. dedicated manufacturing and application technique", "Técnica de fabricación y aplicación específica M.F.H.A.",
               "Technique de fabrication et d'application dédiée M.F.H.A.", "Tecnica di produzione e applicazione dedicata M.F.H.A.",
               "Специальная технология производства и применения M.F.H.A.", "تقنية M.F.H.A. الخاصة للتصنيع والتطبيق"),
 'k58_cv_ca': ("In urology, andrology and gynaecology: aesthetic applications intended for the anatomical volume, contour and local tissue support needs of the female and male genital area.",
               "En urología, andrología y ginecología: aplicaciones estéticas destinadas a las necesidades de volumen anatómico, contorno y soporte tisular local de la zona genital femenina y masculina.",
               "En urologie, andrologie et gynécologie : applications esthétiques destinées aux besoins de volume anatomique, de contour et de soutien tissulaire local de la zone génitale féminine et masculine.",
               "In urologia, andrologia e ginecologia: applicazioni estetiche destinate alle esigenze di volume anatomico, contorno e supporto tissutale locale della zona genitale femminile e maschile.",
               "В урологии, андрологии и гинекологии: эстетическое применение, направленное на потребности в анатомическом объёме, контуре и локальной поддержке тканей женской и мужской генитальной области.",
               "في مجالات المسالك البولية وطب الذكورة وأمراض النساء: تطبيقات تجميلية موجّهة لاحتياجات الحجم التشريحي والمحيط ودعم الأنسجة الموضعي في المنطقة التناسلية لدى النساء والرجال."),
 # --- Hekimler (Revize 71) ---
 'k31_dr_r': ("Orthopaedic and Trauma Surgeon", "Cirujano de Ortopedia y Traumatología", "Chirurgien orthopédiste et traumatologue",
              "Chirurgo ortopedico e traumatologo", "Хирург-ортопед и травматолог", "جراح العظام والكسور"),
 'k36_dr2_r': ("Orthopaedic and Trauma Specialist · Sports Medicine", "Especialista en Ortopedia y Traumatología · Medicina deportiva",
               "Spécialiste en orthopédie et traumatologie · Médecine du sport", "Specialista in ortopedia e traumatologia · Medicina dello sport",
               "Специалист по ортопедии и травматологии · Спортивная медицина", "أخصائي جراحة العظام والكسور · الطب الرياضي"),
 'k49_dr3_d': ("Stem cell applications and cord blood banking", "Aplicaciones de células madre y banco de sangre de cordón",
               "Applications des cellules souches et banque de sang de cordon", "Applicazioni con cellule staminali e banca del sangue cordonale",
               "Применение стволовых клеток и банкинг пуповинной крови", "تطبيقات الخلايا الجذعية وبنوك دم الحبل السري"),
 'k71_dr6_n': ('Prof. Dr. Gülis Kavadar', 'Prof. Dr. Gülis Kavadar', 'Pr Gülis Kavadar', 'Prof. Dr. Gülis Kavadar', 'Проф. д-р Гюлис Кавадар', 'البروفيسورة الدكتورة غوليس كافادار'),
 'k71_dr6_r': ("Specialist in Physical Medicine and Rehabilitation", "Especialista en Medicina Física y Rehabilitación", "Spécialiste en médecine physique et de réadaptation",
               "Specialista in medicina fisica e riabilitazione", "Специалист по физической медицине и реабилитации", "أخصائية الطب الفيزيائي وإعادة التأهيل"),
 'k71_dr7_n': ('Asst. Prof. Dr. Buğra Çetin', 'Prof. Ayudante Dr. Buğra Çetin', 'Dr Buğra Çetin, maître de conférences', 'Dott. Buğra Çetin, ricercatore', 'Доц. д-р Бугра Четин', 'الدكتور بوغرا تشتين، أستاذ مساعد'),
 'k71_dr7_r': ("Urology and Andrology", "Urología y Andrología", "Urologie et andrologie", "Urologia e andrologia", "Урология и андрология", "المسالك البولية وطب الذكورة"),
 'k71_dr8_n': ('Prof. Dr. Gökhan Meriç', 'Prof. Dr. Gökhan Meriç', 'Pr Gökhan Meriç', 'Prof. Dr. Gökhan Meriç', 'Проф. д-р Гёкхан Мерич', 'البروفيسور الدكتور غوكهان ميريتش'),
 'k71_dr8_r': ("Orthopaedic and Trauma Specialist", "Especialista en Ortopedia y Traumatología", "Spécialiste en orthopédie et traumatologie",
               "Specialista in ortopedia e traumatologia", "Специалист по ортопедии и травматологии", "أخصائي جراحة العظام والكسور"),
 'bk_h': ("Our Advisory Physicians", "Nuestros médicos asesores", "Nos médecins conseillers", "I nostri medici consulenti", "Наши врачи-консультанты", "أطباؤنا الاستشاريون"),
 'pgb_p': ("Our advisory physicians, frequently asked questions and indications.", "Nuestros médicos asesores, preguntas frecuentes e indicaciones.",
           "Nos médecins conseillers, les questions fréquentes et les indications.", "I nostri medici consulenti, domande frequenti e indicazioni.",
           "Наши врачи-консультанты, частые вопросы и показания.", "أطباؤنا الاستشاريون، والأسئلة الشائعة، ودواعي الاستعمال."),
 'pgg_p': ("The congresses and fairs we attend, the meetings we organise, and announcements.", "Los congresos y ferias a los que asistimos, las reuniones que organizamos y los anuncios.",
           "Les congrès et salons auxquels nous participons, les réunions que nous organisons et les annonces.", "I congressi e le fiere a cui partecipiamo, gli incontri che organizziamo e gli annunci.",
           "Конгрессы и выставки, в которых мы участвуем, встречи, которые мы организуем, и объявления.", "المؤتمرات والمعارض التي نشارك فيها، والاجتماعات التي ننظمها، والإعلانات."),
 'fq_a3': ("Simply enter the healthcare professionals area and fill in the “Information request” form. Your request is forwarded to the regional representative, who will contact you as soon as possible. You can use the same form for clinical trainings and workshops.",
           "Basta con entrar en el área de profesionales sanitarios y completar el formulario «Solicitud de información». Su solicitud se envía al responsable regional, que se pondrá en contacto con usted lo antes posible. Puede usar el mismo formulario para formaciones clínicas y talleres.",
           "Il suffit d'accéder à l'espace professionnels de santé et de remplir le formulaire « Demande d'information ». Votre demande est transmise au responsable régional, qui vous contactera dans les meilleurs délais. Vous pouvez utiliser le même formulaire pour les formations cliniques et les ateliers.",
           "È sufficiente entrare nell'area professionisti sanitari e compilare il modulo «Richiesta di informazioni». La richiesta viene inoltrata al referente di zona, che vi contatterà il prima possibile. Potete usare lo stesso modulo per formazioni cliniche e workshop.",
           "Достаточно войти в раздел для специалистов здравоохранения и заполнить форму «Запрос информации». Запрос передаётся региональному представителю, который свяжется с вами в кратчайшие сроки. Эту же форму можно использовать для клинических обучений и мастер-классов.",
           "يكفي الدخول إلى قسم المتخصصين في الرعاية الصحية وتعبئة نموذج «طلب معلومات». يُحال طلبك إلى مسؤول المنطقة الذي سيتواصل معك في أقرب وقت ممكن. ويمكنك استخدام النموذج نفسه للتدريبات السريرية وورش العمل."),
 # --- Dile bağlı olmayan, eksik olan anahtarlar (aynı değer) ---
 'ql_d2': ('13485',) * 6,
 'k18_s3_pr': ('PlusFlex Kit · ArthroPlus Kit · Regenflex Kit',) * 6,
}

# Unvan ve ad yazımı mevcut çevirilerin düzeniyle (FR "Pr", RU/AR harf çevirisi); yalnız Türkçesi görünen diller
T76_KISMI = {
 'k31_dr_n': {'fr': 'Pr Benedetto Pinto', 'ru': 'Проф. д-р Бенедетто Пинто', 'ar': 'البروفيسور الدكتور بينيديتو بينتو'},
 'k36_dr2_n': {'fr': 'Pr Italo Capparucci', 'ru': 'Проф. д-р Итало Каппаруччи', 'ar': 'البروفيسور الدكتور إيتالو كاباروتشي'},
 'k49_dr3_n': {'fr': 'Pr Utku Ateş', 'ru': 'Проф. д-р Утку Атеш', 'ar': 'البروفيسور الدكتور أوتكو أتيش'},
}

# Hekim kartı ve "SVF" etiketi dışında sabit HTML'de kalan erişilebilirlik etiketi
ARIA76 = {'Tanıtım filmini oynat': ('Play the corporate film', 'Reproducir el vídeo corporativo', 'Lire le film institutionnel',
                                     'Riproduci il video istituzionale', 'Воспроизвести корпоративный фильм', 'تشغيل الفيلم التعريفي')}


def revize76(h):
    d = {l: {k: v[i] for k, v in T76.items()} for i, l in enumerate(L76)}
    for k, m in T76_KISMI.items():
        for l, v in m.items():
            d[l][k] = v
    al = {l: {k: v[i] for k, v in ARIA76.items()} for i, l in enumerate(L76)}
    js = ('/* Revize 76: tüm diller güncellendi */\nfor(const [l,o] of Object.entries(' + _json76.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n'
          '(function(){const A=' + _json76.dumps(al, ensure_ascii=False) + ';const f=()=>{const L=(window.IF&&IF.lang)||"tr",m=A[L];document.querySelectorAll("[aria-label]").forEach(e=>{const o=e.dataset.ar76||e.getAttribute("aria-label");if(!(o in A.en))return;e.dataset.ar76=o;e.setAttribute("aria-label",m&&m[o]||o)})};'
          'document.addEventListener("DOMContentLoaded",f);window.addEventListener("load",f);document.addEventListener("click",e=>{if(e.target.closest("[data-lang],.lang,#lang,[data-l]"))setTimeout(f,60)});})();\n')
    k = h.index('const IF=window.IF=')
    h = h[:k] + js + h[k:]
    # Uzun çeviriler hücre bölümü düğmelerinde taşmasın: Türkçe dışında iki satıra inebilir (Türkçe görünüm aynı)
    css = ('\n/* Revize 76: çeviri uzunluğu — hücre bölümü düğmeleri */\n'
           'html:not([lang=tr]) body #hucre.cell-sec.k25>.k25-btns.k25-btns .b-pri{white-space:normal!important;height:auto!important;min-height:52px!important;line-height:1.22;padding-block:7px;text-align:start}\n'
           'html:not([lang=tr]) body #hucre.cell-sec.k25>.k25-btns.k25-btns .b-pri>span:not(.o){white-space:normal!important;min-width:0}\n')
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]
