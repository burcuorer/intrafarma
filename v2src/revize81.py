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


JS81_0 = r"""
/* ===== Revize 81 · ortak: ürün adı → adres (urunler.html?urun=…) ===== */
window.k81Sl=function(n){if(window.SLA51&&SLA51[n])return SLA51[n];const M={'ç':'c','ğ':'g','ı':'i','ö':'o','ş':'s','ü':'u','â':'a','î':'i','û':'u'};
 return String(n).toLocaleLowerCase('tr').replace(/[çğıöşüâîû]/g,c=>M[c]||c).replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'');};
"""

JS81_5 = r"""
/* ===== Revize 81 madde 5 · "Örnek içerik · Intrafarma onayı bekleniyor" etiketi yalnız metni firmadan gelmemiş ürünlerde =====
   Liste ürün adresine göre; firma metni gelince ürün listeden çıkarılır (WordPress: ürün kaydında "Metin onay bekliyor" kutusu). */
(function(){
 const BEKLEYEN=['mezenkimal-kok-hucre','vivexo-5-milyar-5-ml','vivexo-5-milyar-2-ml','exonish-20-milyar-5-ml','exonish-nazal-5-milyar-5-ml','goz-damlasi-10-milyar-5-ml','pext','easy-prp'];
 window.k81Ornek=n=>BEKLEYEN.indexOf(window.k81Sl(n))>=0;
 const pr=window.k51Pro;window.k51Pro=function(p){pr&&pr(p);const tg=document.querySelector('#zoom .z-body>.tag');if(tg&&p)tg.hidden=!k81Ornek(p.n);};
})();
"""

JS81_4 = r"""
/* ===== Revize 81 madde 4 · Biyo-dekontaminasyon üç üründe ortak metin =====
   Wellisair'in metni (alt başlıklar, iki açıklama, slogan; Pro'da dört madde) Nuvohla Room ve Nuvohla Lift'te de aynı anahtarlardan
   (k58_bd_*) okunur: kayıt ürün adresine (slug) bağlı, adı değişse de kopmaz. "WADU-02" yalnız Wellisair'de.
   "Modelin farkı" (fark): isteğe bağlı tek cümle; anahtarın metni boşsa görünmez (WordPress: ürün kaydında "Modelin farkı" alanı). */
(function(){if(!window.UD51)return;
 const K81={'nuvohla':{bd:1,fark:'k81_fark_nuvohla'},'nuvohla-lift':{bd:1,fark:'k81_fark_nuvohla_lift'}};
 const tr=k=>{if(!k)return'';const v=window.IF&&IF.tr?IF.tr(k):k;return v&&v!==k?v:'';};
 const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const sl=window.k81Sl;
 const fill=()=>{const P=((window.IFD||{}).PRODS)||[];P.forEach(q=>{const x=K81[sl(q.n)];if(x&&!UD51[q.n])UD51[q.n]=x;});};
 window.k81Fark=n=>{const x=window.UD51&&UD51[n];return x&&x.fark?tr(x.fark):'';};
 const d=window.k51Det;window.k51Det=function(p,L){fill();d&&d(p,L);const D=document.getElementById('ucD');if(!D)return;D.querySelectorAll('.k81-fark').forEach(e=>e.remove());
  const f=p&&k81Fark(p.n);if(!f)return;const hd=D.querySelector('.k36-hd'),h1=hd&&hd.querySelector('.k36-h');if(h1)h1.insertAdjacentHTML('afterend','<p class="k81-fark">'+esc(f)+'</p>');};
 const pr=window.k51Pro;window.k51Pro=function(p){fill();pr&&pr(p);const z=document.getElementById('zoom');if(!z)return;z.querySelectorAll('.k81-fark').forEach(e=>e.remove());
  const f=p&&k81Fark(p.n);if(!f)return;const k=z.querySelector('.k51-pro');if(k)k.insertAdjacentHTML('afterbegin','<p class="k81-fark">'+esc(f)+'</p>');};
 fill();
})();
"""

CSS81_4 = r"""
/* Revize 81 madde 4: "Modelin farkı" satırı (ürün adının altında, slogan tonunda) */
html body .k81-fark{margin:10px 0 0;max-width:60ch;font:600 16px/1.55 var(--f-b);color:#1B6F86}
html body #zoom .k81-fark{margin:0 0 4px;font-size:15px}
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
    h = _ins_js81(h, JS81_0)
    if 4 in act:
        # Pro penceresi: yalnız ortak biyo-dekontaminasyon bloğu olan üründe (Nuvohla) de .k51-pro kurulsun; "Temsili ürün sayfası" cümlesi gizlenir
        h = _r81("  if(!h)return;if(l)l.hidden=true;", "  if(!h&&!x.bd)return;if(l)l.hidden=true;", h)
        h = _ins_js81(h, JS81_4)
        h = _ins_css81(h, CSS81_4)
    if 5 in act:
        h = _ins_js81(h, JS81_5)
        h = _r81("<span class=\"stag\">'+IF.tr('d_sample')+'</span>", "'+(window.k81Ornek&&!k81Ornek(p.n)?'':'<span class=\"stag\">'+IF.tr('d_sample')+'</span>')+'", h)
    # SON (yeni maddeler bu satırın üstüne)
    return h
