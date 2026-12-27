# -*- coding: utf-8 -*-
"""Revize 88 (27.12.2026): Regenflex T&M › Fan Tekniği çizimi ve sitede tek yazı ailesi (KOMUT-revize-88.md).
1) İğne/kanül şeması yerine teknik doku kesiti: media/gorsel/kanul/igne.svg, kanul.svg. Yazılar HTML katmanında, 7 dil.
2) IBM Plex Mono kaldırıldı: --f-m artık --f-b'yi izler (Poppins; Rusça ve Arapçada o dilin kendi fontu). Yeni kurallarda --f-m kullanılmaz."""
import json as _json88, re as _re88

T88 = {
    'tr': {'k88_ig': 'İğne enjeksiyonu', 'k88_kn': 'Kanül enjeksiyonu', 'k88_kes': 'Keskin uç', 'k88_kun': 'Künt uç', 'k88_l1': 'Deri', 'k88_l2': 'Deri altı', 'k88_l3': 'Peritendinöz alan', 'k88_l4': 'Tendon'},
    'en': {'k88_ig': 'Needle injection', 'k88_kn': 'Cannula injection', 'k88_kes': 'Sharp tip', 'k88_kun': 'Blunt tip', 'k88_l1': 'Skin', 'k88_l2': 'Subcutis', 'k88_l3': 'Peritendinous', 'k88_l4': 'Tendon'},
    'ar': {'k88_ig': 'الحقن بالإبرة', 'k88_kn': 'الحقن بالقنية', 'k88_kes': 'طرف حاد', 'k88_kun': 'طرف غير حاد', 'k88_l1': 'الجلد', 'k88_l2': 'تحت الجلد', 'k88_l3': 'حول الوتر', 'k88_l4': 'الوتر'},
    'it': {'k88_ig': 'Iniezione con ago', 'k88_kn': 'Iniezione con cannula', 'k88_kes': 'Punta affilata', 'k88_kun': 'Punta smussa', 'k88_l1': 'Cute', 'k88_l2': 'Sottocute', 'k88_l3': 'Peritendineo', 'k88_l4': 'Tendine'},
    'ru': {'k88_ig': 'Инъекция иглой', 'k88_kn': 'Инъекция канюлей', 'k88_kes': 'Острый кончик', 'k88_kun': 'Тупой кончик', 'k88_l1': 'Кожа', 'k88_l2': 'Подкожный слой', 'k88_l3': 'Перитенд. зона', 'k88_l4': 'Сухожилие'},
    'es': {'k88_ig': 'Inyección con aguja', 'k88_kn': 'Inyección con cánula', 'k88_kes': 'Punta afilada', 'k88_kun': 'Punta roma', 'k88_l1': 'Piel', 'k88_l2': 'Subcutáneo', 'k88_l3': 'Peritendinoso', 'k88_l4': 'Tendón'},
    'fr': {'k88_ig': 'Injection à l’aiguille', 'k88_kn': 'Injection à la canule', 'k88_kes': 'Pointe tranchante', 'k88_kun': 'Pointe mousse', 'k88_l1': 'Peau', 'k88_l2': 'Sous-cutané', 'k88_l3': 'Péritendineux', 'k88_l4': 'Tendon'},
}

JS88 = r"""/* Revize 88: teknik doku kesiti (iğne / kanül); yazılar çizimin üstünde HTML, her dilde */
 const FAN=()=>{const d=(window.IF_BASE||'')+'media/gorsel/kanul/',t=k=>esc(tr(k));
  return '<div class="k88">'+[['igne','k88_kes','k88_ig'],['kanul','k88_kun','k88_kn']].map(a=>'<figure><div class="k88-c"><img src="'+d+a[0]+'.svg?v=88" alt="" width="460" height="404" loading="lazy" decoding="async">'
   +[1,2,3,4].map(i=>'<i class="k88-l'+i+'">'+t('k88_l'+i)+'</i>').join('')+'<i class="k88-u">'+t(a[1])+'</i></div><figcaption>'+t(a[2])+'</figcaption></figure>').join('')+'</div>';};
"""

CSS88 = """
/* Revize 88: Fan Tekniği çizimi */
html body .k88{display:grid;grid-template-columns:1fr 1fr;gap:12px}
html body .k88 figure{margin:0;padding:0;border:1px solid #D9E3EC;border-radius:12px;overflow:hidden;background:#fff}
html body .k88 .k88-c{position:relative;container-type:inline-size;direction:ltr}
html body .k88 img{display:block;width:100%;height:auto;max-width:none;margin:0;border:0;border-radius:0}
html body .k88 i{position:absolute;right:8px;transform:translateY(-50%);font:500 10px/1 var(--f-b);font-size:clamp(10px,4cqw,13px);font-style:normal;letter-spacing:0;white-space:nowrap;color:#12365F;text-shadow:0 0 3px #fff,0 0 3px #fff,0 0 3px #fff,0 0 2px #fff}
html body .k88 .k88-l1{top:42.6%}html body .k88 .k88-l2{top:57.9%}html body .k88 .k88-l3{top:70.3%}html body .k88 .k88-l4{top:85.1%}html body .k88 .k88-u{top:17.3%;right:28.5%}
html body .k88 figure+figure :is(.k88-l1,.k88-l2,.k88-l3,.k88-l4){display:none}
html body .k88 figcaption{padding:10px 12px;border-top:1px solid #D9E3EC;background:#F4F8FC;color:#12365F;font:600 13px/1.35 var(--f-b);letter-spacing:0;text-align:start}
@media (max-width:560px){html body .k88{grid-template-columns:1fr}}
html body :is(code,kbd,samp){font-family:var(--f-b)}
html:lang(ru) body .sf-col h4{letter-spacing:0;font-size:11px;white-space:nowrap}
/* Revize 88: ürün bilgisi başlıkları */
html body .k51 h3,html body #zoom .k51 h3,html body #zoom .k51 h4{font-weight:600;letter-spacing:.03em}
"""


def _r88(a, b, h, n=1):
    c = h.count(a)
    if c != n:
        raise SystemExit('REVİZE 88: eşleşme %d (beklenen %d): %s' % (c, n, a[:90]))
    return h.replace(a, b)


def revize88(h):
    # 1) çizim
    i = h.index(" const FAN='<div class=\"k51-fanf\">")
    j = h.index(" const ICG=[", i)
    if j - i > 2200:
        raise SystemExit('REVİZE 88: çizim bloğu bulunamadı')
    h = h[:i] + ' ' + JS88 + h[j:]
    h = _r88("+FAN.replace('__IG__',esc(tr('k51_fan_ig'))).replace('__KN__',esc(tr('k51_fan_kn')))+'</div>'", "+FAN()+'</div>'", h)
    a = '/* Mobil 1 madde 3: telefonda liste içeriği'
    h = _r88(a, '/* Revize 88 metinleri */\nfor(const [l,o] of Object.entries(' + _json88.dumps(T88, ensure_ascii=False) + '))Object.assign(T[l]=T[l]||{},o);\n' + a, h)
    # 2) tek yazı ailesi. Poppins büyük harfi daha geniş: eski aralık yarıya iner, satır genişliği aynı kalır
    say = [0]

    def aralik(m):
        def yari(x):
            say[0] += 1
            v = '%.3f' % (float(x.group(1)) / 2)
            return 'letter-spacing:' + v.lstrip('0').rstrip('0') + 'em'
        return _re88.sub(r'letter-spacing:(0?\.\d+)em', yari, m.group(0))
    h = _re88.sub(r'\{[^{}]*var\(--(?:f-m|mono)[,)][^{}]*\}', aralik, h)
    if say[0] < 80:
        raise SystemExit('REVİZE 88: harf aralığı kuralları bulunamadı (%d)' % say[0])
    h = _r88('--f-m:"IBM Plex Mono",ui-monospace,Menlo,Consolas,monospace;', '--f-m:var(--f-b);', h)
    h = _r88(';--f-m:"IBM Plex Sans Arabic","IBM Plex Mono",ui-monospace,monospace}', '}', h)
    h = _r88('var(--mono,ui-monospace,monospace)', 'var(--f-b)', h, 2)
    h = _r88('FM=\'"IBM Plex Mono", Menlo, monospace\'', 'FM=\'"Poppins", Arial, sans-serif\'', h)
    i = h.rindex('</style>')
    return h[:i] + CSS88 + h[i:]
