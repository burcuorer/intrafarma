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


def revize31(h):
    # madde 1: ana sayfa şeridinde ayrı metin anahtarı; şerit ölçüleri (Revize 30 madde 11) aynı
    h = _r31('<h2 id="uaH" class="k13-h2" data-t="k13_ua_h"></h2><p class="k13-ua-p" data-t="ua_p"></p>',
             '<h2 id="uaH" class="k13-h2" data-t="k13_ua_h"></h2><p class="k13-ua-p" data-t="k31_ua_p"></p>', h)
    # madde 5: Kurumsal hero'dan "Kalite Politikamız" düğmesi kalkar; "Bizi Tanıyın" kalır
    h = _r31('<a class="k12-b k12-b1" href="#biz"><span data-t="k12_b1"></span> →</a><a class="k12-b k12-b2" href="#kalite" data-t="nv_kal"></a>',
             '<a class="k12-b k12-b1" href="#biz"><span data-t="k12_b1"></span> →</a>', h)
    # metinler: v2keys.json'dan sonra, 7 dil
    by_lang = {l: {k: v[l] for k, v in K31.items()} for l in L31}
    h = _r31('const IF=window.IF=', 'for(const [l,o] of Object.entries(%s))Object.assign(T[l]=T[l]||{},o);\nconst IF=window.IF=' % _j31.dumps(by_lang, ensure_ascii=False), h)
    return h
