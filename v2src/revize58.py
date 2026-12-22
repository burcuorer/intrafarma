# -*- coding: utf-8 -*-
"""Revize 58 (22.12.2026) — yeni ürün açıklamaları (müşteri sunumu "Website_Ürün_Açıklamaları_1_1", slayt 21–24).
Komut: KOMUT-revize-58-yeni-aciklamalar.md. Yalnızca Türkçe (CLAUDE.md "Dil çalışması"): yeni k58_* anahtarları
7 dilde Türkçe metinle girer, çeviri CEVIRI-BEKLEYENLER.md'de bekler.
Şablon Revize 51: veri UD51'e eklenir (k51Det / k51Pro aynı bloğu çizer); bu dosya yalnız ek alanları işler:
  nm   görünen ad (başlık)            sl   slogan (başlığın altında)
  sahne sahne görseli (başlığın sağında, 16:9, lazy)   bd   Biyolojik Dekontaminasyon tanıtımı   cal  klinik alan etiketi
Madde 1 biyolojik dekontaminasyon (Ürünler › grup 6 + Wellisair) · 2 Chronohyal Time · 3 Chronohyal Volume + grup başlığı ·
4 Milliexo alt başlığı (revize51.py, yalnız TR). R58 ortam değişkeni derlenecek maddeleri seçer (madde bazlı commit)."""
import json as _json58
import os as _os58

R58 = _os58.environ.get('R58', '123')  # madde 4 revize51.py'de (k51_mx_slg TR)
L58 = ('tr', 'en', 'es', 'fr', 'it', 'ru', 'ar')


def _r58(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('revize58: %r bulundu %d, beklenen %d' % (a[:70], c, n))
    return h.replace(a, b)


T58 = {
    1: {
        'k58_bd_h': 'Biyolojik Dekontaminasyon Sistemleri',
        'k58_bd_slo': 'Hava ve Yüzeylerde Biyolojik Kontaminasyon Kontrolü',
        'k58_bd_q': '“Bio-Decontamination” Nedir?',
        'k58_bd_qp': 'Ortam havasında, yüzeylerde ve ekipmanlarda bulunan biyolojik kontaminasyonun giderilmesine veya kabul edilebilir düzeylere indirgenmesine yönelik uygulamadır.',
        'k58_bd_oh': 'Hidroksil Radikali Teknolojisi',
        'k58_bd_ohp': 'Hidroksil radikallerinin (•OH) oksidatif özelliklerinden yararlanan bu teknoloji, çevresel mikrobiyal yükün azaltılmasına yönelik geliştirilmiş bir biyolojik dekontaminasyon yaklaşımıdır. Geleneksel filtrasyon yöntemlerinden farklı olarak, oksidatif reaksiyon mekanizmasını temel alan bir çalışma prensibine sahiptir.',
        'k58_bd_lh': 'Bir dezenfeksiyon & hava temizleme cihazı yerine;',
        'k58_bd_l1': 'Ortam bakteri & virüslerini kendi **özel sistemi ile elimine eden,**',
        'k58_bd_l2': 'Bu amaçla en yetkin **ajanları (Ozon ve Hidrojen Peroksit) kullanan,**',
        'k58_bd_l3': 'Çevresel **mikrobiyal yük azalması sağlayan,**',
        'k58_bd_l4': 'Ortam kalitesini artırdığını gösteren klinik datalara sahip, sistem & cihazdır.',
        'k58_bd_ft': 'Doğanın Atmosferi Temizleme Mekanizmalarından İlham Alan Teknolojiler',
        'k58_wl_slg': 'WADU-02',
    },
    2: {
        'k58_l_oz': 'Öne Çıkan Özellikler',
        'k58_l_cae': 'KLİNİK VE ESTETİK KULLANIM ALANI',
        'k58_ct_nm': 'CHRONOHYAL® TIME',
        'k58_ct_sl': 'Zamanı yavaşlatın',
        'k58_ct_slg': 'Süre ve Kontrol Odaklı Formülasyon',
        'k58_ct_d': '**CHRONOHYAL® TIME**, hyaluronik asidin doğal moleküler yapısının korunmasını esas alan özel üretim teknolojisi **(M.F.H.A. Technology)** ile, lineer ve çapraz bağlı hyaluronik asit yapılarını bir araya getiren, uzun süreli doku kalıcılığı hedefiyle geliştirilmiş özgün bir formülasyon sunar.',
        'k58_ct_o1': '3 mL ürün hacmi',
        'k58_ct_o2': 'Düşük çapraz bağ profiline sahip HA matriksi',
        'k58_ct_o3': 'Uzun süreli doku kalıcılığı odaklı formülasyon',
        'k58_ct_o4': 'M.F.H.A. özel üretim ve uygulama tekniği',
        'k58_ct_ca': 'Üroloji, androloji ve jinekoloji alanlarında; kadın ve erkek genital bölgesinin fonksiyonel ve estetik gereksinimlerine, lokal doku desteğine ve duyarlılık modülasyonuna yönelik uygulamalar.',
    },
    3: {
        'k58_l_oz': 'Öne Çıkan Özellikler',
        'k58_l_cae': 'KLİNİK VE ESTETİK KULLANIM ALANI',
        'k58_cv_nm': 'CHRONOHYAL® VOLUME',
        'k58_cv_sl': 'Hacimle şekil. Dolgunlukla fark.',
        'k58_cv_slg': 'Hacim ve Kontur Odaklı Formülasyon',
        'k58_cv_d': '**CHRONOHYAL® VOLUME**, hyaluronik asidin doğal moleküler yapısının korunmasını esas alan özel üretim teknolojisi **(M.F.H.A. Technology)** ile, lineer ve yüksek oranda çapraz bağlı hyaluronik asit yapılarını bir araya getiren, uzun süreli doku kalıcılığı hedefiyle geliştirilmiş özgün bir formülasyon sunar.',
        'k58_cv_o1': '10 mL ürün hacmi',
        'k58_cv_o2': 'Yüksek çapraz bağ profiline sahip HA matriksi',
        'k58_cv_o3': 'Hacim ve kontur odaklı jel formülasyonu',
        'k58_cv_o4': 'Uzun süreli doku kalıcılığı odaklı formülasyon',
        'k58_cv_o5': 'M.F.H.A. özel üretim ve uygulama tekniği',
        'k58_cv_ca': 'Üroloji, androloji ve jinekoloji alanlarında, kadın ve erkek genital bölgesinin anatomik hacim, kontur ve lokal doku desteği gereksinimlerine yönelik estetik uygulamalar.',
        'k58_gen_h': 'Genital Estetik Hyaluronik Asit Uygulamaları',
    },
}

UD58 = {
    1: {'Wellisair': {'slg': 'k58_wl_slg', 'bd': 1}},
    2: {'Chronohyal Time': {'nm': 'k58_ct_nm', 'sl': 'k58_ct_sl', 'slg': 'k58_ct_slg', 'd': 'k58_ct_d', 'sahne': 'chronohyal-time',
                            'rows': [['k58_l_oz', ['k58_ct_o1', 'k58_ct_o2', 'k58_ct_o3', 'k58_ct_o4']]], 'ca': 'k58_ct_ca', 'cal': 'k58_l_cae'}},
    3: {'Chronohyal Volume': {'nm': 'k58_cv_nm', 'sl': 'k58_cv_sl', 'slg': 'k58_cv_slg', 'd': 'k58_cv_d', 'sahne': 'chronohyal-volume',
                              'rows': [['k58_l_oz', ['k58_cv_o1', 'k58_cv_o2', 'k58_cv_o3', 'k58_cv_o4', 'k58_cv_o5']]], 'ca': 'k58_cv_ca', 'cal': 'k58_l_cae'}},
}

JS58 = r"""
/* ===== Revize 58: yeni ürün açıklamaları (Biyolojik Dekontaminasyon · Chronohyal) — Revize 51 şablonuna ek alanlar ===== */
(function(){if(!window.UD51)return;Object.assign(UD51,__UD__);
 const tr=k=>{if(!k)return'';const v=window.IF&&IF.tr?IF.tr(k):k;return v&&v!==k?v:'';};
 const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const rt=k=>esc(tr(k)).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>');
 /* Biyolojik Dekontaminasyon tanıtımı: Ürünler › grup 6 ve Wellisair penceresi aynı anahtarlar */
 const BD=(hx,ft)=>'<div class="k58-bdh"><'+hx+'>'+esc(tr('k58_bd_h'))+'</'+hx+'><p class="k58-slo">'+esc(tr('k58_bd_slo'))+'</p></div>'
  +'<div class="k58-bdg"><div class="k58-bdc"><h3>'+esc(tr('k58_bd_q'))+'</h3><p>'+esc(tr('k58_bd_qp'))+'</p></div>'
  +'<div class="k58-bdc"><h3>'+esc(tr('k58_bd_oh'))+'</h3><p>'+esc(tr('k58_bd_ohp'))+'</p></div>'
  +'<div class="k58-bdc k58-ins"><h3>'+esc(tr('k58_bd_lh'))+'</h3><ol>'+[1,2,3,4].map(i=>'<li>'+rt('k58_bd_l'+i)+'</li>').join('')+'</ol></div></div>'
  +(ft?'<p class="k58-ft">'+esc(tr('k58_bd_ft'))+'</p>':'');
 window.k58BD=BD;
 const NM=k=>esc(tr(k)).replace(/®/g,'<sup class="k58-r">®</sup>');
 window.k58Grp=function(on){const G=document.getElementById('ucG');if(!G)return;document.querySelectorAll('.k58-gi,.k58-gf').forEach(e=>e.remove());
  if(!on||!tr('k58_bd_h'))return;
  G.insertAdjacentHTML('beforebegin','<section class="k58-gi k58-bd" aria-label="'+esc(tr('k58_bd_h'))+'">'+BD('h2',0)+'</section>');
  G.insertAdjacentHTML('afterend','<p class="k58-gf k58-ft">'+esc(tr('k58_bd_ft'))+'</p>');};
 const SC=x=>'<figure class="k58-sc"><img src="'+esc((window.IF_BASE||'')+'media/urun/sahne/'+x.sahne+'.webp?v=58')+'" alt="" width="1672" height="941" loading="lazy" decoding="async"></figure>';
 /* kurumsal ürün sayfası: k51Det'ten sonra */
 const d51=window.k51Det;window.k51Det=function(p,L){d51&&d51(p,L);const x=UD51[p.n],D=document.getElementById('ucD');if(!x||!D)return;const hd=D.querySelector('.k36-hd');if(!hd)return;
  hd.querySelectorAll('.k58').forEach(e=>e.remove());const h1=hd.querySelector('.k36-h'),slg=hd.querySelector('.k36-slg');
  if(x.nm&&h1&&tr(x.nm))h1.innerHTML=NM(x.nm);
  if(x.sl&&h1)h1.insertAdjacentHTML('afterend','<p class="k58 k58-sl">'+esc(tr(x.sl))+'</p>');
  if(x.sahne&&h1){const w=document.createElement('div');w.className='k58 k58-ht';const t=document.createElement('div');t.className='k58-htt';
   h1.before(w);w.appendChild(t);[hd.querySelector('.k36-ey'),h1,hd.querySelector('.k58-sl'),slg].forEach(e=>{if(e)t.appendChild(e);});w.insertAdjacentHTML('beforeend',SC(x));}
  if(x.bd){const at=hd.querySelector('.k51')||slg||h1;if(at)at.insertAdjacentHTML('afterend','<div class="k58 k58-bd k58-in">'+BD('h2',1)+'</div>');}
 };
 /* Pro ürün görünümü: k51Pro'dan sonra (aynı metinler) */
 const p51=window.k51Pro;window.k51Pro=function(p){p51&&p51(p);const z=document.getElementById('zoom');if(!z)return;z.querySelectorAll('.k58').forEach(e=>e.remove());
  const x=p&&UD51[p.n];if(!x)return;const k=z.querySelector('.k51-pro');if(!k)return;const t=document.getElementById('zTitle');
  if(x.nm&&t&&tr(x.nm))t.innerHTML=NM(x.nm);
  if(x.sl)k.insertAdjacentHTML('afterbegin','<p class="k58 k58-sl">'+esc(tr(x.sl))+'</p>');
  if(x.sahne){const w=document.createElement('div');w.className='k58 k58-ht';const tt=document.createElement('div');tt.className='k58-htt';k.prepend(w);w.appendChild(tt);
   [k.querySelector('.k58-sl'),k.querySelector('.k51-pslg')].forEach(e=>{if(e)tt.appendChild(e);});w.insertAdjacentHTML('beforeend',SC(x));}
  if(x.bd){const at=k.querySelector('.k51-pslg');const h='<div class="k58 k58-bd k58-in">'+BD('h4',1)+'</div>';if(at)at.insertAdjacentHTML('afterend',h);else k.insertAdjacentHTML('afterbegin',h);}
 };
})();
"""

CSS58 = r"""
/* Revize 58: Biyolojik Dekontaminasyon tanıtımı + Chronohyal slogan/sahne */
/* Pro penceresi: içerik uzunsa başlık yukarıda kesilmesin (ortalama yalnız sığarsa) */
html body #zoom .z-body{align-content:start;align-content:safe center}
html body .k58-gi{margin:0 0 34px;padding:30px 32px 32px;border-radius:22px;background:linear-gradient(160deg,#F4F9FC 0%,#EAF3F8 100%);border:1px solid rgba(18,54,95,.08)}
html body .k58-bdh{margin:0 0 22px}
html body .k58-bdh :is(h2,h4){margin:0;font:700 clamp(22px,2.2vw,30px)/1.2 var(--f-d);color:#12365F;letter-spacing:-.01em}
html body .k58-bdh h4{font-size:19px}
html body .k58-slo{margin:8px 0 0;font:600 clamp(15px,1.3vw,18px)/1.4 var(--f-b);color:#17707A}
html body .k58-bdg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
html body .k58-bdc{padding:20px 22px;border-radius:16px;background:#fff;border:1px solid rgba(18,54,95,.07)}
html body .k58-bdc h3{margin:0 0 10px;font:700 16px/1.35 var(--f-d);color:#12365F}
html body .k58-bdc p{margin:0;font:400 14.5px/1.65 var(--f-b);color:#43566A}
html body .k58-ins ol{margin:0;padding:0;list-style:none;counter-reset:k58;display:grid;gap:9px}
html body .k58-ins li{position:relative;padding-inline-start:30px;font:400 14.5px/1.55 var(--f-b);color:#43566A;counter-increment:k58}
html body .k58-ins li::before{content:counter(k58);position:absolute;inset-inline-start:0;top:1px;width:21px;height:21px;border-radius:50%;background:#12365F;color:#fff;font:600 11.5px/21px var(--f-b);text-align:center}
html body .k58-ins li b{color:#12365F;font-weight:600}
html body .k58-ft{margin:30px 0 0;text-align:center;font:600 clamp(16px,1.5vw,20px)/1.4 var(--f-d);color:#17707A;letter-spacing:.005em}
html body .k58-gf{margin:38px auto 0;max-width:780px}
html body .k58-in{margin:22px 0 4px}
html body .k58-in .k58-bdh h2{font-size:clamp(20px,1.7vw,23px)}
html body .k58-in .k58-bdg{grid-template-columns:minmax(0,1fr);gap:12px}
html body .k58-in .k58-bdc{padding:16px 18px}
html body .k58-in .k58-ft{text-align:start;margin-top:18px;font-size:16px}
html body .k58-sl{margin:6px 0 0;font:500 italic clamp(17px,1.5vw,21px)/1.35 var(--f-d);color:#17707A}
html body .k58-ht{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,42%);gap:22px;align-items:center}
html body .k58-htt>*:last-child{margin-bottom:0}
html body .k58-sc{margin:0;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#EEF3F6;border:1px solid rgba(18,54,95,.06)}
html body .k58-r{font-size:.42em;vertical-align:super;line-height:0;margin-inline-start:.04em}
html body .k58-sc img{display:block;width:100%;height:100%;object-fit:cover;object-position:60% 50%}
html body #zoom .k58-ht{gap:16px;margin:0 0 12px}
html body #zoom .k58-bdh h4{font:700 19px/1.25 var(--f-d);color:#12365F;text-transform:none;letter-spacing:-.01em;margin:0}
html body #zoom .k58-bdc h3{font:700 15px/1.35 var(--f-d);color:#12365F;text-transform:none;letter-spacing:0;margin:0 0 8px}
html body #zoom .k58-sl{font-size:17px;margin-top:0}
@media (max-width:1100px){html body .k58-gi .k58-bdg{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}html body .k58-gi .k58-ins{grid-column:1/-1}}
@media (max-width:760px){html body .k58-gi{padding:22px 18px 24px}html body .k58-gi .k58-bdg{grid-template-columns:minmax(0,1fr)}html body .k58-ht,html body #zoom .k58-ht{grid-template-columns:minmax(0,1fr);gap:14px}html body .k58-sc{max-width:520px}}
"""


def revize58(h):
    act = {int(c) for c in R58 if c in '123'}
    if not act:
        return h
    ud, tt = {}, {}
    for m in sorted(act):
        ud.update(UD58[m])
        tt.update(T58[m])
    # klinik alan etiketi ürüne göre (Chronohyal: "KLİNİK VE ESTETİK KULLANIM ALANI")
    h = _r58("if(x.ca)h+='<div class=\"k51-ca\"><h3>'+esc(tr('k51_l_ca'))", "if(x.ca)h+='<div class=\"k51-ca\"><h3>'+esc(tr(x.cal||'k51_l_ca'))", h)
    if 1 in act:
        # Ürünler › Biyolojik Dekontaminasyon grubu: ürünlerin üstünde tanıtım, altında slogan
        h = _r58("$('#ucG').hidden=det;$('#ucD').hidden=!det;",
                 "$('#ucG').hidden=det;$('#ucD').hidden=!det;if(window.k58Grp)k58Grp(!det&&IFU.AXS[UC.ax]==='biodekontaminant'&&!UC.q.trim());", h)
    if 3 in act:
        # genital estetik alt grubunun başlığı (Ürünler sayfası grup başlığı)
        h = _r58("'<h2 class=\"uc-sh\">'+esc2(tr(SUBS()[k][1]))+'</h2>'",
                 "'<h2 class=\"uc-sh\">'+esc2(tr(k==='genital-estetik'&&tr('k58_gen_h')!=='k58_gen_h'?'k58_gen_h':SUBS()[k][1]))+'</h2>'", h)
    # metinler: yalnız Türkçe; diğer dillerde Türkçesi görünür (CEVIRI-BEKLEYENLER.md)
    d = {l: dict(tt) for l in L58}
    k = h.index('const IF=window.IF=')
    h = h[:k] + 'for(const [l,o] of Object.entries(' + _json58.dumps(d, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + h[k:]
    js = JS58.replace('__UD__', _json58.dumps(ud, ensure_ascii=False))
    k = h.index('const IF=window.IF=')
    h = h[:k] + js + h[k:]
    i = h.rindex('</style>')
    return h[:i] + CSS58 + h[i:]
