# -*- coding: utf-8 -*-
"""Revize 36 (17.12.2026, müşterinin "Website Çalışması 5" dosyası).
1) İkinci danışman hekim: Prof. Dr. Italo Capparucci — ana sayfa özeti ve Bilimsel Platform'daki Danışma Kurulu aynı listeden
   (window.IF_HEKIM). Unvan/uzmanlık müşteriden bekleniyor: alan hazır, boş; boşken satır hiç çizilmez.
2) Ürün detay şablonu (tüm ürünler): üstteki görselli karşılama bandı kalkar. Breadcrumb → görsel (açık radyal zemin) + etiket,
   H1, slogan, kısa açıklama → faz şeridi → "Numune / bilgi talebi" + "Pro'da broşürü indir" → lacivert bantta 4 özellik kartı
   (turkuaz ikon; mor yok) → kilit kutusu. Her alan ürün verisinden; boş alanın bloğu çizilmez. Bilgi tablosu (ürün grubu /
   klinik alanlar / dil) kalkar (onaylandı). Benzer Ürünler kalır.
3) Kilit kutusu yeni metin + "Pro alanına giriş →".
4) Bilimsel Platform menü kartlarının görselleri (assets/img/bp-*.webp).
5) ArthroPlus Kit içeriği (şablonun ilk dolu örneği). Klinik Değer kartında ağrı iddiası yerine nötr cümle (onaylandı);
   tıbbi iddialar yalnız Pro'da. Ürün videosu yok.
Diğer diller şimdilik Türkçe metin (çeviriler en sonda). Hücre animasyonuna ve Pro alanına dokunulmaz. Birebir eşleşme."""


def _r36(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 36: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def _css36(h, css):
    k = h.rindex('</style>')
    return h[:k] + css + h[k:]


def _cut36(h, start, end, new):
    """start metninden (dahil) sonraki ilk end metnine (dahil) kadar olan parçayı new ile değiştirir; start tek olmalı."""
    if h.count(start) != 1:
        raise SystemExit('REVİZE 36: başlangıç eşleşmesi %d: %s' % (h.count(start), start[:90]))
    i = h.index(start)
    j = h.index(end, i) + len(end)
    return h[:i] + new + h[j:]


L36 = ('tr', 'en', 'ar', 'it', 'ru', 'es', 'fr')
_T36 = {
    # madde 1 — ikinci hekim (unvan/uzmanlık müşteriden gelecek; boş)
    'k36_dr2_n': 'Prof. Dr. Italo Capparucci',
    'k36_dr2_r': '',
    'k36_dr2_d': '',
    # madde 2 — şablon
    'k36_num': 'Numune / bilgi talebi',
    'k36_bro': "Pro'da broşürü indir",
    'k36_faz': 'Faz',
    'k36_oz_h': 'Öne çıkan özellikler',
    'k36_num_pre': 'Numune / bilgi talebi: {n}',
    # madde 3 — kilit kutusu
    'k36_lk_t': 'Sağlık Profesyonellerine Özel İçerik',
    'k36_lk_b': 'Uygulama protokolleri, bilimsel yayınlar ve teknik dokümanlara PRO alanından erişebilirsiniz.',
    'k36_lk_go': 'Pro alanına giriş',  # ok işaretini düğmenin kendi oku çizer
    # madde 5 — ArthroPlus Kit
    'k36_ap_slg': 'Eklem ve Kıkırdak Onarımı için Gelişmiş İkili Formül',
    'k36_ap_d': 'ArthroPlus Kit, eklem ve kıkırdak desteğinde birbirini tamamlayan iki farklı yaklaşımı tek bir stratejide buluşturarak '
                'matriks yapılanmasından viskoelastik desteğe uzanan yeni nesil bir eklem & kıkırdak destek konsepti sunar. '
                'Faz I ile başlayan bütüncül tedavi yolculuğu, 7–10 gün sonra Faz II uygulamasıyla tamamlanır.',
    'k36_ap_f1g': 'Gün 1', 'k36_ap_f1t': 'Matriks aktivasyonu', 'k36_ap_f1a': 'Biyolojik hazırlık fazı',
    'k36_ap_f2g': 'Gün 7–10', 'k36_ap_f2t': 'Viskoelastik destek', 'k36_ap_f2a': 'Kalıcılık fazı',
    'k36_ap_o1t': 'Ardışık Uygulama Protokolü',
    'k36_ap_o1d': 'Birbirini tamamlayan 2 farklı ürün, ardışık uygulama protokolünde bir araya gelir.',
    'k36_ap_o2t': 'Sinerjik Etki',
    'k36_ap_o2d': 'Matriks desteği, viskoelastik koruma ve doku yenilenmesini bir arada sunan bütüncül yaklaşım.',
    'k36_ap_o3t': 'Hedeflenen Klinik Destek',
    'k36_ap_o3d': 'Dejeneratif ve travmatik eklem hasarlarında fonksiyonel iyileşme odaklı çözüm.',
    'k36_ap_o4t': 'Klinik Değer',
    'k36_ap_o4d': 'Klinik kanıtlara dayalı, fonksiyon odaklı bütüncül yaklaşım.',
}
# 7 dil yapısı: şimdilik tüm dillerde Türkçe (çeviri turunda doldurulacak)
K36 = {k: {l: v for l in L36} for k, v in _T36.items()}

# hekim listesi + kart üretici (ana sayfa özeti 'ana', Danışma Kurulu 'kur'); tr/esc çağıran kapsamdan gelir
_JS_HEKIM = (
    "window.IF_HEKIM=window.IF_HEKIM||[{img:'media/hekim/benedetto-pinto.webp',n:'k31_dr_n',r:'k31_dr_r',d:'k31_dr_d'},"
    "{img:'assets/img/hekim-capparucci.webp',n:'k36_dr2_n',r:'k36_dr2_r',d:'k36_dr2_d',pos:'50% 18%'}];\n"
    "window.k36Dr=(j,m,tr,esc)=>{const H=IF_HEKIM[j],B=window.IF_BASE||'',tv=k=>{const v=k?tr(k):'';return v&&v!==k?v:'';},"
    "im='<img src=\"'+esc(B+H.img)+'\" alt=\"\" width=\"200\" height=\"200\" loading=\"lazy\" decoding=\"async\"'+(H.pos?' style=\"object-position:'+H.pos+'\"':'')+'>',"
    "cap='<figcaption><b data-t=\"'+H.n+'\">'+esc(tv(H.n))+'</b>'+(tv(H.r)?'<span data-t=\"'+H.r+'\">'+esc(tv(H.r))+'</span>':'')"
    "+(m==='kur'&&tv(H.d)?'<small data-t=\"'+H.d+'\">'+esc(tv(H.d))+'</small>':'')+'</figcaption>';"
    "return m==='kur'?'<figure class=\"soon-c dr31\" style=\"--i:'+j+'\"><span class=\"dr31-ph\">'+im+'</span>'+cap+'</figure>'"
    ":'<figure class=\"dr32\" data-rv=\"up\" style=\"--i:'+j+'\"><div class=\"mk-av a'+(j+1)+' has-img\">'+im+'</div>'+cap+'</figure>';};\n")

# ürün içeriği: ürün adına göre alan anahtarları (WordPress'te ürün kaydının alanları: slogan, kısa açıklama, fazlar, 4 kart)
_JS_DET = r"""
/* Revize 36: ürün detay şablonu — alanlar ürün verisinden (p.k36 ya da UD36[ad]); boş alanın bloğu çizilmez */
const UD36={'ArthroPlus Kit':{slg:'k36_ap_slg',d:'k36_ap_d',
 faz:[['k36_ap_f1g','k36_ap_f1t','k36_ap_f1a'],['k36_ap_f2g','k36_ap_f2t','k36_ap_f2a']],
 oz:[['seq','k36_ap_o1t','k36_ap_o1d'],['syn','k36_ap_o2t','k36_ap_o2d'],['tgt','k36_ap_o3t','k36_ap_o3d'],['doc','k36_ap_o4t','k36_ap_o4d']]}};
const IC36={seq:'<circle cx="6" cy="12" r="3.2"/><circle cx="18" cy="12" r="3.2"/><path d="M9.6 12h4.8M12.6 9.8l2 2.2-2 2.2"/>',
 syn:'<path d="M12 3.5l7 2.8v5.2c0 4.3-3 7.6-7 9-4-1.4-7-4.7-7-9V6.3z"/><path d="M8.8 12.2l2.2 2.2 4.4-4.6"/>',
 tgt:'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4.4"/><circle cx="12" cy="12" r="1.2"/>',
 doc:'<path d="M7 3.5h7l4 4V20.5H7z"/><path d="M14 3.5v4h4M9.5 12.5h6M9.5 15.5h6M9.5 9.5h2.5"/>'};
function k36Det(p,L,axn){const D=$('#ucD');if(!D)return;
 const x=Object.assign({},UD36[p.n]||{},p.k36||{}),tv=k=>{if(!k)return'';const v=tr(k);return v&&v!==k?v:'';},R=['I','II','III','IV'];
 const sb=p.s&&SUBS()[p.s]?tr(SUBS()[p.s][1]):'',ey=[axn,sb].filter(Boolean).join(' · ');
 const ds=tv(x.d)||(p.d&&(p.d[L]||p.d.en||p.d.tr))||tr('d_lede').replace('{n}',p.n).replace('{a}',axn),slg=tv(x.slg);
 const faz=(x.faz||[]).map((f,i)=>({g:tv(f[0]),t:tv(f[1]),a:tv(f[2]),i})).filter(f=>f.g||f.t);
 const oz=(x.oz||[]).map(o=>({ic:IC36[o[0]]||IC36.doc,t:tv(o[1]),d:tv(o[2])})).filter(o=>o.t);
 const info=D.querySelector('.uc-info'),dg=D.querySelector('.uc-dg'),box=D.querySelector('.uc-box');if(!info||!dg)return;
 D.insertAdjacentHTML('afterbegin','<nav class="k36-bc" aria-label="'+esc2(tr('bc_l')!=='bc_l'?tr('bc_l'):'Sayfa yolu')+'"><ol></ol></nav>');
 setTimeout(()=>{const s=document.querySelector('#vUrunler .pg-det .bc ol'),t=D.querySelector('.k36-bc ol');if(s&&t)t.innerHTML=s.innerHTML;},0);
 info.insertAdjacentHTML('afterbegin','<div class="k36-hd"><p class="k36-ey">'+esc2(ey)+'</p><h1 class="k36-h">'+esc2(p.n)+'</h1>'
  +(slg?'<p class="k36-slg">'+esc2(slg)+'</p>':'')+'<p class="k36-p">'+esc2(ds)+'</p></div>'
  +(faz.length?'<ol class="k36-faz">'+faz.map(f=>'<li><span class="k36-fn">'+esc2(tr('k36_faz')+' '+R[f.i])+'</span>'+(f.g?'<b>'+esc2(f.g)+'</b>':'')
     +(f.t?'<strong>'+esc2(f.t)+'</strong>':'')+(f.a?'<small>'+esc2(f.a)+'</small>':'')+'</li>').join('')+'</ol>':'')
  +'<div class="k36-cta"><a class="b-pri k36-num" href="'+esc2((window.IF_BASE||'')+'iletisim.html?urun='+encodeURIComponent(p.n)+'#form')+'"><span>'+esc2(tr('k36_num'))+'</span><span class="o"></span></a>'
  +'<button type="button" class="k36-bro"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7.5 10.5 12 15l4.5-4.5M5 19.5h14"/></svg><span>'+esc2(tr('k36_bro'))+'</span></button></div>');
 const bro=info.querySelector('.k36-bro');if(bro)bro.addEventListener('click',()=>{IF.after=p.n;IF.openGate();});
 let at=dg;
 if(oz.length){dg.insertAdjacentHTML('afterend','<section class="k36-band" aria-labelledby="k36OzH"><h2 class="k36-sr" id="k36OzH">'+esc2(tr('k36_oz_h'))+'</h2><div class="k36-oz">'
   +oz.map(o=>'<div class="k36-oc"><span class="k36-oi"><svg viewBox="0 0 24 24" aria-hidden="true">'+o.ic+'</svg></span><h3>'+esc2(o.t)+'</h3>'+(o.d?'<p>'+esc2(o.d)+'</p>':'')+'</div>').join('')+'</div></section>');
  at=dg.nextElementSibling;}
 if(box){box.classList.add('k36-lk');at.insertAdjacentElement('afterend',box);}
}
"""

_CSS36 = """
/* Revize 36: ürün detay şablonu */
#vUrunler:has(#ucD:not([hidden]) .k36-hd)>.pg-det{display:none!important}
#vUrunler:has(#ucD:not([hidden]) .k36-hd) .hs.uc{padding-top:calc(var(--hdr,72px) + 28px)!important}
#vUrunler:has(#ucD:not([hidden]) .k36-hd) #ucD .uc-back,#vUrunler:has(#ucD:not([hidden]) .k36-hd) #ucD .uc-meta{display:none!important}
#ucD .k36-bc{margin:0 0 22px;font:500 14px/1.4 var(--f-b);color:#5B6B7B}
#ucD .k36-bc ol{display:flex;flex-wrap:wrap;gap:6px 10px;list-style:none;margin:0;padding:0}
#ucD .k36-bc li{display:flex;align-items:center;gap:10px}
#ucD .k36-bc li+li::before{content:"›";color:#9AAABA}
#ucD .k36-bc a{color:#4A6074;text-decoration:none;border-bottom:1px solid rgba(74,96,116,.35)}
#ucD .k36-bc a:hover{color:#12365F}
#vUrunler:has(#ucD:not([hidden]) .k36-hd) #ucD .uc-dg{align-items:center}
#vUrunler:has(#ucD:not([hidden]) .k36-hd) #ucD .uc-vis{background:radial-gradient(120% 95% at 50% 42%,#FFFFFF 0%,#F1F6FA 46%,#DDE9F1 100%)!important;border:1px solid rgba(18,54,95,.08);box-shadow:0 10px 30px rgba(18,54,95,.08)}
#vUrunler:has(#ucD:not([hidden]) .k36-hd) #ucD .uc-vis>small,#vUrunler:has(#ucD:not([hidden]) .k36-hd) #ucD .uc-vis>span{display:none!important}
.k36-hd{margin:0 0 22px}
.k36-ey{margin:0 0 10px;font:600 12.5px/1.4 var(--f-m);letter-spacing:.12em;text-transform:uppercase;color:#1F8F98}
.k36-h{margin:0;font:700 clamp(34px,3.4vw,50px)/1.1 var(--f-d);color:#12365F;letter-spacing:-.01em}
.k36-slg{margin:12px 0 0;font:600 clamp(17px,1.5vw,20px)/1.4 var(--f-d);color:#1F5AA6}
.k36-p{margin:14px 0 0;font:400 16px/1.7 var(--f-b);color:#4A6074;max-width:60ch}
.k36-faz{list-style:none;margin:0 0 24px;padding:0;display:flex;align-items:stretch;gap:28px}
.k36-faz li{position:relative;flex:1 1 0;min-width:0;display:flex;flex-direction:column;gap:3px;padding:14px 18px;border:1px solid rgba(18,54,95,.1);border-radius:16px;background:#F4F8FC}
.k36-faz li+li::before{content:"→";position:absolute;inset-inline-start:-22px;top:50%;transform:translateY(-50%);font:600 16px/1 var(--f-b);color:#4CBDB4}
[dir=rtl] .k36-faz li+li::before{content:"←"}
.k36-fn{font:600 11.5px/1.3 var(--f-m);letter-spacing:.12em;text-transform:uppercase;color:#1F8F98}
.k36-faz b{font:700 15px/1.3 var(--f-d);color:#12365F}
.k36-faz strong{font:600 14.5px/1.35 var(--f-b);color:#12365F}
.k36-faz small{font:400 13px/1.4 var(--f-b);color:#5B6B7B}
.k36-cta{display:flex;flex-wrap:wrap;align-items:center;gap:12px 14px}
.k36-cta .k36-num{text-decoration:none}
.k36-cta .b-pri .o{display:none!important}
.k36-bro{display:inline-flex;align-items:center;gap:9px;min-height:48px;padding:0 20px;border:1.5px solid rgba(18,54,95,.25);border-radius:999px;background:#fff;color:#12365F;font:600 15px/1 var(--f-b);cursor:pointer;transition:border-color .2s,background .2s}
.k36-bro:hover{border-color:#12365F;background:#F4F8FC}
.k36-bro svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.k36-band{position:relative;margin:44px 0 0;padding:44px 0;background:#12365F;box-shadow:0 0 0 100vmax #12365F;clip-path:inset(0 -100vmax)}
.k36-sr{position:absolute!important;width:1px!important;height:1px!important;overflow:hidden!important;clip:rect(0 0 0 0)!important;white-space:nowrap!important;margin:-1px!important;padding:0!important;border:0!important}
.k36-oz{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.k36-oc{padding:22px 20px;border:1px solid rgba(143,220,224,.25);border-radius:18px;background:rgba(255,255,255,.05)}
.k36-oi{display:grid;place-items:center;width:46px;height:46px;margin:0 0 14px;border-radius:50%;background:rgba(76,189,180,.14);color:#4CBDB4}
.k36-oi svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.k36-oc h3{margin:0 0 6px;font:700 16px/1.3 var(--f-d);color:#fff}
.k36-oc p{margin:0;font:400 14px/1.55 var(--f-b);color:#CFE0F2}
#vUrunler:has(#ucD:not([hidden]) .k36-hd) #ucD .uc-box.k36-lk{margin:36px 0 0}
#vUrunler:has(#ucD:not([hidden]) .k36-hd) #ucD .k36-band+.uc-box.k36-lk{margin-top:44px}
@media (max-width:1100px){.k36-oz{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){#vUrunler:has(#ucD:not([hidden]) .k36-hd) .hs.uc{padding-top:calc(var(--hdr,64px) + 18px)!important}
 .k36-faz{flex-direction:column;gap:22px}.k36-faz li+li::before{content:"↓";inset-inline-start:50%;top:-19px;transform:translateX(-50%)}
 [dir=rtl] .k36-faz li+li::before{content:"↓";transform:translateX(50%)}
 .k36-band{margin-top:32px;padding:32px 0}.k36-oz{grid-template-columns:1fr}
 .k36-cta>*{flex:1 1 100%;justify-content:center}}
/* Revize 36 madde 1: Capparucci fotoğrafı dikey; yüz ortada */
"""


def revize36(h):
    import json as _j
    # madde 1 — hekim kartları tek listeden
    h = _r36('const IF=window.IF=', _JS_HEKIM + 'const IF=window.IF=', h)
    h = _cut36(h, "kk&&j===0?'<figure class=\"soon-c dr31\"", "</figcaption></figure>'",
               "kk&&j<IF_HEKIM.length?k36Dr(j,'kur',tr,esc2)")
    h = _cut36(h, "j===0?'<figure class=\"dr32\"", "</figcaption></figure>'",
               "j<IF_HEKIM.length?k36Dr(j,'ana',tr,esc2)")
    # madde 2 — şablon (yalnız ürün ayrıntısı; liste görünümü değişmez)
    h = _r36('function ucGo(href,push){', _JS_DET + 'function ucGo(href,push){', h)
    h = _r36("ucExtra(p,L);if(window.k20Lock)k20Lock(p);", "ucExtra(p,L);if(window.k20Lock)k20Lock(p);k36Det(p,L,axn);", h)
    # madde 3 — kilit kutusu
    h = _r36("""'<div class="uc-box lock"><h2>'+tr('lk_t')+'</h2><p>'+tr('lk_b')+'</p><button type="button" class="b-pri" id="ucGate"><span>'+esc2(tr('pd_cta'))+'</span>""",
             """'<div class="uc-box lock"><h2>'+esc2(tr('k36_lk_t'))+'</h2><p>'+esc2(tr('k36_lk_b'))+'</p><button type="button" class="b-pri" id="ucGate"><span>'+esc2(tr('k36_lk_go'))+'</span>""", h)
    # madde 4 — Bilimsel Platform menü kartları (assets/img/ altındaki görseller BASE'e göre)
    h = _r36("nav_kurul:'genis/kurul-hekim.webp',nv_yay:'genis/hero-bilim.webp',ft_sss:'genis/hero-laboratuvar.webp'",
             "nav_kurul:'assets/img/bp-kurul.webp',nv_yay:'assets/img/bp-kutuphane.webp',ft_sss:'assets/img/bp-sss.webp'", h)
    h = _r36("(MG_IMG[k]?B()+'media/'+MG_IMG[k]:'')", "(MG_IMG[k]?B()+(/^assets\\//.test(MG_IMG[k])?'':'media/')+MG_IMG[k]:'')", h, 2)
    # numune talebi: İletişim formunda ürün adı not alanına yazılır
    h = _r36("if(!window.IFU||IFU.page==='home')go(0);",
             "if(!window.IFU||IFU.page==='home')go(0);\n/* Revize 36: ürün sayfasından gelen numune / bilgi talebi — ürün adı forma */\n"
             "{const u=new URLSearchParams(location.search).get('urun'),t=document.querySelector('#form textarea[name=not]');"
             "if(u&&t&&!t.value){const T0=(window.IF&&IF.T&&IF.T[IF.lang||'tr'])||{};t.value=(T0.k36_num_pre||'Numune / bilgi talebi: {n}').replace('{n}',u.slice(0,120))+'\\n';}}", h)
    h = _css36(h, _CSS36)
    by = {l: {k: v[l] for k, v in K36.items()} for l in L36}
    h = _r36('const IF=window.IF=', 'for(const [l,o] of Object.entries(%s))Object.assign(T[l]=T[l]||{},o);\nconst IF=window.IF=' % _j.dumps(by, ensure_ascii=False), h)
    return h
