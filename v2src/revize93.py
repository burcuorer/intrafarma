# -*- coding: utf-8 -*-
"""Revize 93 (29.12.2026): firmanın 29 Aralık dosyaları (KOMUT-revize-93.md). Metinler firmanın Word dosyasındaki gibidir.
 1 Markanıza Özel Üretim metinleri ve görselleri · 2 Klinik Alanlar karşılama metinleri · 3 Ürün grubu karşılama metinleri
 4 Sıkça Sorulan Sorular (13 yeni soru) · 5 sekiz iş ortağı logosu
Yalnız Türkçe değişir; yeni metnin çevirisi yoksa diğer dillerde Türkçesi görünür (CEVIRI-BEKLEYENLER.md)."""
import json as _json93


def _r93(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 93: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


SSS93 = [
    ('Kök hücre ve eksozom aynı biyolojik teknoloji midir?',
     'Hayır. Kök hücreler, kendini yenileme ve belirli hücre tiplerine farklılaşma potansiyeline sahip canlı hücrelerdir. Eksozomlar ise hücreler tarafından salınan; protein, lipit ve genetik materyal taşıyarak hücreler arası iletişimde rol oynayan mikroskobik veziküllerdir. Her iki teknoloji, biyolojik yapıları, etki mekanizmaları ve klinik potansiyelleri bakımından birbirinden ayrılır.'),
    ('Kendi kanımızın içinde nasıl bir biyolojik potansiyel gizli?',
     'Kanımız, yalnızca oksijen ve besin taşıyan bir yapı değil, aynı zamanda vücudun doğal onarım mekanizmalarında rol alan zengin bir biyolojik kaynaktır. İçerdiği trombositler, büyüme faktörleri ve sinyal molekülleri; hücresel aktivite, inflamasyonun düzenlenmesi ve doku onarım süreçlerinde önemli görevler üstlenir. PRP gibi otolog biyolojik uygulamalar, kişinin kendi kanındaki bu bileşenlerin klinik amaçlarla değerlendirilmesine dayanır.'),
    ('Tüm PRP sistemleri aynı mıdır?',
     'Hayır. PRP sistemleri; trombosit konsantrasyonu, lökosit içeriği ve ayrıştırma teknolojisi bakımından farklılık gösterir. Bu parametreler, elde edilen PRP’nin biyolojik profilini ve fonksiyonel özelliklerini şekillendirir. Bu nedenle sistem seçiminde hedeflenen klinik amaç, biyolojik içerik ve hazırlama standardizasyonu önem taşır.'),
    ('Eklem sağlığında ardışık tedavi protokollerinin bilimsel temeli nedir?',
     'Eklem sağlığı, biyolojik ve mekanik süreçlerin birbiriyle etkileşimine dayanır. Ardışık tedavi protokolleri; eklem lubrikasyonu, viskoelastik denge ve doku bütünlüğü gibi farklı klinik hedeflere yönelik uygulamaların, birbirini tamamlayacak şekilde belirli bir sırada planlanmasını esas alır. Bu yaklaşım, tek bir mekanizmaya odaklanmak yerine çok yönlü ve bütünsel bir tedavi stratejisi oluşturmayı amaçlar.'),
    ('Diz kireçlenmesinde ameliyat tek seçenek mi?',
     'Hayır. Hastalığın evresine göre egzersiz, fizik tedavi ve uygun hastalarda çeşitli enjeksiyon yöntemleri değerlendirilebilir. Tedavi seçenekleri kişiye özel planlanır; her enjeksiyon yöntemi her hasta için uygun değildir.'),
    ('Otolog ve allojenik ne anlama gelir?',
     'Otolog, kişinin kendi hücre, kan veya dokularından elde edilen biyolojik materyalleri; allojenik ise aynı türe ait başka bir bireyden elde edilen biyolojik materyalleri ifade eder.'),
    ('Hücrelerin kendilerine özgü bir iletişim dili olduğunu biliyor muydunuz?',
     'Hücreler, biyolojik sinyaller ve eksozomlar aracılığıyla birbirleriyle sürekli iletişim halindedir. Doğal birer biyolojik mesaj taşıyıcısı olan eksozomlar; protein, lipit ve genetik materyalleri taşıyarak hücresel aktivitenin düzenlenmesinde, inflamasyonun modülasyonunda ve doku onarım mekanizmalarında destek rol oynar. Bu moleküler iletişim ağı, yeni nesil rejeneratif tıp teknolojilerinin önemli bilimsel odaklarından biridir.'),
    ('Hyaluronik asidin ürolojideki biyolojik ve estetik rolü nedir?',
     'Hyaluronik asit; su tutma kapasitesi, viskoelastik özellikleri ve hacim kazandırma potansiyeli sayesinde üroloji ve androloji alanlarında farklı kullanım amaçlarına sahiptir. Genital estetikte penil hacim ve kontur düzenlemesi, fonksiyonel ürolojide ise mesanenin doğal koruyucu bariyerinin desteklenmesi amacıyla değerlendirilmektedir.'),
    ('Tenisçi dirseği yalnızca sporcularda mı görülür? Enjeksiyon uygulamalarının tedavideki yeri nedir?',
     'Tenisçi dirseği (lateral epikondilit), yalnızca sporcularda değil; tekrarlayan el, bilek ve ön kol hareketlerine bağlı olarak günlük yaşamda ve mesleki aktivitelerde de ortaya çıkabilen bir tendon rahatsızlığıdır. Tedavi sürecinde fizik tedavi ve rehabilitasyonun yanı sıra, uygun hastalarda hyaluronik asit ve PRP gibi enjeksiyon uygulamaları ağrının yönetilmesi ve fonksiyonel kapasitenin desteklenmesi amacıyla değerlendirilebilir. Bu yöntemlerin klinik etkinliğine ilişkin kanıtlar farklılık göstermektedir.'),
    ('Eklemlerimizin doğal kayganlığı neden azalır ve osteoartritte hangi tedavi yöntemleri uygulanır?',
     'Yaşlanma, mekanik yüklenmeler ve dejeneratif süreçler, eklem kıkırdağının yapısal bütünlüğünü ve sinovyal sıvının viskoelastik özelliklerini olumsuz etkileyebilir. Osteoartrit (eklem kireçlenmesi), ağrı, eklem sertliği ve hareket kısıtlılığı ile karakterize kronik bir eklem hastalığıdır. Tedavi sürecinde fizik tedavi ve rehabilitasyonun yanı sıra, uygun hastalarda hyaluronik asit, PRP ve kolajen bazlı enjeksiyon uygulamaları; ağrının yönetilmesi, eklem fonksiyonlarının ve hareket kabiliyetinin desteklenmesi hedefiyle değerlendirilebilir. Bu uygulamaların klinik kanıt düzeyleri farklılık göstermektedir.'),
    ('Hyaluronik asit kadın sağlığında nasıl bir rol üstlenir?',
     'Hyaluronik asit; yüksek su tutma kapasitesi, viskoelastik özellikleri ve hücre dışı matriksteki doğal rolü sayesinde kadın sağlığında hem fonksiyonel hem de estetik uygulamalarda değerlendirilmektedir. Uygun formülasyonları; vajinal kuruluğun yönetilmesi, genital dokuların nem dengesinin desteklenmesi ve genital estetikte hacim ve kontur düzenlemesi gibi farklı kullanım amaçlarına sahiptir.'),
    # Dosyada cevap "Evet." diye başlıyor ama devamı farklı olduklarını söylüyor: "Hayır." yazıldı, firmaya bildirilecek
    ('Tüm hyaluronik asit enjeksiyonları aynı özelliklere mi sahiptir?',
     'Hayır. Hyaluronik asit preparatları; moleküler ağırlık, konsantrasyon, çapraz bağ teknolojisi ve viskoelastik özellikler bakımından farklılık gösterir. Bu parametreler, ürünün fiziksel ve biyolojik profilini şekillendirir.'),
    ('Gıda takviyeleri ilaçların yerine kullanılabilir mi?',
     'Hayır. Takviye edici gıdalar, normal beslenmenin desteklenmesi amacıyla geliştirilir. Hastalıkların önlenmesi veya tedavi edilmesi amacıyla kullanılan ilaçların yerine geçmez.'),
]

CSS93 = """/* ===== Revize 93 ===== */
html body #vUretim>.pg.k17-hero.k17-hero .pg-in>p.k93-lb2{margin-top:14px!important}
html body #vUretim>.pg.k17-hero.k17-hero .pg-in>p strong{font-weight:600;color:var(--k-d)}
html body #vUretim>.pg.k17-hero.k17-hero .k93-cta{display:grid;grid-template-columns:minmax(0,1fr) 44px;gap:16px;align-items:center;max-width:520px;padding:18px 0 0;border-top:1px solid rgba(18,54,95,.16);text-decoration:none;color:var(--k-d)}
.k93-cta b{display:block;font:600 18px/1.35 var(--f-d);color:var(--k-d)}
.k93-cta small{display:block;margin-top:4px;font:400 15px/1.55 var(--f-b);color:var(--ink-2)}
.k93-cta i{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--k-d);transition:background .3s,transform .3s}
.k93-cta i svg{width:16px;height:16px;fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.k93-cta:hover i,.k93-cta:focus-visible i{background:var(--k-a);transform:translateY(2px)}
html body #vUretim .ur-g h3{font-size:20px!important;line-height:1.3!important}
/* uzun karşılama metinleri: başlık alanı metne göre yükselir, telefonda metin kesilmez */
@media (min-width:761px){html body #vUretim>.pg.k17-hero.k17-hero{--k17h:704px}}
@media (min-width:761px) and (max-width:1200px){html body #vUretim>.pg.k17-hero.k17-hero{--k17h:760px}html body #vUretim>.pg.k17-hero.k17-hero .pg-in>p:not(.eyebrow),html body #vUretim>.pg.k17-hero.k17-hero .k93-cta{max-width:41vw!important}}
@media (min-width:1024px){html body #vAlan>.pg.k17-hero.k17-hero{--k17h:648px}}
@media (max-width:1023px){html body #site .pg.al-ph.k19-hh.k19-hh>.pg-in.k19-ht.k19-ht>h1+p{display:block!important;-webkit-line-clamp:none!important;overflow:visible!important}}
html body #vAlan>.pg.k17-hero .k93-ara{display:block;height:12px}
html body #sss .fq-l details.k93-gz{display:none!important}
.k93-tum{margin-top:24px;display:inline-flex;align-items:center;gap:8px;padding:12px 20px;border-radius:999px;border:1px solid rgba(18,54,95,.22);background:#fff;color:var(--k-d);font:600 15px/1.2 var(--f-b);cursor:inherit;transition:border-color .3s,color .3s}
.k93-tum:hover,.k93-tum:focus-visible{border-color:var(--k-a);color:var(--k-a)}
"""


def revize93(h):
    tr = {
        # 1 · Markanıza Özel Üretim
        'lb_h': 'Sizin Markanız.<br><em>Bizim Uzmanlığımız.</em>',
        'lb_p': 'Hyaluronik asit ve kolajen enjeksiyonları ile takviye edici gıda kategorilerinde, markanızın ihtiyaçlarına ve hedef pazarına özel <strong>Private Label</strong> çözümleri sunuyoruz.',
        'lb_cta': 'Fikrinizi Ürüne, Ürününüzü Değere Dönüştürelim.',
        'ur1': 'Ürün Konsepti ve Formülasyon',
        'ur_p1': 'Markanızın ihtiyaçları, hedef pazarı ve ticari stratejisi doğrultusunda ürün konseptini, formülasyonunu ve teknik özelliklerini şekillendiriyoruz.',
        'ur2': 'Üretim ve Regülasyon Yönetimi',
        'ur_p2': 'Markanıza özel üretim süreçlerini, kalite standartları, teknik dokümantasyon ve regülasyon süreçlerini yönetiyoruz.',
        'ur3': 'Markalaşma ve Pazara Sunum',
        'ur_p3': 'Ürün kimliği ve ambalaj tasarımından etiketlemeye, lojistikten dağıtıma kadar kapsamlı çözümler sunarak markanızın pazara erişimini destekliyoruz.',
        # 2 · Klinik Alanlar
        'al_p0': 'Eklem dejenerasyonları, kıkırdak, kas, tendon ve kemik dokusuna ilişkin klinik ihtiyaçlara yönelik geniş bir ürün portföyü sunuyoruz.<span class="k93-ara"></span>Hücresel tedavilerden PRP sistemlerine, hyaluronik asit & kolajen enjeksiyonlarından takviye edici gıdalara uzanan çözümlerimizle kas-iskelet sistemi sağlığına bütüncül bir perspektifle yaklaşıyoruz.',
        'al_p1': 'Sinir sistemi sağlığı, nörodejeneratif süreçler ve sinir dokusu hasarlarına odaklanan, hücresel iletişim ve doku onarım mekanizmalarına yönelik yeni nesil rejeneratif teknolojiler.',
        'al_p2': 'Fonksiyonel üroloji ve androlojiden genital estetiğe uzanan, rejeneratif teknolojiler ve hyaluronik asit uygulamalarını kapsayan ürün portföyü.',
        'al_p3': 'Genital estetik ve üreme sağlığına yönelik rejeneratif teknolojilerden hyaluronik asit bazlı uygulamalara uzanan kapsamlı ürün portföyü.',
        'al_p4': 'Cilt yenilenmesi ve gençleştirme, saç dökülmesi, pigmentasyon bozuklukları ve doku onarımı gibi dermatolojik ve estetik ihtiyaçlara yönelik, yeni nesil rejeneratif ürün portföyü.',
        'al_p5': 'Solunum sistemi sağlığı ve akciğer doku bütünlüğü odağında, hücresel tedavilerden biyodekontaminasyon sistemlerine uzanan kapsamlı ürün portföyü.',
        'al_p6': 'Göz sağlığına yönelik, yeni nesil hücresel ve rejeneratif ürün teknolojileri.',
        'al_p7': 'Eklem sağlığı, kas ve tendon hasarları ile kas-iskelet sistemi fonksiyonlarına odaklanan, veteriner hekimliğe özel rejeneratif ve destekleyici ürün portföyü.',
        # 3 · Ürün grupları (Hipsafe metni sitede zaten aynı)
        'ax_p0': 'Göbek kordonunun Wharton jeli dokusundan elde edilen mezenkimal kök hücre ve eksozomları kapsayan, farklı uzmanlık alanlarına yönelik geliştirilmiş yeni nesil biyolojik ürün portföyü.',
        'ax_p1': 'Kişinin kendi biyolojik dokularından kök hücre ve eksozom elde edilmesine yönelik geliştirilen, kişiye özgü rejeneratif yaklaşımları temel alan yeni nesil otolog hazırlama ve ayrıştırma sistemleri.',
        'ax_p2': 'Farklı moleküler ağırlık, konsantrasyon ve bağ yapılarına (lineer ve çapraz bağlı) sahip, kas-iskelet sistemi sağlığı ve genital estetik uygulamalarındaki klinik ihtiyaçlara yönelik geliştirilmiş kapsamlı ürün portföyü.',
        'ax_p3': 'Kas-iskelet sistemi sağlığı odağında; eklem, kıkırdak, kas ve tendon dokularının yapısal ve fonksiyonel bütünlüğünü desteklemeye yönelik geliştirilmiş kolajen bazlı ürün portföyü.',
        'ax_p4': 'Kişinin kendi kanındaki doğal biyolojik potansiyeli temel alan, farklı ayrıştırma teknolojileriyle çeşitlenen ve multidisipliner klinik ihtiyaçlara yönelik geliştirilen yeni nesil otolog biyolojik sistemler.',
        'ax_p5': 'Kas-iskelet sistemi sağlığı odağında, günlük beslenmeyi desteklemeye yönelik geliştirilmiş farklı bileşen ve formülasyonlarla çeşitlenen takviye edici gıda portföyü.',
        'ax_p6': 'Doğanın havayı temizleme mekanizmalarından ilham alan, ortam havası ve yüzeylerdeki mikrobiyal yükün azaltılması amacıyla geliştirilmiş biyodekontaminasyon sistemleri.',
        # 4
        'fq_h': 'Sıkça Sorulan Sorular',
    }
    yeni = {
        'k93_lb2': 'Uluslararası üretim iş birliklerimiz ve sektörel uzmanlığımızla; ürün konseptinden formülasyon geliştirmeye, ambalaj tasarımından regülasyon süreçlerine ve tedarik planlamasına kadar tüm aşamaları bütünsel bir yaklaşımla yönetiyoruz.',
        'k93_cta': 'Ürün vizyonunuzu bizimle paylaşın, markanıza özel çözümleri birlikte şekillendirelim.',
        'k93_tum': 'Tüm soruları göster', 'k93_az': 'Daha az göster',
    }
    for i, (q, a) in enumerate(SSS93, 1):
        yeni['k93_q%d' % i], yeni['k93_a%d' % i] = q, a

    # 1 · hero: ikinci paragraf ve forma inen çağrı
    h = _r93('<h1 id="urH" data-t="lb_h"></h1><p data-t="lb_p"></p><div class="pg-act"><a class="hc-m" href="iletisim.html"><span data-t="lb_cta"></span><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5"/></svg></a></div>',
             '<h1 id="urH" data-t="lb_h"></h1><p data-t="lb_p"></p><p class="k93-lb2" data-t="k93_lb2"></p><div class="pg-act"><a class="k93-cta" href="#isbirligi"><span><b data-t="lb_cta"></b><small data-t="k93_cta"></small></span><i aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M8 3v10M4 9l4 4 4-4"/></svg></i></a></div>', h)
    h = _r93("nv_ozc:'genis/ozel-uretim-hero.webp',nv_ilk:'genis/intrafarma-ambalaj-1200.webp'",
             "nv_ozc:'genis/ozel-uretim-menu.webp',nv_ilk:'genis/ozel-uretim-ilk-adim.webp'", h)
    # 2 · karşılama metninde paragraf arası
    h = _r93("ap.textContent=t&&t!=='al_p'+alanI?t:tr('ua_p');", "ap.innerHTML=t&&t!=='al_p'+alanI?t:tr('ua_p');", h)
    # 4 · sorular: ilk soru, firmanın 13 sorusu, sonra kalite belgeleri; ilk 6 açık, kalanı düğmeyle
    i = h.index('<section class="hs fq" id="sss"')
    j = h.index('</section>', i)
    s = h[i:j]
    k = s.index('data-t="fq2"')
    k = s.index('</details>', k) + len('</details>')
    q = ''.join('\n        <details><summary data-t="k93_q%d"></summary><p data-t="k93_a%d"></p></details>' % (n, n) for n in range(1, len(SSS93) + 1))
    h = h[:i] + s[:k] + q + s[k:] + h[j:]
    # cevaplar sıraya göre değil, sorunun kendi anahtarına göre (eskiden "kalite belgeleri" sorusunda talep cevabı görünüyordu)
    i = h.index('<section class="hs fq" id="sss"')
    j = h.index('</section>', i)
    s = h[i:j]
    for n in (1, 2, 4):
        s = _r93('data-t="fq%d"></summary><p data-t="fq_a">' % n, 'data-t="fq%d"></summary><p data-t="fq_a%d">' % (n, n), s)
    h = h[:i] + s + h[j:]
    h = _r93("if(a&&T2('fq_a'+(i+1))){", "if(a&&a.dataset.t==='fq_a'&&T2('fq_a'+(i+1))){", h)
    # 5 · logolar (dosyalar media/ortaklar içinde); An Khoa Khanh'ın logosu yok, firmanın yazdığı kısa adla yazı olarak
    h = _r93('"An Khoa Khanh Company Limited"', '"An Khoa Khanh"', h)

    i = h.rindex('</style>')
    h = h[:i] + CSS93 + h[i:]
    k = h.index('const IF=window.IF=')
    js = ('/* ===== Revize 93 (29.12.2026) ===== */\n'
          'Object.assign(T.tr,' + _json93.dumps(tr, ensure_ascii=False) + ');\n'
          'for(const l of Object.keys(T))Object.assign(T[l],' + _json93.dumps(yeni, ensure_ascii=False) + ');\n')
    h = h[:k] + js + h[k:]
    # soru listesi panelden de gelse çalışır: ilk 6 görünür, kalanı "Tüm soruları göster" ile açılır
    i = h.rindex('</script>', 0, h.index('<script type="importmap">'))
    h = h[:i] + """
/* ===== Revize 93: uzun soru listesi ===== */
addEventListener('load',()=>{const L=document.querySelector('#sss .fq-l');if(!L||L.querySelector('.k93-tum'))return;const N=6,D=[...L.querySelectorAll(':scope>details')];if(D.length<=N+2)return;
 const b=document.createElement('button');b.type='button';b.className='k93-tum';let a=false;
 const yaz=()=>{D.forEach((d,i)=>d.classList.toggle('k93-gz',!a&&i>=N));b.setAttribute('aria-expanded',a);b.textContent=IF.tr(a?'k93_az':'k93_tum')+(a?'':' ('+D.length+')');};
 b.addEventListener('click',()=>{a=!a;yaz();if(a)D.forEach(d=>d.classList.add('in','seen'));if(a)D[N].querySelector('summary').focus({preventScroll:true});else L.scrollIntoView({block:'start'});});L.appendChild(b);yaz();if(IF.onLang)IF.onLang.push(yaz);});
""" + h[i:]
    return h
