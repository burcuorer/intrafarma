# -*- coding: utf-8 -*-
"""Revize 49b (21.12.2026) — yeni hekim: Prof. Dr. Şevket Özkaya. Komut: KOMUT-revize-49b-hekim-sevket-ozkaya.md (madde 1–2).
1) Fotoğraf media/hekim/sevket-ozkaya.webp; IF_HEKIM'e 4. kayıt; ad + unvan 7 dil; uzmanlık (d) boş → satır çizilmez.
2) 4 hekim: masaüstü (≥1024) tek satır 4 eşit sütun, tablet (761–1023) 2×2, mobil mevcut (ana sayfa kaydırma, Bilim tek sütun)."""
import json as _json49b


def _r49b(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize49b: %r bulundu %d, beklenen %d' % (a[:60], c, n))
    return h.replace(a, b)


L49B = ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')
T49B = {
    'k49b_dr4_n': ('Prof. Dr. Şevket Özkaya', 'Prof. Dr. Şevket Özkaya', 'Prof. Dr. Şevket Özkaya', 'Pr Şevket Özkaya',
                   'Prof. Dr. Şevket Özkaya', 'Проф. д-р Шевкет Озкая', 'البروفيسور الدكتور شوكت أوزكايا'),
    'k49b_dr4_r': ('Göğüs Hastalıkları Uzmanı', 'Pulmonologist', 'Neumólogo', 'Pneumologue', 'Pneumologo', 'Пульмонолог',
                   'أخصائي الأمراض الصدرية'),
    'k49b_dr4_d': ('',) * 7,
}

CSS49B = r"""
/* ===== Revize 49b madde 2: 4 hekim — tablet 2×2 (masaüstü 4 eşit sütun Revize 49 değişkeniyle) ===== */
@media (min-width:761px) and (max-width:1023px){html body #vHome #kurul-ozet #krG.kr-g{grid-template-columns:repeat(2,minmax(0,1fr))!important}
 html body .soon-kur .soon-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
"""


def revize49b(h):
    h = _r49b("n:'k49_dr3_n',r:'k49_dr3_r',d:'k49_dr3_d'}];\n",
              "n:'k49_dr3_n',r:'k49_dr3_r',d:'k49_dr3_d'},{img:'media/hekim/sevket-ozkaya.webp',n:'k49b_dr4_n',r:'k49b_dr4_r',d:'k49b_dr4_d',pos:'50% 22%'}];\n", h)
    d = {l: {k: v[i] for k, v in T49B.items()} for i, l in enumerate(L49B)}
    k = h.index('const IF=window.IF=')
    h = h[:k] + 'for(const [l,o] of Object.entries(' + _json49b.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + h[k:]
    i = h.rindex('</style>')
    return h[:i] + CSS49B + h[i:]
