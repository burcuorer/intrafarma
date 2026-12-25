# -*- coding: utf-8 -*-
"""Revize 82 (25.12.2026): firma cevapları — iki yeni danışman hekim, ürün uygulama videoları (YouTube), Nuvohla modellerinin farkı.
Madde 1: 9. ve 10. hekim (Dr. Cem Ergenç, Prof. Dr. Cihan Aksoy) yalnız Bilimsel Platform › Kurul'da (ana sayfa yine ilk 4);
         9+ hekimde düzen 5+5 / 4+4+2 / telefonda 2'şerli; dış bağlantı oku soyadının son kelimesiyle birlikte kalır.
Madde 3: mevcut `videolar` alanına 7 ürün grubunun videosu (başlıklar firmanın tablosundan, 7 dilde).
Madde 4: Revize 81'deki "Modelin farkı" alanı Nuvohla Room ve Nuvohla Lift için dolduruldu (7 dilde).
Metinler 7 dile çevrildi (komut: "Metinler 7 dile çevrilir"). Kurum, telefon, e-posta, site bağlantısı eklenmez."""
import os as _os82, json as _json82, re as _re82

R82 = _os82.environ.get('R82', '134')


def _r82(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 82: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _tr82(h, d):
    """d: {anahtar: {dil: metin}} → her dile kendi metni."""
    o = {}
    for k, v in d.items():
        for l, t in v.items():
            o.setdefault(l, {})[k] = t
    k = h.index('const IF=window.IF=')
    return h[:k] + 'for(const [l,o] of Object.entries(' + _json82.dumps(o, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + h[k:]


def _css82(h, css):
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


def _js82(h, js):
    k = h.index('const IF=window.IF=')
    return h[:k] + js + h[k:]


_FTR = {'en': 'Specialist in Physical Medicine and Rehabilitation', 'es': 'Especialista en Medicina Física y Rehabilitación',
        'fr': 'Spécialiste en médecine physique et de réadaptation', 'it': 'Specialista in medicina fisica e riabilitazione',
        'ru': 'Специалист по физической медицине и реабилитации'}

TR82_1 = {
    'k82_dr9_n': {'tr': 'Dr. Cem Ergenç', 'en': 'Dr. Cem Ergenç', 'es': 'Dr. Cem Ergenç', 'fr': 'Dr Cem Ergenç', 'it': 'Dr. Cem Ergenç',
                  'ru': 'Д-р Джем Эргенч', 'ar': 'د. جيم إرغنتش'},
    'k82_dr9_r': {'tr': 'Takım Doktoru', 'en': 'Team Physician', 'es': 'Médico de equipo', 'fr': "Médecin d'équipe",
                  'it': 'Medico della squadra', 'ru': 'Врач команды', 'ar': 'طبيب الفريق'},
    'k82_dr10_n': {'tr': 'Prof. Dr. Cihan Aksoy', 'en': 'Prof. Dr. Cihan Aksoy', 'es': 'Prof. Dr. Cihan Aksoy', 'fr': 'Pr Cihan Aksoy',
                   'it': 'Prof. Dr. Cihan Aksoy', 'ru': 'Проф. д-р Джихан Аксой', 'ar': 'البروفيسور الدكتور جيهان أكسوي'},
    'k82_dr10_r': dict(_FTR, tr='Fiziksel Tıp ve Rehabilitasyon Uzmanı', ar='أخصائي الطب الفيزيائي وإعادة التأهيل'),
}

CSS82_1 = r"""
/* ===== Revize 82 madde 1 · 9 ve üzeri hekim (Kurul): masaüstü 5+5, 761–1099 px 4+4+2 (son sıra ortalı), telefonda 2'şerli ===== */
@media (min-width:761px){
 html body .soon-kur .soon-g:has(>:nth-child(9)){--kn:4;display:flex!important;flex-wrap:wrap!important;justify-content:center!important;align-items:stretch!important;gap:24px!important}
 html body .soon-kur .soon-g:has(>:nth-child(9))>*{flex:0 0 calc((100% - (var(--kn) - 1)*24px)/var(--kn))!important;width:calc((100% - (var(--kn) - 1)*24px)/var(--kn))!important;max-width:none!important;margin:0!important;box-sizing:border-box!important}}
@media (min-width:1100px){html body .soon-kur .soon-g:has(>:nth-child(9)){--kn:5}}
@media (min-width:761px) and (max-width:900px){html body .soon-kur .soon-g:has(>:nth-child(9)) .dr31-ph{width:120px!important;max-width:120px!important}}
@media (max-width:760px){html body .soon-kur .soon-g:has(>:nth-child(9))>:nth-child(odd):last-child{grid-column:1/-1!important;justify-self:center;width:calc((100% - 12px)/2)!important}}
/* dış bağlantı oku: soyadın son kelimesiyle aynı satırda (ok bu kelimeye taşındı) */
html body #site figure.k79-site figcaption>b .k82-nw.k82-nw{white-space:nowrap;display:inline!important;font:inherit!important;color:inherit!important;letter-spacing:inherit!important;margin:0!important;padding:0!important;opacity:1!important}
html body figure.k79-site figcaption>b:has(.k82-nw)::after{content:none;display:none}
"""

JS82_1 = r"""
/* ===== Revize 82 madde 1 · hekim kartı: bağlantılı kartta adın son kelimesi + ok birlikte (satır sonunda ok tek başına kalmaz) ===== */
(function(){const g=window.k36Dr;if(!g||g.k82)return;
 window.k36Dr=(j,m,tr,esc)=>{const o=g(j,m,tr,esc);if(o.indexOf('k79-site')<0)return o;
  return o.replace(/(<figcaption><b[^>]*>)([^<]*?)(\S+)(<\/b>)/,(x,a,b,c,d)=>a+b+'<span class="k82-nw">'+c+'</span>'+d);};
 window.k36Dr.k82=1;window.k36Dr.k79=1;})();
"""

V82 = [  # (ürün adları, YouTube kimliği, başlık anahtarı, süre)
    (['Milliexo'], 'jFzhzk4QdVs', 'k82_v_mx', '3:56'),
    (['Lipocell Mini'], 'Jru7kRykw64', 'k82_v_lm', '4:59'),
    (['Regenflex T&M'], '7BefifmxnBk', 'k82_v_tm', '17:27'),
    (['Arthrys 2 mg', 'Arthrys 5 mg', 'Arthrys Regain'], 'bB5fAuBKQ_4', 'k82_v_ar', '2:51'),
    (['SW-ABMC (BMAC)'], 'oUOB09WUFIo', 'k82_v_sw', '3:23'),
    (['Wellisair'], 'o6DROrm51mk', 'k82_v_wl', '5:45'),
    (['Easy PRP'], 'M2y3dc56xpU', 'k82_v_ep', '4:25'),
]


def _vt(n, kind):
    """kind: u = uygulama videosu, h = hazırlama videosu, t = tanıtım videosu"""
    return {
        'u': {'tr': n + ' uygulama videosu', 'en': n + ' application video', 'es': 'Vídeo de aplicación de ' + n,
              'fr': "Vidéo d'application de " + n, 'it': 'Video di applicazione di ' + n, 'ru': 'Видео применения ' + n,
              'ar': 'فيديو تطبيق ' + n},
        'h': {'tr': n + ' hazırlama videosu', 'en': n + ' preparation video', 'es': 'Vídeo de preparación de ' + n,
              'fr': 'Vidéo de préparation de ' + n, 'it': 'Video di preparazione di ' + n, 'ru': 'Видео приготовления ' + n,
              'ar': 'فيديو تحضير ' + n},
        't': {'tr': n + ' tanıtım videosu', 'en': n + ' introduction video', 'es': 'Vídeo de presentación de ' + n,
              'fr': 'Vidéo de présentation de ' + n, 'it': 'Video di presentazione di ' + n, 'ru': 'Презентационное видео ' + n,
              'ar': 'فيديو تعريفي بـ ' + n},
    }[kind]


TR82_3 = {
    'k82_v_mx': _vt('Milliexo', 'h'),
    'k82_v_lm': _vt('Lipocell Mini', 'u'),
    'k82_v_tm': _vt('Regenflex T&M', 'u'),
    'k82_v_ar': {'tr': 'Arthrys uygulama tekniği (İngilizce altyazılı)', 'en': 'Arthrys application technique (English subtitles)',
                 'es': 'Técnica de aplicación de Arthrys (subtítulos en inglés)', 'fr': "Technique d'application d'Arthrys (sous-titres en anglais)",
                 'it': 'Tecnica di applicazione di Arthrys (sottotitoli in inglese)', 'ru': 'Техника применения Arthrys (с английскими субтитрами)',
                 'ar': 'تقنية تطبيق Arthrys (مع ترجمة باللغة الإنجليزية)'},
    'k82_v_sw': _vt('SW-ABMC', 'u'),
    'k82_v_wl': _vt('Wellisair', 't'),
    'k82_v_ep': _vt('Easy PRP', 'u'),
}

TR82_4 = {
    'k81_fark_nuvohla': {
        'tr': 'Hava ve yüzey biyo-dekontaminasyonu sağlayan, ayarlanabilir çalışma modlarına sahip, klinik, ofis ve kişisel yaşam alanlarına yönelik cihazdır.',
        'en': 'A device providing air and surface bio-decontamination, with adjustable operating modes, intended for clinics, offices and personal living spaces.',
        'es': 'Dispositivo que proporciona biodescontaminación del aire y de las superficies, con modos de funcionamiento ajustables, destinado a clínicas, oficinas y espacios de vida personales.',
        'fr': "Appareil assurant la biodécontamination de l'air et des surfaces, doté de modes de fonctionnement réglables, destiné aux cliniques, aux bureaux et aux espaces de vie personnels.",
        'it': "Dispositivo per la biodecontaminazione dell'aria e delle superfici, con modalità di funzionamento regolabili, destinato a cliniche, uffici e spazi abitativi personali.",
        'ru': 'Устройство для биодеконтаминации воздуха и поверхностей с регулируемыми режимами работы, предназначенное для клиник, офисов и личных жилых помещений.',
        'ar': 'جهاز يوفّر إزالة التلوث البيولوجي من الهواء والأسطح، بأوضاع تشغيل قابلة للضبط، مخصّص للعيادات والمكاتب ومساحات المعيشة الشخصية.'},
    'k81_fark_nuvohla_lift': {
        'tr': 'Aynı biyo-dekontaminasyon teknolojisini kullanan, asansörler ve yoğun insan trafiğine sahip ortak alanlarda kullanıcı müdahalesi olmadan çalışmak üzere tasarlanmış cihazdır.',
        'en': 'A device using the same bio-decontamination technology, designed to operate without user intervention in lifts and shared areas with heavy foot traffic.',
        'es': 'Dispositivo que utiliza la misma tecnología de biodescontaminación, diseñado para funcionar sin intervención del usuario en ascensores y zonas comunes con gran afluencia de personas.',
        'fr': "Appareil utilisant la même technologie de biodécontamination, conçu pour fonctionner sans intervention de l'utilisateur dans les ascenseurs et les espaces communs à forte fréquentation.",
        'it': "Dispositivo che utilizza la stessa tecnologia di biodecontaminazione, progettato per funzionare senza intervento dell'utente in ascensori e aree comuni ad alto passaggio.",
        'ru': 'Устройство на основе той же технологии биодеконтаминации, предназначенное для работы без участия пользователя в лифтах и местах общего пользования с интенсивным потоком людей.',
        'ar': 'جهاز يستخدم تقنية إزالة التلوث البيولوجي نفسها، صُمّم للعمل دون تدخّل المستخدم في المصاعد والمساحات المشتركة ذات الحركة الكثيفة.'},
}


def _js82_3():
    rows = [[n, vid, key, s] for names, vid, key, s in V82 for n in names]
    return r"""
/* ===== Revize 82 madde 3 · ürün uygulama videoları (YouTube, firmanın kanalı) — mevcut `videolar` alanına =====
   Başlık 7 dilde (anahtar), süre firmanın tablosundan. Hipsafe'e eklenmez; Nuvohla'da bağlantı gelene kadar bölüm görünmez. */
(function(){const V=""" + _json82.dumps(rows, ensure_ascii=False) + r""";
 const P=(window.IFD&&IFD.PRODS)||[];
 V.forEach(([n,id,k,s])=>{const p=P.find(x=>x.n===n);if(!p)return;const L=Array.isArray(p.videolar)?p.videolar:(p.videolar=[]);
  if(L.some(o=>o&&o.youtube===id))return;
  L.push({youtube:id,sure:s,get baslik(){const t=window.IF&&IF.tr?IF.tr(k):'';return t&&t!==k?t:'';}});});
})();
"""


def _arrow82():
    """Revize 79'daki ok kurallarını (maske görseli aynı) son kelimeye taşır."""
    src = io.open(_os82.path.join(HERE, 'revize79.py'), encoding='utf-8').read()
    out = []
    for a in ('html body figure.k79-site figcaption>b::after{', '[dir=rtl] figure.k79-site figcaption>b::after{',
              'html body figure.k79-site:hover figcaption>b::after{'):
        k = src.index(a)
        e = src.index('}', k)
        out.append(src[k:e + 1].replace('figcaption>b::after', 'figcaption>b .k82-nw.k82-nw::after', 1))
    return '\n/* Revize 82: dış bağlantı oku son kelimenin içinde */\n' + '\n'.join(out) + '\n'


def revize82(h):
    act = {int(c) for c in R82 if c in '134'}
    if 1 in act:
        h = _r82("{img:'media/hekim/gokhan-meric.webp',n:'k71_dr8_n',site:'https://gokhanmeric.net/',r:'k71_dr8_r',pos:'50% 22%'}];",
                 "{img:'media/hekim/gokhan-meric.webp',n:'k71_dr8_n',site:'https://gokhanmeric.net/',r:'k71_dr8_r',pos:'50% 22%'},"
                 "{img:'media/hekim/cem-ergenc.webp',n:'k82_dr9_n',r:'k82_dr9_r',pos:'50% 30%'},"
                 "{img:'media/hekim/cihan-aksoy.webp',n:'k82_dr10_n',r:'k82_dr10_r',pos:'50% 30%'}];", h)
        h = _tr82(h, TR82_1)
        h = _js82(h, JS82_1)
        h = _css82(h, CSS82_1 + _arrow82())
    if 3 in act:
        h = _tr82(h, TR82_3)
        # veri, video bölümünü çizen koddan (Revize 20) önce yüklenir
        h = _r82('{const ytId=u=>', _js82_3() + '{const ytId=u=>', h)
    if 4 in act:
        h = _tr82(h, TR82_4)
    # SON (yeni maddeler bu satırın üstüne)
    return h
