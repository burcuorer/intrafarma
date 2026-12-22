# -*- coding: utf-8 -*-
"""Revize 52 (22.12.2026; Revize 57 madde 3 ile uygulandı) — Komut: KOMUT-revize-52-klinik-alan-slash-v3.md.
Veri (CA, cms_defaults) aynen kalır; ayırma görünüm katmanında, ortak IF_CA2 ailesiyle (' / ' ile böl).
1) Tek alan: 1. parça ana satır, 2. parça altında küçük satır (.ca2: ~%62, 400, --ink-2, 5 px). H1, mega/mobil menü, ana sayfa kartları,
   alan sayfası yan listesi, görsel altyazısı. <title> ve breadcrumb tek satır: " · ".
2) Liste: ürün penceresi / Pro "KLİNİK ALANLAR" virgülsüz, alt alta (.k52-cal), aralık 11 px; Pro kutusunda yazı 17 px, üstten hizalı.
   Tek satır gereken çipler: yalnız ana ad, ikinci ad title'da. Arama sonucu: iki satır.
4) Ürün dozları: "Ad · doz" → kırılma yalnız "·" öncesinde, doz parçası ve sayı–birim arası bölünmez (görünüm katmanında
   kırılmaz boşluk; ürün verisi ve adres/slug değişmez). Kartta doz satırı nowrap.
Kapsam dışı: ürün adları/dozlardaki "/", adres, "Lot / seri", "Hemşire / Ebe" vb."""


def _r52(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 52: eşleşme %d (beklenen %d): %s' % (c, n, a[:100]))
    return h.replace(a, b)


JS52 = r"""
/* Revize 52: klinik alan adı yardımcıları (tek ortak mantık: ' / ' ile böl) */
window.IF_CA1=n=>String(n==null?'':n).split(' / ')[0];
window.IF_CAs=n=>String(n==null?'':n).split(' / ').slice(1).join(' · ');
window.IF_CAh=(n,esc)=>{const s=IF_CAs(n);return esc(IF_CA1(n))+(s?'<small class="ca2">'+esc(s)+'</small>':'');};
window.IF_CAl=(ids,CA,href,esc)=>'<div class="k52-cal">'+ids.map(i=>(href?'<a href="'+href(i)+'">':'<div>')+IF_CAh(CA[i],esc)+(href?'</a>':'</div>')).join('')+'</div>';
/* Revize 52 madde 4: "Ad · doz" — doz ve sayı–birim arası kırılmaz; kırılma yalnızca "·" öncesinde */
(()=>{const rxU=/(\d)[ \t]+(?=(?:mg|ml|mL|ML|g|µg|mcg|cc|IU|mm|cm)(?![A-Za-z]))/g,SK=/^(SCRIPT|STYLE|TEXTAREA|OPTION|INPUT|SELECT|CODE|PRE|TITLE)$/;
 const fix=t=>{let s=t.replace(rxU,'$1\u00a0');const i=s.lastIndexOf(' · ');if(i>=0){const d=s.slice(i+3);if(/^\d/.test(d)&&d.length<=28&&!/\n/.test(d))s=s.slice(0,i)+' ·\u00a0'+d.replace(/ /g,'\u00a0');}return s;};
 const one=n=>{const p=n.parentElement;if(!p||SK.test(p.tagName)||p.isContentEditable)return;const v=n.nodeValue;if(!v||!/\d/.test(v))return;const f=fix(v);if(f!==v)n.nodeValue=f;};
 const walk=r=>{if(r.nodeType===3){one(r);return;}if(r.nodeType!==1)return;const w=document.createTreeWalker(r,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode())one(n);};
 const go=()=>{walk(document.body);new MutationObserver(ms=>{for(const m of ms){if(m.type==='characterData')one(m.target);else m.addedNodes.forEach(walk);}}).observe(document.body,{childList:true,subtree:true,characterData:true});};
 if(document.body)go();else addEventListener('DOMContentLoaded',go);})();
"""

CSS52 = r"""
/* ===== Revize 52: klinik alan adı ikinci satırı (tüm IF_CA2 / IF_CAh kullanımları) — küçük, normal, ikincil renk ===== */
html :is(#k52,body) .ca2.ca2.ca2.ca2.ca2{display:block!important;font-size:max(12px,.62em)!important;font-weight:400!important;line-height:1.3!important;color:var(--ink-2,#5B6B7A)!important;margin-top:5px!important;opacity:1!important;letter-spacing:0!important;text-transform:none!important}
html :is(#k52,body) #uaG .ca2.ca2.ca2.ca2.ca2{color:rgba(255,255,255,.86)!important}
html body #vAlan #alH .ca2.ca2{font-size:.4em!important;margin-top:6px!important}
/* liste: virgül yok, alt alta, 11 px aralık */
html body .k52-cal{display:flex!important;flex-direction:column;align-items:flex-start;gap:11px;text-align:start}
html body .k52-cal>*{display:block}
html body .uc-areas{display:block!important}
html body #zoom .tiles .k52-t .k52-cal{font-size:.9em;line-height:1.3}
html body #zoom .tiles{align-items:start}
html body .pmeta .k52-dd .k52-cal{gap:9px}
/* doz satırı bölünmez */
html body .k37-dz{white-space:nowrap}
"""


def revize52(h):
    # ortak fonksiyon: 3+ parçada da "/" görünmesin
    h = _r52("s.className='ca2';s.textContent=p.slice(1).join(' / ');", "s.className='ca2';s.textContent=p.slice(1).join(' · ');", h)
    k = h.index('window.IF_CAc=')
    k = h.index('\n', k) + 1
    h = h[:k] + JS52 + h[k:]
    # madde 2: ürün sayfası / penceresi "KLİNİK ALANLAR"
    h = _r52("const areas=pCA(p).map(i=>'<a href=\"'+IFU.alan(i)+'\">'+esc2(CA[i])+'</a>').join('');",
             "const areas=IF_CAl(pCA(p),CA,i=>IFU.alan(i),esc2);", h)
    # Pro ürün penceresi kutusu
    h = _r52("T(tr('d_ca'),pCA(p).map(i=>CA[i]).join(', '))",
             "'<div class=\"tile k52-t\"><span>'+esc2(tr('d_ca'))+'</span><b>'+IF_CAl(pCA(p),CA,null,esc2)+'</b></div>'", h)
    # Pro katalog ayrıntısı
    h = _r52("IF.tr('d_ca')+'</dt><dd>'+esc(cas)+'</dd>", "IF.tr('d_ca')+'</dt><dd class=\"k52-dd\">'+IF_CAl(pCA(p),CA[L],null,esc)+'</dd>", h)
    # madde 1: alan sayfası H1, yan liste, breadcrumb, <title>
    h = _r52("hh=$('#alH');hh.textContent=CA[alanI];", "hh=$('#alH');IF_CA2(hh,CA[alanI]);", h)
    h = _r52("a.innerHTML='<span></span>';a.firstChild.textContent=n;o.appendChild(a);", "a.innerHTML='<span></span>';IF_CA2(a.firstChild,n);o.appendChild(a);", h)
    h = _r52("if(alanI>=0)items.push([CA[alanI],null]);", "if(alanI>=0)items.push([IF_CAc(CA[alanI]),null]);", h)
    h = _r52("t=alanI>=0?CA[alanI]:tr('nav2');", "t=alanI>=0?IF_CAc(CA[alanI]):tr('nav2');", h)
    # mobil menü, kayan anahtar kelimeler, görsel altyazısı
    h = _r52("a.href=IFU.alan(i);a.textContent=n;nu.appendChild(a);", "a.href=IFU.alan(i);IF_CA2(a,n);nu.appendChild(a);", h)
    h = _r52("const sp=document.createElement('span');sp.textContent=n;kw.appendChild(sp);", "const sp=document.createElement('span');sp.textContent=IF_CAc(n);kw.appendChild(sp);", h)
    h = _r52("cap.textContent=(IFD.CA[IF.lang||'tr']||IFD.CA.en)[i]||'';", "IF_CA2(cap,(IFD.CA[IF.lang||'tr']||IFD.CA.en)[i]||'');", h)
    # arama sonucu: iki satır
    h = _r52("IFU.alan(o.i))+'\">'+esc2(o.n)+'</a>", "IFU.alan(o.i))+'\">'+IF_CAh(o.n,esc2)+'</a>", h)
    # çipler: yalnız ana ad, ikinci ad title
    h = _r52("CA.forEach((n,i)=>ca.appendChild(chip(IF_CAc(n),ucHref({ca:i}),UC.ca===i,'sm')));",
             "CA.forEach((n,i)=>{const c=chip(IF_CA1(n),ucHref({ca:i}),UC.ca===i,'sm');if(IF_CAs(n))c.title=IF_CAs(n);ca.appendChild(c);});", h)
    h = _r52("CA[L].forEach((n,i)=>ca.appendChild(chip(IF_CAc(n),CS.ca===i,'sm',()=>{CS.ca=CS.ca===i?-1:i;CS.det=-1;renderCat();})));",
             "CA[L].forEach((n,i)=>{const c=chip(IF_CA1(n),CS.ca===i,'sm',()=>{CS.ca=CS.ca===i?-1:i;CS.det=-1;renderCat();});if(IF_CAs(n))c.title=IF_CAs(n);ca.appendChild(c);});", h)
    h = _r52("b.textContent=s&&s!==k?s:n;", "b.textContent=s&&s!==k?s:IF_CA1(n);if(IF_CAs(n))b.title=IF_CAs(n);", h)
    i = h.rindex('</style>')
    return h[:i] + CSS52 + h[i:]
