# -*- coding: utf-8 -*-
"""Revize 96 (31.12.2026): KOMUT-revize-96.md
 1 Bilimsel Kütüphane: TissYou'nun Arthrys sayfasındaki yedi klinik çalışma. Herkese açık sayfada bölge, yazar, kurum ve yıl;
   tam başlık ve bağlantı sağlık profesyoneli girişinden sonra Pro > Belge merkezi > Yayınlar'da (dosya kopyalanmaz, TissYou'ya gider)
 2 Hipsafe Türkçe kullanım kılavuzu: Pro > ürün penceresi ve Belge merkezi
Yalnız Türkçe (CEVIRI-BEKLEYENLER.md)."""
import json as _json96
import html as _html96


def _r96(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 96: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


# (tür, herkese açık başlık, yazar, kurum/dergi, yıl, Pro başlığı, bağlantı)
YAYIN96 = [
    ('kr', 'Diz eklemi', 'Federico Valli', 'IRCCS Istituto Ortopedico Galeazzi, Milano', 2022, 'Diz osteoartriti', '4480/?tmstv=1743090127'),
    ('kr', 'Diz ve kalça eklemi', 'Francesco Fiacchi', 'Mantova, İtalya', 2022, 'Diz ve kalça osteoartriti', '4490/?tmstv=1743090078'),
    ('kr', 'Başparmak kök eklemi', 'Paolo Donato Cortese, Paola Bortot', 'Centro di Medicina Villorba, Treviso', 2023, 'Rizartroz (başparmak kök eklemi)', '4495/?tmstv=1743090079'),
    ('rk', 'Diz yan bağı', 'Binh Luu Thi ve ark.', 'Journal of Clinical & Medical Surgery', 2023, 'Diz yan bağı ağrısı', '4500/?tmstv=1743090080'),
    ('kr', 'Dirsek tendonları', 'Francesco Porta', 'Pistoia, İtalya', 2023, 'Epikondilit', '4505/?tmstv=1743090081'),
    ('kr', 'Omuz tendonu', 'Luca Latini ve ark.', 'Carlo Urbani Hastanesi, Senigallia', 2023, 'Supraspinatus tendon yırtığı', '4510/?tmstv=1743090083'),
    ('kr', 'Bel bölgesi', 'Maciej Materkowski ve ark.', 'Polish Doctors Consortium', 2024, 'Bel ağrısı', '4515/?tmstv=1743090084'),
]
TUR96 = {'kr': 'Klinik rapor', 'rk': 'Randomize kontrollü çalışma'}

CSS96 = r"""
/* ===== Revize 96 · Bilimsel Kütüphane ===== */
.k96-p{max-width:62ch;margin:0 0 28px;color:var(--ink-2);font-size:16px;line-height:1.6}
.k96-g{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.k96-g>li{display:flex}
.k96-c{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;width:100%;min-height:232px;padding:22px;border-radius:18px;border:1px solid rgba(16,64,104,.14);background:#fff;color:var(--ink);transition:border-color .2s,box-shadow .2s,transform .2s}
.k96-c:hover{border-color:rgba(16,64,104,.34);box-shadow:0 12px 30px rgba(16,64,104,.10);transform:translateY(-2px)}
.k96-c:focus-visible{outline:3px solid #1E5AA8;outline-offset:3px}
.k96-c small{color:#17707A;font-weight:600;font-size:13px;line-height:1.35}
.k96-c b{margin-top:10px;font-weight:700;font-size:20px;line-height:1.25;color:#12365F}
.k96-c span{margin-top:10px;font-size:14px;line-height:1.5;color:var(--ink-2)}
.k96-c i{font-style:normal;display:flex;align-items:center;gap:8px;margin-top:auto;padding-top:16px;font-size:14px;font-weight:600;color:#1E5AA8}
.k96-c i svg{width:16px;height:16px;flex:none;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.k96-c.k96-son{background:#12365F;border-color:#12365F}
.k96-c.k96-son b,.k96-c.k96-son i{color:#fff}
.k96-c.k96-son span{color:rgba(255,255,255,.84)}
@media (max-width:1100px){.k96-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){.k96-g{grid-template-columns:minmax(0,1fr);gap:12px}.k96-c{min-height:0;padding:18px}.k96-c b{margin-top:6px;font-size:18px}.k96-c span{margin-top:6px}.k96-c i{padding-top:12px}}
/* Pro: telefonda Ürünler, Belgeler ve Talepler panelinin zemini bilgisayardaki gibi açık (turkuaz kalıyordu) */
@media (max-width:1100px){html body .cat,html body .cat.pro-mode{background:rgb(246,250,251)}}
@media (prefers-reduced-motion:reduce){.k96-c{transition:none}.k96-c:hover{transform:none}}
"""

JS96 = r"""
/* herkese açık kartlar: sağlık profesyoneli girişi, ardından Belge merkezi > Yayınlar */
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('.k96-c');if(!b||!window.IF||!IF.openGate)return;IF.after='#yayin';IF.openGate();});
"""


def revize96(h):
    esc = lambda s: _html96.escape(s, quote=True)
    kilit = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>'
    tr = {'k96_p': 'TissYou’nun Arthrys ürün grubu sayfasında yer verdiği klinik çalışmalar. Yeni yayınlar geldikçe bu bölüme eklenecek.',
          'k96_oku': 'Çalışmayı oku', 'k96_son': 'Sağlık profesyoneli misiniz?',
          'k96_sonp': 'Çalışmaların tamamı sağlık profesyonellerine açıktır. Kısa bir onayla hepsine ulaşın.', 'k96_gir': 'Yayınlara git',
          'k96_ac': 'Aç', 'k96_dis': 'TissYou sayfasında açılır · İngilizce'}
    kart = ''
    for i, (t, ad, yz, kr, yil, _p, _u) in enumerate(YAYIN96, 1):
        tr['k96_t' + t] = TUR96[t]
        tr['k96_b%d' % i] = ad
        kart += ('<li><button type="button" class="k96-c"><small data-t="k96_t%s"></small><b data-t="k96_b%d"></b><span>%s<br>%s&nbsp;·&nbsp;%d</span>'
                 '<i>%s<em style="font-style:normal" data-t="k96_oku"></em></i></button></li>' % (t, i, esc(yz), esc(kr), yil, kilit))
    kart += ('<li><button type="button" class="k96-c k96-son"><b data-t="k96_son" style="margin-top:0"></b><span data-t="k96_sonp"></span>'
             '<i>%s<em style="font-style:normal" data-t="k96_gir"></em></i></button></li>' % kilit)
    h = _r96('<p class="pend-card"><i aria-hidden="true"></i><span data-t="bl_soon"></span></p>',
             '<p class="k96-p" data-t="k96_p"></p><ul class="k96-g">' + kart + '</ul>', h)

    # Pro · Belge merkezi: [başlık, tür 4 = yayın, bağlantı, -, alt satır]
    pro = [['Arthrys — ' + p + ' · ' + TUR96[t], 4, 'https://www.tissyou.com/download/' + u, None, yz + ' · ' + str(yil)] for t, _a, yz, _k, yil, p, u in YAYIN96]
    h = _r96("if(!window.IF_CMS){window.IF_DOCS91=IF_DOCS;window.IF_DOCS=[];}",
             "window.IF_DOCS=(window.IF_DOCS||[]).concat(" + _json96.dumps(pro, ensure_ascii=False).replace(', null, ', ', undefined, ') + ");/* Revize 96 */\n"
             "if(!window.IF_CMS){window.IF_DOCS91=IF_DOCS;window.IF_DOCS=[];}", h)
    h = _r96("(o.d[2]?'PDF':IF.tr('d_fmt'))", "(o.d[4]?esc(o.d[4])+' · '+esc(IF.tr('k96_dis')):o.d[2]?'PDF':IF.tr('d_fmt'))", h)
    h = _r96("target=\"_blank\" rel=\"noopener\">'+IF.tr('d_dl')+'</a>':'');", "target=\"_blank\" rel=\"noopener\">'+IF.tr(o.d[4]?'k96_ac':'d_dl')+'</a>':'');", h)
    h = _r96("const nm=IF.after;IF.after='';\n if(nm){", "const nm=IF.after;IF.after='';\n if(nm==='#yayin')openPro('docs',{dt:4});\n else if(nm){", h)

    # Hipsafe kılavuzu (panel varsa ürün kaydından gelir)
    a = "p.docs=[{n:'Broşür',ty:2,url:(window.IF_BASE||'')+'media/belge/arthroplus-kit-brosur.pdf'}];"
    h = _r96(a, a + "const q=((window.IFD||{}).PRODS||[]).find(x=>x.n==='Hipsafe');if(q&&!(q.docs&&q.docs.length))"
             "q.docs=[{n:'Kullanım kılavuzu',ty:0,url:(window.IF_BASE||'')+'media/belge/hipsafe-kullanim-kilavuzu.pdf'}];", h)

    i = h.rindex('</style>')
    h = h[:i] + CSS96 + h[i:]
    k = h.index('const IF=window.IF=')
    return h[:k] + ('/* ===== Revize 96 (31.12.2026) ===== */\n'
                    'for(const l of Object.keys(T))Object.assign(T[l],' + _json96.dumps(tr, ensure_ascii=False) + ');\n' + JS96) + h[k:]
