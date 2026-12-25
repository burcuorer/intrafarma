# -*- coding: utf-8 -*-
"""Revize 83 (25.12.2026): son 8 ürünün metni ve orijinal eksozom görselleri (KOMUT-revize-83.md).
Veri: revize83_metinler.json (firmanın metni, yalnız yazım düzeltmeleri) · çeviriler: revize83_ceviri.json (Türkçe metin → 6 dil;
doz ve partikül değerleri çevrilmez).
  1  dört eksozom ürününün orijinal görseli (media/urun/3d/, ?v=83; tek görsel → küçük resim sırası ve 3B düğmesi yok)
  2  Mezenkimal Kök Hücre, PEXT, Easy PRP — Revize 78 şablonu (UD51); Easy PRP "Made in Türkiye"
  3  beş eksozom ürünü: ad + alt başlık → partikül/hacim kutuları → kullanım alanları (etiket, tıklanmaz) → ortak "Eksozom" bloğu
     (tek kaynak; herkese açık sayfada liste, Pro'da pro_liste; cGMP rozetli üretim kartı)
  4  Exonish · 20 milyar / 5 ml: Oftalmoloji (6) eklenir
  5  "Örnek içerik" etiketi ve "… portföyünün … ekseninde yer alır." cümlesi bütün ürünlerden kalkar
  6  Prof. Dr. Cihan Aksoy: resmî hekim sayfası bağlantısı
R83 ortam değişkeni derlenecek maddeleri seçer (madde bazlı commit)."""
import io as _io83, json as _json83, os as _os83, re as _re83

R83 = _os83.environ.get('R83', '123456')
L83 = ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')
V83 = ['vivexo-5-milyar-5-ml', 'vivexo-5-milyar-2-ml', 'exonish-20-milyar-5-ml', 'exonish-nazal-5-milyar-5-ml']
K83 = {'Mezenkimal Kök Hücre': 'mk', 'PEXT': 'px', 'Easy PRP': 'ep', 'Vivexo · 5 milyar / 5 ml': 'v5', 'Vivexo · 5 milyar / 2 ml': 'v2',
       'Exonish · 20 milyar / 5 ml': 'ex', 'Exonish Nazal · 5 milyar / 5 ml': 'en', 'Göz Damlası · 10 milyar / 5 ml': 'gd'}


def _r83(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 83: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _j83(ad):
    return _json83.load(_io83.open(_os83.path.join(HERE, ad), encoding='utf-8'))


def veri83():
    """T: anahtar → Türkçe metin · U: UD51 kayıtları · O: ortak bloklar (anahtarlarla)"""
    M = _j83('revize83_metinler.json')
    T, U, O, KU = {}, {}, {}, {}

    def put(k, s):
        T[k] = s
        return k

    def ku(s):  # kullanım alanı adları ortak anahtarlarla (beş üründe aynı ad tek anahtar)
        if s not in KU:
            KU[s] = put('k83_ku%d' % len(KU), s)
        return KU[s]
    for on, o in M['_ortak'].items():
        k = 'k83_o_' + on + '_'
        O[on] = {'h': put(k + 'h', o['baslik']), 'd': [put(k + 'd%d' % i, s) for i, s in enumerate(o['aciklama'])],
                 'l': [put(k + 'l%d' % i, s) for i, s in enumerate(o['liste'])],
                 'pl': [put(k + 'p%d' % i, s) for i, s in enumerate(o['pro_liste'])],
                 'uu': put(k + 'uu', o['uretim_ust']), 'ub': put(k + 'ub', o['uretim_baslik']), 'u': put(k + 'u', o['uretim']),
                 'rz': o['rozet']}
    for n, v in M.items():
        if n.startswith('_'):
            continue
        k = 'k83_' + K83[n] + '_'
        x = {}
        if v.get('slogan'):
            x['sl'] = put(k + 'sl', v['slogan'])
        if v.get('baslik'):
            x['slg'] = put(k + 'slg', v['baslik'])
        A = v.get('aciklama') or []
        if A:
            x['d'] = put(k + 'd0', A[0])
            if len(A) > 1:
                x['dx'] = [put(k + 'd%d' % i, s) for i, s in enumerate(A) if i]
        if v.get('liste'):
            x['rows'] = [[put(k + 'lh', v.get('liste_baslik') or ''), [put(k + 'l%d' % i, s) for i, s in enumerate(v['liste'])]]]
        if v.get('liste_not'):
            x['not'] = put(k + 'lnot', v['liste_not'])
        if v.get('rozet') == 'Made in Türkiye':
            x['rz'] = ['trk']
        if v.get('bilgi') or v.get('ortak'):
            e = {}
            if v.get('bilgi'):  # etiket çevrilir, değer çevrilmez
                e['bi'] = [[put(k + 'b%d' % i, a), b] for i, (a, b) in enumerate(v['bilgi'])]
            if v.get('bilgi_not'):
                e['bn'] = put(k + 'bn', v['bilgi_not'])
            if v.get('kullanim_liste'):
                e['kh'] = put('k83_kh', v.get('kullanim_baslik') or 'Kullanım Alanları')
                e['ku'] = [ku(s) for s in v['kullanim_liste']]
            if v.get('ortak'):
                e['o'] = v['ortak']
            x['ek'] = e
        U[n] = x
    return T, U, O


def _tr83(h, T):
    C = _j83('revize83_ceviri.json')
    d = {l: {k: (s if l == 'tr' else (C.get(s, {}).get(l) or s)) for k, s in T.items()} for l in L83}
    k = h.index('const IF=window.IF=')
    return h[:k] + 'for(const [l,o] of Object.entries(' + _json83.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + h[k:]


def _js83(h, js):
    k = h.index('const IF=window.IF=')
    return h[:k] + js + h[k:]


def _css83(h, css):
    i = h.rindex('</style>')
    return h[:i] + css + h[i:]


JS83 = r"""
/* ===== Revize 83 madde 2–3: son 8 ürünün metni (UD51) — eksozom ürünlerinde önce fark (partikül/hacim, kullanım alanları), sonra ortak tanım ===== */
(function(){if(!window.UD51)return;const U=__UD__,O=__ORT__;
 Object.keys(U).forEach(n=>{UD51[n]=U[n];});window.IF_ORTAK83=O;
 const tr=k=>{if(!k)return'';const v=window.IF&&IF.tr?IF.tr(k):k;return v&&v!==k?v:'';};
 const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const rt=k=>esc(tr(k)).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>');
 const B=()=>window.IF_BASE||'';
 /* değer satır sonunda bölünmez: "20 milyar" büyük, "(20 × 10⁹)" altında; ikisi de tek parça */
 const nb=s=>esc(s).replace(/ /g,'&nbsp;');
 const val=v=>{const m=String(v).match(/^(.*?)\s*(\(.*\))$/);return m?'<b>'+nb(m[1])+'</b><small>'+nb(m[2])+'</small>':'<b>'+nb(v)+'</b>';};
 let PRO=0;
 const top=e=>{let h='';
  if(e.bi&&e.bi.length)h+='<dl class="k83-bi">'+e.bi.map(r=>'<div><dt>'+esc(tr(r[0]))+'</dt><dd dir="ltr">'+val(r[1])+'</dd></div>').join('')+'</dl>';
  if(e.bn&&tr(e.bn))h+='<p class="k83-bn">'+esc(tr(e.bn))+'</p>';
  if(e.ku&&e.ku.length)h+='<div class="k83-ku"><h3>'+esc(tr(e.kh))+'</h3><ul>'+e.ku.map(k=>'<li>'+esc(tr(k))+'</li>').join('')+'</ul></div>';
  return h;};
 const ort=(e,pro)=>{const o=e.o&&O[e.o];if(!o)return'';const L=(pro?o.pl:o.l)||[];
  return '<section class="k83-ort"><h3>'+esc(tr(o.h))+'</h3>'+o.d.map(k=>'<p>'+rt(k)+'</p>').join('')
   +(L.length?'<ul class="k83-ol">'+L.map(k=>'<li>'+rt(k)+'</li>').join('')+'</ul>':'')
   +'<div class="k83-gmp"><img src="'+esc(B()+o.rz)+'" width="92" height="92" alt="cGMP" loading="lazy" decoding="async"><div><small>'+esc(tr(o.uu))+'</small><h4>'+esc(tr(o.ub))+'</h4><p>'+rt(o.u)+'</p></div></div></section>';};
 const kh=window.k51Html;window.k51Html=function(x){let h=kh?kh(x):'';if(x&&x.ek)h=top(x.ek)+h+ort(x.ek,PRO);return h;};
 /* kurumsal sayfa: alt başlık (ad altında) — sayfada hazır alt başlık yoksa eklenir */
 const d0=window.k51Det;window.k51Det=function(p,L){d0&&d0(p,L);const D=document.getElementById('ucD'),hd=D&&D.querySelector('.k36-hd');if(!hd)return;
  hd.querySelectorAll('.k83-slg').forEach(e=>e.remove());const x=p&&UD51[p.n];if(!x||!x.slg||hd.querySelector('.k36-slg'))return;
  const at=hd.querySelector('.k58-sl')||hd.querySelector('.k36-h');if(at)at.insertAdjacentHTML('afterend','<p class="k36-slg k83-slg">'+rt(x.slg)+'</p>');};
 /* Pro penceresi: ortak blokta Pro listesi */
 const p0=window.k51Pro;window.k51Pro=function(p){PRO=1;try{p0&&p0(p);}finally{PRO=0;}};
})();
"""

CSS83 = r"""
/* ===== Revize 83 madde 3: eksozom ürünleri — sitedeki kart/etiket ölçüleriyle ===== */
html body .k83-bi{margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
html body .k83-bi>div{min-width:0;padding:16px 18px;border:1px solid rgba(18,54,95,.12);border-radius:16px;background:#F4F8FC}
html body .k83-bi dt{font:600 13px/1.35 var(--f-b);color:#4A6078}
html body .k83-bi dd{margin:6px 0 0;display:flex;flex-direction:column;align-items:flex-start;gap:2px;color:#12365F}
[dir=rtl] html body .k83-bi dd{align-items:flex-end}
html body .k83-bi dd b{font:700 clamp(24px,2.3vw,30px)/1.1 var(--f-d);color:#12365F;white-space:nowrap}
html body .k83-bi dd small{font:600 14px/1.3 var(--f-b);color:#1F8F98;white-space:nowrap}
html body .k83-bn{margin:-6px 0 0;font:400 14px/1.5 var(--f-b);color:#4A6078}
html body .k83-ku h3{margin:0 0 10px;font:600 12.5px/1.4 var(--f-m);letter-spacing:.12em;text-transform:uppercase;color:#1F8F98}
html body .k83-ku ul{margin:0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:6px 8px}
/* etiket: tıklanmaz, düğmeye benzemez (kenarlık ve gölge yok, imleç normal) */
html body .k83-ku li{padding:5px 11px;border-radius:999px;background:#EAF5F4;font:600 13px/1.25 var(--f-b);color:#16615E;cursor:default;user-select:text}
html body .k83-ort{padding-top:20px;border-top:1px solid rgba(18,54,95,.1)}
html body .k83-ort>h3{margin:0 0 10px;font:700 clamp(20px,1.8vw,24px)/1.25 var(--f-d);color:#12365F}
html body .k83-ort>p{margin:0 0 10px;font:400 15.5px/1.7 var(--f-b);color:#4A6078}
html body .k83-ol{margin:4px 0 0;padding:0;list-style:none;display:flex;flex-direction:column;gap:6px}
html body .k83-ol li{position:relative;padding-inline-start:18px;font:400 15px/1.6 var(--f-b);color:#33475B}
html body .k83-ol li::before{content:"";position:absolute;inset-inline-start:2px;top:.66em;width:6px;height:6px;border-radius:50%;background:#4CBDB4}
html body .k83-gmp{margin-top:18px;display:flex;align-items:flex-start;gap:18px;padding:18px 20px;border:1px solid rgba(18,54,95,.12);border-radius:16px;background:#fff}
html body .k83-gmp>img{flex:0 0 92px;width:92px;height:92px}
html body .k83-gmp>div{min-width:0}
html body .k83-gmp small{display:block;font:600 12.5px/1.4 var(--f-m);letter-spacing:.06em;color:#1F8F98}
html body .k83-gmp h4{margin:4px 0 6px;font:700 17px/1.35 var(--f-d);color:#12365F}
html body .k83-gmp p{margin:0;font:400 14.5px/1.65 var(--f-b);color:#4A6078}
html body #zoom .k83-ort>p{font-size:14.5px}
@media (max-width:760px){
 html body .k83-bi{gap:10px}
 html body .k83-bi>div{padding:12px 12px}
 html body .k83-bi dd b{font-size:22px}
 html body .k83-bi dd small{font-size:12.5px}
 html body .k83-gmp{flex-direction:column;gap:12px;padding:16px}
 html body .k83-gmp>img{flex-basis:auto;width:88px;height:88px}}
"""

JS83_5 = r"""
/* ===== Revize 83 madde 5: son 8 ürünün metni geldi — "Örnek içerik" etiketi ve "… ekseninde yer alır." cümlesi hiçbir üründe yok ===== */
(function(){window.k81Ornek=()=>false;
 const tr=k=>{const v=window.IF&&IF.tr?IF.tr(k):k;return v&&v!==k?v:'';};
 const lede=t=>{const s=String(tr('d_lede')||'');const a=s.split('{n}')[1];const m=a&&a.split('{a}')[0];return !!(m&&m.trim().length>3&&String(t||'').includes(m.trim()));};
 const clean=()=>{document.querySelectorAll('#ucD .k36-hd>.k36-p,#ucP,.pinfo .lede,.pinfo .stag,#zoom .z-body>.tag').forEach(e=>{if(e.matches('.stag,.tag')||lede(e.textContent))e.hidden=true;});};
 const d0=window.k51Det;window.k51Det=function(p,L){d0&&d0(p,L);clean();};
 const p0=window.k51Pro;window.k51Pro=function(p){p0&&p0(p);clean();};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',()=>setTimeout(clean,0));else setTimeout(clean,0);
})();
"""

CSS83_5 = r"""
/* Revize 83 madde 5: "Örnek içerik" etiketi hiçbir yerde görünmez */
html body #zoom .z-body>.tag,html body .pinfo .stag{display:none!important}
html body .k36-hd>.k36-p[hidden],html body #ucP[hidden]{display:none!important}
"""


def revize83(h):
    act = {int(c) for c in R83 if c in '123456'}
    if 1 in act:
        # adres eki ?v=83 (kart, ürün sayfası, Pro penceresi, arama: K3D listesi klasörden derlenir)
        a = "['pext','imag','mezenkimal-kok-hucre'].includes(sl)?'?v=70':"
        assert h.count(a) >= 1, 'REVİZE 83: görsel sürüm ifadesi bulunamadı'
        h = h.replace(a, _json83.dumps(V83).replace('"', "'") + ".includes(sl)?'?v=83':" + a)
    if 2 in act or 3 in act:
        T, U, O = veri83()
        keep = set()
        for n, x in U.items():
            if (3 in act and 'ek' in x) or (2 in act and 'ek' not in x):
                keep.add(n)
        U = {n: x for n, x in U.items() if n in keep}
        if 3 not in act:
            O = {}
        h = _tr83(h, T)
        h = _js83(h, JS83.replace('__UD__', _json83.dumps(U, ensure_ascii=False)).replace('__ORT__', _json83.dumps(O, ensure_ascii=False)))
        if 3 in act:
            h = _css83(h, CSS83)
    if 4 in act:
        a = "if(!window.IF_CMS)PRODS.forEach(p=>{if(M[p.n])p.ca=M[p.n].slice();});"
        h = _r83(a, a + "\n /* Revize 83 madde 4: Exonish · 20 milyar / 5 ml — Oftalmoloji (6) */"
                 "\n if(!window.IF_CMS){const q=PRODS.find(p=>p.n==='Exonish · 20 milyar / 5 ml');if(q&&Array.isArray(q.ca)&&!q.ca.includes(6))q.ca.push(6);}", h)
    if 5 in act:
        h = _js83(h, JS83_5)
        h = _css83(h, CSS83_5)
    if 6 in act:
        h = _r83("{img:'media/hekim/cihan-aksoy.webp',n:'k82_dr10_n',r:'k82_dr10_r',",
                 "{img:'media/hekim/cihan-aksoy.webp',n:'k82_dr10_n',site:'https://www.acibadem.com.tr/doktor/cihan-aksoy/',r:'k82_dr10_r',", h)
    # SON (yeni maddeler bu satırın üstüne)
    return h
