# -*- coding: utf-8 -*-
"""Revize 43d (18.12.2026) — Klinik Alanlar mega menüsü: iki satırlı adlarda ikinci satır birinci satırla aynı kalınlık, boyut ve renkte
(Revize 42b'de kartlarda yapılanın menüye uygulanması; Burcu'nun onayı). Tüm dillerde aynı bileşen (IF_CA2)."""


def _css43d(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


def revize43d(h):
    return _css43d(h, '\n/* Revize 43d · mega menü (ve tüm IF_CA2 kullanımları): ikinci satır birinci satırla aynı */\n'
                      'html body .mg-gi .ca2,html body .ca2{font:inherit!important;color:inherit!important;opacity:1!important}\n')


import json as _json43d
import re as _re43d

# Klinik Alanlar menüsü / kartları: diğer dillerde Türkçe kalan metinler (Burcu: "tüm dillerde gerekli güncellemeler tamamlansın")
_VET = {'en': 'Veterinary Medicine', 'es': 'Medicina Veterinaria', 'fr': 'Médecine Vétérinaire', 'it': 'Medicina Veterinaria',
        'ru': 'Ветеринария', 'ar': 'الطب البيطري'}
_VET2 = {'en': 'Canine, Feline & Equine Orthopaedics', 'es': 'Ortopedia Canina, Felina y Equina', 'fr': 'Orthopédie Canine, Féline et Équine',
         'it': 'Ortopedia Canina, Felina ed Equina', 'ru': 'Ортопедия собак, кошек и лошадей', 'ar': 'جراحة عظام الكلاب والقطط والخيول'}
_K = {
 'en': {'k13_s0': 'Orthopaedics', 'k13_s1': 'Neurology', 'k13_s2': 'Urology', 'k13_s3': "Women's Health", 'k13_s4': 'Dermatology', 'k13_s5': 'Pulmonology', 'k13_s6': 'Ophthalmology', 'k13_s7': 'Veterinary', 'k13_s8': 'Other',
        'k13_all': 'All Clinical Areas', 'k15_one': 'Featured areas', 'k15_alt_ortopedi-fiziksel-tip': 'Joint, cartilage, tendon', 'k15_alt_dermatoloji-medikal-estetik': 'Skin renewal', 'k15_alt_oftalmoloji': 'Ocular surface and vision'},
 'es': {'k13_s0': 'Ortopedia', 'k13_s1': 'Neurología', 'k13_s2': 'Urología', 'k13_s3': 'Salud de la Mujer', 'k13_s4': 'Dermatología', 'k13_s5': 'Neumología', 'k13_s6': 'Oftalmología', 'k13_s7': 'Veterinaria', 'k13_s8': 'Otras',
        'k13_all': 'Todas las áreas clínicas', 'k15_one': 'Áreas destacadas', 'k15_alt_ortopedi-fiziksel-tip': 'Articulación, cartílago, tendón', 'k15_alt_dermatoloji-medikal-estetik': 'Renovación cutánea', 'k15_alt_oftalmoloji': 'Superficie ocular y visión'},
 'fr': {'k13_s0': 'Orthopédie', 'k13_s1': 'Neurologie', 'k13_s2': 'Urologie', 'k13_s3': 'Santé de la Femme', 'k13_s4': 'Dermatologie', 'k13_s5': 'Pneumologie', 'k13_s6': 'Ophtalmologie', 'k13_s7': 'Vétérinaire', 'k13_s8': 'Autres',
        'k13_all': 'Tous les domaines cliniques', 'k15_one': 'Domaines phares', 'k15_alt_ortopedi-fiziksel-tip': 'Articulation, cartilage, tendon', 'k15_alt_dermatoloji-medikal-estetik': 'Renouvellement cutané', 'k15_alt_oftalmoloji': 'Surface oculaire et vision'},
 'it': {'k13_s0': 'Ortopedia', 'k13_s1': 'Neurologia', 'k13_s2': 'Urologia', 'k13_s3': 'Salute della Donna', 'k13_s4': 'Dermatologia', 'k13_s5': 'Pneumologia', 'k13_s6': 'Oftalmologia', 'k13_s7': 'Veterinaria', 'k13_s8': 'Altre',
        'k13_all': 'Tutte le aree cliniche', 'k15_one': 'Aree in evidenza', 'k15_alt_ortopedi-fiziksel-tip': 'Articolazione, cartilagine, tendine', 'k15_alt_dermatoloji-medikal-estetik': 'Rinnovamento cutaneo', 'k15_alt_oftalmoloji': 'Superficie oculare e visione'},
 'ru': {'k13_s0': 'Ортопедия', 'k13_s1': 'Неврология', 'k13_s2': 'Урология', 'k13_s3': 'Женское здоровье', 'k13_s4': 'Дерматология', 'k13_s5': 'Пульмонология', 'k13_s6': 'Офтальмология', 'k13_s7': 'Ветеринария', 'k13_s8': 'Другие',
        'k13_all': 'Все клинические направления', 'k15_one': 'Ключевые направления', 'k15_alt_ortopedi-fiziksel-tip': 'Суставы, хрящи, сухожилия', 'k15_alt_dermatoloji-medikal-estetik': 'Обновление кожи', 'k15_alt_oftalmoloji': 'Поверхность глаза и зрение'},
 'ar': {'k13_s0': 'جراحة العظام', 'k13_s1': 'طب الأعصاب', 'k13_s2': 'المسالك البولية', 'k13_s3': 'صحة المرأة', 'k13_s4': 'الأمراض الجلدية', 'k13_s5': 'الأمراض الصدرية', 'k13_s6': 'طب العيون', 'k13_s7': 'البيطرة', 'k13_s8': 'أخرى',
        'k13_all': 'جميع المجالات السريرية', 'k15_one': 'مجالات مميزة', 'k15_alt_ortopedi-fiziksel-tip': 'المفاصل والغضاريف والأوتار', 'k15_alt_dermatoloji-medikal-estetik': 'تجديد البشرة', 'k15_alt_oftalmoloji': 'سطح العين والرؤية'},
}


def _lang_at(h, i):
    m = None
    for m in _re43d.finditer(r'"(tr|en|es|fr|it|ru|ar|ro)": \[', h[max(0, i - 3000):i]):
        pass
    return m.group(1) if m else None


def _per_lang(h, tr_val, d):
    out, pos, n = [], 0, 0
    for m in _re43d.finditer(_re43d.escape('"%s"' % tr_val), h):
        l = _lang_at(h, m.start())
        if l in d:
            out.append(h[pos:m.start()] + _json43d.dumps(d[l], ensure_ascii=False)); pos = m.end(); n += 1
    out.append(h[pos:])
    if n != 6:
        raise SystemExit('REVİZE 43d: %s için %d dil bulundu (beklenen 6)' % (tr_val, n))
    return ''.join(out)


def revize43d_dil(h):
    h = _per_lang(h, 'Veteriner Hekimlik', _VET)
    h = _per_lang(h, 'Köpek, Kedi ve At Ortopedisi', _VET2)
    js = 'for(const [l,o] of Object.entries(' + _json43d.dumps(_K, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n'
    k = h.index('const IF=window.IF=')
    return h[:k] + js + h[k:]
