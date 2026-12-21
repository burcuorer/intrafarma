# -*- coding: utf-8 -*-
"""Revize 49 (21.12.2026) — yeni hekim: Prof. Dr. Utku Ateş. Komut: KOMUT-revize-49-hekim-utku-ates.md (madde 1–4).
1) Fotoğraf media/hekim/hekim-utku-ates.webp (480×480, yuvarlak gösterim, Revize 42b).
2) IF_HEKIM'e 3. kayıt (Pinto, Capparucci'den sonra).
3) Unvan / uzmanlık 7 dilde (ad her dilde aynı).
4) Ana sayfa özeti ve Bilim › Danışma Kurulu: hekim sayısı kadar eşit sütun, "Yakında" yer tutucusu yok
   (hekim yoksa eski yer tutucular). Ana sayfa mobil yatay kaydırma aynen; Bilim mobil tek sütun alt alta."""
import json as _json49


def _r49(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize49: %r bulundu %d, beklenen %d' % (a[:60], c, n))
    return h.replace(a, b)


L49 = ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')
T49 = {
    'k49_dr3_n': ('Prof. Dr. Utku Ateş',) * 7,
    'k49_dr3_r': ('Histoloji ve Embriyoloji Uzmanı', 'Histology and Embryology Specialist',
                  'Especialista en Histología y Embriología', 'Spécialiste en histologie et embryologie',
                  'Specialista in Istologia ed Embriologia', 'Специалист по гистологии и эмбриологии',
                  'اختصاصي علم الأنسجة وعلم الأجنة'),
    'k49_dr3_d': ('Kök hücre uygulamaları ve kordon kanı bankacılığı · Doku mühendisliği ve rejeneratif tıp',
                  'Stem cell applications and cord blood banking · Tissue engineering and regenerative medicine',
                  'Aplicaciones de células madre y banco de sangre de cordón · Ingeniería de tejidos y medicina regenerativa',
                  'Applications des cellules souches et banque de sang de cordon · Ingénierie tissulaire et médecine régénérative',
                  'Applicazioni delle cellule staminali e banca del sangue cordonale · Ingegneria tissutale e medicina rigenerativa',
                  'Применение стволовых клеток и банк пуповинной крови · Тканевая инженерия и регенеративная медицина',
                  'تطبيقات الخلايا الجذعية وبنوك دم الحبل السري · هندسة الأنسجة والطب التجديدي'),
}

CSS49 = r"""
/* ===== Revize 49 madde 4: hekim sayısı kadar eşit sütun (ana sayfa özeti + Danışma Kurulu); Bilim mobil tek sütun ===== */
@media (min-width:761px){html body #vHome #kurul-ozet #krG.kr-g{display:grid!important;grid-template-columns:repeat(var(--k49n,4),minmax(0,1fr))!important}
 html body #vHome #kurul-ozet #krG.kr-g>figure:is(.dr32,.kr32-s){width:auto!important;flex:none!important}}
html body .soon-kur .soon-g{grid-template-columns:repeat(var(--k49n,4),minmax(0,1fr))}
@media (max-width:760px){html body .soon-kur .soon-g{grid-template-columns:1fr}
 html body .soon-kur .dr31-ph{width:150px;max-width:150px}}
"""


def revize49(h):
    h = _r49("pos:'50% 18%'}];\n",
             "pos:'50% 18%'},{img:'media/hekim/hekim-utku-ates.webp',n:'k49_dr3_n',r:'k49_dr3_r',d:'k49_dr3_d'}];\n", h)
    # ana sayfa: hekim sayısı kadar kart (WP n_kurul = en fazla); hekim yoksa eski yer tutucular
    h = _r49("g.innerHTML=Array.from({length:Math.max(N,1)},",
             "const K49=IF_HEKIM.length?Math.max(1,Math.min(N,IF_HEKIM.length)):Math.max(N,1);g.style.setProperty('--k49n',K49);"
             "g.innerHTML=Array.from({length:K49},", h)
    # Danışma Kurulu (Bilim): yer tutucu yok, hekim sayısı kadar sütun
    h = _r49("'<div class=\"soon-g\"'+(kk?'':' aria-hidden=\"true\"')+'>'+(kk?[0,1,2,3]:[0,1,2])",
             "'<div class=\"soon-g\"'+(kk?' style=\"--k49n:'+(IF_HEKIM.length||4)+'\"':' aria-hidden=\"true\"')+'>'"
             "+(kk?(IF_HEKIM.length?IF_HEKIM.map((_,j)=>j):[0,1,2,3]):[0,1,2])", h)
    d = {l: {k: v[i] for k, v in T49.items()} for i, l in enumerate(L49)}
    k = h.index('const IF=window.IF=')
    h = h[:k] + 'for(const [l,o] of Object.entries(' + _json49.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + h[k:]
    i = h.rindex('</style>')
    return h[:i] + CSS49 + h[i:]
