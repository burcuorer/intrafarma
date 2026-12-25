# -*- coding: utf-8 -*-
"""Revize 81 (25.12.2026) — Drive KOMUT-revize-81.md. Biyo-dekontaminasyon ürünleri ve Pro ürün penceresi.
R81 ortam değişkeni hangi maddelerin uygulanacağını seçer (varsayılan hepsi). Birebir eşleşme; eşleşmezse durur.
Madde 1 (Pro penceresinde lacivert boşluk) revize78.py'deki çakışan kuralın daraltılmasıyla çözüldü."""
import json as _json81, os as _os81, re as _re81

R81 = _os81.environ.get('R81', '23456')


def _r81(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 81: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _ins_js81(h, js):
    k = h.index('const IF=window.IF=')
    return h[:k] + js + h[k:]


def _ins_css81(h, css):
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


CSS81_3 = r"""
/* ===== Revize 81 madde 3 · Pro ürün kütüphanesi: 761–1023 px'te de üç kart yan yana (Biyo-dekontaminasyon grubu dahil) ===== */
@media (min-width:761px) and (max-width:1023px){html body #cat .pgrid{grid-template-columns:repeat(3,minmax(0,1fr))!important}}
"""


def revize81(h):
    act = {int(c) for c in R81 if c in '23456'}
    if not act:
        return h
    if 2 in act:
        # 3D: tüm modellerde 0° ön yüz (logo); 12° hafif derinlik için. Dönme 3 sn sonra, yavaş; ziyaretçi dokununca tamamen durur.
        h = _r81("'camera-orbit':(sl==='wellisair'?'-28deg 80deg auto':'35deg 72deg auto')",
                 "'camera-orbit':(sl==='wellisair'?'12deg 80deg auto':'12deg 75deg auto')", h)
        h = _r81("if(!RM){A['auto-rotate']='';A['auto-rotate-delay']='0';A['rotation-per-second']='14deg';}",
                 "if(!RM){A['auto-rotate']='';A['auto-rotate-delay']='3000';A['rotation-per-second']='8deg';}", h)
        h = _r81("     mv.addEventListener('error',fail);\n",
                 "     mv.addEventListener('error',fail);\n"
                 "     /* Revize 81: ziyaretçi modele dokununca/sürükleyince kendiliğinden dönme kalıcı olarak durur */\n"
                 "     mv.addEventListener('camera-change',ev=>{if(ev.detail&&ev.detail.source==='user-interaction')mv.removeAttribute('auto-rotate');});\n"
                 "     mv.addEventListener('pointerdown',()=>mv.removeAttribute('auto-rotate'),{once:true});\n", h)
    if 3 in act:
        h = _ins_css81(h, CSS81_3)
    # SON (yeni maddeler bu satırın üstüne)
    return h
