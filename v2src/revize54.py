# -*- coding: utf-8 -*-
"""Revize 54 (22.12.2026) — Komut: KOMUT-revize-54-hekim-eray-copcu-medya.md (eski sürüm: bayrakla gizleme; Burcu, 22.12.2026: "Eski bayrakla gizle").
Madde 1) Prof. Dr. Eray Copcu: media/hekim/eray-copcu.webp; IF_HEKIM'e 5. kayıt; ad + unvan 7 dil; uzmanlık (d) boş → satır çizilmez.
   5 hekim: geniş masaüstü tek satır 5 eşit kart (kart ≥200 px); dar masaüstü ve tablet 3+2 (ikinci satır ortalı); mobil mevcut; RTL aynalı.
   Ana sayfa özetindeki üst sınır (n_kurul, en fazla 4) hekim sayısına çıkarıldı.
Madde 2–3) R54 ortam değişkeni (varsayılan '12'): '1' yalnız madde 1, '12' ikisi."""
import json as _json54, os as _os54

R54 = _os54.environ.get('R54', '12')


def _r54(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize54: %r bulundu %d, beklenen %d' % (a[:70], c, n))
    return h.replace(a, b)


L54 = ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')
T54 = {
    'k54_dr5_n': ('Prof. Dr. Eray Copcu', 'Prof. Dr. Eray Copcu', 'Prof. Dr. Eray Copcu', 'Pr Eray Copcu',
                  'Prof. Dr. Eray Copcu', 'Проф. д-р Эрай Джопджу', 'البروفيسور الدكتور إراي جوبجو'),
    'k54_dr5_r': ('Plastik, Rekonstrüktif ve Estetik Cerrahi Uzmanı', 'Plastic, Reconstructive and Aesthetic Surgeon',
                  'Cirujano Plástico, Reconstructivo y Estético', 'Chirurgien plasticien, reconstructeur et esthétique',
                  'Chirurgo plastico, ricostruttivo ed estetico', 'Пластический, реконструктивный и эстетический хирург',
                  'أخصائي الجراحة التجميلية والترميمية'),
    'k54_dr5_d': ('',) * 7,
}

CSS54_1 = r"""
/* ===== Revize 54 madde 1: 5 hekim — ≥1200 tek satır 5 eşit kart; 761–1199 3+2, ikinci satır ortalı ===== */
@media (min-width:761px) and (max-width:1199px){
 html body #vHome #kurul-ozet #krG.kr-g:has(>:nth-child(5):last-child),html body .soon-kur .soon-g:has(>:nth-child(5):last-child){display:flex!important;flex-wrap:wrap;justify-content:center;gap:24px!important}
 html body #vHome #kurul-ozet #krG.kr-g:has(>:nth-child(5):last-child)>*,html body .soon-kur .soon-g:has(>:nth-child(5):last-child)>*{flex:0 0 calc((100% - 48px) / 3)!important;width:calc((100% - 48px) / 3)!important;max-width:calc((100% - 48px) / 3)!important;min-width:0!important;margin:0!important;box-sizing:border-box!important}}
"""


def revize54(h):
    h = _r54("n:'k49b_dr4_n',r:'k49b_dr4_r',d:'k49b_dr4_d',pos:'50% 22%'}];\n",
             "n:'k49b_dr4_n',r:'k49b_dr4_r',d:'k49b_dr4_d',pos:'50% 22%'},{img:'media/hekim/eray-copcu.webp',n:'k54_dr5_n',r:'k54_dr5_r',d:'k54_dr5_d',pos:'50% 30%'}];\n", h)
    h = _r54("N=isNaN(v)?4:Math.max(0,Math.min(4,v));",
             "HN=Math.max(4,(window.IF_HEKIM||[]).length),N=isNaN(v)?HN:Math.max(0,Math.min(HN,v));", h)
    d = {l: {k: v[i] for k, v in T54.items()} for i, l in enumerate(L54)}
    k = h.index('const IF=window.IF=')
    h = h[:k] + 'for(const [l,o] of Object.entries(' + _json54.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + h[k:]
    css = CSS54_1
    if '2' in R54:
        h, css2 = revize54_medya(h)
        css += css2
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


def revize54_medya(h):
    return h, ''
