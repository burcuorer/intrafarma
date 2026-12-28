# -*- coding: utf-8 -*-
"""Revize 91 (28.12.2026): firmanın 28 Aralık geri bildirimi (KOMUT-revize-91.md).
Yalnız Türkçe metinler değişir; yeni metinlerin çevirisi yoksa diğer dillerde Türkçesi görünür (CEVIRI-BEKLEYENLER.md).
 1 eksozom animasyonu "Transfer" → "Mesaj" · 2 ürün grupları 4+4 · 3 Kongre ve Etkinlikler 299+ · 4 Alanında Öncü Hekimler metni
 5 Klinik Alanlar 4+4 (menü ve sayfa) · 6 Bilimsel Kütüphane başlığı içerik olmasa da görünür · 7 Exonish Nazal 10 milyar / 7 ml
 8 "Bio-Dekontaminasyon Sistemleri" · 9 Cihan Aksoy bağlantısı · 10 Premium alt başlık iki satır · 11 on birinci hekim
 12 dört etkinlik · 13 ArthroPlus broşürü (yalnız Pro)"""
import json as _json91, re as _re91


def _r91(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 91: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


ETK91 = [  # firmanın "Kongre ve Etkinlikler" dosyası; yeniden eskiye
    ('campinject', '20–22 Kasım 2026', 'Calista Luxury Resort, Belek, Antalya', 'Campinject Ultraforce 2026',
     'Bilimsel paylaşımlar, değerli buluşmalar! Campinject Ultraforce 2026 etkinliğinde sağlık profesyonelleriyle bir araya gelerek bilimsel bilgi paylaşımında bulunduk, ürünlerimizi ve yenilikçi tedavi yaklaşımlarımızı tanıttık.'),
    ('baku', '3–6 Eylül 2026', 'Bakü Marriott Hotel Boulevard', 'Türkçe Konuşulan Ülkeler Ortopedi ve Travmatoloji Uluslararası Kongresi',
     'Uluslararası bilimsel platformlarda da varlığımızı güçlendirme vizyonumuz doğrultusunda Bakü’de düzenlenen kongrede farklı ülkelerden sağlık profesyonelleriyle bir araya geldik.'),
    ('italya', '5–7 Haziran 2026', 'İtalya', 'İntrafarma & Regenyal Project Toplantısı',
     'Uluslararası iş ortağımız Regenyal Laboratuvarları ile birlikte İtalya’da düzenlediğimiz bilimsel toplantıda, hekimlerimizle bir araya gelerek dejeneratif eklem hastalıklarına yönelik güncel tedavi yaklaşımlarını, bilimsel gelişmeleri ve klinik deneyimleri değerlendirdik.'),
    ('anadolu', '11 Nisan 2026', 'Mövenpick Hotel İstanbul Bosphorus', 'Regenflex Anadolu Buluşması',
     'Regenyal iş birliğiyle hayata geçirdiğimiz Regenflex Anadolu Buluşması’nda, Anadolu’nun farklı şehirlerinden hekimleri ortak bir bilimsel platformda buluşturduk. Güncel tedavi yaklaşımlarının ve klinik deneyimlerin ele alındığı toplantımızla mesleki etkileşimi ve bilimsel gelişimi destekledik.'),
]

CSS91 = r"""
/* ===== Revize 91 ===== */
/* madde 2 · ana sayfa ürün grupları: iki sütunda 4+4 */
@media (min-width:901px){html body #urunler .hp-l{grid-template-rows:repeat(4,auto)!important}}
/* madde 5 · Klinik Alanlar sayfası: 4+4 */
@media (min-width:761px){
 html body #site #vUzmanlik #uzG.uz-g.uz-g.uz-g{max-width:1040px!important;gap:22px!important}
 html body #site #vUzmanlik #uzG.uz-g .ua-c.ua-c.ua-c{flex:0 0 calc((100% - 66px)/4)!important;width:calc((100% - 66px)/4)!important}
}
/* madde 11 · 11 hekim: masaüstünde 6+5 (tek kart alt satırda kalmasın) */
@media (min-width:1100px){html body .soon-kur .soon-g:has(>:nth-child(11)):not(:has(>:nth-child(13))){--kn:6;gap:20px!important}
 html body .soon-kur .soon-g:has(>:nth-child(11)):not(:has(>:nth-child(13)))>*{flex-basis:calc((100% - 100px)/6)!important;width:calc((100% - 100px)/6)!important;padding-inline:12px!important}}
/* madde 13 · Pro ürün penceresi: broşür düğmesi */
html body #zoom .k91-bro{display:inline-flex;align-items:center;gap:10px;width:max-content;max-width:100%;min-height:44px;box-sizing:border-box;margin:0;padding:10px 20px;border:1px solid var(--k-a,#1E5AA8);border-radius:999px;background:#fff;color:var(--k-d,#12365f);font:600 14px/1.2 var(--f-b);text-decoration:none}
html body #zoom .k91-bro:is(:hover,:focus-visible){background:var(--k-a,#1E5AA8);color:#fff}
html body #zoom .k91-bro svg{width:18px;height:18px;flex:none;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
/* madde 10 · Premium alt başlık: iki satır */
html body .vh .vh-kit .k18-alt{white-space:pre-line}
/* madde 12 · etkinlik kartları: dört kart yan yana ya da 2+2 */
html body #etkinlikler .l77-g:has(>:nth-child(4)){grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
@media (max-width:760px){html body #etkinlikler .l77-g:has(>:nth-child(4)){grid-template-columns:minmax(0,1fr);gap:18px}}
html body #etkinlikler .l77-c h3{font-size:18px}
html body #etkinlikler .l77-m{text-transform:none;letter-spacing:.01em}
"""

JS91 = r"""
/* madde 13 · Pro ürün penceresi: dosyası olan broşür tek dokunuşla iner ("Pro'da broşürü indir" düğmesinin varış yeri) */
(function(){const g=window.k51Pro;window.k51Pro=function(p){g&&g(p);const z=document.getElementById('zoom');if(!z)return;z.querySelectorAll('.k91-bro').forEach(e=>e.remove());
 const d=((p&&p.docs)||[]).find(x=>x&&+x.ty===2&&x.url);if(!d)return;const at=[...z.querySelectorAll('.k51-pro .k51-pd,.k51-pro .k51-pslg')].pop()||z.querySelector('#zTitle');if(!at)return;
 const a=document.createElement('a');a.className='k91-bro';a.href=d.url;a.target='_blank';a.rel='noopener';a.setAttribute('download','');
 a.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7.5 10.5 12 15l4.5-4.5M5 19.5h14"/></svg><span data-t="k91_bro"></span>';a.lastChild.textContent=window.IF&&IF.tr?IF.tr('k91_bro'):'Broşürü indir';at.after(a);};})();
"""


def revize91(h):
    tr = {
        'k42_e3': 'Mesaj',                                                                        # 1
        'kr_p': 'Bilimsel gelişim yolculuğumuzda bilgi birikimleri ve klinik uzmanlıklarıyla bize eşlik eden ulusal ve uluslararası sağlık profesyonelleri.',  # 4
        'k18_s3_alt': 'Özgün Protokolleri ile\nİntrafarma Ardışık Tedavi Platformu',               # 10
    }
    # 7 dilde: yeni kayıtlar (çevirisi olmayan dilde Türkçesi)
    yeni = {'k91_dr11_n': 'Uzm. Dr. Ayşegül Ellialtıoğlu', 'k91_dr11_r': 'Fiziksel Tıp ve Rehabilitasyon Uzmanı',
            'k91_bro': 'Broşürü indir'}  # 11
    etk = []
    for i, (g, t, y, b, m) in enumerate(ETK91):
        k = 'k91_et%d_' % (i + 1)
        yeni.update({k + 't': t, k + 'y': y, k + 'b': b, k + 'm': m})
        etk.append({'img': 'media/etkinlik/%s.webp' % g, 'tarih': t, 'yer': k + 'y', 'baslik': k + 'b', 'metin': k + 'm'})
    for i in range(len(ETK91)):
        yeni.pop('k91_et%d_t' % (i + 1))

    # 3 · Kongre ve Etkinlikler sayısı
    h = _r91('<b data-n="200" data-suf="+" data-rk="kongre">200+</b>', '<b data-n="299" data-suf="+" data-rk="kongre">299+</b>', h)
    h = _r91("kongre:'200+'", "kongre:'299+'", h, 2)
    # 6 · Bilimsel Kütüphane: boşken de başlık ve bağlantılar açık; bölümde tek satırlık not
    a = h.index(" if(id==='#blog'){const w=document.getElementById('yayinlar')")
    b = h.index("return true;}\n", a) + len("return true;}\n")
    h = h[:a] + h[b:]
    # 7 · Exonish Nazal: doz ve adres; eski etiketli görsel ve 3B model gösterilmez ("Görsel yakında")
    h = _r91('Exonish Nazal · 5 milyar / 5 ml', 'Exonish Nazal · 10 milyar / 7 ml', h, 3)
    h = _r91('[["k83_en_b0", "5 milyar (5 × 10⁹)"], ["k83_en_b1", "5 ml"]]', '[["k83_en_b0", "10 milyar (10 × 10⁹)"], ["k83_en_b1", "7 ml"]]', h)
    h = _r91('window.SLU51={', 'window.SLU51={"exonish-nazal-5-milyar-5-ml": "exonish-nazal-10-milyar-7-ml",', h)
    # 8 · ürün grubu adı
    h = _r91('"Biyo-dekontaminasyon Sistemleri", "Hipsafe"]', '"Bio-Dekontaminasyon Sistemleri", "Hipsafe"]', h)
    # 5 · Klinik Alanlar menüsü: 4+4
    h = _r91("[...lst.children].slice(5).forEach(li=>l2.appendChild(li))", "[...lst.children].slice(4).forEach(li=>l2.appendChild(li))", h)
    # 9 · Prof. Dr. Cihan Aksoy
    h = _r91("site:'https://www.acibadem.com.tr/doktor/cihan-aksoy/'", "site:'https://www.neuroverseclinic.com/prof-dr-cihan-aksoy/'", h)
    # 11 · on birinci hekim (yalnız Kurul sayfası; ana sayfada ilk dört)
    h = _r91("r:'k82_dr10_r',pos:'50% 30%'}];", "r:'k82_dr10_r',pos:'50% 30%'},{img:'media/hekim/aysegul-ellialtioglu.webp',n:'k91_dr11_n',"
             "site:'https://www.draysegulellialtioglu.com/',r:'k91_dr11_r',pos:'50% 30%'}];", h)
    # 13 · ArthroPlus broşürü: Pro › ürün penceresi ve Belge merkezi (panel varsa ürün kaydından gelir)
    h = _r91("/* Pro belge kütüphanesi: panelde ürünlere eklenen belgelerden oluşur",
             "/* Revize 91 madde 13 · panel yokken: ürün broşürü (yalnız Pro) */\n"
             "if(!window.IF_CMS){const p=((window.IFD||{}).PRODS||[]).find(x=>x.n==='ArthroPlus Kit');if(p&&!(p.docs&&p.docs.length))p.docs=[{n:'Broşür',ty:2,url:(window.IF_BASE||'')+'media/belge/arthroplus-kit-brosur.pdf'}];}\n"
             "/* Pro belge kütüphanesi: panelde ürünlere eklenen belgelerden oluşur", h)
    # Belge merkezi: panel yokken gerçek broşür örnek listenin başına eklenir, örnekler yerinde kalır
    h = _r91("d.url||'']);}));window.IF_DOCS=D;}", "d.url||'']);}));window.IF_DOCS=D;}\nif(!window.IF_CMS){window.IF_DOCS91=IF_DOCS;window.IF_DOCS=[];}", h)
    h = _r91(" const ax=$('#catAx');ax.innerHTML='';\n ax.appendChild(chip(IF.tr('dt_all'),CS.dt<0,",
             " if(window.IF_DOCS91&&!DOCS.k91){DOCS=IF_DOCS91.concat(DOCS);DOCS.k91=1;}\n const ax=$('#catAx');ax.innerHTML='';\n ax.appendChild(chip(IF.tr('dt_all'),CS.dt<0,", h)

    h = _r91("'</b><small>'+IF.tr('d_fmt')+'</small>", "'</b><small>'+(o.d[2]?'PDF':IF.tr('d_fmt'))+'</small>", h)

    k = h.index('const IF=window.IF=')
    js = ('/* ===== Revize 91 (28.12.2026) ===== */\n'
          'Object.assign(T.tr,' + _json91.dumps(tr, ensure_ascii=False) + ');\n'
          'for(const l of Object.keys(T))Object.assign(T[l],' + _json91.dumps(yeni, ensure_ascii=False) + ');\n'
          'window.IF_ETKINLIK=' + _json91.dumps(etk, ensure_ascii=False) + ';\n')
    js += JS91
    h = h[:k] + js + h[k:]
    i = h.rindex('</style>')
    return h[:i] + CSS91 + h[i:]
