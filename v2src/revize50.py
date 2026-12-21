# -*- coding: utf-8 -*-
"""Revize 50 (21.12.2026) — iş ortakları müşterinin güncel listesiyle birebir (17 firma). Komut: KOMUT-revize-50-is-ortaklari.md (madde 1–4).
1) 10 firma kaldırıldı (logolar media/ortaklar/_arsiv/ klasörüne taşındı).
2) 8 firma kaldı, adları güncellendi.  3) 9 yeni firma (web adresi boş).
   Logo dosyası yoksa şeritte firma adı yazı olarak (Poppins, gri, tek satır); media/ortaklar/<f>.webp eklenince otomatik logo.
4) İş birlikleri başlığındaki sayaç listeden: "17 ortak" (Burcu, 21.12.2026: "sayaç 17 olsun")."""
import json as _json50

PT50 = [  # [f, n, u, koyu zemin]
    ['endorfinmed', 'Endorfinmed', ''],
    ['erl-group', 'ERL Group', ''],
    ['dual-trend', 'Dual Trend', 'https://www.dualtrend.it'],
    ['tissyou', 'Tissyou', ''],
    ['regenyal', 'Regenyal Laboratories', 'https://www.regenyal.eu'],
    ['emotec', 'Emotec', 'https://www.emotec.it'],
    ['meika', 'Meika Group', 'https://www.meikagroup.com'],
    ['vida-srl', 'Vida Srl', ''],
    ['helite', 'Helite', 'https://www.helite.com'],
    ['hyjawe', 'Hyjawe Trades', 'https://www.hyjawe.com'],
    ['neftis', 'Neftis Laboratories', 'https://neftislaboratorios.com'],
    ['vivosel', 'Vivosel', ''],
    ['airtecnics', 'Airtecnics Air Curtains', ''],
    ['biosan', 'Biosan', ''],
    ['an-khoa-khanh', 'An Khoa Khanh Company Limited', ''],
    ['seawon', 'Seawon', ''],
    ['str-biyoteknoloji', 'STR Biyoteknoloji', ''],
]


def _r50(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize50: %r bulundu %d, beklenen %d' % (a[:60], c, n))
    return h.replace(a, b)


JS50 = r"""
/* Revize 50: iş ortakları varsayılan listesi (17) + logo yoksa firma adı yazı olarak */
window.IF_PT50=__PT50__;
window.k50N=()=>{const c=window.IF_CMS&&Array.isArray(IF_CMS.partners)&&IF_CMS.partners.length?IF_CMS.partners:IF_PT50;return c.length;};
window.k50Tx=im=>{const h=im.closest('.pt-l,.k12-lg'),n=(im.dataset&&im.dataset.n)||im.alt||(h&&h.getAttribute('title'))||'';if(!h||!n)return;
 const s=document.createElement('span');s.className='k50-tx';s.textContent=n;im.replaceWith(s);h.classList.add('k50-on');k50Fit(s);};
/* tek satıra sığdır: yazı 11 px'e kadar küçülür; yine sığmazsa (çok uzun ad, dar kutu) iki satıra iner — ad kesilmez */
window.k50Fit=s=>requestAnimationFrame(()=>{if(!s.isConnected||!s.clientWidth)return;s.style.fontSize='';s.classList.remove('k50-2');let f=parseFloat(getComputedStyle(s).fontSize);
 while(s.scrollWidth>s.clientWidth+1&&f>11){f-=.5;s.style.fontSize=f+'px';}if(s.scrollWidth>s.clientWidth+1)s.classList.add('k50-2');});
addEventListener('resize',()=>{clearTimeout(window.k50T);window.k50T=setTimeout(()=>document.querySelectorAll('.k50-tx').forEach(k50Fit),200);});
document.addEventListener('error',e=>{const t=e.target;if(t&&t.tagName==='IMG'&&t.closest&&t.closest('.pt-l,.k12-lg'))k50Tx(t);},true);
"""

CSS50 = r"""
/* ===== Revize 50: logosu olmayan iş ortağı — ad yazı olarak (Poppins, gri, tek satır) ===== */
html body :is(.pt-l,.k12-lg).k50-on{display:flex!important;align-items:center;justify-content:center;text-decoration:none}
html body :is(.pt-l,.k12-lg) .k50-tx{display:block;max-width:100%;font:600 14px/1.2 'Poppins',var(--f-d,sans-serif);color:#7E8E9B;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;letter-spacing:.01em;padding:0 4px}
html body :is(.pt-l,.k12-lg) .k50-tx.k50-2{white-space:normal;text-align:center;line-height:1.15;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
html body :is(.pt-l,.k12-lg).k50-on:hover .k50-tx{color:#4A6074}
@media (max-width:760px){html body :is(.pt-l,.k12-lg) .k50-tx{font-size:12px}}
"""


def revize50(h):
    # varsayılan liste
    i = h.index("const PT=(window.IF_CMS&&Array.isArray(window.IF_CMS.partners)&&window.IF_CMS.partners.length&&window.IF_CMS.partners)||[")
    j = h.index("]];\nconst track=$('#ptTrack');", i)
    head = "const PT=(window.IF_CMS&&Array.isArray(window.IF_CMS.partners)&&window.IF_CMS.partners.length&&window.IF_CMS.partners)||"
    h = h[:i] + head + "window.IF_PT50;\nconst track=$('#ptTrack');" + h[j + len("]];\nconst track=$('#ptTrack');"):]
    # firma adı yazı yedeği için ad
    h = _r50("im.alt=copy?'':n;im.loading='lazy';im.decoding='async';a.appendChild(im);track.appendChild(a);",
             "im.alt=copy?'':n;im.dataset.n=n;a.title=n;im.loading='lazy';im.decoding='async';a.appendChild(im);track.appendChild(a);", h)
    # sayaç: iş birlikleri başlığı listeden (st-g istatistiği "ortak" anahtarında kalır)
    h = h.replace('<span data-rk=\\"ortak\\">35+</span>', '<span data-rk=\\"ptn\\">17</span>')
    h = _r50("{urun:String(((window.IFD||{}).PRODS||[]).length||38)}",
             "{urun:String(((window.IFD||{}).PRODS||[]).length||38),ptn:String(window.k50N?k50N():17)}", h, 2)
    k = h.index('const IF=window.IF=')
    h = h[:k] + JS50.replace('__PT50__', _json50.dumps(PT50, ensure_ascii=False)) + h[k:]
    i = h.rindex('</style>')
    return h[:i] + CSS50 + h[i:]
