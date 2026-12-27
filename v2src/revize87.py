# -*- coding: utf-8 -*-
"""Revize 87 (27.12.2026): İletişim › adres bölümü — 3B şehir maketi harita, yol tarifi ve harita uygulamaları (KOMUT-revize-87.md).
Görsel: media/gorsel/harita/adres.webp (masaüstü), adres-m.webp (telefon). Sokak ve bina verisi OpenStreetMap (ODbL, görselde atıf zorunlu).
Bağlantılar firmanın Google işletme kaydına gider (place id). WordPress: IF_CMS.harita = {lat,lng,pid,ad} varsayılanın üzerine yazar."""
import json as _json87

T87 = {
    'tr': {'k87_yol': 'Yol tarifi al', 'k87_ac': 'Haritada aç', 'k87_uy': 'Haritada aç:', 'k87_osm': 'Harita verisi © OpenStreetMap katkıcıları'},
    'en': {'k87_yol': 'Get Directions', 'k87_ac': 'Open in maps', 'k87_uy': 'Open in:', 'k87_osm': 'Map data © OpenStreetMap contributors'},
    'ar': {'k87_yol': 'احصل على الاتجاهات', 'k87_ac': 'افتح في الخرائط', 'k87_uy': 'افتح في:', 'k87_osm': 'بيانات الخريطة © المساهمون في OpenStreetMap'},
    'it': {'k87_yol': 'Indicazioni stradali', 'k87_ac': 'Apri nella mappa', 'k87_uy': 'Apri in:', 'k87_osm': 'Dati mappa © collaboratori di OpenStreetMap'},
    'ru': {'k87_yol': 'Построить маршрут', 'k87_ac': 'Открыть на карте', 'k87_uy': 'Открыть в:', 'k87_osm': 'Данные карты © участники OpenStreetMap'},
    'es': {'k87_yol': 'Cómo llegar', 'k87_ac': 'Abrir en el mapa', 'k87_uy': 'Abrir en:', 'k87_osm': 'Datos del mapa © colaboradores de OpenStreetMap'},
    'fr': {'k87_yol': 'Itinéraire', 'k87_ac': 'Ouvrir dans la carte', 'k87_uy': 'Ouvrir dans :', 'k87_osm': 'Données cartographiques © contributeurs OpenStreetMap'},
}

JS87 = r"""  /* Revize 87: 3B şehir maketi; haritaya dokununca telefonun harita uygulaması açılır (iPhone: Apple Haritalar, diğerleri: Google Haritalar) */
  const H=Object.assign({lat:41.0095299,lng:28.6548917,pid:'ChIJIyYSAStftRQR8uvuXMwpLGc',ad:'Intrafarma'},(window.IF_CMS&&IF_CMS.harita)||{}),ll=H.lat+','+H.lng,E=encodeURIComponent,hq=E(H.ad+', '+String(IF.tr('il_av')||adr).replace(/<[^>]*>/g,' ').replace(/\s+/g,' ').trim());
  const L={g:'https://www.google.com/maps/search/?api=1&query='+hq+(H.pid?'&query_place_id='+E(H.pid):''),gd:'https://www.google.com/maps/dir/?api=1&destination='+hq+(H.pid?'&destination_place_id='+E(H.pid):''),
   a:'https://maps.apple.com/?q='+E(H.ad)+'&ll='+ll,ad:'https://maps.apple.com/?daddr='+ll+'&q='+E(H.ad),y:'https://yandex.com.tr/harita/?pt='+H.lng+','+H.lat+'&z=17&l=map'};
  const ios=/iPad|iPhone|iPod/.test(navigator.userAgent)||(/Mac/.test(navigator.platform||'')&&navigator.maxTouchPoints>1);
  const ln=(c,u,k,t)=>'<a class="'+c+'" href="'+u.replace(/&/g,'&amp;')+'" target="_blank" rel="noopener"'+(k?' data-t="'+k+'"':'')+'>'+(t||T(k))+'</a>';
  const m=document.createElement('div');m.className='ct-map k87-map';
  m.innerHTML='<div class="k87-gr"><picture><source media="(max-width:760px)" srcset="'+(window.IF_BASE||'')+'media/gorsel/harita/adres-m.webp?v=87"><img src="'+(window.IF_BASE||'')+'media/gorsel/harita/adres.webp?v=87" alt="" loading="lazy" decoding="async"></picture><i class="k87-nb" aria-hidden="true"></i></div>'
   +ln('k87-tum',ios?L.a:L.g,'k87_ac')
   +'<div class="k87-kart"><b>'+H.ad.replace(/[&<>"]/g,'')+'</b><p data-t="il_av"></p>'+ln('k87-yol',ios?L.ad:L.gd,'k87_yol')
   +'<div class="k87-uy"><span data-t="k87_uy">'+T('k87_uy')+'</span>'+ln('',L.g,'','Google')+ln('',L.a,'','Apple')+ln('',L.y,'','Yandex')+'</div></div>'
   +ln('k87-osm','https://www.openstreetmap.org/copyright','k87_osm');
  m.querySelector('[data-t="il_av"]').innerHTML=(IF.tr('il_av')||adr);
  IF.onLang.push(()=>setTimeout(()=>{const p=m.querySelector('[data-t="il_av"]');if(p)p.innerHTML=IF.tr('il_av');m.querySelectorAll('[data-t^="k87_"]').forEach(e=>{e.textContent=IF.tr(e.dataset.t);});},0));
"""

CSS87 = """
/* Revize 87: İletişim adres bölümü */
html body #vIletisim .k87-map{height:auto!important;background:#CFDDEB;overflow:hidden;border-radius:28px!important;box-shadow:0 24px 60px -34px rgba(14,42,74,.45)}
html body .k87-map::before,html body .k87-map::after{display:none!important}
.k87-gr{position:relative;aspect-ratio:2240/880;overflow:hidden;transition:transform .9s cubic-bezier(.22,1,.36,1)}
.k87-gr img{display:block;width:100%;height:100%;object-fit:cover}
.k87-tum{position:absolute;inset:0;z-index:1;font-size:0;color:transparent}
.k87-tum:focus-visible{outline:3px solid #1E5AA8;outline-offset:-6px;border-radius:28px}
.k87-nb{position:absolute;left:63%;top:59.2%;width:10%;aspect-ratio:1/.64;margin:-3.2% 0 0 -5%;border-radius:50%;border:2px solid #17707A;opacity:0;animation:k87nb 2.8s ease-out infinite}
@keyframes k87nb{0%{transform:scale(.9);opacity:.55}70%,100%{transform:scale(1.7);opacity:0}}
@media (hover:hover){.k87-map:hover .k87-gr{transform:scale(1.025)}}
.k87-kart{position:absolute;z-index:2;left:28px;top:50%;transform:translateY(-50%);width:336px;box-sizing:border-box;padding:26px 26px 22px;border-radius:20px;background:rgba(255,255,255,.94);box-shadow:0 18px 44px -22px rgba(14,42,74,.45);color:#12365F}
.k87-kart>b{display:block;font:700 20px/1.25 var(--f-d)}
.k87-kart>p{margin:8px 0 18px!important;font:400 15px/1.6 var(--f-b)!important;color:#4A6075!important}
.k87-yol{display:flex;align-items:center;justify-content:center;min-height:48px;padding:0 22px;border-radius:999px;background:#1E5AA8;color:#fff!important;font:600 15px/1.2 var(--f-b);text-decoration:none;transition:background .2s}
.k87-yol:hover{background:#12365F}
.k87-uy{display:flex;flex-wrap:wrap;align-items:center;gap:0 12px;margin-top:10px;font:400 13px/1.3 var(--f-b);color:#5B6B7A}
.k87-uy a{display:inline-flex;align-items:center;min-height:36px;color:#17707A;font-weight:600;text-decoration:none}
.k87-uy a:hover{text-decoration:underline;text-underline-offset:3px}
.k87-osm{position:absolute;z-index:2;right:16px;bottom:12px;padding:3px 9px;border-radius:99px;background:rgba(255,255,255,.72);font:400 11px/1.4 var(--f-b);color:#3E5468!important;text-decoration:none}
html[dir=rtl] .k87-kart{text-align:right}
@media (max-width:1000px) and (min-width:761px){.k87-kart{left:18px;width:288px;padding:18px 18px 12px}.k87-kart>p{font-size:14px!important;margin-bottom:12px!important}.k87-uy{gap:0 9px;font-size:12.5px}}
@media (max-width:760px){
 html body #vIletisim .k87-map{background:#fff;border-radius:22px!important}
 .k87-gr{aspect-ratio:1080/900}
 .k87-nb{left:50%;top:63.2%;width:25%;margin:-8% 0 0 -12.5%}
 .k87-tum{bottom:auto;aspect-ratio:1080/900;inset:0 0 auto}
 .k87-kart{position:relative;left:auto;top:auto;transform:none;width:auto;padding:22px 20px 18px;border-radius:0;box-shadow:none;background:#fff}
 .k87-uy a{min-height:44px;font-size:15px}.k87-uy{font-size:14px}
 .k87-osm{position:absolute;right:10px;bottom:auto;top:calc((100vw - 40px)*.8333 - 30px);font-size:10px}
}
@media (prefers-reduced-motion:reduce){.k87-nb{animation:none;opacity:.35}.k87-gr{transition:none!important;transform:none!important}}
"""


def _r87(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 87: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def revize87(h):
    i = h.index("  const m=document.createElement('a');m.className='ct-map';m.target='_blank';")
    j = h.index("  g.after(m);}", i)
    if j - i > 1400:
        raise SystemExit('REVİZE 87: harita bloğu bulunamadı')
    h = h[:i] + JS87 + h[j:]
    a = '/* Mobil 1 madde 3: telefonda liste içeriği'
    h = _r87(a, '/* Revize 87 metinleri */\nfor(const [l,o] of Object.entries(' + _json87.dumps(T87, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + a, h)
    i = h.rindex('</style>')
    return h[:i] + CSS87 + h[i:]
