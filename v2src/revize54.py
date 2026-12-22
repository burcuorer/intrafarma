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


T54M = {
    'k54_kon_p': ('Kongre ve etkinliklerimiz yakında burada.', 'Our congresses and events will be here soon.',
                  'Nuestros congresos y eventos estarán aquí pronto.', 'Nos congrès et événements seront bientôt présentés ici.',
                  'I nostri congressi ed eventi saranno presto qui.', 'Наши конгрессы и мероприятия скоро появятся здесь.',
                  'ستتوفر مؤتمراتنا وفعالياتنا هنا قريباً.'),
    'hk_med_h': ('Tanıtım Filmi', 'Company Film', 'Vídeo corporativo', 'Film institutionnel', 'Video istituzionale',
                 'Имиджевый фильм', 'الفيلم التعريفي'),
}

JS54M = r"""/* Revize 54 madde 2: Medya Merkezi — gizlenen bölümler bu bayraktan. Veri gelince listeden çıkarmak yeterli
   (basin = Basında Biz, duyuru = Duyurular, video = Videolar). Kod ve metinler yerinde durur. */
window.IF_MEDYA_GIZLI=window.IF_MEDYA_GIZLI||['basin','duyuru','video'];
(()=>{const M={basin:'basinda-biz',duyuru:'duyurular',video:'videolar'},G=(window.IF_MEDYA_GIZLI||[]).filter(k=>M[k]),R=document.documentElement;
 R.dataset.mgz=G.join(' ');const ids=G.map(k=>M[k]);
 /* eski adresler (?sayfa=basinda-biz, guncel.html#videolar …) → Medya Merkezi başı */
 const sp=new URLSearchParams(location.search).get('sayfa'),hs=decodeURIComponent(location.hash.slice(1)),onG=(R.dataset.page||'').toLowerCase()==='guncel';
 if(sp&&ids.includes(sp)){location.replace((window.IF_BASE||'')+'guncel.html');return;}
 const fix=()=>{const x=decodeURIComponent(location.hash.slice(1));if(ids.includes(x)){try{history.replaceState(history.state,'',location.pathname+location.search);}catch(e){}scrollTo(0,0);}};
 if(onG&&ids.includes(hs))fix();if(onG)addEventListener('hashchange',fix);
 /* Medya bloğu (İletişim): Basında Biz gizliyse başlık "Kongre ve Etkinlikler" */
 const k=document.getElementById('k24H');if(k&&G.includes('basin'))k.dataset.t='nv_kon';})();
"""

CSS54M = r"""
/* ===== Revize 54 madde 2: Medya Merkezi — IF_MEDYA_GIZLI bayrağındaki bölümler, menü bağlantıları ve kartlar gizli ===== */
html[data-mgz~="basin"] [data-mk="basin"],html[data-mgz~="duyuru"] [data-mk="duyuru"],html[data-mgz~="video"] [data-mk="video"]{display:none!important}
@media (min-width:761px){html[data-mgz~="basin"][data-mgz~="video"] .k24-g{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
"""


def revize54_medya(h):
    # menü: Kongre ve Etkinlikler eklenir; gizlenebilir bağlantılar işaretlenir
    h = _r54('<a class="mg-l" href="guncel.html#basinda-biz" data-t="nv_bas"></a><a class="mg-l" href="guncel.html#haberler" data-t="nv_hab"></a><a class="mg-l" href="guncel.html#videolar" data-t="nv_vid"></a>',
             '<a class="mg-l" href="guncel.html#etkinlikler" data-t="nv_kon"></a><a class="mg-l" href="guncel.html#basinda-biz" data-t="nv_bas" data-mk="basin"></a><a class="mg-l" href="guncel.html#haberler" data-t="nv_hab"></a><a class="mg-l" href="guncel.html#videolar" data-t="nv_vid" data-mk="video"></a>', h)
    # Medya Merkezi sayfası: bölümler
    h = _r54('<section class="hs bs" id="basinda-biz"', '<section class="hs bs" id="basinda-biz" data-mk="basin"', h)
    h = _r54('<section class="hs vd" id="videolar"', '<section class="hs vd" id="videolar" data-mk="video"', h)
    h = _r54('<section class="hs dy" id="duyurular"', '<section class="hs dy" id="duyurular" data-mk="duyuru"', h)
    # Medya bloğu kartları: Basında Biz / Videolar işaretlenir, başa Kongre ve Etkinlikler kartı
    ev = ('<a class="k24-c" href="guncel.html#etkinlikler" data-k24="etkinlikler"><span class="k24-im"><svg class="k24-ic" viewBox="0 0 40 40" aria-hidden="true">'
          '<rect x="6" y="9" width="28" height="25" rx="3"/><path d="M6 16h28M13 5v7M27 5v7M12 22h4M18 22h4M24 22h4M12 28h4M18 28h4"/></svg></span>'
          '<span class="k24-b"><small class="k24-lab" data-t="nv_kon"></small><b class="k24-t" data-t="nv_kon"></b><time class="k24-d"></time>'
          '<span class="k24-p" data-t="k54_kon_p"></span><span class="k24-m"><span data-t="k24_more"></span> →</span></span></a>')
    h = _r54('<div class="k24-g"><a class="k24-c" href="guncel.html#basinda-biz" data-k24="basinda-biz">',
             '<div class="k24-g">' + ev + '<a class="k24-c" href="guncel.html#basinda-biz" data-k24="basinda-biz" data-mk="basin">', h)
    h = _r54('<a class="k24-c" href="guncel.html#videolar" data-k24="videolar">', '<a class="k24-c" href="guncel.html#videolar" data-k24="videolar" data-mk="video">', h)
    d = {l: {k: v[i] for k, v in T54M.items()} for i, l in enumerate(L54)}
    k = h.index('const IF=window.IF=')
    h = h[:k] + 'for(const [l,o] of Object.entries(' + _json54.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + JS54M + h[k:]
    return h, CSS54M
