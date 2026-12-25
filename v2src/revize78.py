# -*- coding: utf-8 -*-
"""Revize 78 (25.12.2026) — firmadan gelen ürün metinleri, doz düzeltmesi, klinik alan eşleştirmesi.
Komut: KOMUT-revize-78.md. Veri: revize78_metinler.json (13 ürün, firmanın metni kelimesi kelimesine),
revize78_klinik.json (39 ürünün klinik alanları). Çeviriler: revize78_ceviri.json (anahtar → {dil: metin}).
Madde 1 (doz) revize51.py + cms_defaults.json'da. Bu dosya:
  2  ürün metinleri — Revize 51 şablonu (UD51) üzerine; k51Det/k51Pro'dan sonra ek alanlar:
     dx  açıklamanın sonraki paragrafları   pp  yalnız Pro penceresindeki açıklama (hastalık ifadeli tam metin)
     vu  ürün görselinin yanındaki belirgin etiket (Collpeak)   rz 'trk'  "Made in Türkiye" rozeti
  3  klinik alan eşleştirmesi — ürün bazında liste (p.ca), grup varsayılanının (AXCA) yerine;
     ürünü olmayan klinik alan menüde, filtrede ve şeritte gösterilmez (kod silinmez); Veteriner notu kalkar.
R78 ortam değişkeni derlenecek maddeleri seçer (madde bazlı commit)."""
import io as _io78
import json as _json78
import os as _os78
import re as _re78

R78 = _os78.environ.get('R78', '234')
L78 = ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')
_H78 = _os78.path.dirname(_os78.path.abspath(__file__)) if '__file__' in globals() else HERE


def _r78(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize78: %r bulundu %d, beklenen %d' % (a[:70], c, n))
    return h.replace(a, b)


def _j78(ad):
    return _json78.load(_io78.open(_os78.path.join(_H78, ad), encoding='utf-8'))


# ürün → anahtar kısaltması
K78 = {'Chronohyal Time': 'ct', 'Chronohyal Volume': 'cv', 'Collpeak': 'cp', 'Osblass': 'ob', 'Imag': 'im', 'Atrofit': 'at',
       'Intra Type II': 't2', 'Nemact': 'ne', 'Intrakin': 'ik', 'Seawon ACP': 'sw', 'IF PRP Kit': 'ip', 'Intranova PRP': 'in',
       'Hipsafe': 'hs'}
RZ78 = {'Made in Korea': 'kr', 'Made in Türkiye': 'trk'}


def nb78(s):
    """içerik satırında miktar bölünmesin: "Ad – 1.500 mg" → ad ile miktar arası ve miktar içi bölünmez boşluk"""
    return _re78.sub(r'\s[–-]\s([\d.,]+)\s(mg|µg|mL|ml|g)(?=$|[\s)])', '\u00a0–\u00a0\\1\u00a0\\2', s)


def _bold78(n, s):
    """Chronohyal: önceki sürümdeki gibi ürün adı ve teknoloji adı kalın (kelimeler aynı)"""
    if n.startswith('Chronohyal'):
        s = _re78.sub(r'^(CHRONOHYAL® \w+)', r'**\1**', s).replace('(M.F.H.A Technology)', '**(M.F.H.A Technology)**')
    return s


def veri78():
    """TR metinler (anahtar → metin) ve UD51 ek kayıtları"""
    M = _j78('revize78_metinler.json')
    T, U = {}, {}
    for n, v in M.items():
        k = 'k78_' + K78[n] + '_'
        x = {}

        def put(f, s):
            T[k + f] = s
            return k + f
        if n.startswith('Chronohyal'):
            # mevcut Revize 58 kaydı aynı metinlerle duruyor; değişen yalnız açıklama
            U[n] = {'d': put('d0', _bold78(n, v['aciklama'][0]))}
            continue
        if v.get('ad'):
            x['nm'] = put('ad', v['ad'])
        if v.get('slogan'):
            x['sl'] = put('sl', v['slogan'])
        if v.get('baslik') or v.get('ust_baslik'):
            x['slg'] = put('slg', v.get('baslik') or v.get('ust_baslik'))
        if v.get('form'):
            x['tags'] = [put('fm', v['form'])]
        if v.get('vurgu'):
            x['vu'] = put('vu', v['vurgu'])
        A = v.get('aciklama') or []
        if A:
            x['d'] = put('d0', A[0])
            if len(A) > 1:
                x['dx'] = [put('d%d' % i, s) for i, s in enumerate(A) if i]
        if v.get('liste'):
            x['rows'] = [[put('lh', v.get('liste_baslik') or ''), [put('l%d' % i, nb78(s)) for i, s in enumerate(v['liste'])]]]
        if v.get('liste_not'):
            x['not'] = put('lnot', v['liste_not'])
        if v.get('kullanim'):
            x['ca'] = put('ca', v['kullanim'])
            if v.get('kullanim_baslik'):
                x['cal'] = put('cal', v['kullanim_baslik'])
        if v.get('rozet'):
            x['rz'] = [RZ78[v['rozet']]]
        if v.get('pro_aciklama'):
            x['pp'] = [put('p%d' % i, s) for i, s in enumerate(v['pro_aciklama'])]
        U[n] = x
    return T, U


JS78 = r"""
/* ===== Revize 78: firmadan gelen ürün metinleri — Revize 51/58 şablonuna ek alanlar ===== */
(function(){if(!window.UD51)return;const U=__UD__;
 Object.keys(U).forEach(n=>{UD51[n]=n.startsWith('Chronohyal')&&UD51[n]?Object.assign({},UD51[n],U[n]):U[n];});
 const tr=k=>{if(!k)return'';const v=window.IF&&IF.tr?IF.tr(k):k;return v&&v!==k?v:'';};
 const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const rt=k=>esc(tr(k)).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>');
 /* Made in Türkiye rozeti: Made in Korea rozetiyle aynı dil (bayrak kutusu + alt yazı) */
 const TRK='<svg class="k51-rzs" viewBox="0 0 330 96" role="img" aria-label="Made in Türkiye"><rect x="99" y="8" width="132" height="44" fill="#E30A17" stroke="#B8C0C6" stroke-width="2"/>'
  +'<circle cx="152" cy="30" r="12.5" fill="#fff"/><circle cx="155.6" cy="30" r="10" fill="#E30A17"/>'
  +'<path fill="#fff" d="M163.5 30l10.4-3.4-6.4 8.9V24.5l6.4 8.9z"/>'
  +'<text x="165" y="86" text-anchor="middle" font-family="Poppins,Arial,sans-serif" font-weight="700" font-size="27" letter-spacing="5" fill="#5F6B73">MADE IN TÜRKİYE</text></svg>';
 const k51h=window.k51Html;if(k51h)window.k51Html=function(x){let h=k51h(x);
  if(x&&x.rz&&x.rz.includes('trk')){const g='<div class="k51-rz" role="group" aria-label="'+esc(tr('k51_rz_h'))+'">';
   if(h.includes(g))h=h.replace(g,g+TRK);else h+=g+TRK+'</div>';}
  return h;};
 /* görünen ad (ör. "IF PRP Kit Ailesi"): kartlar, başlıklar ve sayfa yolu; adres değişmez */
 const nmOf=n=>{const x=UD51[n];return x&&x.nm&&!n.startsWith('Chronohyal')?tr(x.nm):'';};
 const para=(arr,cls)=>(arr||[]).map(k=>tr(k)?'<p class="'+cls+' k78">'+rt(k)+'</p>':'').join('');
 const vu=(box,x)=>{if(!box)return;box.querySelectorAll('.k78-vu').forEach(e=>e.remove());if(x&&x.vu&&tr(x.vu))box.insertAdjacentHTML('beforeend','<div class="k78-vu">'+esc(tr(x.vu))+'</div>');};
 /* kurumsal ürün sayfası: açıklamanın sonraki paragrafları + görsel etiketi (Pro metni burada yok) */
 const d0=window.k51Det;window.k51Det=function(p,L){d0&&d0(p,L);const x=UD51[p.n],D=document.getElementById('ucD');if(!D)return;
  D.querySelectorAll('.k78').forEach(e=>e.remove());vu(D.querySelector('.uc-vis'),x);if(!x)return;
  const ps=D.querySelector('.k36-hd .k36-p');if(ps&&x.dx)ps.insertAdjacentHTML('afterend',para(x.dx,'k36-p k78-p'));
  const nm=nmOf(p.n);if(nm)setTimeout(()=>{const c=D.querySelector('.k36-bc [aria-current]');if(c)c.textContent=nm;},30);};
 /* Pro penceresi: pro açıklaması varsa açıklamanın yerine geçer */
 const p0=window.k51Pro;window.k51Pro=function(p){p0&&p0(p);const z=document.getElementById('zoom');if(!z)return;
  z.querySelectorAll('.k78').forEach(e=>e.remove());const x=p&&UD51[p.n];vu(z.querySelector('.pph'),x);if(!x)return;
  const pd=z.querySelector('.k51-pro .k51-pd');if(!pd)return;
  if(x.pp&&x.pp.length&&tr(x.pp[0])){pd.innerHTML=rt(x.pp[0]);pd.insertAdjacentHTML('afterend',para(x.pp.slice(1),'k51-pd k78-p'));}
  else if(x.dx)pd.insertAdjacentHTML('afterend',para(x.dx,'k51-pd k78-p'));};
 const k44=window.k44N;if(k44)window.k44N=function(n){return nmOf(n)||k44(n);};
})();
"""

CSS78 = r"""
/* Revize 78: ek paragraflar · görsel etiketi (Collpeak) */
html body .k36-p.k78-p{margin-top:10px}
html body #zoom .k51-pd.k78-p{margin-top:10px}
html body #ucD .uc-vis{position:relative}
/* Revize 81 madde 1: #zoom .pph burada relative yapılmaz (Pro penceresinde görsel alanı çerçeveyi doldurmalı; .pph zaten absolute, etiket ona göre konumlanır) */
html body .k78-vu{position:absolute;z-index:3;top:18px;inset-inline-start:18px;max-width:calc(100% - 36px);padding:9px 16px;border-radius:999px;background:#12365F;color:#fff;
 font:700 15px/1.25 var(--f-b);letter-spacing:.01em;box-shadow:0 8px 22px rgba(18,54,95,.22);pointer-events:none}
/* Arapça: doz satırı (ör. Arthrys "1 mg/ml · 10 ml") ters dönmez */
[dir=rtl] .k51-dz{unicode-bidi:plaintext;text-align:right}
@media (max-width:760px){html body .k78-vu{top:12px;inset-inline-start:12px;padding:7px 12px;font-size:13.5px}}
"""

# --- madde 3: klinik alan eşleştirmesi -------------------------------------------------------------
JS78C = r"""
/* Revize 78 madde 3: ürün bazında klinik alan listesi (grup varsayılanı yerine) — ürünler, alan sayfaları ve Pro aynı kaynaktan */
(function(){const M=__CA__;if(!window.IF_CMS)PRODS.forEach(p=>{if(M[p.n])p.ca=M[p.n].slice();});
 /* ürünü olmayan klinik alan: menüde, filtrede ve şeritte gösterilmez (veri girilince kendiliğinden döner) */
 window.k78E=i=>!PRODS.some(p=>pCA(p).includes(i));
 const st=()=>{const AL=(window.IFU&&IFU.AL)||[],s=[];(CA.tr||[]).forEach((n,i)=>{if(k78E(i)&&AL[i])s.push(AL[i].replace(/[^a-z0-9-]/g,''));});
  let e=document.getElementById('k78ca');if(!e){e=document.createElement('style');e.id='k78ca';document.head.appendChild(e);}
  e.textContent=s.length?s.map(a=>'html body a[href*="alan='+a+'"]:not([aria-current]):not(#k78a):not(#k78b),html body [data-alan="'+a+'"]:not(#k78a):not(#k78b)').join(',')+'{display:none!important}':'';};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',st);else setTimeout(st,0);
})();
"""


def _tx78(k, l, v):
    """çeviride de içerik satırlarında miktar bölünmez; Arapçada miktar soldan sağa kalır (ters dönmez)"""
    if _re78.search(r'_l\d+$', k):
        v = nb78(v)
    if l == 'ar':
        v = _re78.sub(r'(?<!\u2066)([\d.,]+\u00a0(?:mg|µg|mL|ml))', '\u2066\\1\u2069', v)
    return v


def revize78(h):
    act = {int(c) for c in R78 if c in '234'}
    if not act:
        return h
    tt, ud = veri78()
    try:
        C = _j78('revize78_ceviri.json') if 4 in act else {}
    except FileNotFoundError:
        C = {}
    if 2 in act:
        # metinler: Türkçe; çevirisi olan dillerde kendi dili, olmayanlarda Türkçesi
        d = {l: {k: _tx78(k, l, C.get(k, {}).get(l) or v) for k, v in tt.items()} for l in L78}
        for k, o in C.items():
            if k not in tt:
                for l in L78:
                    if o.get(l):
                        d[l][k] = o[l]
        k = h.index('const IF=window.IF=')
        h = h[:k] + 'for(const [l,o] of Object.entries(' + _json78.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + h[k:]
        js = JS78.replace('__UD__', _json78.dumps(ud, ensure_ascii=False))
        k = h.index('const IF=window.IF=')
        h = h[:k] + js + h[k:]
        i = h.rindex('</style>')
        h = h[:i] + CSS78 + h[i:]
    if 3 in act:
        ca = _j78('revize78_klinik.json')
        a = "window.pCA=p=>(p&&Array.isArray(p.ca)&&p.ca.length?p.ca:AXCA[p.a]||[]);"
        h = _r78(a, a + JS78C.replace('__CA__', _json78.dumps(ca, ensure_ascii=False)), h)
        # Ürünler filtreleri (masaüstü çipleri + telefondaki seçim listesi aynı çiplerden) ve ana sayfa şeridinin çipleri
        h = _r78("CA[L].forEach((n,i)=>{const c=chip(IF_CA1(n),CS.ca===i,'sm',", "CA[L].forEach((n,i)=>{if(k78E(i)&&CS.ca!==i)return;const c=chip(IF_CA1(n),CS.ca===i,'sm',", h)
        h = _r78("CA.forEach((n,i)=>{const cf=UC.ax>=0&&!PR.some(p=>k68.m(p,UC.ax,i,UC.s));", "CA.forEach((n,i)=>{if(k78E(i)&&UC.ca!==i)return;const cf=UC.ax>=0&&!PR.some(p=>k68.m(p,UC.ax,i,UC.s));", h)
        h = _r78("b.className='k13-chip';", "b.className='k13-chip';if(window.k78E&&k78E(i))b.style.display='none';", h)
        # Veteriner Hekimlik: "eşleştirme firma onayıyla kesinleşecek" notu kalkar (ürünleri artık belli)
        h = _r78("const on=NOTE.includes(i)&&", "const on=NOTE.includes(i)&&!(window.k78E&&!k78E(i))&&", h)
    return h
