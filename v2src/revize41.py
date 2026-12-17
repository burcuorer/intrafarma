# -*- coding: utf-8 -*-
"""Revize 41 (18.12.2026) — KOMUT-revize-41-klinik-menu.md.
1) Klinik Alanlar mega menüsü: "Öne çıkan alanlar" 3 → 2 kart (Ortopedi + Dermatoloji; Oftalmoloji kalkar). Görsel alanı
   daralır, açılan yer klinik adlarına.
2) İkili klinik adlarında "/" kalkar, ikinci branş alt satır (aynı renk, normal ağırlık, bir boy küçük). Her ad en fazla 2
   satır; satır 1 tek satır. Aynı düzen: mobil menü (aynı liste), Klinik Alanlar kartları (ana sayfa + Klinik Alanlar sayfası).
   Ürünler / Pro filtre çiplerinde tek satır, "/" yerine " · ". 7 dil (veride ayraç her dilde " / ").
"""


def _r41(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 41: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css41(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


_JS41 = r"""/* Revize 41: ikili klinik adı iki satır (ilk branş üstte, ikinci altta); çiplerde " · " */
window.IF_CA2=(el,n)=>{const p=String(n==null?'':n).split(' / ');el.textContent=p[0];if(p.length>1){const s=document.createElement('span');s.className='ca2';s.textContent=p.slice(1).join(' / ');el.appendChild(s);}};
window.IF_CAc=n=>String(n==null?'':n).split(' / ').join(' · ');
"""

_CSS41 = r"""
/* ==== Revize 41 — Klinik Alanlar menüsü: 2 kart, iki satırlı adlar ==== */
html body .ca2{display:block;font-weight:400;font-size:.88em;line-height:1.3;margin-top:1px;color:inherit}
/* kartlarda ikinci branş kesilmesin (3 satır sınırı kalkar) */
html body :is(#uaG,#uzG) .ua-c .ua-tt b.ua-tt b,html body :is(#uaG,#uzG) .ua-c .ua-tt b{-webkit-line-clamp:unset!important;line-clamp:none!important;display:block!important;overflow:visible!important;max-height:none!important}
@media (min-width:1101px){
 html body .site-top #nvUa{gap:40px!important}
 html body .site-top #nvUa .mg-pkg{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:14px!important}
 html body .site-top #nvUa{grid-template-columns:max-content max-content minmax(0,1fr)!important;justify-content:space-between}
 html body .site-top #nvUa .mg-pk{width:min(400px,100%);justify-self:end}
 html body .site-top #nvUa .mg-gl{column-count:1!important;width:auto!important;display:flex!important;flex-direction:column;gap:4px}
 html body .site-top #nvUa .mg-gl>li{margin:0!important;break-before:auto!important}
 html body .site-top #nvUa .mg-gi{gap:18px}
 html body .site-top #nvUa .mg-gi{padding:6px 8px!important;align-items:flex-start!important}
 html body .site-top #nvUa .mg-gi>span{white-space:nowrap;min-width:0}
 html body .site-top #nvUa .mg-gi::after{line-height:1.28!important;font-size:16px!important;margin-top:0}
}
@media (max-width:1100px){
 html body .site-top #nvUa .mg-gl>li>a.mg-gi.mg-gi{height:auto!important;min-height:0!important;padding:9px 0!important;display:flex!important;flex-direction:column;justify-content:center;align-items:flex-start!important;line-height:1.3!important}
 html body .site-top #nvUa .mg-gl>li{height:auto!important;min-height:0!important}
}
"""


def revize41(h):
    h = _r41('const IF=window.IF=', _JS41 + 'const IF=window.IF=', h)
    # madde 1: öne çıkan 2 alan
    h = _r41("O.oneAlan:['ortopedi-fiziksel-tip','dermatoloji-medikal-estetik','oftalmoloji']).map(k=>IFU.AL.indexOf(k)).filter(i=>i>=0).slice(0,3);",
             "O.oneAlan:['ortopedi-fiziksel-tip','dermatoloji-medikal-estetik']).map(k=>IFU.AL.indexOf(k)).filter(i=>i>=0).slice(0,2);", h)
    # madde 2: mega menü (masaüstü + mobil menü aynı liste)
    h = _r41("a.className='mg-gi';a.href=IFU.alan(i);a.innerHTML='<span></span>';a.querySelector('span').textContent=n;",
             "a.className='mg-gi';a.href=IFU.alan(i);a.innerHTML='<span></span>';IF_CA2(a.querySelector('span'),n);", h)
    # klinik alan kartları (ana sayfa #uaG; Klinik Alanlar sayfası #uzG bunun kopyası)
    h = _r41("a.querySelector('b').textContent=n;{const s2", "IF_CA2(a.querySelector('b'),n);{const s2", h)
    # filtre çipleri: Pro + Ürünler
    h = _r41("ca.appendChild(chip(n,CS.ca===i", "ca.appendChild(chip(IF_CAc(n),CS.ca===i", h)
    h = _r41("ca.appendChild(chip(n,ucHref({ca:i})", "ca.appendChild(chip(IF_CAc(n),ucHref({ca:i})", h)
    # iki bağımsız sütun (satır yükseklikleri birbirini etkilemesin); mobilde alt alta tek liste gibi akar
    h = _r41("ua.replaceChildren(lst,pw);", "{const l2=document.createElement('ul');l2.className='mg-gl mg-gl2';[...lst.children].slice(5).forEach(li=>l2.appendChild(li));ua.replaceChildren(lst,l2,pw);}", h)
    h = _css41(h, _CSS41)
    return h
