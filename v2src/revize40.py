# -*- coding: utf-8 -*-
"""Revize 40 (17.12.2026) — KOMUT-revize-40-v2.md.
1) Ürün grubu / ürün numaraları ("01, 02…") kaynağında kaldırılır: Pro ürün kütüphanesi (filtre çipleri, kart rozeti, ürün
   detayı), mega menüler (Ürünler + Klinik Alanlar; numara rozetleri dahil), ana sayfa ürün listesi, Ürünler sayfası kartı ve
   detayı, Klinik Alanlar sayfasındaki ürün grubu başlıkları. Kalanlar: slayt sayaçları, süreç adımları, hücre organel numaraları.
1b) Filtrelerde renkle gruplama: ÜRÜN GRUBU (beyaz zemin, lacivert yazı/kenar; seçili dolu lacivert) ve KLİNİK ALAN
   (açık turkuaz zemin, koyu turkuaz yazı; seçili dolu koyu turkuaz #1D7A73 — komuttaki #2E8F88 beyazla 3.9:1, 4.5 kuralı için
   bir ton koyu). Seçili çipte ✓ + kalın yazı. Satırlar arasında ince çizgi. Her grubun "Tümü" çipi; kesişim filtresi aynı.
   Pro kütüphanesi ve herkese açık Ürünler sayfası (açılır kutuların yerine çip satırları; mobilde yatay kaydırmalı iki satır).
Diğer diller şimdilik TR metin (çeviriler en sonda)."""


def _r40(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 40: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css40(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


L40 = ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')
_T40 = {'k40_grp': 'Ürün grubu'}
_JS_SC40 = r"""/* Revize 40: kaydırmalı filtre satırında seçili çip görünür kalsın (mobil) */
(function(){const fit=r=>{if(r.scrollWidth<=r.clientWidth+2)return;const c=r.querySelector('.chip[aria-current=true],.chip[aria-pressed=true]');if(!c)return;
 const rr=r.getBoundingClientRect(),cr=c.getBoundingClientRect();if(cr.left<rr.left+8||cr.right>rr.right-8)r.scrollLeft+=(cr.left+cr.width/2)-(rr.left+rr.width/2);};
 const go=()=>['ucAx','ucCa','ucSub','catAx','catCa'].forEach(id=>{const r=document.getElementById(id);if(!r||r.dataset.k40)return;r.dataset.k40='1';
  new MutationObserver(()=>requestAnimationFrame(()=>fit(r))).observe(r,{childList:true});requestAnimationFrame(()=>fit(r));});
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();setTimeout(go,1500);})();
"""
_JS_T40 = ('for(const [l,o] of Object.entries(' + __import__('json').dumps({l: _T40 for l in L40}, ensure_ascii=False)
           + '))Object.assign(T[l]=T[l]||{},o);\n')

_CSS40 = r"""
/* ==== Revize 40 madde 1b — filtreler: ürün grubu (lacivert) / klinik alan (turkuaz) ==== */
html body :is(#catAx,#ucAx) .chip,html body #vUrunler #ucAx .chip{background:#fff!important;color:#12365F!important;border:1.5px solid #12365F!important;box-shadow:none!important;font-weight:500!important;transition:background .2s,color .2s}
html body :is(#catAx,#ucAx) .chip:is(:hover,:focus-visible):not([aria-pressed=true]):not([aria-current=true]){background:rgba(18,54,95,.08)!important}
html body :is(#catAx,#ucAx) .chip:is([aria-pressed=true],[aria-current=true]){background:#12365F!important;color:#fff!important;border-color:#12365F!important;font-weight:700!important}
html body :is(#catCa,#ucCa) .chip,html body #vUrunler #ucCa .chip{background:#E3F4F2!important;color:#1D5F5A!important;border:1.5px solid transparent!important;box-shadow:none!important;font-weight:500!important;transition:background .2s,color .2s}
html body :is(#catCa,#ucCa) .chip:is(:hover,:focus-visible):not([aria-pressed=true]):not([aria-current=true]){background:#CDEBE7!important}
html body :is(#catCa,#ucCa) .chip:is([aria-pressed=true],[aria-current=true]){background:#1D7A73!important;color:#fff!important;border-color:#1D7A73!important;font-weight:700!important}
html body #vUrunler #ucAx .chip:is(:hover,:focus-visible):not([aria-current=true]){background:rgba(18,54,95,.08)!important}
html body #vUrunler #ucAx .chip[aria-current=true]{background:#12365F!important;color:#fff!important;border-color:#12365F!important;font-weight:700!important}
html body #vUrunler #ucCa .chip:is(:hover,:focus-visible):not([aria-current=true]){background:#CDEBE7!important}
html body #vUrunler #ucCa .chip[aria-current=true]{background:#1D7A73!important;color:#fff!important;border-color:#1D7A73!important;font-weight:700!important}
html body :is(#catAx,#ucAx,#catCa,#ucCa) .chip:is([aria-pressed=true],[aria-current=true])::before{content:"✓";margin-inline-end:6px;font-weight:700}
html body :is(#catAx,#ucAx,#catCa,#ucCa) .chip:focus-visible{outline:2px solid #1E5AA6!important;outline-offset:2px}
html body :is(#catAx,#ucAx,#catCa,#ucCa)>.lab{flex:none;font:500 12px/1.2 var(--f-m)!important;letter-spacing:.08em!important;text-transform:uppercase!important;color:#4A6074!important;margin:0!important;margin-inline-end:6px!important;white-space:nowrap}
html:lang(ar) body :is(#catAx,#ucAx,#catCa,#ucCa)>.lab{text-transform:none!important;letter-spacing:0!important}
/* alt kategori satırı (ürün grubunun altı): ürün grubu dilinde, küçük */
html body #vUrunler #ucSub{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
html body #vUrunler #ucSub .chip{background:#fff!important;color:#12365F!important;border:1.5px solid rgba(18,54,95,.45)!important;box-shadow:none!important;height:30px!important;min-height:0!important;padding:0 12px!important;font-size:13px!important;font-weight:500!important;display:inline-flex!important;align-items:center!important;border-radius:999px!important;text-decoration:none!important;white-space:nowrap}
html body #vUrunler #ucSub .chip:is(:hover,:focus-visible):not([aria-current=true]){background:rgba(18,54,95,.08)!important}
html body #vUrunler #ucSub .chip[aria-current=true]{background:#12365F!important;color:#fff!important;border-color:#12365F!important;font-weight:700!important}
html body #vUrunler #ucSub .chip[aria-current=true]::before{content:"✓";margin-inline-end:6px;font-weight:700}
/* Pro: etiket turkuaz panel zemininde de okunur (lacivert) */
html body :is(#catAx,#catCa)>.lab{color:#12365F!important}
/* Pro kütüphanesi: iki satır arasında çizgi */
html body #catAx{align-items:center}
html body #catCa{border-top:1px solid rgba(18,54,95,.12);padding-top:18px!important;margin-top:18px!important}
/* herkese açık Ürünler sayfası: açılır kutular yerine iki çip satırı */
html body #vUrunler .uf-row{display:none!important}
html body #vUrunler #ucBar{display:flex!important;flex-wrap:wrap!important;align-items:center!important;gap:14px!important;padding:16px 18px!important;border-radius:18px 18px 0 0!important;background:#F4F7F9!important;border:1px solid #E1E8EB!important;border-bottom:0!important;margin-bottom:0!important}
html body #vUrunler #ucBar .uc-q{order:0;flex:0 1 360px!important;margin-inline-start:auto!important;width:auto!important}
html body #vUrunler #ucBar #ucAx{order:1;display:flex!important;flex:1 1 100%!important;flex-wrap:wrap!important;align-items:center!important;gap:8px!important;margin:0!important;width:100%!important;overflow:visible!important}
html body #vUrunler #ucSub{background:#F4F7F9!important;border-inline:1px solid #E1E8EB!important;margin:0!important;padding:0 18px 14px!important}
html body #vUrunler #ucCa{display:flex!important;flex-wrap:wrap!important;align-items:center!important;gap:8px!important;position:static!important;margin:0 0 24px!important;padding:16px 18px 18px!important;background:#F4F7F9!important;border:1px solid #E1E8EB!important;border-top:1px solid rgba(18,54,95,.12)!important;border-radius:0 0 18px 18px!important;box-shadow:none!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important}
html body #vUrunler #ucCa>.lab{position:static!important;width:auto!important;display:inline-block!important}
html body #vUrunler #ucCa[hidden],html body #vUrunler #ucBar[hidden]{display:none!important}
html body #vUrunler #ucAx .chip,html body #vUrunler #ucCa .chip{height:34px!important;min-height:0!important;padding:0 13px!important;font-size:13.5px!important;display:inline-flex!important;align-items:center!important;white-space:nowrap;text-decoration:none!important;border-radius:999px!important}
@media (max-width:767px){
 html body #vUrunler #ucBar{padding:14px 14px!important;gap:12px!important}
 html body #vUrunler #ucBar .uc-q{flex:1 1 100%!important;margin:0!important}
 html body :is(#vUrunler #ucAx,#vUrunler #ucCa,#catAx,#catCa){flex-wrap:nowrap!important;overflow-x:auto!important;scrollbar-width:none;-webkit-overflow-scrolling:touch;scroll-padding-inline:14px}
 html body :is(#vUrunler #ucAx,#vUrunler #ucCa,#catAx,#catCa)::-webkit-scrollbar{display:none}
 html body :is(#vUrunler #ucAx,#vUrunler #ucCa,#catAx,#catCa)>*{flex:none!important}
 html body #vUrunler #ucBar #ucAx,html body #vUrunler #ucSub{flex-wrap:nowrap!important;overflow-x:auto!important;margin-inline:-14px!important;padding-inline:14px!important;width:calc(100% + 28px)!important;box-sizing:border-box!important}
 html body #vUrunler #ucSub{margin-inline:0!important;width:auto!important;display:flex!important;gap:8px!important}
 html body #vUrunler #ucSub[hidden]{display:none!important}
 html body #vUrunler #ucCa{padding:14px!important}
 html body #catCa{padding-top:14px!important;margin-top:14px!important}
}
"""


def revize40(h):
    # ---- madde 1: numaralar kaynağında kalkar ----
    # Pro kütüphanesi
    h = _r40("chip(String(i+1).padStart(2,'0')+' '+n", "chip(n", h)
    h = _r40("'<i>'+String(p.a+1).padStart(2,'0')+'</i></span>", "'</span>", h)
    h = _r40("<small>'+String(p.a+1).padStart(2,'0')+' · '+esc(axn)+'</small>", "<small>'+esc(axn)+'</small>", h)
    h = _r40("<dd>'+String(p.a+1).padStart(2,'0')+' '+esc(axn)+'</dd>", "<dd>'+esc(axn)+'</dd>", h)
    # ana sayfa ürün listesi
    h = _r40("<i>'+String(i+1).padStart(2,'0')+'</i><b></b>", "<b></b>", h)
    # Klinik Alanlar sayfası: ürün grubu başlıkları
    h = _r40("h.textContent=String(ax+1).padStart(2,'0')+' · '+AX[ax];", "h.textContent=AX[ax];", h)
    # Ürünler sayfası: kart etiketi ve ürün detayı
    h = _r40("""'<span class="uc-t"><i>'+String(p.a+1).padStart(2,'0')+'</i>'""", """'<span class="uc-t">'""", h)
    h = _r40("<small>'+String(p.a+1).padStart(2,'0')+' · '+esc2(axn)+'</small>", "<small>'+esc2(axn)+'</small>", h)
    h = _r40("""'">'+String(p.a+1).padStart(2,'0')+' '+esc2(axn)+'</a>""", """'">'+esc2(axn)+'</a>""", h)
    # mega menüler (Klinik Alanlar + Ürünler) ve numara rozetleri; klinik alan kartları ve "diğer alanlar" listesi
    h = _r40("a.innerHTML='<i>'+String(i+1).padStart(2,'0')+'</i><span></span>';", "a.innerHTML='<span></span>';", h, 2)
    h = _r40("no.textContent=String(i+1).padStart(2,'0');c.querySelector('.mg-im').appendChild(no);", "", h)
    h = _r40("""'<span></span><i>'+String(i+1).padStart(2,'0')+'</i>'""", """'<span></span>'""", h)
    h = _r40("""<span class="ua-n">'+String(i+1).padStart(2,'0')+'</span>""", "", h)
    # ---- madde 1b: etiket + "Tümü" ----
    h = _r40('const IF=window.IF=', _JS_T40 + _JS_SC40 + 'const IF=window.IF=', h)
    # Pro: ürün grubu satırına etiket, klinik alan satırına "Tümü"
    h = _r40("ax.innerHTML='';ca.innerHTML='';\n ax.appendChild(chip(IF.tr('cat_all'),CS.ax<0,'',()=>{CS.ax=-1;CS.det=-1;renderCat();}));",
             "ax.innerHTML='';ca.innerHTML='';\n {const lb=document.createElement('span');lb.className='lab';lb.textContent=IF.tr('k40_grp');ax.appendChild(lb);}\n ax.appendChild(chip(IF.tr('cat_all'),CS.ax<0,'',()=>{CS.ax=-1;CS.det=-1;renderCat();}));", h)
    h = _r40("const lab=document.createElement('span');lab.className='lab';lab.textContent=IF.tr('cat_ca');ca.appendChild(lab);",
             "const lab=document.createElement('span');lab.className='lab';lab.textContent=IF.tr('cat_ca');ca.appendChild(lab);\n ca.appendChild(chip(IF.tr('cat_all'),CS.ca<0,'sm',()=>{CS.ca=-1;CS.det=-1;renderCat();}));", h)
    # herkese açık Ürünler: ürün grubu satırına etiket
    h = _r40("ax.appendChild(chip(tr('cat_all'),ucHref({ax:-1}),UC.ax<0));",
             "{const lb=document.createElement('span');lb.className='lab';lb.textContent=tr('k40_grp');ax.appendChild(lb);}ax.appendChild(chip(tr('cat_all'),ucHref({ax:-1}),UC.ax<0));", h)
    h = _css40(h, _CSS40)
    return h
